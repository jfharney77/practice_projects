# claude_skills_practice

## What this practices

Writing project-level Claude Code skills and checking that Claude follows them. The skills
live in `../.claude/skills/`:

- `api-conventions`: endpoints get validation and example docstrings, Claude offers to
  generate an `api_client.py`, and it writes a demo script into `scripts/`.
- `explain-code`: explanations use an analogy, an ASCII diagram, a walkthrough and a gotcha,
  and can be saved to `../.claude/explanations/`.
- `grill-me` and `write-a-prd`: interview-style skills, not yet exercised here.

The code is a deliberately trivial FastAPI app, so any change in output comes from the skill
and not from the problem.

## The exercise

1. Ask Claude to add an endpoint to `src/main.py` and confirm the `api-conventions` skill
   shaped the result: `/repeat`, `/repeat/half` and `/repeat/third`, the sync and async
   clients in `src/api_client.py`, and `scripts/call_repeat_third_api.sh`.
2. Ask Claude to explain `src/main.py` and confirm the `explain-code` format, as in
   `../.claude/explanations/explanation-fastapi-repeat-2026-03-20.md`.
3. Use `grill-me` or `write-a-prd` to plan a next endpoint, then build it.

Run it from this directory:

```bash
pip install fastapi uvicorn httpx
bash scripts/run.sh                      # serves on http://localhost:8000
bash scripts/call_repeat_third_api.sh    # in a second terminal
```

## Done when

- Steps 1 to 3 each produced output that matches its skill without extra prompting, or
  the skill text was changed until it did.
- The section below says what was learned.

Status: steps 1 and 2 are done (March 2026). Step 3 has not been started.

## What was learned

Fill this in when the exercise is finished. Observations from the files so far:

- A skill can generate follow-on work, not only format output. `api-conventions` produced a
  client and a demo script, not just endpoints.
- Name output locations exactly. The skill says `scripts/`, yet `run.sh` sat in a separate
  `script/` directory until September 2026.
- `CLAUDE.md` points at `.claude/skills/...`, but those files sit in the parent directory.
  Those relative paths resolve only from `practice_projects/`.
