# STATUS

## What was built

A local-first Python CLI, `agent-skill-builder`, that scaffolds beginner
agent skills so people stop copying system prompts from GitHub blindly.

For each skill it creates a local directory with four beginner-friendly files:

- `system_prompt.md` — the agent's system prompt, written in plain language
- `tools.schema.json` — a machine-validatable tool schema
- `invocation_example.md` — a step-by-step invocation example
- `eval_checklist.md` — a checklist to evaluate the skill before use

It also validates skill schemas offline (`skill-builder validate`), with no
API keys, no accounts, and no network access.

Project files:

- `idea.md` — idea triage, VERDICT: BUILD
- `skill_builder/__init__.py`, `__main__.py`, `cli.py`, `schema.py`, `scaffold.py`
- `tests/test_schema.py`, `tests/test_cli.py`, `tests/test_scaffold.py`
- `conftest.py` — makes `pytest` run from the folder without installing
- `pyproject.toml` — project metadata and `skill-builder` console script
- `README.md` — usage with copy-paste commands; credits Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `STATUS.md` — this file
- `.gitignore` — excludes caches and build artifacts

## How to run it

Install:

```bash
pip install .
```

Scaffold a new skill:

```bash
python3 -m skill_builder init medication_triage --out skills
```

Validate a skill schema:

```bash
python3 -m skill_builder validate skills/medication_triage/tools.schema.json
```

Or via the console script after install:

```bash
skill-builder init medication_triage --out skills
skill-builder validate skills/medication_triage/tools.schema.json
```

Run the test suite offline:

```bash
pytest
```

## Verification results

- `pytest`: 17 passed (schema validation, CLI, and scaffolded-file contents)
- Manual end-to-end: `init` created all four skill files with correct name
  interpolation; `validate` reported `valid schema: ...`; invalid schema
  exits non-zero with error messages
- No stubs, TODOs, or placeholder content anywhere in the project
- Local-first: no API keys, no accounts, no network access

## Known gaps

- Tool schema is a strict JSON Schema subset; advanced JSON Schema keywords
  are not supported (intentional, keeps it offline and dependency-free).
- Skills are not published to PyPI in this session (no pushing, no remote
  repos, no publishing per instructions).
- No CI workflows (no `.github/workflows`).

## License and credit

MIT License, Copyright (c) 2026 Asdale Dynamics, LLC. Credit to Asdale
Dynamics, LLC appears in README.md and LICENSE.
