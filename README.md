# Urban Grocers API: automated tests for kit `name` validation

[![checks](https://github.com/Ed-eng-a11/urban-grocers-api-tests/actions/workflows/checks.yml/badge.svg)](https://github.com/Ed-eng-a11/urban-grocers-api-tests/actions/workflows/checks.yml)

Automated API tests, written in Python with `requests` and `pytest`, for the **create a kit** endpoint of the Urban Grocers app (`POST /api/v1/kits`). The suite covers a 9-case checklist for the `name` field and uses boundary value analysis and equivalence partitioning.

This was the graded project for Sprint 8 (Introduction to Automated Testing) of the TripleTen QA Engineering bootcamp. It was reviewed and approved.

## What is tested

Each kit is created for a brand-new user. The test creates the user, reads its `authToken` and sends it as `Authorization: Bearer <token>`.

| # | Case | `name` value | Expected |
|---|------|--------------|----------|
| 1 | Minimum allowed length | `"a"` (1 char) | `201`, same `name` in response |
| 2 | Maximum allowed length | 511 chars | `201`, same `name` in response |
| 3 | Below minimum | `""` (0 chars) | `400` |
| 4 | Above maximum | 512 chars | `400` |
| 5 | Special characters | `"№%@",` | `201`, same `name` in response |
| 6 | Spaces | `" A Aaa "` | `201`, same `name` in response |
| 7 | Digits | `"123"` | `201`, same `name` in response |
| 8 | Parameter missing | *(no `name` key)* | `400` |
| 9 | Wrong type | `123` (number) | `400` |

## Results

In the last local run recorded in the pytest cache, tests **3, 4, 8 and 9 failed**: the API did not return `400` for an empty name, a 512-character name, a missing `name` or a numeric `name`. The project brief says some tests are expected to fail. The failures point to defects in the API's input validation, not in the test code.

## Tech stack

- Python 3
- `requests` (HTTP client)
- `pytest` (test runner)
- GitHub Actions (lint and test collection on every push)

## Project structure

```
configuration.py             # server URL (from the URL_SERVICE env var) and API paths
data.py                      # headers and request bodies
sender_stand_request.py      # functions that send the HTTP requests
create_kit_name_kit_test.py  # helpers and the 9 test cases
```

Configuration, test data, request logic and assertions each live in a separate module, so a change to the URL or a payload only needs one edit. Tests work on copies of the shared dictionaries, so one test never changes another's data.

## How to run

1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start an Urban Grocers test server (provided by TripleTen) and copy its URL without the trailing slash.
3. Set the URL and run the tests:
   ```bash
   # macOS / Linux
   export URL_SERVICE="https://<your-server>.containerhub.tripleten-services.com"
   pytest -v

   # Windows (PowerShell)
   $env:URL_SERVICE = "https://<your-server>.containerhub.tripleten-services.com"
   pytest -v
   ```

The CI workflow runs `ruff` and `pytest --collect-only` only. The test server is a temporary instance, so the full suite runs locally.

## API documentation

The Urban Grocers apiDoc is served by the test server at `<server URL>/docs/`, under **Main.Kits → Crear un kit** (the server docs are in Spanish).
