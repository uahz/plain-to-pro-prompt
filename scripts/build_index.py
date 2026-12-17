#!/usr/bin/env python3
"""Build or check library/INDEX.md from the six prompt library files.

Usage:
    python3 scripts/build_index.py          # rewrite library/INDEX.md
    python3 scripts/build_index.py --check  # exit 1 if INDEX.md is stale
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LIBRARY_FILES = [
    ("engineering.md", "工程师角色", "工程"),
    ("agents.md", "Agent 工作流", "Agent"),
    ("practitioners.md", "一线实践者方法", "实践者"),
    ("products.md", "主流 AI 产品风格", "产品风格"),
    ("creators.md", "内容创作与办公", "创作与办公"),
    ("image-video.md", "图像与视频", "视觉"),
]

INTRO = """# 提示词索引（75 条）

> 本文件由 `scripts/build_index.py` 从六个分类文件自动生成，请勿手动编辑。
> 修改提示词后运行 `python3 scripts/build_index.py` 更新本索引。
>
> 按任务快速定位可先看 [ROUTING.md](ROUTING.md)；来源与许可见 [README.md](README.md)。

"""


def escape_cell(value: str) -> str:
    return value.replace("|", "\\|").strip()


def parse_file(path: Path) -> list[tuple[str, str, str]]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## (\d+)\.\s+(.+)$", text, re.M))
    rows: list[tuple[str, str, str]] = []
    for index, match in enumerate(matches):
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        section = text[start:end]
        use_match = re.search(r"^\*\*适用\*\*：(.+)$", section, re.M)
        raw_use = use_match.group(1) if use_match else ""
        # Keep the first sentence / line short for the index table.
        raw_use = raw_use.split("。")[0].strip()
        if raw_use and not raw_use.endswith(("。", "；", "，", "：")):
            raw_use += "。"
        rows.append((match.group(1), match.group(2).strip(), escape_cell(raw_use)))
    return rows


def build(root: Path) -> str:
    parts = [INTRO]
    for filename, title, _short in LIBRARY_FILES:
        path = root / "library" / filename
        rows = parse_file(path)
        parts.append(f"## {title}（{len(rows)}）\n\n")
        parts.append(f"来源文件：[{filename}]({filename})\n\n")
        parts.append("| # | 提示词 | 适用 |\n| --- | --- | --- |\n")
        for number, name, use in rows:
            parts.append(f"| {number} | {escape_cell(name)} | {use} |\n")
        parts.append("\n")
    return "".join(parts).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path)
    parser.add_argument("--check", action="store_true", help="check only; do not write")
    args = parser.parse_args()
    root = args.root.resolve()
    target = root / "library" / "INDEX.md"
    expected = build(root)

    if args.check:
        actual = target.read_text(encoding="utf-8") if target.exists() else ""
        if actual != expected:
            print(
                "library/INDEX.md is out of date. Run `python3 scripts/build_index.py` and commit the result.",
                file=sys.stderr,
            )
            return 1
        print("library/INDEX.md is up to date.")
        return 0

    target.write_text(expected, encoding="utf-8")
    print(f"Wrote {target.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())