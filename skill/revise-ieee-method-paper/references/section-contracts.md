# Section Contracts

## Introduction

State the application, communication problem, literature gap, proposed idea, closed-loop workflow, and contributions. Do not introduce implementation details that the method later abandons. Contributions must match the final algorithms and experiments.

## System Model and Problem Formulation

Define entities, state, observation, communication, task success, information availability, resource constraints, causal policy interfaces, and objective. Avoid estimator architectures, request heuristics, response scores, and training procedures.

Keep a communication-model subsection restricted to physical links, packet resources, deadlines, and cost when the paper separately develops task-information mechanisms.

## Analysis Framework

Define the common decision variable, uncertainty measure, theoretical decomposition, and online estimation interface. State whether quantities are pointwise, conditional, averaged, exact, approximate, offline-only, or online-used.

When a task-performance bridge is used, keep the reference policy as an
analysis or supervision label unless optimality is proved. Define the first
joint-action mismatch and the reference/deployed trajectory coupling here,
not implicitly inside an algorithm section.

## Receiver-Side Policy

Answer only:

- Is current information reliable?
- Should sensing precede communication?
- Should communication be triggered?
- What types, entities, and fields are requested?

Keep response scoring and sender learning out of this section.

The receiver contract must also specify the decision-state branches, the
observation-close rule, the final packed request content, and the output
context supplied to the sender-side mechanism.

## Sender-Side Mechanism

Define request parsing, candidate granularity, value estimation, budget-feasible selection, receiver fusion, feedback, and delayed update. Do not reuse a receiver correction unless the method explicitly requires a second distinct correction.

State that the sender consumes the received packed packet, that locally owned
action information cannot be forwarded from another agent, and that the learned
score is conditioned on feedback actually observed under the delivery and
matching process. Pseudocode must agree with the prose on candidate filtering,
packing, fusion ordering, zero versus missing feedback, and update delay.

## Offline Training and Online Deployment

Define label generation, losses, calibration, warm start, frozen modules, and adaptive state. Do not repeat online algorithms or complexity derivations.

## Experiments

Specify implementation-equivalent configurations, baselines, metrics, budgets, ablations, uncertainty reporting, and limitations. Every named mechanism must be defined in the method.

## Conclusion

Summarize the actual method, supported findings, and limitations. Do not introduce future work that the current method already claims to implement. Avoid numerical claims unsupported by the final experiment configuration.

Do not claim that a closed-loop heuristic solves the original stochastic
control problem merely because its proxies, request logic, and feedback path
are mathematically connected.
