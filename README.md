# Agent Skill Builder CLI

Scaffold and validate local agent skills: system prompt, tool schema,
invocation example, and eval checklist.

Built for beginners who copy agent skills from GitHub and want to understand
what they are running instead of pasting prompts blindly.

Local-first. No API keys. No accounts. No network needed. MIT licensed.

Built by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026) — publisher of
*The Massive AI Manual* and dylanasdale.github.io, where AI is explained
plain English, like a friend would.

## Why this exists

Beginners find an agent skill on GitHub, copy its system prompt, and paste it
into a local agent runner. They can't tell why the skill misbehaves, there's no
machine-validatable tool schema, no invocation example, and no eval checklist
to catch unsafe output.

This CLI creates a complete, inspectable, testable skill folder so you can
read it, test it, and trust it before you use it.

## Install

From source:

```bash
git clone <this-repo>
cd agent-skill-builder-cli
pip install .
```

Or run directly without installing:

```bash
python3 -m skill_builder init ...
```

## Usage

Scaffold a new agent skill:

```bash
python3 -m skill_builder init medication_triage --out skills
```

This creates `skills/medication_triage/` with four beginner-friendly files:

- `system_prompt.md` — the agent's system prompt, written in plain language
- `tools.schema.json` — a machine-validatable tool schema
- `invocation_example.md` — a step-by-step invocation example
- `eval_checklist.md` — a checklist to evaluate the skill before use

Validate a skill's tool schema:

```bash
python3 -m skill_builder validate skills/medication_triage/tools.schema.json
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

After installing with `pip install .`, you can also use the `skill-builder`
command directly:

```bash
skill-builder init medication_triage --out skills
skill-builder validate skills/medication_triage/tools.schema.json
```

## Tests

Run the test suite offline (no network, no keys):

```bash
pytest
```

All tests pass offline. They cover schema validation, the CLI, and the
contents of the files this tool scaffolds.

## License

MIT License

Copyright (c) 2026 Asdale Dynamics, LLC

Credit: Asdale Dynamics, LLC
