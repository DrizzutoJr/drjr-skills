---
name: lookup-decision-records
description: >-
  Automatically delegate questions about prior project choices, constraints or rationale during planning, specification and implementation, or whenever someone asks why a decision was made. Return a focused answer without opening decision records in the caller.
---

# Look up decision records

Before asking the user, follow the [shared question guidance](../_shared/questions.md).

1. Apply the [isolation and store rules](../_shared/decision-records.md). Frame the question around the actual change, e.g. “Which source wins if consent settings disagree, and why?” Ask for scope if the subject is unknown. Never request an inventory.
2. Start a fresh, isolated, read-only subagent. Pass the absolute path to [researcher.md](researcher.md) **without reading it yourself**, the question, relevant scope and terms, resolved store and only the directions needed to read it. Instruct it to follow that file and return directly. Don't pass the conversation, credentials or full configuration.
3. Wait for the answer. Carry forward only applicable constraints, reasons and citations. Distinguish no match from incomplete access or conflicting evidence. Surface gaps to the calling workflow; unattended work must flag rather than guess any blocked choice. Delegate follow-ups the same way.
