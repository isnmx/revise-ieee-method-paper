---
name: revise-ieee-method-paper
description: Audit, restructure, synchronize, and polish method-heavy IEEE manuscripts in LaTeX. Use for full-manuscript or section-by-section revision when the task involves theoretical definitions, system models, algorithms, online/offline information boundaries, notation consistency, method--experiment alignment, IEEE-style compression, or LaTeX compilation and integration. Also use when a manuscript has evolved through multiple algorithm versions and stale terminology, experiments, labels, or claims may remain.
---

# Revise IEEE Method Paper

Revise method-heavy IEEE manuscripts as coupled technical systems, not isolated prose. Preserve scientific meaning, expose unresolved modeling problems, and keep theory, algorithms, experiments, and claims synchronized.

## Revision invariants

Before polishing prose, freeze and continuously audit these invariants:

- The task objective is defined once and remains the final evaluation target; information-theoretic quantities are proxies or bridges unless a direct equivalence is proved.
- Centralized/reference and distributed executions use explicitly separated trajectories. Any reference-relative bound, posterior, MAP error, or implementation gap uses a stated common conditioning law.
- Every online variable has an owner, acquisition event, timestamp/freshness rule, and deadline. Offline-only variables never enter an online policy input.
- Receiver and sender responsibilities are separated: the receiver assesses uncertainty, requests and fuses information, while the sender constructs and selects locally feasible responses and performs delayed learning updates.
- The packet received and parsed after budget-constrained packing is the authoritative downstream input; pre-packing sets must not silently re-enter sender-side features.
- Missing/censored feedback is distinct from an observed zero-valued feedback sample. Learning targets must state the feedback-observation condition.
- Every heuristic selector, greedy packing rule, or learned score is labeled as such and is not presented as an exact optimizer or global guarantee without proof.

## Select a mode

Choose the narrowest mode that satisfies the request:

| Mode | Use for | Primary output |
|---|---|---|
| `audit` | Whole-manuscript diagnosis before rewriting | Prioritized structural and scientific audit |
| `section` | Collaborative revision of one section or subsection | Logic outline, revised Chinese or English, and TeX |
| `sync` | Propagating a changed definition or algorithm across chapters | Interface and notation synchronization patch |
| `experiment` | Checking whether experiments validate the stated method | Method--implementation--evidence matrix |
| `compile` | Fixing LaTeX integration problems | Compile-passing source and issue report |
| `finalize` | Submission-oriented final pass | Concise IEEE-style manuscript and residual-risk list |

For a broad request, run `audit` before `section` or `finalize`.

## Establish the source of truth

1. Identify the main `.tex` file, bibliography, figure directories, target venue, and current algorithm version.
2. Preserve user changes and avoid silently merging multiple manuscript versions.
3. If several files are plausible sources of truth and their contents diverge materially, list the candidates and request one explicit choice before editing.
4. Record whether experiments were produced by the currently stated method. Treat this as unknown until supported by code, configuration, or consistent manuscript evidence.

For a whole manuscript, run:

```bash
python scripts/extract_structure.py MAIN.tex --format markdown
python scripts/audit_latex.py MAIN.tex --bib references.bib
```

Use `--compile` with `audit_latex.py` when a TeX toolchain is available.

## Freeze the method contract before final polishing

Build a compact contract containing:

- global/offline-only variables;
- online inputs available to each actor;
- actor outputs and message contents;
- within-slot event order and update delays;
- resource constraints and optimized cost;
- learned, calibrated, fixed, and online-updated components;
- mechanisms that experiments claim to evaluate.

Add five ledgers to the contract: an event/deadline ledger; an information-boundary ledger; a message-authority ledger recording what survives packing; a trajectory-coupling ledger for reference and deployed executions; and a feedback-censoring ledger distinguishing generated, identifiable, valid, invalid, delivered, matched, and missing samples.

Do not finalize prose while this contract is changing. Read [references/mathematical-consistency.md](references/mathematical-consistency.md) for theoretical and causal checks.

## Run the revision workflow

Follow [references/workflow.md](references/workflow.md). The mandatory sequence is:

1. Audit structure and deterministic LaTeX issues.
2. Freeze the method contract and notation ledger.
3. Run a closure audit for objective, trajectory coupling, online availability, timing, resources, and feedback censoring.
4. Revise the core analysis and algorithms.
5. Trace every algorithm input/output to its upstream definition and downstream consumer.
6. Synchronize the system model and introduction backward from the finalized method.
7. Align experiments and conclusion with the implemented method.
8. Compile, render, inspect, and perform the final IEEE-style pass.

Do not use language polishing to hide a modeling gap, an unavailable online variable, an inexact decomposition, or an experiment that evaluates another algorithm.

## Revise one section collaboratively

When the user prefers stepwise revision, use this default cadence:

1. Translate the current subsection faithfully into Chinese when needed.
2. State the subsection's single role in the paper.
3. Outline the paragraph-level logic and identify conceptual gaps.
4. Resolve definitions and interfaces before rewriting.
5. Produce a complete Chinese draft.
6. Tighten explanatory language and remove repeated downstream detail.
7. Produce formal IEEE-style English TeX.
8. Trace the subsection interface to its upstream inputs and downstream consumers.
9. Check symbols, labels, causal inputs, message authority, and references against adjacent sections.

Do not jump directly to a polished English rewrite when the user is still deciding the mathematical logic.

## Enforce section boundaries

Read [references/section-contracts.md](references/section-contracts.md) whenever material may belong to more than one chapter. Keep each definition in one authoritative location and cite it elsewhere.

Typical dependency order:

```text
System model -> analysis interface -> receiver algorithm -> sender algorithm
             -> offline training/deployment -> experiments -> conclusion
```

After the method stabilizes, synchronize the Introduction and System Model in reverse. Do not assume a forward-only writing order.

## Gate method--experiment consistency

Before polishing Experimental Results or Conclusion, read [references/experiment-alignment.md](references/experiment-alignment.md). Stop finalization when any of the following holds:

- an experimental mechanism is undefined in the method;
- a proposed mechanism has no implementation or validation path;
- the evaluated budget or metric differs from the optimization objective without a scope disclaimer;
- results came from an obsolete algorithm version;
- the conclusion claims more than the experiment establishes.

Never relabel old results as evidence for a new algorithm without implementation equivalence.

## Apply IEEE writing and equation discipline

Read [references/ieee-style-checklist.md](references/ieee-style-checklist.md) during `section` and `finalize` modes.

Prefer:

- claim-first paragraphs;
- one function per subsection;
- compact transitions;
- equations that define, derive, constrain, or operationalize;
- precise terms such as `response-packet budget` when headers and overhead are included.

Remove equations that only restate prose or duplicate an algorithm. Preserve equations that close a theoretical or causal interface.

## Validate the integrated manuscript

Run the deterministic audit again after merging sections. Resolve:

- compilation errors;
- duplicate labels and sections;
- undefined references and citations;
- missing figures;
- incompatible algorithm commands or IEEE packages;
- stale section numbers and algorithm labels.

Then conduct a non-deterministic final audit for notation meaning, causal availability, method--experiment identity, and claim strength. A successful compile is necessary but not sufficient.

The rendered PDF must also be inspected visually for clipped equations, broken tables, algorithm overflow, bad page breaks, missing glyphs, and unreadable dense regions. For a closed-loop method, verify the generic trace

```text
task objective -> analysis/reference proxy -> receiver decision
-> packed request -> sender candidate/selection -> receiver fusion
-> feedback attribution -> delayed update -> next-slot selection.
```

If any arrow lacks a defined variable, deadline, owner, or implementation path, report a P1 closure issue rather than hiding it with prose.

## Output conventions

For an audit, report issues as:

- `P0`: blocks correctness, compilation, or scientific validity;
- `P1`: major consistency or reproducibility issue;
- `P2`: style, compression, or presentation improvement.

For a revised section, lead with the outcome and provide complete replacement TeX. Mention only material assumptions or unresolved dependencies.

For a final handoff, report:

- files changed;
- compile status;
- unresolved citations/assets;
- scientific blockers that cannot be fixed by wording;
- whether experiments match the stated method.

## Non-negotiable rules

1. Do not fabricate citations, results, implementations, or equivalence between algorithm versions.
2. Do not call a heuristic decomposition exact unless the identity is demonstrated under the stated conditioning context.
3. Do not let an online policy access offline-only, future, or globally unavailable variables.
4. Do not apply the same correction twice at receiver and sender stages.
5. Do not preserve stale experimental terminology for stylistic convenience.
6. Do not complete a final pass without an actual compile when source files and tools are available.
