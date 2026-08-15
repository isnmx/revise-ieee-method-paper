# Mathematical and Causal Consistency

## Random variables and realizations

- Distinguish (S_t) from its realization (s_t).
- If uncertainty is evaluated at a realized information context, ensure later mutual-information expressions use the same context or define an explicit shorthand.
- Do not mix pointwise conditional entropy with a quantity averaged over the conditioning variable while claiming an exact identity.

## Decompositions

- State the conditioning order.
- Derive signs through the chain rule.
- Identify redundancy or interaction terms explicitly.
- Verify nonnegativity claims from definitions, not intuition.
- Separate a diagnostic profile from the vector actually consumed online.

## Online availability

For every policy input, ask:

1. Who observes it?
2. At what time?
3. Through which sensing or message event?
4. Is it fresh and received before the deadline?
5. Does using it leak global, future, or offline information?

Clarify how action-feasibility masks, target-removal events, and role information become locally known.

## Temporal closure

- Define the order of sensing, optional waiting, requests, responses, fusion, feedback, and execution.
- Ensure current feedback cannot change an already selected response.
- Ensure an additional observation contains genuinely new information. Under noiseless sensing of an unchanged state and coverage set, a repeated observation has zero information value.

## Resource closure

- Distinguish payload, complete packet size, bandwidth, and total attempted communication load.
- Do not convert mutual information directly to packet length without an explicit coding model.
- Distinguish a local candidate price from the system-level communication coefficient.

## Approximation closure

- Distinguish an ideal optimization problem from the implemented heuristic.
- Do not write a heuristic output as the exact argmax solution.
- State when feedback is conditional on successful delivery or censored by feedback loss.

