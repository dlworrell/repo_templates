#!/usr/bin/env python3
"""Create a new project from a template that has a ``template.json`` catalogue.

    python3 tools/new_project.py c_library ../mylib \\
        --set PROJECT_NAME="My Library" --set PROJECT_SLUG=mylib ...

The result depends only on the template and the values given: the tool adds no
date, user name or machine path. It never overwrites. The destination must be
missing or empty, and nothing is written unless every value is valid and every
placeholder is filled in.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = re.compile(r"\{\{([A-Z_]+)\}\}")

# Values reach C strings, JSON, YAML, M4 and Makefiles, so each allows only
# characters that need no quoting in any of them.
PATTERNS = {
    "PROJECT_NAME": (r"[A-Za-z0-9][A-Za-z0-9 ._-]{0,79}", "letters, digits, spaces and . _ -"),
    "PROJECT_SLUG": (r"[a-z][a-z0-9_]{0,39}", "a lower-case C identifier"),
    "PROJECT_DESCRIPTION": (r"[A-Za-z0-9][A-Za-z0-9 .,()/_-]{0,199}", "one line of plain text"),
    "GITHUB_OWNER": (r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", "a GitHub account name"),
    "REPOSITORY_NAME": (r"[A-Za-z0-9_-][A-Za-z0-9._-]{0,99}", "a GitHub repository name"),
    "VERSION": (r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", "a version such as 0.1.0"),
}

# A program with one of these names would clash with a build target or a folder.
RESERVED_SLUGS = frozenset(
    "all build check clean consumer dist distcheck docs help include install"
    " m4 package src test tests uninstall".split()
)


class TemplateError(ValueError):
    """The template or the values cannot produce a complete project."""


def check_values(given: dict[str, str]) -> dict[str, str]:
    values = {"VERSION": "0.1.0", **given}
    values.setdefault("REPOSITORY_NAME", values.get("PROJECT_SLUG", ""))
    unknown = sorted(set(values) - set(PATTERNS))
    if unknown:
        raise TemplateError(f"unknown value: {', '.join(unknown)}")
    for name, (pattern, meaning) in PATTERNS.items():
        if not values.get(name):
            raise TemplateError(f"{name} is required: {meaning}")
        if not re.fullmatch(pattern, values[name], re.ASCII):
            raise TemplateError(f"{name} must be {meaning}: {values[name]!r}")
    if values["PROJECT_SLUG"] in RESERVED_SLUGS:
        raise TemplateError(f"PROJECT_SLUG is reserved: {values['PROJECT_SLUG']!r}")
    values["PROJECT_SLUG_UPPER"] = values["PROJECT_SLUG"].upper()
    return values


def fill(text: str, values: dict[str, str], where: str) -> str:
    def value(match: re.Match[str]) -> str:
        if match[1] not in values:
            raise TemplateError(f"{where}: no value for {match[0]}")
        return values[match[1]]

    return PLACEHOLDER.sub(value, text)


def render(template: str, given: dict[str, str]) -> dict[str, str]:
    """Return every file of the new project as ``{path: text}``."""
    if not re.fullmatch(r"[a-z_]+", template):
        raise TemplateError(f"unknown template: {template!r}")
    catalogue = ROOT / "templates" / template / "template.json"
    if not catalogue.is_file():
        raise TemplateError(f"template {template!r} has no template.json")
    definition = json.loads(catalogue.read_text(encoding="utf-8"))
    values = check_values(given)
    values["TEMPLATE_ID"] = definition["template_id"]
    values["TEMPLATE_VERSION"] = definition["version"]

    files: dict[str, str] = {}
    for entry in definition["files"]:
        target = fill(entry["target"], values, "template.json")
        path = PurePosixPath(target)
        if path.is_absolute() or ".." in path.parts or target in files:
            raise TemplateError(f"unsafe or repeated target: {target}")
        text = (ROOT / entry["source"]).read_text(encoding="utf-8")
        files[target] = fill(text, values, entry["source"])
    return files


def write(files: dict[str, str], destination: Path) -> None:
    if destination.is_symlink() or (
        destination.exists()
        and (not destination.is_dir() or any(destination.iterdir()))
    ):
        raise TemplateError(f"destination is not empty: {destination}")
    for target, text in files.items():
        path = destination / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("template", help="template name, for example c_library")
    parser.add_argument("destination", type=Path, help="new or empty directory")
    parser.add_argument(
        "--set", action="append", default=[], metavar="NAME=VALUE",
        help=f"a value for the template: {', '.join(PATTERNS)}",
    )
    args = parser.parse_args(argv)
    try:
        given: dict[str, str] = {}
        for item in args.set:
            name, separator, value = item.partition("=")
            if not separator or name in given:
                raise TemplateError(f"expected each NAME=VALUE once: {item!r}")
            given[name] = value
        files = render(args.template, given)
        write(files, args.destination)
    except (TemplateError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(f"Created {len(files)} files in {args.destination}")
    print("Next: choose a license, then follow README.md in the new project.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
