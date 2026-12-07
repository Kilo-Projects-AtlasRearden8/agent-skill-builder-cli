"""Command-line interface for the Agent Skill Builder."""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from .schema import SchemaError, validate_schema_file
from .scaffold import skill_directory, write_skill_files


def _cmd_init(args: argparse.Namespace) -> int:
    root = args.out or "skills"
    directory = skill_directory(root, args.name)
    try:
        written = write_skill_files(directory, args.name)
    except FileExistsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    for path in written:
        print(f"created {path}")
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    try:
        errors = validate_schema_file(args.schema)
    except SchemaError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if errors:
        print(f"invalid schema: {args.schema}", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"valid schema: {args.schema}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skill-builder",
        description="Scaffold and validate local agent skills.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser(
        "init", help="scaffold a new agent skill directory"
    )
    init_parser.add_argument("name", help="name of the skill to create")
    init_parser.add_argument(
        "--out",
        default="skills",
        help="directory to create skills under (default: skills)",
    )
    init_parser.set_defaults(func=_cmd_init)

    validate_parser = subparsers.add_parser(
        "validate", help="validate a skill tool schema file"
    )
    validate_parser.add_argument("schema", help="path to tools.schema.json")
    validate_parser.set_defaults(func=_cmd_validate)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
