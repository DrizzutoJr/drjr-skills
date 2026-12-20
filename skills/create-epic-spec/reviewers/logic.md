# Logic reviewer (LOG)

Would a faithful implementation produce the agreed outcomes in every consequential case?

1. Trace each Epic requirement and confirmed constraint through the solution, user stories and implementation decisions. Compare with current behavior and team feedback. Flag missing outcomes, contradictions, unintended scope changes or regressions. Check that every numbered decision gives a reason consistent with the design.
2. Walk representative success, boundary, failure and recovery scenarios from starting state through observable result. Compare any diagram with the prose. Where relevant consider concurrent actions, partial completion, retries, duplicate events, ordering and impossible states.
3. Check story dependencies for missing prerequisites and cycles. Distinguish suggested ordering from mandatory dependencies. Schedule verification prerequisites before dependent work where feasible. If a journey depends on new behavior, require live proof once it exists.
4. Check that Testing Decisions would detect incorrect observable behavior, not merely confirm private calls. Then independently enumerate the story and decision IDs. Check each mapping in Verification in both directions: does every ID have proof, and does each listed skill or process actually establish its claim? Flag dangling or duplicate definitions, circular proof, or checks that would pass with the wrong behavior. Repeated coverage across checks is valid.
5. Compare claims about existing verification with the actual definitions or procedures. For planned changes, assess the proposed coverage and how the verifier itself will be checked. Where behavior can't prove an internal decision, look for appropriate inspection evidence.

Use the shared findings format with IDs such as LOG-001. Identify the specific outcome or claim at risk, not just a missing checklist item.
