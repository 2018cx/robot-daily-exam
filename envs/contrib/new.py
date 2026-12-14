# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6,<7", "tomli-w>=1,<2"]
# ///
"""Create a one-day contribution from a released 1204 exam."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tomllib

import tomli_w
import yaml

CONTRIB = Path(__file__).resolve().parent
SCENES = ("home", "office", "hospital", "library", "restaurant", "supermarket")
WORLD = Path("environment/world/world.yaml")


def one_day(source, package):
    task = tomllib.loads((source / "task.toml").read_text())
    world = yaml.safe_load((source / WORLD).read_text())
    steps = task["steps"]
    if [s["name"] for s in steps] != [f"d{i}" for i in range(1, 11)] or world["n_days"] != 10:
        raise ValueError("Expected a ten-day 1204 package")

    task["task"]["name"] = f"robot-daily-exam/{package}"
    task["task"]["description"] = "One day in a candidate Robot Daily Exam environment"
    task["task"]["keywords"] = ["embodied", "robot"]
    task["metadata"]["days"] = 1
    task["metadata"].pop("task_version", None)  # The release hash no longer applies.
    # Harbor normally collects the world summary on the final day.
    summary = next(a for a in steps[-1]["artifacts"] if a["source"] == "/world_logs/life.json")
    steps[0]["artifacts"].append(summary)
    task["steps"] = steps[:1]

    world["n_days"] = 1
    for field in ("requests", "moves"):
        world["job"][field] = [item for item in world["job"][field] if item["day"] == 1]
    return tomli_w.dumps(task), yaml.safe_dump(world, sort_keys=False, allow_unicode=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="scene followed by a short name, e.g. home-quiet-morning")
    parser.add_argument("mode", choices=("nav", "motors"))
    args = parser.parse_args()
    scene = args.name.split("-")[0]
    if scene not in SCENES or not re.fullmatch(r"[a-z]+(-[a-z0-9]+)+", args.name):
        parser.error("Use <scene>-<short-name>. Scenes: " + ", ".join(SCENES))

    source = CONTRIB.parent / "robot-daily-exam" / f"rdev3-{scene}-10d-{args.mode}"
    folder = CONTRIB / args.name
    target = folder / f"{args.name}-1d-{args.mode}"
    if not source.is_dir():
        parser.error(f"Missing released exam {source.name}. Check the 1204 packages first.")
    if folder.is_symlink() or target.exists() or target.is_symlink():
        parser.error(f"Cannot create {target}. Choose another name or use the existing package.")

    # Copy only tracked files, excluding local logs, credentials and caches.
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=source, text=True).split("\0")
    if "steps/d1/tests/test.sh" not in files:
        parser.error("Run from a git checkout of the 1204 exams")
    task, world = one_day(source, target.name)
    target.mkdir(parents=True)
    for name in files:
        if not name or name == "task.toml" or Path(name) == WORLD:
            continue
        if name.startswith("steps/") and not name.startswith("steps/d1/"):
            continue
        if name.startswith("environment/factory/TASK_") and not name.endswith("/TASK_d1.md"):
            continue
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / name, dest)
    (target / "task.toml").write_text(task)
    (target / WORLD).write_text(world)

    # An existing idea keeps its description and credits.
    description = folder / "CONTRIB.md"
    if not description.exists() and not description.is_symlink():
        template = (CONTRIB / "TEMPLATE/CONTRIB.md").read_text()
        template = template.replace("<name>", args.name).replace("<package>", target.name)
        template = template.replace("<scene>", scene).replace("(nav / motors)", f"({args.mode})")
        template = template.replace("New subtasks / New scene / New robot", "New subtasks")
        description.write_text(template.replace("Idea / Runnable", "Runnable"))
    else:
        print("Kept CONTRIB.md. Add the runnable sections from TEMPLATE/CONTRIB.md for this package and mark it Unverified.")
    print(f"Created envs/contrib/{args.name}/{target.name} from {source.name}.")
    print("Edit CONTRIB.md and the requests and scoring in environment/world/world.yaml.")
    print("See CONTRIBUTING.md for validation. No simulator or model has been run.")


if __name__ == "__main__":
    main()
