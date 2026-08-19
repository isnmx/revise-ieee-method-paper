# IEEE Method-Paper Style Checklist

## Paragraphs

- Lead with the technical claim or definition.
- Give each paragraph one role.
- Remove throat-clearing phrases and repeated roadmaps.
- Avoid explaining the same symbol immediately before and after its equation.
- Prefer `where` clauses for short definitions and prose for interpretation.
- For algorithm descriptions, explain each state transition and branch purpose
  once; do not repeat the full pseudocode in surrounding prose.
- Use a compact closure paragraph to state each section's upstream input,
  current output, and downstream consumer.

## Equations

Keep an equation when it:

- defines a reused object;
- establishes an identity or bound;
- specifies a constraint or policy interface;
- closes an algorithmic dependency.

Remove or combine an equation when it only restates prose, duplicates pseudocode, or defines a one-use trivial alias.

Use labels and `\eqref{}` rather than hard-coded equation numbers.

## Terminology

- Use one term per concept throughout.
- Distinguish `state`, `observation`, `information`, `message`, and `packet`.
- Distinguish `valid`, `fresh`, `received`, `selected`, `attempted`, and `incorporated`.
- Distinguish `posterior confidence` from channel SNR by using different symbols.
- Match `payload budget` or `packet budget` to the modeled quantity.

## Claims

- Use `provides a feasible implementation` rather than `solves` when global optimality is not established.
- Use `sample-level proxy` when a realized statistic equals mutual information only in expectation.
- State whether an ordering, decomposition, or heuristic is analytical or operational.
- Avoid `optimal`, `guaranteed`, and `significant` without the required proof or statistical evidence.
- Present the closed-loop mechanism as the contribution when entropy, KL
  divergence, contextual bandits, or other standard tools are supporting
  components.
- Use `reference-relative`, `heuristic`, `sample-level proxy`, and
  `successfully associated feedback` when those qualifications are required by
  the mathematics.

## IEEE LaTeX

- Avoid packages that override IEEEtran formatting without necessity.
- Use the command style required by the loaded algorithm package.
- Keep captions self-contained and concise.
- Prefer ASCII asset filenames for submission portability.
- Compile bibliography and resolve all warnings before handoff.
- Render the final PDF and inspect every page for equation clipping, table and
  algorithm overflow, missing glyphs, abnormal whitespace, and unreadable
  equation density. Compilation alone is not visual validation.
