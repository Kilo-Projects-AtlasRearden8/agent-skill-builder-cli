# Agent Skill Builder CLI

Scaffold and validate local agent skills: system prompt, tool schema,
invocation example, and eval checklist. Built for beginners who copy agent
skills from GitHub and want to understand what they are running instead of
pasting prompts blindly.

Local-first. No API keys. No accounts. MIT licensed.

Credit: built by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026),
publisher of *The Massive AI Manual* and dylanasdale.github.io — AI explained
plain English, like a friend would.

## Install

```bash
git clone <this-repo>
cd agent-skill-builder-cli
pip install .
```

Or run directly from source:

```bash
python -m skill_builder init ...
```

## Usage

Scaffold a new agent skill:

```bash
python -m skill_builder init medication_triage --out skills
```

This creates `skills/medication_triage/` with four files:

- `system_prompt.md` — the agent's system prompt
- `tools.schema.json` — machine-validatable tool schema
- `invocation_example.md` — example invocation
- `eval_checklist.md` — checklist to evaluate the skill

Validate a skill's tool schema:

```bash
python -m skill_builder validate skills/medication_triage/tools.schema.json
```

A valid schema prints:

```
valid schema: skills/medication_triage/tools.schema.json
```

An invalid schema prints the problems and exits non-zero:

```
invalid schema: skills/medication_triage/tools.schema.json
  - schema 'name' must be a non-empty string
```

Install the console script (optional):

```bash
pip install .
skill-builder init medication_triage --out skills
skill-builder validate skills/medication_triage/tools.schema.json
```

## Tests

Run the test suite offline:

```bash
pytest
```

## License

MIT License

Copyright (c) 2026 Asdale Dynamics, LLC
