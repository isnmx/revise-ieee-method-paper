# Method--Experiment Alignment

## Build the evidence matrix

For each claimed contribution, record:

| Field | Question |
|---|---|
| Definition | Where is the mechanism mathematically defined? |
| Implementation | Which code/configuration realizes it? |
| Inputs | Are they available under the online information constraint? |
| Hyperparameters | Are they reported and fixed or learned? |
| Metric | What observable quantity tests the claim? |
| Comparison | Which baseline or ablation isolates the mechanism? |
| Claim | What conclusion is justified? |

## Mandatory failure checks

Block finalization if:

- experiments use an obsolete selector, gate, stopping rule, or message format;
- a new response learner has no corresponding experiment;
- method names are changed without rerunning the implementation;
- a total-cost objective is evaluated only with response fields and the distinction is hidden;
- a learned posterior is used for reliability without calibration metrics;
- a redundancy mechanism is claimed without an ablation that isolates it;
- baseline names lack citations or adaptation details.

## Metric alignment

Distinguish:

- task success;
- semantic response payload;
- complete response-packet load;
- request and feedback control load;
- attempted over-the-air load;
- latency or deadline success.

Use `communication efficiency` only when the measured quantity supports that scope. Otherwise write `semantic response-payload efficiency` or another exact term.

## Recommended validation families

- Posterior estimator: accuracy, NLL, Brier score, ECE, reliability diagram.
- Structured profile: component error, correlation, ranking regret, structural residual.
- Timing policy: no-wait or fixed-wait ablation.
- Redundancy correction: no-correction ablation.
- Adaptive sender: discounted, stationary, no-feedback, random, and oracle comparisons when feasible.
- Communication: budget sweep and request/response/feedback breakdown.
- Robustness: dynamics, topology, loss, delay, and team-size shifts relevant to the claims.

Never invent missing results. Produce a rerun plan instead.

