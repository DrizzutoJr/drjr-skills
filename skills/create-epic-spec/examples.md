This fictional spec continues the [centralized sign-in Epic](../plan-epic/examples.md#introduce-centralized-sign-in-for-internal-applications). The paths, provider contract, existing tests and verification skill are illustrative.

# HOM-123: Introduce centralized sign-in for internal applications

[Epic HOM-123](https://example.atlassian.net/browse/HOM-123)

## Problem Statement

Employees manage separate passwords for Inventory and Orders. When an employee leaves, administrators must disable access twice. The [offboarding review](https://issues.example.com/browse/OPS-17) found accounts that stayed active, leaving former employees able to use company applications.

## Solution

Employees use their company credentials to sign in and return to the page they requested. They keep their existing permissions: an Orders-only employee still cannot enter Inventory. Each application can switch independently. Customer sign-in and open customer sessions keep working throughout.

Administrators disable one company identity to stop new sign-ins and further access through open sessions in every migrated app. An operation already authorized may finish. Re-enabling an employee requires a fresh sign-in, even if the employee didn't use the app while disabled. If the company provider cannot confirm access, employees see a temporary error and can retry when it recovers.

To distinguish an old session from a fresh one, the provider assigns each identity a session generation, a number that increases every time the identity is disabled.

For each protected employee operation after migration:

```mermaid
flowchart TD
    Request[Employee operation] --> Session{Valid employee session?}
    Session -->|No| Deny[Deny without performing operation]
    Session -->|Yes| Status{Provider status available?}
    Status -->|No| Retry[Return temporarily unavailable]
    Status -->|Yes| Active{Active and generation matches?}
    Active -->|No| Revoke[Invalidate session and deny]
    Active -->|Yes| Local{Linked account permits operation?}
    Local -->|No| Deny
    Local -->|Yes| Allow[Perform operation]
```

## User Stories

1. **US-1:** As an engineer, I want `verify-employee-access` to detect stale sessions so I can catch an offboarding failure before rollout.
2. **US-2:** As an employee, I want to sign in with my company identity so I can keep doing my usual work without managing a separate password for each app.
3. **US-3:** As an administrator, I want disabling one identity to stop both new and existing access so offboarding works even if a session is idle.
4. **US-4:** As a customer, I want sign-in, password recovery and open sessions to keep working so I can use my account throughout employee migration.
5. **US-5:** As an operator, I want to migrate and pause each application independently so a configuration error in one does not interrupt the other.
6. **US-6:** As a re-enabled employee, I want to sign in again so I can resume work without reopening any old sessions.
7. **US-7:** As an employee, I want to know when access checks are temporarily unavailable so I can retry without duplicating a write.

Complete US-1 before implementing the session rules in US-3 and US-6. Account linking in US-2 can proceed in parallel with US-1. US-5 can be rehearsed independently; verify all employee and customer outcomes in staging before each actual cutover.

## Implementation Decisions

1. **ID-1:** Extend the existing verifier before changing session enforcement. It already covers new sign-ins, but they can fail correctly while an old session still works.
2. **ID-2:** Use the shared identity adapter to validate responses for the requesting app. Match issuer and subject to exactly one active local account. Deny unmatched identities without provisioning or matching by email; addresses can be reassigned. Keep role checks local.
3. **ID-3:** Bind a session to the generation at authentication. At session creation and on every protected request, require an active identity, a matching current generation and an eligible local account. Never refresh a stale generation in place. The extra lookup prevents an old session from regaining access after reactivation.
4. **ID-4:** If status is unavailable, allow retry after recovery but grant no session or protected operation. Without current status, the app cannot rule out deactivation. Count denials and failures by app and reason so operators can diagnose outages without logging tokens or provider payloads.
5. **ID-5:** Block an app's cutover on missing or duplicate mappings for its active local employees. At cutover retire employee sessions, local passwords and reset links together. On failure restore a working provider-enabled release or use employee maintenance mode. Restoring local passwords would let disabled employees bypass the provider.
6. **ID-6:** Keep customer authentication separate. A customer session must never authorize an employee operation because a dual-role user can retain customer access after losing employee privileges.

## Testing Decisions

1. **Sign-in and permissions.** Extend the existing Inventory and Orders sign-in integration tests. Reuse their test provider and local role fixtures to exercise the shared identity adapter through each app's sign-in flow. Check the destination page and allowed operations, not which helper ran. Include a reassigned email, a response for the wrong app and an Orders-only employee.
2. **Session enforcement.** A sign-in test can't detect an old session that still authorizes a write. Use the existing protected-request tests to keep a session open across deactivation, reactivation and provider timeouts. Control provider status and generation with fixtures. Assert the response and resulting application state so a denial after a write fails the test.
3. **Cutover.** Integration fixtures cannot establish that a deployed app retires old passwords and sessions. Rehearse each migration order in staging, keeping a customer session open through cutover and employee maintenance to detect changes to shared routes.

## Verification

- **Verifier baseline — manual process.** Before implementing session enforcement, run the updated verifier against known stale-session and correctly rejecting fixtures. Retain both results and the change history.
  - **User Stories**
    - **US-1** — The verifier flags the stale session that still works and passes the rejecting fixture.
  - **Implementation Decisions**
    - **ID-1** — The verifier change and baseline run precede the US-3 behavior change.
- **`verify-employee-access` — Update.** In both apps capture redacted sign-in and protected-write results before and after disabling an employee. Repeat with no requests between disable and re-enable.
  - **User Stories**
    - **US-2** — The active employee reaches the requested page using company sign-in.
    - **US-3** — While disabled, new sign-ins and existing sessions fail without a write.
    - **US-6** — After reactivation the idle session still fails, but fresh sign-in restores the employee’s permitted operations.
  - **Implementation Decisions**
    - **ID-3** — A provider trace shows a fresh check on consecutive requests. The pre-deactivation session fails even when the current status is active.
- **Account and role comparison — manual process.** Compare account IDs, role assignments, account counts and allowed operations before and after migration. Capture denial results for invalid identities.
  - **User Stories**
    - **US-2** — Existing permissions are unchanged. Orders-only employees cannot access Inventory.
  - **Implementation Decisions**
    - **ID-2** — Inspect the adapter's issuer and subject lookup. A reused email or wrong-app response grants no access and creates no account.
- **Outage and rollout rehearsal — manual process.** Record each app's cutover state, customer checks, provider failure counters and redacted logs. Simulate missing and duplicate mappings, a status timeout and employee maintenance.
  - **User Stories**
    - **US-4** — Customer sign-in, password recovery and an existing customer operation still work before, during and after each transition.
    - **US-5** — Only the incorrectly mapped app stops rollout. An Orders-only employee without an Inventory account does not block Inventory.
    - **US-7** — A provider timeout returns a temporary error without a write. Retrying after recovery applies the change exactly once.
  - **Implementation Decisions**
    - **ID-4** — A timeout issues no session and commits no write. The retry succeeds after recovery. Counters reflect the failure without sensitive log content.
    - **ID-5** — Old employee sessions, passwords and reset links fail after cutover, including during recovery.
    - **ID-6** — A dual-role user's customer session still cannot perform an employee write.

## Out of Scope

- Replacing the company identity provider.
- Creating employee accounts or changing application roles.
- Changing customer authentication or recovery policy.

## Further Notes

The shared identity adapter currently lives in `shared/identity`. The identity team registers each callback and provides verified account mappings. See `docs/identity/consumers.md` for the provider's status and session generation contract. The implementation agent can choose how to share the access checks and how operators inspect mapping discrepancies without exposing identity data.
