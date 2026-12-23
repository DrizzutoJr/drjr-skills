# Announce a PR for review

The calling skill supplies the message and obtains explicit sharing approval covering the PR, destination and message. For `implement-epic` only, explicit invocation authorizes its standard ready-for-review announcement to the configured approval channel; check the sender without a second approval prompt. Private implementation updates follow that skill's own thread rules. Use the consuming repository's `docs/agents/drjr.md`: `External Systems` → `Slack` for access and `Pull Requests` → `Approval channel` for delivery. Setup alone doesn't authorize a post.

## Preview the delivery method

Before requesting sharing approval, check the configured sender's documentation or tool schema without posting. It must preserve the approved formatting, clickable links and intended mentions. Some connectors translate Markdown to Slack markup or escape links. Don't run Slack `mrkdwn` through another Markdown converter.

If the project authorizes Slack's native Web API for sending, use [chat.postMessage](https://docs.slack.dev/reference/methods/chat.postMessage/) with the exact approved `text`, verified channel ID, `mrkdwn: true` and both `unfurl_links` and `unfurl_media` false. Omit `parse`. For replies add `thread_ts` and `reply_broadcast` as described below. Use the approved credential provider without exposing tokens. Connector access alone doesn't authorize direct API access.

If the configured sender can't preserve the message or deliver a required broadcast, explain the limitation and ask for an approved alternative. Never silently change the sender, destination or message.

## After PR confirmation

1. **Check the target.** Confirm the PR is open for review at the approved revision. Resolve the exact workspace and channel. Stop if the destination changed, is ambiguous or can't be verified. Never substitute another channel or DM. Use audience-safe text and verified links; avoid unintended mentions and link previews exposing restricted material.
2. **Find the original announcement.** Use confirmed results or a narrow lookup in that channel for the exact PR URL. Resolve replies and broadcasts to the original parent message. If the match or delivery history is uncertain, ask for confirmation or a message link. If the thread or delivery mode differs from the approved preview, pause for fresh approval. If this revision was already shared, return the existing link without posting again.
3. **Send once.** For a new PR announcement, post one top-level message. For an approved update, send one reply with `thread_ts` set to the original announcement's `ts`. Apply the calling skill's approved broadcast rule using Slack's “Also send to channel” (`reply_broadcast`); otherwise default to thread only. Never simulate a broadcast with a separate post or DM.
4. **Verify delivery.** Confirm the returned channel and message ID or permalink. When Slack returns structured message data, check that links and mentions rendered, and that the reply has the expected parent and broadcast status. Report the link or confirmed identifier, including any formatting or visibility issues. Never repost a delivered message to fix formatting or an unverified broadcast. On failure, retain the PR URL and proposed text, report what remains unsent or uncertain, and offer a Slack-only retry. Check for delivery before retrying an ambiguous send. Never recreate the PR to retry Slack.
