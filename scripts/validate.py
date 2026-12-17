#!/usr/bin/env python3
"""Validate the plain-to-pro-prompt skill repository.

Uses only the Python standard library so it can run in any GitHub Actions job.
Run from the repository root:

    python3 scripts/validate.py
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

EXPECTED_COUNTS = {
    "engineering.md": 18,
    "agents.md": 12,
    "practitioners.md": 10,
    "products.md": 9,
    "creators.md": 15,
    "image-video.md": 11,
}

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "README.en.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SOURCES.md",
    "CHANGELOG.md",
    "library/README.md",
    "library/INDEX.md",
    "library/ROUTING.md",
    "evals/README.md",
    "evals/cases.md",
    "scripts/validate.py",
    "scripts/build_index.py",
    ".github/workflows/validate.yml",
]

SECRET_PATTERNS = [
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)


def check_frontmatter(root: Path, report: Report) -> None:
    path = root / "SKILL.md"
    if not path.exists():
        report.error("SKILL.md is missing")
        return
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        report.error("SKILL.md must start with YAML frontmatter")
        return
    end = text.find("\n---\n", 4)
    if end == -1:
        report.error("SKILL.md frontmatter is not closed")
        return
    lines = text[4:end].splitlines()
    keys = []
    for line in lines:
        if not line.strip():
            continue
        if line.startswith((" ", "\t")):
            report.error(f"SKILL.md frontmatter has an unsupported indented line: {line!r}")
            continue
        if ":" not in line:
            report.error(f"SKILL.md frontmatter line is not a key/value pair: {line!r}")
            continue
        key, value = line.split(":", 1)
        keys.append(key.strip())
        if not value.strip():
            report.error(f"SKILL.md frontmatter key {key.strip()!r} has an empty value")
    if set(keys) != {"name", "description"} or len(keys) != 2:
        report.error(f"SKILL.md frontmatter must contain only name and description, got {keys}")
    name_match = re.search(r"^name:\s*(.+)$", text, re.M)
    if name_match and name_match.group(1).strip() != "plain-to-pro-prompt":
        report.error("SKILL.md name must be plain-to-pro-prompt")


def check_required_files(root: Path, report: Report) -> None:
    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            report.error(f"Required file is missing: {rel}")


def check_library(root: Path, report: Report) -> int:
    total = 0
    for filename, expected in EXPECTED_COUNTS.items():
        path = root / "library" / filename
        if not path.exists():
            report.error(f"Library file is missing: {filename}")
            continue
        text = path.read_text(encoding="utf-8")
        headings = list(re.finditer(r"^## (\d+)\.\s+(.+)$", text, re.M))
        blocks = re.findall(r"^```text\n.*?^```$", text, re.M | re.S)
        if len(headings) != expected:
            report.error(f"{filename}: expected {expected} prompts, found {len(headings)}")
        if len(blocks) != len(headings):
            report.error(
                f"{filename}: expected one ```text block per prompt, found {len(blocks)} blocks "
                f"for {len(headings)} prompts"
            )
        numbers = [m.group(1) for m in headings]
        if numbers != [f"{i:02d}" for i in range(1, len(headings) + 1)]:
            report.error(f"{filename}: prompt numbering is not sequential from 01")
        starts = [m.start() for m in headings]
        ends = starts[1:] + [len(text)]
        for index, (match, start, end) in enumerate(zip(headings, starts, ends), start=1):
            section = text[start:end]
            if "**适用**" not in section:
                report.error(f"{filename} #{index:02d}: missing **适用**")
            if "**来源**" not in section:
                report.error(f"{filename} #{index:02d}: missing **来源**")
            if "```text" not in section:
                report.error(f"{filename} #{index:02d}: missing ```text prompt block")
        total += len(headings)
    if total != sum(EXPECTED_COUNTS.values()):
        report.error(f"Library total is {total}, expected {sum(EXPECTED_COUNTS.values())}")
    return total


def check_placeholders(root: Path, report: Report) -> None:
    for path in sorted(root.rglob("*.md")):
        if any(part == ".git" for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        if text.count("{{") != text.count("}}"):
            report.error(
                f"{path.relative_to(root)}: unbalanced placeholder braces "
                f"({text.count('{{')} '{{{{' vs {text.count('}}')} '}}}}')"
            )


def iter_unfenced_lines(text: str):
    """Yield lines outside fenced code blocks (supports 3+ backtick fences)."""
    fence = ""
    for line in text.splitlines():
        stripped = line.strip()
        match = re.match(r"^(`{3,}|~{3,})", stripped)
        if match:
            marker = match.group(1)[0]
            length = len(match.group(1))
            if not fence:
                fence = marker * length
            elif marker == fence[0] and length >= len(fence) and stripped == marker * length:
                fence = ""
            continue
        if not fence:
            yield line


def check_links(root: Path, report: Report) -> int:
    checked = 0
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    for path in sorted(root.rglob("*.md")):
        if any(part == ".git" for part in path.parts):
            continue
        for line in iter_unfenced_lines(path.read_text(encoding="utf-8")):
            for match in link_re.finditer(line):
                href = match.group(1).strip("<>")
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_part = unquote(href.split("#", 1)[0])
                if not target_part:
                    continue
                checked += 1
                if target_part.startswith("/"):
                    target = root / target_part.lstrip("/")
                else:
                    target = (path.parent / target_part).resolve()
                if not target.exists():
                    report.error(f"{path.relative_to(root)}: broken local link -> {href}")
    return checked


def check_secrets(root: Path, report: Report) -> int:
    scanned = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".zip"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        scanned += 1
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                report.error(f"{path.relative_to(root)}: possible {label} found")
    return scanned


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    report = Report()

    check_frontmatter(root, report)
    check_required_files(root, report)
    total = check_library(root, report)
    check_placeholders(root, report)
    links = check_links(root, report)
    scanned = check_secrets(root, report)

    if report.errors:
        print("Validation failed:", file=sys.stderr)
        for message in report.errors:
            print(f" - {message}", file=sys.stderr)
        return 1

    print("Validation passed.")
    print(f" - SKILL.md frontmatter: OK")
    print(f" - Prompt library: {total} prompts across {len(EXPECTED_COUNTS)} files")
    print(f" - Local Markdown links checked: {links}")
    print(f" - Text files scanned for secret patterns: {scanned}")
    print(" - Run `python3 scripts/build_index.py --check` to verify library/INDEX.md is up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())