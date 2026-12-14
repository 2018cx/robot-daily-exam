# Selecting a candidate for release

This checklist is for maintainers. A contributor can submit an idea or a runnable package without a reference solution.

## Before merging into 2.0.0-dev

- Review the design, the success criteria and how the robot can discover any hidden information. Check the scope of the diff and preserve credit for earlier work. An idea can merge here.
- For a runnable package, review the reported day, the scoring logic, asset sources and redistribution terms. Check the package, Dockerfiles, Compose configuration and scripts before running any third-party code. Use an isolated environment without personal credentials or access to host data. Use limited test credentials only when needed.
- Confirm the environment can start and process a request, an action and a verifier result. A model can fail the request. Keep **Unverified** in the runnable contribution's `CONTRIB.md`, even when a model scores full marks. Record gaps in solution coverage in the PR.

## Before publishing 2.0

1. Select a candidate. Build the final packages and images, including any changes made during integration. Record the source commit, package hashes, image digests and asset sources with the test results.
2. Require a reference solution for every new subtask. A maintainer must reproduce it using the allowed robot interface and budget for each mode being released. Accept an oracle script or a replayable trajectory, including a successful model run. Record the initial state, seed, mode, replay command and outcome. Anyone can supply missing solutions.
3. Check the actual world state against the verifier. A correct result must earn the expected credit. Test a plausible near miss for each new scoring rule and a no-action baseline. Neither should earn the points for work left undone.
4. Reproduce a successful **whole day** from its initial state within budget. All subtasks must succeed together, without resets or manual state changes. For dependencies across days, run the preceding days in order.
5. Repeat the run from the release artifacts in a clean environment. Record **Verified** in `CONTRIB.md` with the tested package and mode, build identifiers and a link to the verification record. Publish those exact artifacts. Return affected packages to **Unverified** when the task, images or scoring change and repeat the affected checks.

If a solution is missing or a check fails, keep the candidate **Unverified** on the development branch and track the fix in a follow-up PR. Keep private solutions and credentials out of published artifacts and logs.
