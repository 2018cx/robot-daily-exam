<!--
Docs or script fix? Target main, say what you fixed and how you checked it, and delete the rest.
For 2.0, target 2.0.0-dev. Use [Idea], [Subtasks] <scene>:, [Scene] <place>: or [Robot] <robot>:.
A complete idea is ready for review. Draft is for work in progress.
-->

## What this adds

<!-- One or two sentences. Keep the task design in CONTRIB.md. -->

- [ ] This targets `2.0.0-dev` and changes only `envs/contrib/<name>/`, including `CONTRIB.md`.
- [ ] The commits contain no credentials, run folders, media or large assets.

<!-- Idea? Delete everything below this line. -->

## One day in the simulator

<!-- One run with an agent OR a reference solution is enough. A low score is fine. -->

- Package, command without secrets, and model or oracle:
- New requests encountered, what the robot did, and how the verifier scored it:
- Unexpected behaviour or subtasks still untested, if any:

## Reference solution

<!-- Strongly encouraged for review. Required before release. Keep the package marked Unverified until maintainers reproduce the solution and check scoring. -->

Script or replayable trajectory, subtasks covered and gaps (or “sent privately” / “none yet”):

<!-- Optional evidence includes scores, screenshots, video or a reviewed public run link. -->

## New scene or robot only

- [ ] The package uses the public images named in `CONTRIB.md`.
- [ ] I included Dockerfiles in `docker/` and documented downloads, asset sources and licenses in `CONTRIB.md`.
