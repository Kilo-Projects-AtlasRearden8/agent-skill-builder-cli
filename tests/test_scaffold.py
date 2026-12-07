"""Tests for scaffolding skill files."""

import json
from pathlib import Path

from skill_builder.scaffold import write_skill_files


def test_write_skill_files_creates_all_four(tmp_path: Path) -> None:
    directory = tmp_path / "skills" / "medication_triage"
    written = write_skill_files(directory, "medication_triage")

    assert len(written) == 4
    for filename in (
        "system_prompt.md",
        "tools.schema.json",
        "invocation_example.md",
        "eval_checklist.md",
    ):
        assert (directory / filename).exists(), filename


def test_system_prompt_contains_skill_name(tmp_path: Path) -> None:
    directory = tmp_path / "skills" / "medication_triage"
    write_skill_files(directory, "medication_triage")
    text = (directory / "system_prompt.md").read_text(encoding="utf-8")
    assert "medication_triage" in text
    assert "locally" in text.lower()


def test_tools_schema_is_valid_json_and_passes_validator(tmp_path: Path) -> None:
    from skill_builder.schema import validate_schema

    directory = tmp_path / "skills" / "medication_triage"
    write_skill_files(directory, "medication_triage")
    schema = json.loads(
        (directory / "tools.schema.json").read_text(encoding="utf-8")
    )
    assert schema["name"] == "medication_triage"
    assert validate_schema(schema) == []


def test_invocation_example_mentions_tool_call(tmp_path: Path) -> None:
    directory = tmp_path / "skills" / "medication_triage"
    write_skill_files(directory, "medication_triage")
    text = (directory / "invocation_example.md").read_text(encoding="utf-8")
    assert "medication_triage" in text
    assert "topic" in text


def test_eval_checklist_mentions_validation(tmp_path: Path) -> None:
    directory = tmp_path / "skills" / "medication_triage"
    write_skill_files(directory, "medication_triage")
    text = (directory / "eval_checklist.md").read_text(encoding="utf-8")
    assert "validate" in text
    assert "locally" in text.lower()
