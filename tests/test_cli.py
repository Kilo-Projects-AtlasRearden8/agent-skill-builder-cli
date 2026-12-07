"""Tests for the agent skill builder CLI."""

import subprocess
import sys
from pathlib import Path

import pytest


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "skill_builder.cli", *args],
        capture_output=True,
        text=True,
    )


def test_init_creates_skill_files(tmp_path: Path) -> None:
    result = run_cli("init", "medication_triage", "--out", str(tmp_path / "skills"))
    assert result.returncode == 0, result.stderr

    skill_dir = tmp_path / "skills" / "medication_triage"
    for filename in (
        "system_prompt.md",
        "tools.schema.json",
        "invocation_example.md",
        "eval_checklist.md",
    ):
        assert (skill_dir / filename).exists(), filename


def test_init_rejects_existing_skill(tmp_path: Path) -> None:
    first = run_cli("init", "medication_triage", "--out", str(tmp_path / "skills"))
    assert first.returncode == 0
    second = run_cli("init", "medication_triage", "--out", str(tmp_path / "skills"))
    assert second.returncode == 1
    assert "already exists" in second.stderr


def test_validate_valid_schema(tmp_path: Path) -> None:
    schema = tmp_path / "tools.schema.json"
    schema.write_text(
        '{"name": "x", "description": "d", "parameters": {"type": "object", '
        '"properties": {}, "required": []}}',
        encoding="utf-8",
    )
    result = run_cli("validate", str(schema))
    assert result.returncode == 0, result.stderr
    assert "valid schema" in result.stdout


def test_validate_invalid_schema(tmp_path: Path) -> None:
    schema = tmp_path / "tools.schema.json"
    schema.write_text(
        '{"name": "", "description": "d", "parameters": {"type": "object", '
        '"properties": {}, "required": []}}',
        encoding="utf-8",
    )
    result = run_cli("validate", str(schema))
    assert result.returncode == 1
    assert "invalid schema" in result.stderr
