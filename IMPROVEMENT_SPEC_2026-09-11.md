# Improvement Spec — practice_projects
**Date:** 2026-09-11

Two small practice directories: `claude_skills_practice/` (a `src/` with `api_client.py` and
`main.py`, plus `script/run.sh` and `scripts/call_repeat_third_api.sh`, and its own
`CLAUDE.md`) and `gitlab_practice/` (empty). A `.env.template` and a `.env` at the root.
Two Python files, no tests, no README.

This is the smallest project in the workspace, so the improvements are correspondingly small
— and mostly about whether it should continue to exist.

## 1. Remove the `.env` from the tree

**Problem.** A `.env` sits next to `.env.template` at the root of a scratch directory with no
`.gitignore` of its own. Practice directories are where secrets get left, because nobody
thinks of them as real projects.

**Do.**
- Confirm what's in it, rotate anything live, delete it, and keep only `.env.template`.
- Add a `.gitignore` covering `.env`, `__pycache__/`, `.venv/`.
- Remove the committed `__pycache__` under `src/`.

**Done when.** The only environment file present is the template.

## 2. Fix the `script/` vs `scripts/` split

**Problem.** `claude_skills_practice/` has both a `script/` directory (holding `run.sh`) and a
`scripts/` directory (holding `call_repeat_third_api.sh`). That is a typo that became
structure, and it guarantees future scripts land in whichever one you type first.

**Do.**
- Merge into `scripts/` and delete `script/`.
- Update `CLAUDE.md` and any references.

**Done when.** There is one scripts directory.

## 3. Decide whether `gitlab_practice/` lives or dies

**Problem.** `gitlab_practice/` is empty. An empty directory in a workspace is either an
intention nobody wrote down or a leftover from a deletion. Either way it costs a reader
attention every time they list the tree.

**Do.**
- If you intend to practice GitLab CI, write a one-paragraph `README.md` stating the goal and
  the first exercise — the workspace already has `gitlab-railway` and `gitlab-aws-ecs` skills
  that suggest what's worth practicing.
- Otherwise delete the directory.

**Done when.** Every directory here has content or is gone.

## 4. Give the practice work a stated objective

**Problem.** `claude_skills_practice` has a `CLAUDE.md` but no README, and from the outside
its purpose — an API client, a runner script, a "call repeat third API" script — is
unguessable. Practice with no written objective can't be finished, only abandoned.

**Do.**
- Write `README.md`: what skill is being practiced, what the exercise is, and what "done"
  looks like.
- Note what was actually learned once it's done — that's the artifact worth keeping, not the
  code.

**Done when.** The directory says what it's for and when it's finished.

## 5. Fold this into the workspace's other learning labs, or archive it

**Problem.** The workspace already has several deliberate learning labs with curricula and
status tracking: `nat_practice`, `observability_practice`, `llm_as_a_judge_practice`,
`langsmith_tutorial`, `devin_tutorials`, `tutorial_projects`. A two-file `practice_projects`
with no curriculum sitting alongside them adds a top-level entry without adding a place to
work.

**Do.**
- If `claude_skills_practice` is still live, move it under `claude_skills/` (the skills
  demonstration workspace) where it belongs thematically.
- Otherwise move the whole directory into `old_projects/` with a dated line in that archive's
  index.
- Either way, the workspace loses a top-level directory.

**Done when.** `practice_projects/` is either a real lab with a curriculum or no longer at the
top level.
