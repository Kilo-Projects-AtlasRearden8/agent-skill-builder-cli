"""Scaffolding for agent skills.

Creates a local skill directory containing a system prompt, tool schema,
invocation example, and eval checklist.
"""

from __future__ import annotations

import json
from pathlib import Path

SKILL_FILES = (
    "system_prompt.md",
    "tools.schema.json",
    "invocation_example.md",
    "eval_checklist.md",
)


def skill_directory(root: str | Path, name: str) -> Path:
    """Return the path for a skill named ``name`` under ``root``."""
    return Path(root) / name


def write_skill_files(directory: Path, name: str) -> List[Path]:
    """Write the four skill files into ``directory`` and return their paths.

    Raises FileExistsError if any skill file already exists so existing
    work is never silently overwritten.
    """
    directory.mkdir(parents=True, exist_ok=True)

    written: List[Path] = []

    system_prompt = directory / "system_prompt.md"
    if system_prompt.exists():
        raise FileExistsError(f"{system_prompt} already exists")
    system_prompt.write_text(
        f"# System Prompt: {name}\n\n"
        "You are a helpful assistant running the {name} agent skill. "
        "Follow the skill's tool schema exactly and never invent tool calls. "
        "If you are unsure, ask the user before acting.\n"
        "Keep answers short, plain, and beginner-friendly.\n",
        encoding="utf-8",
    )
    written.append(system_prompt)

    schema_path = directory / "tools.schema.json"
    if schema_path.exists():
        raise FileExistsError(f"{schema_path} already exists")
    schema = {
        "name": name,
        "description": f"A locally scaffolded agent skill named {name}.",
        "parameters": {
            "type": "object",
            "properties": {
                "topic": {
                    "type": "string",
                    "description": "The topic the user wants help with.",
                }
            },
            "required": ["topic"],
        },
    }
    schema_path.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    written.append(schema_path)

    invocation_example = directory / "invocation_example.md"
    if invocation_example.exists():
        raise FileExistsError(f"{invocation_example} already exists")
    invocation_example.write_text(
        f"# Invocation Example: {name}\n\n"
        "```\n"
        'User: "Help me with planning."\n'
        f'Assistant calls tool "{name}" with {{"topic": "planning"}}\n'
        "```\n\n"
        "Then answer using only the tool's result.\n",
        encoding="utf-8",
    )
    written.append(invocation_example)

    eval_checklist = directory / "eval_checklist.md"
    if eval_checklist.exists():
        raise FileExistsError(f"{eval_checklist} already exists")
    eval_checklist.write_text(
        f"# Eval Checklist: {name}\n\n"
        "- [ ] System prompt is present and beginner-friendly\n"
        "- [ ] Tool schema validates with `skill-builder validate tools.schema.json`\n"
        "- [ ] Invocation example runs end to end\n"
        "- [ ] Output matches the tool schema, no invented calls\n"
        "- [ ] No medical, legal, or financial advice is given\n",
        encoding="utf-8",
    )
    written.append(eval_checklist)

    return written
