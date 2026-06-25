---
name: api-conventions
description: API design patterns for this codebase
---

When writing API endpoints:
- Use RESTful naming conventions
- Return consistent error formats
- Include request validation
- Include a docstring with example requests/responses

Also include a question to the user about whether they want to create a client file for the API, e.g. `api_client.py`, that wraps the raw HTTP calls in a more convenient interface. If they say yes, create that file with methods for each endpoint.  (only within the same file, not all of the endpoints in the codebase).  Create an associated bash script that can run that client file and demonstrate calling the API endpoints.  Save the bash script in a `scripts/` directory with a name that reflects the API being called, e.g. `call_user_api.sh`. 