"""Tests for the agent skill builder schema validator."""

import pytest

from skill_builder.schema import validate_schema, validate_schema_file


def test_valid_schema_passes() -> None:
    schema = {
        "name": "medication_triage",
        "description": "Collects medication intake details.",
        "parameters": {
            "type": "object",
            "properties": {
                "medication": {"type": "string", "description": "Medication name"},
                "dosage": {"type": "string", "description": "Dosage amount"},
            },
            "required": ["medication"],
        },
    }
    assert validate_schema(schema) == []


def test_missing_name() -> None:
    schema = {
        "description": "desc",
        "parameters": {"type": "object", "properties": {}, "required": []},
    }
    errors = validate_schema(schema)
    assert any("name" in error for error in errors)


def test_empty_name() -> None:
    schema = {
        "name": "   ",
        "description": "desc",
        "parameters": {"type": "object", "properties": {}, "required": []},
    }
    errors = validate_schema(schema)
    assert any("name" in error for error in errors)


def test_missing_description() -> None:
    schema = {
        "name": "skill",
        "parameters": {"type": "object", "properties": {}, "required": []},
    }
    errors = validate_schema(schema)
    assert any("description" in error for error in errors)


def test_parameters_not_object() -> None:
    schema = {
        "name": "skill",
        "description": "desc",
        "parameters": ["not", "an", "object"],
    }
    errors = validate_schema(schema)
    assert any("parameters" in error for error in errors)


def test_required_field_not_in_properties() -> None:
    schema = {
        "name": "skill",
        "description": "desc",
        "parameters": {
            "type": "object",
            "properties": {"topic": {"type": "string"}},
            "required": ["missing"],
        },
    }
    errors = validate_schema(schema)
    assert any("required" in error for error in errors)


def test_validate_schema_file(tmp_path) -> None:
    schema_path = tmp_path / "tools.schema.json"
    schema_path.write_text(
        '{"name": "x", "description": "d", "parameters": {"type": "object", '
        '"properties": {}, "required": []}}',
        encoding="utf-8",
    )
    assert validate_schema_file(str(schema_path)) == []


def test_validate_schema_file_invalid(tmp_path) -> None:
    schema_path = tmp_path / "tools.schema.json"
    schema_path.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(Exception):
        validate_schema_file(str(schema_path))
