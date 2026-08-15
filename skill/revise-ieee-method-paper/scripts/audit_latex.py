#!/usr/bin/env python3
"""Deterministic audit for IEEE-style LaTeX manuscripts."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path


TEX_EXTENSIONS = (".tex",)
GRAPHIC_EXTENSIONS = (".pdf", ".png", ".jpg", ".jpeg", ".eps")
UPPERCASE_ALG_COMMANDS = (
    "REQUIRE",
    "ENSURE",
    "STATE",
    "IF",
    "ELSE",
    "ENDIF",
    "FORALL",
    "ENDFOR",
    "RETURN",
)


def strip_comments(text: str) -> str:
    lines = []
    for line in text.splitlines():
        match = re.search(r"(?<!\\)%", line)
        lines.append(line[: match.start()] if match else line)
    return "\n".join(lines)


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def collect_tex_files(main_file: Path) -> tuple[list[Path], list[dict]]:
    found: list[Path] = []
    issues: list[dict] = []
    visited: set[Path] = set()

    def visit(path: Path) -> None:
        path = path.resolve()
        if path in visited:
            return
        visited.add(path)
        if not path.exists():
            issues.append({
                "severity": "error",
                "code": "missing-tex-input",
                "message": f"Missing TeX input: {path}",
            })
            return
        found.append(path)
        raw = path.read_text(encoding="utf-8", errors="replace")
        text = strip_comments(raw)
        for match in re.finditer(r"\\(?:input|include)\{([^}]+)\}", text):
            target = match.group(1).strip()
            child = path.parent / target
            if child.suffix.lower() not in TEX_EXTENSIONS:
                child = child.with_suffix(".tex")
            visit(child)

    visit(main_file)
    return found, issues


def add_issue(issues: list[dict], severity: str, code: str, message: str,
              path: Path | None = None, line: int | None = None) -> None:
    item = {"severity": severity, "code": code, "message": message}
    if path is not None:
        item["file"] = str(path)
    if line is not None:
        item["line"] = line
    issues.append(item)


def graphic_exists(source_file: Path, value: str) -> bool:
    candidate = source_file.parent / value
    if candidate.suffix:
        return candidate.exists()
    return any(candidate.with_suffix(ext).exists() for ext in GRAPHIC_EXTENSIONS)


def parse_bib_keys(bib_files: list[Path]) -> set[str]:
    keys: set[str] = set()
    for path in bib_files:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        keys.update(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", text))
    return keys


def audit(main_file: Path, explicit_bib: list[Path]) -> tuple[list[dict], list[Path]]:
    tex_files, issues = collect_tex_files(main_file)
    labels: dict[str, list[tuple[Path, int]]] = defaultdict(list)
    refs: list[tuple[str, Path, int]] = []
    citations: list[tuple[str, Path, int]] = []
    section_titles: dict[tuple[str, str], list[tuple[Path, int]]] = defaultdict(list)
    discovered_bib: list[Path] = []

    for path in tex_files:
        raw = path.read_text(encoding="utf-8", errors="replace")
        text = strip_comments(raw)

        for match in re.finditer(r"\\label\{([^}]+)\}", text):
            labels[match.group(1)].append((path, line_number(text, match.start())))

        for match in re.finditer(r"\\(?:eqref|ref|autoref|cref|Cref)\{([^}]+)\}", text):
            for key in match.group(1).split(","):
                refs.append((key.strip(), path, line_number(text, match.start())))

        for match in re.finditer(r"\\cite\w*\{([^}]+)\}", text):
            for key in match.group(1).split(","):
                citations.append((key.strip(), path, line_number(text, match.start())))

        for match in re.finditer(r"\\(section|subsection|subsubsection)\*?\{([^}]+)\}", text):
            normalized = re.sub(r"\s+", " ", match.group(2).strip())
            section_titles[(match.group(1), normalized)].append(
                (path, line_number(text, match.start()))
            )

        for match in re.finditer(
            r"\\(?:includegraphics|tcomincludegraphics)(?:\[[^\]]*\])?\{([^}]+)\}",
            text,
        ):
            value = match.group(1).strip()
            if "#" in value:
                continue
            if not graphic_exists(path, value):
                add_issue(
                    issues,
                    "error",
                    "missing-graphic",
                    f"Graphic not found: {value}",
                    path,
                    line_number(text, match.start()),
                )

        for match in re.finditer(r"\\bibliography\{([^}]+)\}", text):
            for value in match.group(1).split(","):
                bib = path.parent / value.strip()
                if bib.suffix.lower() != ".bib":
                    bib = bib.with_suffix(".bib")
                discovered_bib.append(bib.resolve())

        if re.search(r"\\documentclass(?:\[[^\]]*\])?\{IEEEtran\}", text):
            if re.search(r"\\usepackage(?:\[[^\]]*\])?\{caption\}", text):
                add_issue(
                    issues,
                    "warning",
                    "ieeetran-caption-package",
                    "The caption package can override IEEEtran caption formatting.",
                    path,
                )

        if "\\usepackage{algpseudocode}" in text:
            for command in UPPERCASE_ALG_COMMANDS:
                match = re.search(rf"\\{command}\b", text)
                if match:
                    add_issue(
                        issues,
                        "error",
                        "algpseudocode-command-case",
                        f"Use algpseudocode command casing instead of \\{command}.",
                        path,
                        line_number(text, match.start()),
                    )

    for label, locations in labels.items():
        if len(locations) > 1:
            rendered = ", ".join(f"{p}:{line}" for p, line in locations)
            add_issue(issues, "error", "duplicate-label", f"Duplicate label {label}: {rendered}")

    for key, path, line in refs:
        if key and key not in labels:
            add_issue(issues, "warning", "undefined-reference", f"Undefined reference: {key}", path, line)

    for (level, title), locations in section_titles.items():
        if len(locations) > 1:
            rendered = ", ".join(f"{p}:{line}" for p, line in locations)
            add_issue(
                issues,
                "warning",
                "duplicate-section-title",
                f"Repeated {level} title '{title}': {rendered}",
            )

    bib_files = [path.resolve() for path in explicit_bib] + discovered_bib
    bib_files = list(dict.fromkeys(bib_files))
    for bib in bib_files:
        if not bib.exists():
            add_issue(issues, "error", "missing-bibliography", f"Bibliography not found: {bib}")
    bib_keys = parse_bib_keys(bib_files)
    if citations and bib_files:
        for key, path, line in citations:
            if key and key not in bib_keys:
                add_issue(issues, "warning", "undefined-citation", f"Undefined citation: {key}", path, line)

    return issues, tex_files


def run_compile(main_file: Path) -> dict:
    executable = shutil.which("latexmk")
    if not executable:
        return {
            "severity": "error",
            "code": "latexmk-missing",
            "message": "latexmk is not available on PATH.",
        }
    command = [
        executable,
        "-pdf",
        "-interaction=nonstopmode",
        "-halt-on-error",
        main_file.name,
    ]
    completed = subprocess.run(
        command,
        cwd=main_file.parent,
        capture_output=True,
        text=True,
        errors="replace",
    )
    output = (completed.stdout + "\n" + completed.stderr).strip()
    return {
        "severity": "info" if completed.returncode == 0 else "error",
        "code": "compile-success" if completed.returncode == 0 else "compile-failure",
        "message": "latexmk completed successfully." if completed.returncode == 0 else "latexmk failed.",
        "returncode": completed.returncode,
        "tail": "\n".join(output.splitlines()[-30:]),
    }


def render_text(issues: list[dict], tex_files: list[Path]) -> None:
    print(f"Audited {len(tex_files)} TeX file(s).")
    if not issues:
        print("No deterministic issues found.")
        return
    order = {"error": 0, "warning": 1, "info": 2}
    for item in sorted(issues, key=lambda value: order.get(value["severity"], 3)):
        location = ""
        if "file" in item:
            location = f" {item['file']}"
            if "line" in item:
                location += f":{item['line']}"
        print(f"[{item['severity'].upper()}] {item['code']}:{location} {item['message']}")
        if item.get("tail"):
            print(item["tail"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("main_tex", type=Path)
    parser.add_argument("--bib", type=Path, action="append", default=[])
    parser.add_argument("--compile", action="store_true")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    main_file = args.main_tex.resolve()
    issues, tex_files = audit(main_file, args.bib)
    if args.compile:
        issues.append(run_compile(main_file))

    if args.as_json:
        print(json.dumps({"files": [str(p) for p in tex_files], "issues": issues}, indent=2))
    else:
        render_text(issues, tex_files)

    return 1 if any(item["severity"] == "error" for item in issues) else 0


if __name__ == "__main__":
    sys.exit(main())

