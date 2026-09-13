# Deferred actions: practice_projects

These steps from `IMPROVEMENT_SPEC_2026-09-11.md` delete files, touch credentials, or change
other project directories, so they were not run. Run them yourself after the checks.

## 1. Rotate the Context7 key in `.env` (spec item 1)

- **What:** `.env` holds `CONTEXT7_KEY` with a 43-character value. It is not the template
  placeholder, so treat it as live.
- **Why:** the spec wants every live secret in a scratch directory rotated before the file goes.
- **Check first:** whether any other project reads the same key (`grep -rl CONTEXT7_KEY
  /home/john/fable5 --include=.env`). Rotating breaks all of them.
- **Do:** open the Context7 dashboard, revoke the key, create a new one, and put it wherever
  it is still needed. No shell command covers this.

Note: `.env` was never committed. `git log --all -- .env` is empty and `.gitignore` line 3
already ignores it, so the key is not in git history on GitHub or GitLab.

## 2. Delete `.env` (spec item 1)

- **What:** remove the root `.env` and keep only `.env.template`.
- **Why:** "Done when: the only environment file present is the template."
- **Check first:** step 1 is done, and nothing in this directory reads the key (nothing
  does today: `grep -rn CONTEXT7 claude_skills_practice` is empty).
- **Do:**
  ```bash
  cd /home/john/fable5/practice_projects
  rm .env
  ls -a | grep env   # expect only .env.template
  ```

## 3. Delete `claude_skills_practice/src/__pycache__/` (spec item 1)

- **What:** a local bytecode cache, including a stale `api_client_third.cpython-312.pyc` for
  a module that no longer exists.
- **Why:** the spec calls it committed. It is not committed: `git ls-files` does not list
  it and `.gitignore` covers `__pycache__/`. Deleting it is housekeeping only.
- **Check first:** nothing. Python rebuilds it on the next import.
- **Do:**
  ```bash
  rm -rf /home/john/fable5/practice_projects/claude_skills_practice/src/__pycache__
  ```

## 4. Optional: delete `gitlab_practice/` (spec item 3)

- **What:** the directory was empty. It now has a `README.md` with a goal and a first
  exercise, which meets the spec's "has content" branch.
- **Why:** the spec's other branch is to delete it if GitLab CI practice is not wanted.
- **Check first:** you really are dropping the goal.
- **Do:**
  ```bash
  cd /home/john/fable5/practice_projects
  git rm -r gitlab_practice && git commit -m "Drop gitlab_practice"
  ```

## 5. Remove `practice_projects/` from the workspace top level (spec item 5)

Pick one option. Both change another project directory, so neither was run.

### Option A: `claude_skills_practice` is still live, so move it into `claude_skills/`

- **Check first:**
  - `git -C /home/john/fable5/claude_skills status` is clean. It is its own git repo.
  - The skills that `claude_skills_practice/CLAUDE.md` names live in
    `practice_projects/.claude/`, not beside the code. Move them too or the exercise breaks.
  - `practice_projects` has remotes on GitHub (`jfharney77/practice_projects`) and GitLab
    (`metsfan77/practice_projects`). Decide whether to archive those repos.
- **Do:**
  ```bash
  cd /home/john/fable5
  mkdir -p claude_skills/practice
  cp -r practice_projects/claude_skills_practice claude_skills/practice/
  cp -r practice_projects/.claude claude_skills/practice/claude_skills_practice/
  # in the copied CLAUDE.md and README.md, change ../.claude to .claude
  git -C claude_skills add practice && git -C claude_skills commit -m "Import claude_skills_practice"
  # once the copy is verified, archive the rest of practice_projects with Option B
  ```

### Option B: archive the whole directory in `old_projects/`

- **Check first:** `git -C /home/john/fable5/old_projects status` is clean.
  `old_projects/README.md` is generated from `.archive/projects.json` by
  `.archive/refresh_index.py`, so add metadata there rather than editing the table.
- **Do:**
  ```bash
  cd /home/john/fable5
  mv practice_projects old_projects/practice_projects
  # add a practice_projects entry, with why it stopped, to old_projects/.archive/projects.json
  python3 old_projects/.archive/refresh_index.py
  python3 old_projects/.archive/refresh_index.py --check
  cd old_projects && python3 .archive/secret_scan.py; cd ..   # exit 0 = clean; do deferred step 2 first
  git -C old_projects add -A && git -C old_projects commit -m "Archive practice_projects (2026-09-13)"
  ```
  No archived project in `old_projects/` keeps its own `.git` (none found at depth 2), and
  this one does. Before committing, run `git -C old_projects/practice_projects bundle create
  ../practice_projects.bundle --all` to keep the history, then decide whether to drop the
  inner `.git`. If you commit with it in place, git records an embedded repo instead of the files.
