# Contributing to Robot Daily Exam

**An idea is enough to open a pull request for 2.0.** If you have a working package, show what happened on one day. **A reference solution is strongly encouraged for a runnable PR and required for release.**

| You want to | How |
|---|---|
| Contribute an idea, subtasks, a scene or a robot | Open a PR to [`2.0.0-dev`](https://github.com/tapeo-ai/robot-daily-exam/tree/2.0.0-dev) for one folder under `envs/contrib/` |
| Put a model or harness on the leaderboard | [Submit results on the website](evals/README.md#submitting-to-the-leaderboard) |
| Report a problem | Open an issue with the "Problem report" form |
| Fix the documentation or a script | Open a PR to `main` |

You can also email **dengjiaji@gmail.com** with the same content and the PR title as the subject.

## Contributing to 2.0

### One contribution is one folder

| Stage | What to submit | When it is ready for review |
|---|---|---|
| Idea | `envs/contrib/<name>/CONTRIB.md` only | You describe the users, requests, success criteria and what the robot needs to discover. No run is needed. |
| Runnable | The same file plus a Harbor package | You [ran one day](#validation) with an agent or a reference solution and describe the outcome in the PR. |

**Idea.** Copy [the template](https://github.com/tapeo-ai/robot-daily-exam/blob/2.0.0-dev/envs/contrib/TEMPLATE/CONTRIB.md) through “Hidden context”. See [a complete example](https://github.com/tapeo-ai/robot-daily-exam/blob/2.0.0-dev/envs/contrib/TEMPLATE/EXAMPLE.md). On GitHub, select `2.0.0-dev` and use **Add file** to create `envs/contrib/home-quiet-morning/CONTRIB.md` with your own folder name. You can do this entirely in the browser.

**Runnable.** Add your Harbor package under `envs/contrib/<name>/<package>/`. Start with [one day in an existing scene](#subtasks-in-an-existing-scene). A [new scene or robot](#a-new-scene-or-a-new-robot) also needs public images, Dockerfiles and asset licenses. You can add a package to an existing idea. Keep the original contributors in the credits.

### How a contribution moves

1. **Open a PR.** Use Draft while you are writing. Mark it ready for review when it meets either row above. A missing solution does not block review or merge.
2. **Become a candidate.** We review the design and, for runnable packages, check the environment, scoring and asset licenses. Once merged into `2.0.0-dev`, anyone can build on the contribution in a follow-up PR.
3. **Join a release.** We select candidates and verify the final build against the [maintainer checklist](https://github.com/tapeo-ai/robot-daily-exam/blob/2.0.0-dev/envs/contrib/VERIFICATION.md). Before release, maintainers must reproduce a solution for every new subtask, check that incorrect actions earn no credit and confirm the tasks can all be completed in one continuous day. Only released exams count towards the leaderboard.

Contributions included in 2.0 are acknowledged in its release notes and paper. For substantial contributions we invite the contributors to join the paper as authors.

### The pull request

1. For local work, fork the repository. In the fork dialog, clear "Copy the `main` branch only", so that your fork has `2.0.0-dev`.
2. Branch from `2.0.0-dev` and add or update one folder. Use a short lowercase name with the scene first, such as `home-quiet-morning`.

   ```bash
   git clone https://github.com/<you>/robot-daily-exam && cd robot-daily-exam
   git checkout -b <name> origin/2.0.0-dev
   ```

   If your fork has only `main`, take the branch from this repository instead:

   ```bash
   git remote add upstream https://github.com/tapeo-ai/robot-daily-exam
   git fetch upstream 2.0.0-dev && git checkout -b <name> upstream/2.0.0-dev
   ```

3. Commit and push your folder to your fork. Open a PR with `2.0.0-dev` as the base. If it went to `main`, we can move it.
4. Choose a title below and fill in the PR description. For an idea, delete the validation and image sections.

| Title | For |
|---|---|
| `[Idea] <one line>` | An idea |
| `[Subtasks] <scene>: <one line>` | New subtasks, users or hidden context in one of the six scenes |
| `[Scene] <place>: <one line>` | A new scene |
| `[Robot] <robot>: <one line>` | A new robot |

A title might be `[Subtasks] hospital: night-shift handover, four subtasks`.

By opening a pull request you agree that the files in it are released under this repository's [MIT license](LICENSE).

### Subtasks in an existing scene

From the repository root on `2.0.0-dev`, create a one-day package with the released images. The name starts with the scene (`home`, `office`, `library`, `hospital`, `restaurant` or `supermarket`). Choose `nav` or `motors`. The command uses [uv](evals/README.md#1-install-three-things) and does not start Docker or call a model.

```bash
uv run envs/contrib/new.py home-quiet-morning nav
```

This creates `envs/contrib/home-quiet-morning/home-quiet-morning-1d-nav/` and a `CONTRIB.md` if one does not already exist. It keeps the scene's original day, including its requests. **Edit the day before you run it.** Copying a full released exam by hand would schedule ten days.

- In `environment/world/world.yaml`, edit the users, items, requests, hidden context and scoring. The [available assets](ASSETS.md) are already in the images.
- Keep `environment/render/stage.json` in sync with what the cameras should draw. See [the package layout](envs/README.md#what-a-package-holds).
- Fill in `CONTRIB.md`, including the command to reproduce your run. A useful addition is one near miss the scorer should reject, such as delivering an item to the wrong desk in the right room.

### A new scene or a new robot

Use an existing scene as the starting point for your package. Give your contribution its own name and update the package path, `[task].name` in `task.toml` and the scene or robot settings to match.

1. Follow the layout of the released images. A scene lives in `/assets/scenes/<scene>/` in the world image and `/drawn/scenes/<scene>/` in the render image. Both contain `scene.usdc`, materials, textures and the collision model in `mjcf/`. A robot has a folder under `robots/` beside `scenes/` and a profile in `/app/env_server/venue/robots/` in the world image.
2. Build on `ghcr.io/haochen2115/rde:1204-world` and `ghcr.io/haochen2115/rde:1204-render`. Push the images to a public registry and use those references in `environment/docker-compose.yaml`.
3. Put the Dockerfiles in `envs/contrib/<name>/docker/`. Document build steps and downloads for large files in `CONTRIB.md`. Keep meshes and textures out of git.
4. List every third-party asset with its source and its license, in the form of [ASSETS.md](ASSETS.md). The license has to allow redistribution for research.

### Validation

**Run one day that exercises your changes.** Start with [machine setup](evals/README.md#3-run-setupsh) and [model endpoints](evals/README.md#5-prepare-the-two-model-endpoints). Choose **one** of the following commands and substitute your package path. Both use the simulated users' model.

**With an agent.** Use any harness and model. Replace `MODEL` with its name.

```bash
harbor run -p envs/contrib/home-quiet-morning/home-quiet-morning-1d-nav -a claude-code -m MODEL -o runs --job-name quiet-agent -y
```

**With a reference solution.** Put the script in the package at `solution/solve.sh`. No agent model is needed.

```bash
harbor run -p envs/contrib/home-quiet-morning/home-quiet-morning-1d-nav -a oracle -o runs --job-name quiet-oracle -y
```

In the PR, give the command without credentials, which new requests came up, what the robot did and what the verifier counted. Mention anything unexpected or still untested. A low score is fine. Starting the environment alone with `harbor task start-env` is a useful preliminary check, but it does not exercise the requests or scoring.

**Reference solutions.** Include an oracle script or a replayable sequence of robot actions from a successful run, including one by a model. Say which subtasks it solves and how to replay it. Partial solutions are welcome. If you have none yet, leave the package marked **Unverified** in `CONTRIB.md`.

The author, another contributor or a maintainer can supply a solution later. Maintainers have no obligation to write one. Without a solution, a contribution may remain a candidate indefinitely.

Only maintainers mark a build **Verified** after reproducing the solution and checking the scoring on the final build. To keep a solution private, email it with the PR link and leave it out of the public package, run logs and PR attachments.

**Optional evidence.** Attach a score, screenshots, video or a Harbor Hub link to the PR. Keep runs and media out of git. Before sharing any run, use `bash evals/redact_runs.sh runs/<job-name>` and inspect the files yourself. The script only recognizes some key formats. If in doubt, share a short summary instead.

## Reporting a problem

Open an issue with the "Problem report" form, titled `[Problem] <package>: <one line>`, or email the same details.

- the package (scene and mode) and the release (`1204`)
- the machine (cores, memory, operating system) and the Harbor version
- the agent harness and the model
- what you expected and what happened, with the lines of the log that show it
- the Harbor Hub job link, if the run is uploaded.

Redact and inspect any logs [before sharing them](#validation). Never paste an API key into an issue. Check [evals/README.md](evals/README.md) for known problems.

## Fixes to the documentation and the scripts

Pull requests to `main` are welcome for the documentation and for the scripts in `evals/` and `setup.sh`. Keep the scored packages in `envs/robot-daily-exam/` unchanged. Submit exam changes to 2.0.
