This fictional spec continues the [centralized sign-in Epic](../plan-epic/examples.md#introduce-centralized-sign-in-for-internal-applications). The paths, provider contract and verification skill below are examples, not project requirements.

# HOM-123: Introduce centralized sign-in for internal applications

[Epic HOM-123](https://example.atlassian.net/browse/HOM-123)

## Goal and scope

Employees currently use separate passwords for Inventory and Orders. After migration, disabling one company identity must prevent access to both applications, including through an open session. Each application can migrate independently. Keep existing employee accounts and roles. Customer sign-in, role management and replacing the identity provider are out of scope.

## Behavior

- An active employee signs in through the company provider and returns to the requested local page with the same permissions as before. Someone with access only to Orders still cannot enter Inventory. Customer sessions never authorize employee operations, even for someone with both accounts.
- An identity without exactly one active, linked account in the requested app gets a generic access denial. Never create an account, guess a match by email or grant a default role.
- Disabling an identity blocks new sign-ins and invalidates all prior sessions, even if the identity is re-enabled before the next request. A request already authorized may finish. Re-enabling requires fresh authentication.
- If the provider cannot confirm status, return a temporary-unavailable response without performing the protected operation. Allow a retry when the provider recovers. Never fall back to a local employee password.

## Design and decisions

Use the existing company sign-in adapter in `shared/identity` to validate the login response for the requesting application. Link its stable issuer and subject pair to the existing local account. Email addresses can be reassigned, so a matching address is not proof of identity.

The provider increments an identity's session generation on every deactivation. The sign-in adapter binds each session to the generation at authentication. At session creation and on every protected request, require an active identity, a matching current generation and an eligible local account. Reject stale sessions rather than refreshing their generation. Use the local account for permissions. We accept the extra status lookup rather than letting a disabled employee retain access until a session expires. Do not reuse a cached “active” result across requests.

## Dependencies and safeguards

The identity team registers each application's callback and provides the status endpoint and verified account mappings. Before switching an app, reconcile only that app's active local employee accounts against the mappings. Missing or duplicate links block that app's cutover, not the other app's.

At cutover, retire existing employee sessions and disable local employee sign-in and password reset together. Monitor sign-in denials and status-check failures per app. Record counts and reason codes, not tokens or provider responses. If access checks fail, pause the next rollout and restore the last working provider-enabled release or place employee access in maintenance mode. Do not restore the password bypass.

## Acceptance and verification

Use a test workspace and retain redacted evidence. These checks apply to both apps unless noted.

1. **Independent migration.** Switch only Inventory. Capture successful provider sign-in there and unchanged Orders and customer sign-in flows. Confirm old Inventory employee sessions, passwords and reset links no longer work. An Orders-only employee without an Inventory mapping must not block cutover. Repeat with the apps reversed.
2. **Permissions stay local.** Compare account IDs and allowed operations before and after sign-in. Confirm an Orders-only employee cannot enter Inventory. Try an unlinked identity with the same email as an existing account; verify denial and unchanged account and role counts.
3. **Offboarding covers open sessions.** Use `verify-employee-access` to sign in to both apps, disable the identity and capture denied new sign-ins. Separately replay an authenticated request in each open session. Confirm denial, invalidation and no protected change. Repeat with no requests between disable and re-enable. Old sessions must fail and fresh sign-in must succeed.
4. **Failure is safe and recoverable.** In staging, simulate a status timeout during sign-in and a protected write. Capture temporary-unavailable responses, no new session or write, and a successful retry after recovery. Check that logs contain no tokens or provider payloads.
5. **Cutover can stop safely.** Omit the mapping for an active Orders account, then try a duplicate mapping. Show that Orders stays on its previous configuration and Inventory remains usable. Exercise maintenance mode after cutover and verify employee passwords still fail.
6. **Customer access is independent.** Before and after each cutover and during employee maintenance, verify customer sign-in, existing sessions, normal operations and password recovery. For a dual-role user, disable employee access and confirm a customer session still cannot perform an employee write.

## Left to implementation

Choose how the applications share the access checks and how operators inspect mapping discrepancies. Neither choice may weaken the access checks or expose identity data in logs.

## Sources

- [HOM-123](https://example.atlassian.net/browse/HOM-123) — affected applications, independent rollout and unchanged roles.
- [Access review OPS-17](https://issues.example.com/browse/OPS-17) — missed deactivations motivated centralized offboarding.
- `docs/identity/consumers.md` — provider registration, stable identifiers, status and session generation.
