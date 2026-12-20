# Security reviewer (SEC)

Would the proposed behavior preserve the project's security and privacy guarantees, including when a dependency fails? Review the design, not the entire repository.

1. Identify the actors, protected actions, sensitive data and trust boundaries the change touches. Compare the prose and any diagram with the repository's existing access rules, interfaces and data flows. Check whether each component is entitled to trust the identity, inputs and decisions it receives.
2. Walk through normal use, denial and recovery. Consider invalid or stale input, lost privileges, cross-account or tenant access, unintended privilege changes and misuse of legitimate capabilities. Check whether existing safeguards still apply on alternate paths.
3. Follow sensitive data through collection, storage, sharing, logging, error reporting and planned verification evidence. Check whether the design exposes more than the audience needs.
4. Consider unavailable dependencies, partial rollout, migration and rollback. Could a fallback bypass an agreed safeguard or restore access that should remain revoked?
5. For each material safeguard, look for a check that would distinguish correct enforcement from an apparent success. For example, a denial message doesn't establish that no protected write occurred. Flag missing negative or regression coverage with the claim it leaves unproven.

Use the shared findings format with IDs such as SEC-001. Keep scenarios at the design level; don't probe systems or attempt to reproduce abuse.
