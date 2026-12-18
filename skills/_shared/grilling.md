# Reach agreement with the fewest necessary questions

Adapted from Matt Pocock’s [grilling](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/productivity/grilling/SKILL.md) ([MIT license](pocock-license.md)).

Use the calling skill's readiness test as a private checklist, not a questionnaire. If you can already produce the agreed result, show the draft immediately. Zero clarification questions is a good outcome.

1. **Separate facts from decisions.** Use what the user has said, inspect the project and consult relevant sources. Don't ask the user to repeat themselves, look up a fact you can find, or explain an obvious benefit. Don't infer a policy from an obvious benefit: protecting an API is useful, but which endpoints must stay public may still need a decision.
2. **Find the decisions that matter now.** Trace which choices depend on others. Ask only about gaps that could change the requested result, its boundaries, or how success is judged at this stage. Leave routine implementation choices to the implementer.
3. **Work in small rounds.** Group related questions whose prerequisites are settled. Isolate a difficult trade-off. Give a recommendation and a short reason whenever possible; phrase the question so “yes” accepts it. Wait for the answer before asking dependent questions.
4. **Challenge selectively.** Distinguish the problem from a proposed solution. Flag a contradiction, meaningful risk or substantially simpler alternative when it could change the decision. Respect confirmed constraints; don't reopen settled choices for completeness.
5. **Reassess after each answer.** Look up newly relevant facts, discard questions the answer resolved, and check the remaining decisions. If the user is unsure, offer a concrete option. Defer only what the calling skill allows. If an essential decision remains open, name it and pause rather than invent an answer.

Stop when the readiness test passes. Let the draft demonstrate your understanding; use its approval as confirmation rather than adding a separate interview sign-off. If the evidence shows no change is needed, explain why and offer to stop.
