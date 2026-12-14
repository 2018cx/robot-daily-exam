# Contributions to 2.0

This folder is where Robot Daily Exam 2.0 is put together. Every folder in it is one contribution: an idea, new subtasks for one of the six scenes, a new scene, or a new robot. [CONTRIBUTING.md](../../CONTRIBUTING.md) says how to add one, and how it moves from a pull request into a release.

```
envs/contrib/<name>/
  CONTRIB.md        what it is, who made it, how to run it
  oracle/           a reference solution for the subtasks it adds, once there is one
  <package>/        a Harbor package, once there is one (or several, such as one per mode)
  docker/           for a new scene or robot: the Dockerfiles of the images
```

| Stage | The folder holds |
|---|---|
| Idea | `CONTRIB.md` only. Anyone may take it further |
| Runnable | The package as well. What its day did when it was run is in the pull request that added it. A script in `oracle/` is welcome, not asked for |

To start one, copy [TEMPLATE/CONTRIB.md](TEMPLATE/CONTRIB.md) into a folder of your own and open a pull request to `2.0.0-dev`, as a draft if you like.

Everything here is a candidate. What goes into the release is chosen when 2.0 is made; the chosen packages are built and verified as they will be released, then move to [envs/robot-daily-exam/](../robot-daily-exam/), which until then holds the exams of the current release. [VERIFICATION.md](VERIFICATION.md) says what a package is checked against before that, and what a release pins. Scores on the leaderboard come from released exams only.

## Running a contribution

A runnable contribution runs like any exam, from the root of the repository:

```bash
RDE_NPC_BACKEND=off harbor task start-env -p envs/contrib/<name>/<package>      # the simulator comes up, no model needed
harbor run -p envs/contrib/<name>/<package> -a claude-code -m <model> -o runs --job-name <job name> -y
```

Its `CONTRIB.md` names the images it needs when they are not the released ones.
