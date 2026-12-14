<!--
A contribution to 2.0 (an idea, subtasks, a scene, a robot): the base of this pull request is 2.0.0-dev, not main,
and it adds one folder, envs/contrib/<name>/. CONTRIBUTING.md has the details.
A fix to the documentation or a script: the base is main. Say what it fixes and delete the rest.
-->

## What this adds

<!-- One or two sentences. The details are in envs/contrib/<name>/CONTRIB.md. -->

- [ ] The base branch is `2.0.0-dev`
- [ ] The title begins with `[Idea]`, `[Subtasks] <scene>:`, `[Scene] <place>:` or `[Robot] <robot>:`
- [ ] Everything is inside `envs/contrib/<name>/`, with a `CONTRIB.md` made from the template
- [ ] No run folders, keys, pictures, videos or large assets in the commits

## Where it is

<!-- Tick one. CONTRIBUTING.md, "How a contribution moves", says what each means. -->

- [ ] An idea: `CONTRIB.md` only, nothing has been run
- [ ] Runnable: the package is here and a day has been worked in it
- [ ] Runnable, but still a draft: the package is here, some subtasks have no solution yet

## Validation

<!-- For a runnable contribution. An idea needs none of this: delete the section. -->

- [ ] The environment starts: `RDE_NPC_BACKEND=off harbor task start-env -p envs/contrib/<name>/<package>`
- [ ] A day has been worked in it — harness and model:

**How it went**

<!-- A few lines: what you ran, what the robot got done, anything that did not behave as you meant it to. -->

## Solution

<!-- Recommended, not required. A solution for a task that will be scored goes by email, not in here. -->

- [ ] `oracle/` holds a script that does the subtasks in this contribution, and `CONTRIB.md` says how to run it
- [ ] There is no solution yet, and this pull request is a draft for that reason
- [ ] A solution for the whole day:

## What counts as a failure

<!-- What looks like success and must not be counted; for example, the bottle taken straight to bed 4. -->

## Nice to have

<!-- None of this is required. Delete what you do not have. -->

- Pictures and the day's replay video, dropped in here (up to 10 MB a file; .mp4, .mov or .webm):
- The score — the `reward.json` of the days:
- The run on Harbor Hub (public, keys removed with `evals/redact_runs.sh`):

## New scene or robot

<!-- Only if the contribution brings images of its own; otherwise delete the section. -->

- [ ] The images are on a public registry, and the package names them
- [ ] `CONTRIB.md` gives each image as `repo@sha256`, and where the added files can be downloaded, with a size and a SHA-256
- [ ] The Dockerfiles are in `docker/`, built on the released world and render images
- [ ] Every third-party asset is listed in `CONTRIB.md` with its source and its license
