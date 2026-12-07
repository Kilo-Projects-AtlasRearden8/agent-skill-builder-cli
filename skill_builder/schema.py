"""Tool schema validation for agent skills.

A skill schema is a small JSON document describing the tools an agent skill
can invoke. It is intentionally a strict subset of JSON Schema so it can be
validated offline with no dependencies.
"""

from __future__ import annotations

import json
from typing import Any, List


class SchemaError(ValueError):
    """Raised when a tool schema is invalid."""


def load_schema(path: str) -> dict[str, Any]:
    """Load and parse a JSON schema file from ``path``.

    Raises SchemaError if the file cannot be read or is not valid JSON.
    """
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError as exc:
        raise SchemaError(f"schema file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise SchemaError(f"invalid JSON in {path}: {exc}") from exc


def validate_schema(schema: dict[str, Any]) -> List[str]:
    """Validate a tool schema document.

    Returns a list of human-readable error messages. An empty list means the
    schema is valid.
    """
    errors: List[str] = []

    if not isinstance(schema, dict):
        return ["schema must be a JSON object"]

    name = schema.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append("schema 'name' must be a non-empty string")

    description = schema.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("schema 'description' must be a non-empty string")

    parameters = schema.get("parameters")
    if not isinstance(parameters, dict):
        errors.append("schema 'parameters' must be an object")
    else:
        if parameters.get("type") != "object":
            errors.append("schema 'parameters.type' must be 'object'")

        properties = parameters.get("properties")
        if not isinstance(properties, dict):
            errors.append("schema 'parameters.properties' must be an object")
        else:
            for prop_name, prop_schema in properties.items():
                if not isinstance(prop_schema, dict):
                    errors.append(
                        f"schema property '{prop_name}' must be an object"
                    )
                    continue
                if "type" not in prop_schema:
                    errors.append(
                        f"schema property '{prop_name}' missing 'type'"
                    )

        required = parameters.get("required")
        if required is not None:
            if not isinstance(required, list):
                errors.append("schema 'parameters.required' must be a list")
            else:
                for item in required:
                    if not isinstance(item, str):
                        errors.append(
                            "schema 'parameters.required' items must be strings"
                        )
                        break
                else:
                    if isinstance(properties, dict):
                        for item in required:
                            if item not in properties:
                                errors.append(
                                    f"required field '{item}' is not defined in "
                                    "parameters.properties"
                                )

    return errors


def validate_schema_file(path: str) -> List[str]:
    """Load a schema file and return its validation errors."""
    schema = load_schema(path)
    return validate_schema(schema)
