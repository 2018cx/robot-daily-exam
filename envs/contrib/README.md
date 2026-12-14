# Contributions to 2.0

Each contribution lives in its own folder on [`2.0.0-dev`](https://github.com/tapeo-ai/robot-daily-exam/tree/2.0.0-dev). Everything here is a candidate. Only [released exams](../robot-daily-exam/) count towards the leaderboard.

- **Idea.** Copy [the template](TEMPLATE/CONTRIB.md) to `<name>/CONTRIB.md` and fill it in through “Hidden context”. See [a complete example](TEMPLATE/EXAMPLE.md).
- **Runnable.** Add a Harbor package and report one day in the PR. From the repository root, `uv run envs/contrib/new.py home-quiet-morning nav` creates a one-day copy of the home exam. It preserves an existing idea's `CONTRIB.md`. Update the stage, add the runnable sections from the template and keep the original contributors in the credits.

See [CONTRIBUTING.md](../../CONTRIBUTING.md) for [validation](../../CONTRIBUTING.md#validation) and how to open a PR. Use the command in a candidate's `CONTRIB.md` to reproduce it. Review third-party code and images before running them in an isolated environment.

A runnable package starts as **Unverified**, even if its author supplies a solution. Only maintainers mark it **Verified** after reproducing the solution and passing the [release checks](VERIFICATION.md) for that build. A reference solution can come from the author, another contributor or a maintainer.
