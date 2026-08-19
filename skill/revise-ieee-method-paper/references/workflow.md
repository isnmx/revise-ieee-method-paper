# Revision Workflow

## Contents

1. Intake and source freeze
2. Structural audit
3. Method contract
4. Closure audit
5. Core-method revision
6. Reverse synchronization
7. Evidence alignment
8. Integration and finalization

## 1. Intake and source freeze

Collect the main TeX source, bibliography, figures, target venue, current method description, and experiment provenance. Identify obsolete drafts but do not merge them automatically. Establish one source of truth.

Deliverable: a source inventory and the current section tree.

## 2. Structural audit

Run deterministic checks before rewriting. Detect duplicate sections and labels, missing references, missing citations, absent figures, package conflicts, and broken algorithm syntax. Then inspect chapter scope and repeated definitions.

Deliverable: a P0/P1/P2 audit.

## 3. Method contract

Summarize the method as interfaces rather than prose:

| Interface | Required content |
|---|---|
| State | physical state, latent context, local observation |
| Receiver | available inputs, decision states, request output |
| Sender | request input, valid local information, response output |
| Feedback | definition, delivery condition, update time |
| Learning | offline labels, fixed models, online state |
| Resources | packet sizes, budgets, deadlines, channel inputs |
| Objective | task reward, communication term, evaluation proxy |

Resolve contradictions before final prose.

Extend the contract with five ledgers: event/deadline; information boundary;
message authority after packing; reference/deployed trajectory coupling; and
feedback censoring. Each ledger records the owner, availability condition,
deadline, and downstream consumer of the relevant object.

Deliverable: a frozen method contract and notation ledger.

## 4. Closure audit

Before rewriting the core method, audit objective closure, trajectory closure,
causal timing, resource accounting, subsection interfaces, and the learning
target under delivery and feedback censoring. Produce a closure matrix with
owner, input, output, deadline, and evidence for each interface. Missing
feedback must not be silently imputed as a zero-valued sample.

## 5. Core-method revision

Revise in dependency order:

1. theoretical decision variable and uncertainty;
2. decomposition or analysis interface;
3. receiver-side policy;
4. sender-side selection and feedback;
5. offline training and deployment.

For each subsection, define its purpose, paragraph logic, equations, online inputs, outputs, and downstream consumers. Compress only after the interface closes.

Deliverable: synchronized method sections.

## 6. Reverse synchronization

Once the method is stable:

- remove unused or premature variables from the System Model;
- add every action set, budget, validity rule, and timing assumption required downstream;
- update Introduction gaps and contributions;
- remove contribution claims abandoned during method revision;
- update Abstract terminology.

Deliverable: Introduction and System Model consistent with the method.

## 7. Evidence alignment

Map every proposed mechanism to implementation, metric, experiment, and claim. Flag obsolete experiments rather than renaming them. Distinguish complete communication cost from semantic-payload proxies.

Deliverable: method--implementation--experiment matrix and rerun list.

## 8. Integration and finalization

Merge into the source-of-truth file, compile, inspect warnings, and check the rendered PDF. Apply the IEEE style checklist only after technical closure. Re-run the deterministic audit after every major merge.

Deliverable: compile-passing manuscript and residual-risk report.

For algorithm-heavy papers, inspect pseudocode and prose together: candidate
filtering, packing, fusion ordering, feedback assignment, and update delay must
agree exactly. Report any mismatch as a reproducibility issue.
