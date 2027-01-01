Before running any build or test that will take **>30 seconds**, check if the repo's GitHub has CI workflows that can do it on GitHub runners instead:

```bash
gh workflow list   # in a repo with GitHub Actions CI
```

| Runtime | What to do | |---------|-----------| | **<30s** (format check, single-package unit test, interactive debug) | Fine to run locally | | **>30s** (full build, integration tests, E2E, multi-package suite) | Use the mirror's CI (`gh workflow run <name> -f scope=...`) or **propose new CI for user approval** if none exists |

Rationale: every minute of heavy compute you run locally is a minute this machine is at OOM risk and unavailable for other sessions. GitHub runners are free for public repos and cheap for private ones — use them.

If no suitable CI flow, create one.

If project not on Github, request user permission for pushing a mirror to Github to make use of Github actions, do NOT silently resort to running on local machine.

**Writing CI workflows — expose `only=<suite>` for multi-suite jobs.** Any workflow with more than one independent test suite on an expensive shared fixture (a booted stack, a seeded DB) should define a `workflow_dispatch`-only `type: choice` input `only` (`all` + the suite keys) so a single suite can be reproduced on the cached fixture instead of re-running everything. Rules: (a) the input is dispatch-only, so PR events can never set it; (b) the suite catalogue is defined once and shared by the step guards, the summary and the input options — a unit test fails on drift; (c) unknown keys fail fast; (d) a partial run must label itself as such in the step summary so it cannot be mistaken for a full gate.

