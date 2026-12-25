# Asking the user

Prefer Pi's `ask_user_question` tool when available. Present structured choices with recommended defaults where appropriate. Fall back to conversational questions when unavailable.

Follow the calling skill's rules for when to ask, what to show first and when to wait. Keep open-ended questions open and use only permitted defaults. A suggested option, dismissal or missing answer is not approval. Don't add prompts to unattended work or replace required Slack or Jira messages.
