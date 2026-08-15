#!/usr/bin/env python3
"""Extract the structural outline and cross-reference counts of a LaTeX paper."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


LEVELS = {"section": 0, "subsection": 1, "subsubsection": 2, "paragraph": 3}


def strip_comments(text: str) -> str:
    output = []
    for line in text.splitlines():
        match = re.search(r"(?<!\\)%", line)
        output.append(line[: match.start()] if match else line)
    return "\n".join(output)


def collect(path: Path, visited: set[Path] | None = None) -> list[Path]:
    visited = visited or set()
    path = path.resolve()
    if path in visited or not path.exists():
        return []
    visited.add(path)
    files = [path]
    text = strip_comments(path.read_text(encoding="utf-8", errors="replace"))
    for match in re.finditer(r"\\(?:input|include)\{([^}]+)\}", text):
        child = path.parent / match.group(1).strip()
        if child.suffix.lower() != ".tex":
            child = child.with_suffix(".tex")
        files.extend(collect(child, visited))
    return files


def parse_file(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    text = strip_comments(raw)
    section_matches = list(
        re.finditer(r"\\(section|subsection|subsubsection|paragraph)\*?\{([^}]+)\}", text)
    )
    sections = []
    for index, match in enumerate(section_matches):
        end = section_matches[index + 1].start() if index + 1 < len(section_matches) else len(text)
        block = text[match.end():end]
        # A structural label must immediately follow the heading, apart from
        # whitespace. Do not scan the first paragraph: an equation or figure
        # label may legally appear there before the first blank line.
        label_match = re.match(r"\s*\\label\{([^}]+)\}", block)
        sections.append({
            "level": match.group(1),
            "title": re.sub(r"\s+", " ", match.group(2).strip()),
            "label": label_match.group(1) if label_match else None,
            "line": text.count("\n", 0, match.start()) + 1,
        })

    return {
        "file": str(path),
        "sections": sections,
        "counts": {
            "labels": len(re.findall(r"\\label\{", text)),
            "references": len(re.findall(r"\\(?:eqref|ref|autoref|cref|Cref)\{", text)),
            "citations": len(re.findall(r"\\cite\w*\{", text)),
            "equations": len(re.findall(r"\\begin\{(?:equation|align|gather|multline)\*?\}", text)),
            "figures": len(re.findall(r"\\begin\{figure\*?\}", text)),
            "tables": len(re.findall(r"\\begin\{table\*?\}", text)),
            "algorithms": len(re.findall(r"\\begin\{algorithm\}", text)),
        },
    }


def render_markdown(records: list[dict]) -> None:
    total = {key: 0 for key in records[0]["counts"]} if records else {}
    for record in records:
        print(f"## {record['file']}")
        print()
        for item in record["sections"]:
            indent = "  " * LEVELS[item["level"]]
            label = f" `{item['label']}`" if item["label"] else ""
            print(f"{indent}- {item['level'].title()}: {item['title']}{label} (line {item['line']})")
        print()
        for key, value in record["counts"].items():
            total[key] += value
        print("Counts: " + ", ".join(f"{key}={value}" for key, value in record["counts"].items()))
        print()
    if records:
        print("## Total")
        print()
        print(", ".join(f"{key}={value}" for key, value in total.items()))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("main_tex", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()

    files = collect(args.main_tex)
    if not files:
        print(f"Main TeX file not found: {args.main_tex}", file=sys.stderr)
        return 1
    records = [parse_file(path) for path in files]
    if args.format == "json":
        print(json.dumps(records, indent=2))
    else:
        render_markdown(records)
    return 0


if __name__ == "__main__":
    sys.exit(main())

