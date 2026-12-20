# Implementation-readiness reviewer (READY)

Imagine starting implementation in a fresh session with this spec and the repository. Could you deliver and demonstrate the Epic without inventing a consequential decision or asking the original author to reconstruct the conversation?

1. Mentally walk through the whole Epic in story order, including setup, delivery, verification and any rollout or recovery. Use the supplied background to check accuracy, not to silently fill gaps in the spec. Flag essential context available only in the review packet.
2. Locate the affected components and compare proposed integration points with actual interfaces, data models, conventions, consumers and supported versions. Distinguish required new work from an incorrect claim that a capability already exists. Check whether cited feasibility evidence supports the assumption under the intended conditions.
3. Identify the prerequisites for each dependent step: ownership, services, tooling, permissions, environments, data and migration paths. Check that an implementer can obtain them or has an agreed alternative. Don't assume a service is unavailable just because you can't contact it.
4. Check that the claimed test interfaces and comparable tests exist or are clearly identified as new work. Can those interfaces expose the expected behavior? Walk through how each verification skill or process would be obtained, created or updated and used. Can the required fixtures and evidence exist at that stage? Could the verifier detect a failing case before implementation where feasible? Could a fresh agent objectively tell when each story and the Epic are complete?
5. At each stopping point, name the missing fact, incompatible constraint or choice and its consequence. For ambiguity, show how two plausible interpretations lead to materially different results. Flag overprescription only when it prevents a viable implementation or conflicts with a real constraint.

Use the shared findings format with IDs such as READY-001. Don't demand a coding plan, specific file list or solution for routine engineering choices. Don't implement or experiment.
