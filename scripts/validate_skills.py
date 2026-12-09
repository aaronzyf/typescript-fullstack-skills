#!/usr/bin/env python3
"""Validate the skill files in this repository.

Checks frontmatter, the companion agents/openai.yaml, relative links between
skills, and whether each README mentions every skill and links to the other.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
README_FILES = [ROOT / "README.md", ROOT / "README.zh-CN.md"]

SHORT_DESCRIPTION_MIN = 25
SHORT_DESCRIPTION_MAX = 64
DESCRIPTION_MIN = 80
DESCRIPTION_MAX = 1024
PLACEHOLDER = "Help with"

errors = []


def fail(message):
    errors.append(message)


def split_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    return text[4:end], text[end + 5:]


def field(frontmatter, key):
    match = re.search(rf"^{key}: (.*)$", frontmatter, re.MULTILINE)
    return match.group(1).strip() if match else None


def check_skill(directory):
    name = directory.name
    skill = directory / "SKILL.md"
    if not skill.is_file():
        fail(f"{name}: SKILL.md is missing")
        return

    frontmatter, body = split_frontmatter(skill.read_text(encoding="utf-8"))
    if frontmatter is None:
        fail(f"{name}: SKILL.md has no frontmatter")
        return

    declared = field(frontmatter, "name")
    if declared != name:
        fail(f"{name}: frontmatter name is {declared!r}, expected {name!r}")

    description = field(frontmatter, "description")
    if not description:
        fail(f"{name}: description is missing")
    elif not DESCRIPTION_MIN <= len(description) <= DESCRIPTION_MAX:
        fail(f"{name}: description is {len(description)} characters")
    elif PLACEHOLDER in description:
        fail(f"{name}: description still contains placeholder text")

    config = directory / "agents" / "openai.yaml"
    if not config.is_file():
        fail(f"{name}: agents/openai.yaml is missing")
    else:
        text = config.read_text(encoding="utf-8")
        for key in ("display_name", "short_description"):
            if not re.search(rf"^\s+{key}: ", text, re.MULTILINE):
                fail(f"{name}: agents/openai.yaml has no {key}")
        short = re.search(r'short_description: "(.*)"', text)
        if not short:
            fail(f"{name}: short_description is not a quoted string")
        elif not SHORT_DESCRIPTION_MIN <= len(short.group(1)) <= SHORT_DESCRIPTION_MAX:
            fail(
                f"{name}: short_description is {len(short.group(1))} characters, "
                f"expected {SHORT_DESCRIPTION_MIN}-{SHORT_DESCRIPTION_MAX}"
            )
        elif PLACEHOLDER in short.group(1):
            fail(f"{name}: short_description still contains placeholder text")

    for target in re.findall(r"\]\(((?:\.\./|references/)[^)]+\.md)\)", body):
        resolved = (skill.parent / target).resolve()
        if not resolved.is_file():
            fail(f"{name}: link {target} does not resolve")


def main():
    if not SKILLS.is_dir():
        fail("skills/ directory is missing")
        directories = []
    else:
        directories = sorted(p for p in SKILLS.iterdir() if p.is_dir())
        for directory in directories:
            check_skill(directory)

    texts = {}
    for path in README_FILES:
        if not path.is_file():
            fail(f"{path.name} is missing")
        else:
            texts[path.name] = path.read_text(encoding="utf-8")

    for name, text in texts.items():
        for directory in directories:
            if directory.name not in text:
                fail(f"{directory.name}: not mentioned in {name}")

    primary = README_FILES[0].name
    if primary in texts:
        for path in README_FILES[1:]:
            if path.name not in texts[primary]:
                fail(f"{primary}: does not link to {path.name}")
            if path.name in texts and primary not in texts[path.name]:
                fail(f"{path.name}: does not link back to {primary}")

    if errors:
        for message in errors:
            print(f"error: {message}")
        return 1

    count = len([p for p in SKILLS.iterdir() if p.is_dir()])
    print(f"ok: {count} skills validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
