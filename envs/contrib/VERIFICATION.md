# What it takes to go from a folder to a release

This page is for maintainers. Contributors do not need to do any of it: what a contribution has to show is in [CONTRIBUTING.md](../../CONTRIBUTING.md#validation).

A merged folder is a candidate. It becomes part of 2.0 only after the checks below have been made on the package and the images that will be released, not on a copy that was built earlier or on the author's machine only.

## Three levels

| Level | What is shown | Who does it | Where a failure goes |
|---|---|---|---|
| Runnable | Static checks pass: paths inside the folder, references to items, scenes and robots that exist, images by `repo@sha256`, no run folders, keys or credentials, and the licenses allow redistribution. The package starts in an isolated environment, renders a frame, receives a request, takes an action and records a score. Starting the environment alone is not enough | static checks and an isolated run | back to the pull request |
| Segment verified | With a fixed seed, robot, control mode and initial state, a reference solution completes the new subtasks, and the cases listed under "What counts as a failure" in `CONTRIB.md` are refused: the same bottle handed over at bed 4 is not credited for the delivery at bed 1. Segment proofs may be reused within the repository if they say which state they start from | the author, or a maintainer or GT contributor acting for them | back to the pull request |
| Day verified | The change is put back into the full schedule and the day is run from its initial state to its end, without resetting midway, changing state by hand or going past the budget. Every scoring unit expected that day is passed, and the events and key frames are checked. Doing nothing must not earn the points of the subtasks that had to be done | a maintainer, with a second reviewer for the release | back to the pull request; if it is found after merging, the candidate is held back rather than released |

For a scene whose days differ, or whose subtasks depend on what happened the day before, each day that differs gets its own proof and the dependency is run from the real previous day. A reference solution that drives the world through a privileged interface proves that level only; saying that the motors work needs a motors run with legal actions.

A package that repeats the same day ten times, as the current ones do, is verified once as a real consecutive day; the other nine days are checked by running the same solution again, before a candidate release.

## What gets released

Build once, verify, release the same artifact. The packages, images and assets are built for the check, and what is promoted afterwards is the result of that build: no regeneration between the proof and the release. The check starts from the pull request's exact commit, and after merging the input fingerprints are compared again. Until the checks are scripted, both steps are done by hand. When a task, an image, an asset, a seed, a budget, the rules or the generator change, the affected level is run again. A change to the credits or the wording of the documentation keeps the proof it had.

Every release carries two files at its root, written once and then checked by a second person rather than assembled by hand from memory:

- `release.lock.json`: what a user installs. The packages with their content hashes, the images by `repo@sha256` and where the packages can be downloaded.
- `verification.json`: what was checked, by whom, on what, and where the evidence is. It refers to the same hashes as the lock file.

[release.lock.example.json](release.lock.example.json) shows the fields. Names of releases, evidence and reviewers belong in it; keys, credentials and, for a scored task, the solutions themselves do not.

## Recovery is the last check

On a clean machine, with nothing but the official locations and no dependency on anything the author hosts: check the hashes against the lock file, load the world and the render image, build or pull the main image, start a day, look at the cameras and the scoring, and re-run the reference solution from the review copy. Then rebuild a scene from the archived addition and the official base image. The first proves a user can run it; the second proves we can maintain it when the author is gone.

The `main` image is built per package from the Harbor task and the agent base image, so its inputs are the package hash and the agent image digest; when a candidate ships a prebuilt `main`, that digest is recorded too.
