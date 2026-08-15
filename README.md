# Revise IEEE Method Paper

An open-source Codex Skill for auditing, restructuring, synchronizing, and polishing method-heavy IEEE manuscripts written in LaTeX.

The Skill treats a manuscript as a coupled technical system. It checks whether definitions, online information boundaries, algorithms, experiments, and claims remain consistent while helping authors revise one section at a time in concise IEEE style.

## What it provides

| Mode | Purpose |
|---|---|
| `audit` | Diagnose manuscript-wide scientific, structural, and LaTeX issues |
| `section` | Revise one section through logic, Chinese drafting, tightening, and English TeX |
| `sync` | Propagate a changed definition or algorithm across chapters |
| `experiment` | Check method--implementation--evidence consistency |
| `compile` | Detect deterministic LaTeX integration problems |
| `finalize` | Perform a submission-oriented IEEE style and consistency pass |

The installable Skill also includes two dependency-free command-line tools:

- `audit_latex.py`: checks references, labels, citations, figures, inputs, selected IEEE package conflicts, and optional compilation;
- `extract_structure.py`: extracts the manuscript hierarchy and structural counts.

## Installation

Python 3.10 or later is required for the helper scripts. `latexmk` is optional and is used only when compilation is explicitly requested.

From a cloned repository, install into the default Codex skill directory:

```bash
python tools/install.py
```

Use `--force` to replace an existing installation or `--destination PATH` to select another skills directory:

```bash
python tools/install.py --destination /path/to/codex/skills --force
```

Manual installation is also possible by copying
`skill/revise-ieee-method-paper` to
`$CODEX_HOME/skills/revise-ieee-method-paper` or, when `CODEX_HOME` is unset,
`~/.codex/skills/revise-ieee-method-paper`.

## Usage

Invoke the Skill explicitly:

```text
Use $revise-ieee-method-paper in audit mode to review my IEEE LaTeX manuscript.
```

For collaborative section-by-section revision:

```text
Use $revise-ieee-method-paper in section mode. First explain the subsection logic
in Chinese, then revise the Chinese draft, tighten it, and return English TeX.
```

Run the deterministic tools directly when needed:

```bash
python skill/revise-ieee-method-paper/scripts/extract_structure.py paper.tex
python skill/revise-ieee-method-paper/scripts/audit_latex.py paper.tex --bib references.bib
python skill/revise-ieee-method-paper/scripts/audit_latex.py paper.tex --compile
```

## Repository layout

```text
skill/revise-ieee-method-paper/  Installable Codex Skill
tests/                           Synthetic regression fixtures and tests
tools/install.py                 Cross-platform local installer
.github/workflows/ci.yml         Windows/Linux continuous integration
```

Repository documentation, tests, and CI stay outside the installable Skill so that they do not consume model context during normal use.

## Development

Run the complete standard-library test suite:

```bash
python -m unittest discover -s tests -v
```

The tests use only synthetic LaTeX fixtures. Do not contribute unpublished manuscripts, experimental results, private bibliography databases, or author-identifying material as test data.

## Safety and scope

The deterministic audit is regex-based and does not implement a complete TeX parser. Its findings supplement, rather than replace, scientific review and an actual submission build.

Reports may contain resolved absolute file paths. Avoid publishing raw reports without reviewing them. Do not run `--compile` on untrusted manuscripts: TeX builds can read local files or execute repository-specific build configuration depending on the local toolchain.

## 中文简介

本仓库将方法型 IEEE 论文的润色过程整理为可复用 Skill，重点检查理论定义、在线算法、符号接口、实验实现和结论之间是否闭环。它支持全文审查，也支持按照“逻辑梳理—中文稿—表达收紧—英文 TeX—跨章节同步”的节奏逐节修改。

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security and privacy considerations are documented in [SECURITY.md](SECURITY.md).

## License

Released under the [MIT License](LICENSE).
