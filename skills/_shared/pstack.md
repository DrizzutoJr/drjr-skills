# pstack prerequisite

For `setup-drjr-skills`, `implement-epic` and `implement-task` only: before project work, verify the active harness has native pstack installed and can resolve `setup-pstack`, `poteto-mode` and `create-verification-skill`. A saved rule alone doesn't establish installation.

Check the current user's saved `setup-pstack` rule for a budget and role mappings in the installed format. Use the harness adapter's location (Claude Code: `~/.claude/rules/pstack-models.md`; [tested Pi integration](../../README.md#set-up-pstack-in-pi): `pstack.budget` and `pstack.models` in the effective Pi settings, including trusted project overrides). For unadapted pstack check `~/.cursor/rules/pstack-models.mdc` with `alwaysApply: true`.

If either check fails or can't be verified, stop. Explain what's missing, direct the user to [install pstack](https://github.com/cursor/plugins/tree/main/pstack#install) if needed, run native `setup-pstack`, then retry in a new session.
