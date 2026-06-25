# Explanation: FastAPI Repeat Endpoint (`src/main.py`)
_Date: 2026-03-20_

## Analogy

Think of it like a rubber stamp. You pick a stamp (`the_string`) and decide how many times to press it down (`count`). The result is all those impressions in a single row.

## Flow Diagram

```
GET /repeat?the_string=ha&count=3
        |
        v
  FastAPI parses query params
  the_string = "ha"  (str)
  count      = 3     (int)
        |
        v
  "ha" * 3  →  "hahaha"
        |
        v
  JSON response: "hahaha"
```

## Step-by-step Walkthrough

1. `FastAPI()` — creates the web app instance
2. `@app.get("/repeat")` — binds the function to `GET /repeat`
3. FastAPI pulls `the_string` and `count` from the URL query string and auto-casts them to the declared types
4. `the_string * count` — Python string multiplication repeats the string `count` times and returns it

## Gotcha

If `count` is `0` or negative, Python returns `""` silently — no error raised. Callers expecting at least one copy of the string won't get a helpful error message.
