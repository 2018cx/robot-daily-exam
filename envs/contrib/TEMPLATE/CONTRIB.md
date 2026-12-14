# <title of the contribution>

| | |
|---|---|
| Stage | idea / runnable |
| Kind | subtasks in an existing scene / new scene / new robot |
| Scene | <one of home, office, library, hospital, restaurant, supermarket, or the new place> |
| Robot | <Galaxea R1 Pro, or another> |
| Contributors | <name, affiliation: as they should appear in the acknowledgments> |

## What it is

<The place, the robot's job there, and who the users are. For subtasks in an existing scene: what they add to it.>

## Subtasks

| Time | User | What the user says | What counts as done |
|---|---|---|---|
| | | | |

## Hidden context

<What the robot is not told, and how the users let it know: a complaint, an answer to a question, something going wrong.>

<!-- An idea ends here. The sections below are for a runnable contribution. What happened when you ran its day goes into the description of the pull request, not into this file. -->

## What counts as a failure

<One or two cases that look like success and must not be credited, and which subtask they belong to. For example: the
bottle taken straight to bed 4 is not credited for the delivery at bed 1. They are checked when the day is verified.>

## Solution

<!-- Recommended, not required. A solution for a task that will be scored goes by email, not into the pull request. -->

<`oracle/solve.py`, a short public example, and how to run it; or "no solution yet, the subtasks still open are ..."; or, for a task that will be scored, "sent by email".>

## How to run

| | |
|---|---|
| Packages | `<package>` (mode), ... |
| Images | the released ones / `<your world image>`, `<your render image>`, each as `repo@sha256` |
| Machine | <cores and memory it needs, if more than the released exams> |

```bash
harbor run -p envs/contrib/<name>/<package> -a <harness> -m <model> -o runs --job-name <job name> -y
```

## Images and assets

<Only for a new scene or robot. The Dockerfiles are in `docker/`. Where the files they add can be downloaded.>

| Asset | Source | License |
|---|---|---|
| | | |
