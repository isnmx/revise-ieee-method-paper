# Contributing

Contributions that improve manuscript reasoning, IEEE writing discipline, LaTeX portability, tests, or documentation are welcome.

## Before opening a pull request

1. Keep the installable package under `skill/revise-ieee-method-paper` concise.
2. Put user-facing repository documentation, tests, and release tooling outside the Skill directory.
3. Do not add real manuscripts, unpublished results, private citations, personal paths, credentials, or third-party figures.
4. Add or update a synthetic regression test for behavioral changes.
5. Run:

   ```bash
   python -m unittest discover -s tests -v
   ```

6. Confirm that internal links from `SKILL.md` resolve and both command-line tools return useful `--help` output.

## Style

- Keep `SKILL.md` imperative and focused on reusable agent instructions.
- Use progressive disclosure: detailed material belongs in `references/`.
- Keep helper scripts compatible with Python 3.10+ and the standard library unless a dependency is clearly justified.
- Treat deterministic checks as diagnostics; do not present regex-based results as a complete TeX or scientific proof checker.

## Pull requests

Explain the problem, the intended behavior, the files changed, and the tests performed. If a change affects the revision workflow, include a short realistic invocation showing how another Codex instance should use it.
