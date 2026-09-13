# gitlab_practice

Goal: learn GitLab CI/CD well enough to write and debug a `.gitlab-ci.yml` by hand, without
leaning on the `gitlab-railway` or `gitlab-aws-ecs` skills. This repo already pushes to
`gitlab.com:metsfan77/practice_projects`, so pipelines run for real. First exercise: add a
root `.gitlab-ci.yml` with a single `test` stage that installs `fastapi`, `httpx` and
`uvicorn`, starts `claude_skills_practice/scripts/run.sh` in the background, and runs
`scripts/call_repeat_third_api.sh` against it. It is done when a push shows a green pipeline
and a deliberately broken endpoint turns it red. After that, add a `deploy` stage modeled on
what the `gitlab-railway` skill generates.

If this goal is dropped, delete this directory (see `../DEFERRED_ACTIONS.md`).
