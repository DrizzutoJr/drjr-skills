This fictional spec continues the [centralized sign-in Epic](../plan-epic/examples.md#introduce-centralized-sign-in-for-internal-applications). The paths, provider contract, existing tests and verification skill are illustrative.

# HOM-123: Introduce centralized sign-in for internal applications

[Epic HOM-123](https://example.atlassian.net/browse/HOM-123)

**Last issued:** US=7, ID=6, TD=3, V=4

## Research Baseline

- `example/internal-apps` — `734ab819eda4b641de84f7464a13bd0c1184fa34` (main)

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

## Feasibility and Constraints

**Implementation readiness: Conditionally ready.** Fixture-based work can start. Both apps need registered callbacks and verified mappings before live staging checks and again before their respective cutovers.

- **Confirmed capabilities and constraints:** The [provider contract](https://example.com/identity/consumers) exposes active status and session generation to each app's service identity. The [environment policy](https://example.com/platform/employee-access) permits both workloads to reach the provider in staging and production, but CI has no provider access. The existing protected-request fixtures can simulate generation changes; `verify-employee-access` currently checks only new sign-ins. Neither proves that deployed callbacks work.
- **Assumptions:** The staging test identities are expected to cover every needed role. Before live checks, compare the available grants with the scenarios below. Request missing fixtures from Identity; don't substitute a privileged account for a denial case.
- **External dependencies:** A search of open HOM work for sign-in, sessions and the shared adapter found [HOM-128](https://example.atlassian.net/browse/HOM-128) in progress. Identity owns callback registration and account mappings in the identity configuration repository. Check their confirmation for each app and environment, then verify callback acceptance and mapping completeness there. A merged configuration PR alone doesn't prove deployment.
- **Unresolved blockers:** None known beyond the stated prerequisites.

## User Stories

1. **US-1:** As an engineer, I want `verify-employee-access` to detect stale sessions so I can catch an offboarding failure before rollout.
   - **Required outcome:** The verifier distinguishes an accepted stale session from one correctly denied.
   - **Depends on:** None
2. **US-2:** As an employee, I want to sign in with my company identity so I can keep doing my usual work without managing a separate password for each app.
   - **Required outcome:** Company sign-in returns employees to the requested page with existing permissions.
   - **Depends on:** ID-2
3. **US-3:** As an administrator, I want disabling one identity to stop both new and existing access so offboarding works even if a session is idle.
   - **Required outcome:** Disabling an identity blocks new sign-ins and further use of open sessions in both apps.
   - **Depends on:** US-1, ID-3
4. **US-4:** As a customer, I want sign-in, password recovery and open sessions to keep working so I can use my account throughout employee migration.
   - **Required outcome:** Customer sign-in, recovery and open sessions survive cutover and employee maintenance.
   - **Depends on:** ID-6
5. **US-5:** As an operator, I want to migrate and pause each application independently so a configuration error in one does not interrupt the other.
   - **Required outcome:** Only the app with invalid mappings pauses rollout. The other can proceed.
   - **Depends on:** ID-5
6. **US-6:** As a re-enabled employee, I want to sign in again so I can resume work without reopening any old sessions.
   - **Required outcome:** After reactivation, old sessions remain invalid; fresh sign-in restores permitted access.
   - **Depends on:** US-1, ID-3
7. **US-7:** As an employee, I want to know when access checks are temporarily unavailable so I can retry without duplicating a write.
   - **Required outcome:** A status outage returns a temporary error without writing. A successful retry writes once.
   - **Depends on:** ID-4

Account linking in US-2 can proceed in parallel with US-1. Rehearse US-5 once ID-5 is in place.

## Implementation Decisions

1. **ID-1:** Extend the existing verifier before changing session enforcement. It already covers new sign-ins, but they can fail correctly while an old session still works.
   - **Required outcome:** A failing and passing baseline precedes session enforcement.
   - **Depends on:** US-1
2. **ID-2:** Use the shared identity adapter to validate responses for the requesting app. Match issuer and subject to exactly one active local account. Deny unmatched identities without provisioning or matching by email; addresses can be reassigned. Keep role checks local.
   - **Required outcome:** Only a valid app-specific identity linked to one active account can use its local permissions. No automatic provisioning.
   - **Depends on:** None
3. **ID-3:** Bind a session to the generation at authentication. At session creation and on every protected request, require an active identity, a matching current generation and an eligible local account. Never refresh a stale generation in place. The extra lookup prevents an old session from regaining access after reactivation.
   - **Required outcome:** Each session and operation requires current active status, the original generation and an eligible local account.
   - **Depends on:** ID-1, ID-2
4. **ID-4:** If status is unavailable, allow retry after recovery but grant no session or protected operation. Without current status, the app cannot rule out deactivation. Count denials and failures by app and reason so operators can diagnose outages without logging tokens or provider payloads.
   - **Required outcome:** An outage grants nothing. App and reason counters distinguish failures and denials without recording secrets.
   - **Depends on:** None
5. **ID-5:** Block an app's cutover on missing or duplicate mappings for its active local employees. Require staging proof of all employee and customer outcomes before cutover. At cutover retire employee sessions, local passwords and reset links together. On failure restore a working provider-enabled release or use employee maintenance mode. Restoring local passwords would let disabled employees bypass the provider.
   - **Required outcome:** Bad mappings gate cutover; legacy employee credentials and sessions cannot work after migration or during recovery.
   - **Depends on:** None
6. **ID-6:** Keep customer authentication separate. A customer session must never authorize an employee operation because a dual-role user can retain customer access after losing employee privileges.
   - **Required outcome:** Customer credentials never grant employee access.
   - **Depends on:** None

## Testing Decisions

1. **TD-1: Sign-in and permissions.** Extend the existing Inventory and Orders sign-in integration tests. Reuse their test provider and local role fixtures to exercise the shared identity adapter through each app's sign-in flow. Check the destination page and allowed operations, not which helper ran. Include a reassigned email, a response for the wrong app and an Orders-only employee.
   - **Required outcome:** Integration tests detect wrong destinations, incorrect role access and invalid identity acceptance.
   - **Depends on:** None
2. **TD-2: Session enforcement.** A sign-in test can't detect an old session that still authorizes a write. Use the existing protected-request tests to keep a session open across deactivation, reactivation and provider timeouts. Control provider status and generation with fixtures. Assert the response and resulting application state so a denial after a write fails the test.
   - **Required outcome:** Protected-request tests detect stale access or a write before denial, including during outages.
   - **Depends on:** None
3. **TD-3: Cutover.** Integration fixtures cannot establish that a deployed app retires old passwords and sessions. Rehearse each migration order in staging, keeping a customer session open through cutover and employee maintenance to detect changes to shared routes.
   - **Required outcome:** Staging rehearsals exercise both migration orders and detect surviving employee credentials or customer disruption.
   - **Depends on:** ID-5, ID-6

## Verification

- **V-1: Verifier baseline — manual process.** Before implementing session enforcement, run the updated verifier against known stale-session and correctly rejecting fixtures. Retain both results and the change history.
  - **User Stories**
    - **US-1** — The verifier flags the stale session that still works and passes the rejecting fixture.
  - **Implementation Decisions**
    - **ID-1** — The verifier change and baseline run precede session enforcement for US-3 and US-6.
- **V-2: `verify-employee-access` — Update.** After confirming staging grants, callbacks and mappings, use the staging test identities. In both apps capture redacted sign-in and protected-write results before and after disabling an employee. Repeat with no requests between disable and re-enable.
  - **User Stories**
    - **US-2** — The active employee reaches the requested page using company sign-in.
    - **US-3** — While disabled, new sign-ins and existing sessions fail without a write.
    - **US-6** — After reactivation the idle session still fails, but fresh sign-in restores the employee’s permitted operations.
  - **Implementation Decisions**
    - **ID-3** — A provider trace shows a fresh check on consecutive requests. Check that session creation and subsequent requests reject inactive identities, generation mismatches and ineligible accounts. The pre-deactivation session fails even when the current status is active.
  - **Testing Decisions**
    - **TD-2** — Inspect and run the protected-request cases. Retain results showing assertions on both response and persisted state across disable, re-enable and timeout.
- **V-3: Account and role comparison — manual process.** Compare account IDs, role assignments, account counts and allowed operations before and after migration. Capture denial results for invalid identities.
  - **User Stories**
    - **US-2** — Existing permissions are unchanged. Orders-only employees cannot access Inventory.
  - **Implementation Decisions**
    - **ID-2** — Inspect the adapter's issuer and subject lookup. A reused email, wrong-app response or missing, duplicate or inactive mapping grants no access and creates no account.
  - **Testing Decisions**
    - **TD-1** — Run both sign-in integration suites. Save results and inspect assertions for destinations, invalid identities and local permissions.
- **V-4: Outage and rollout rehearsal — manual process.** Record each app's cutover state, customer checks, provider failure counters and redacted logs. Simulate missing and duplicate mappings, a status timeout and employee maintenance.
  - **User Stories**
    - **US-4** — Customer sign-in, password recovery and an existing customer operation still work before, during and after each transition.
    - **US-5** — Only the incorrectly mapped app stops rollout. An Orders-only employee without an Inventory account does not block Inventory.
    - **US-7** — A provider timeout returns a temporary error without a write. Retrying after recovery applies the change exactly once.
  - **Implementation Decisions**
    - **ID-4** — A timeout issues no session and commits no write. The retry succeeds after recovery. Check separate failure and denial counts by app and reason. Inspect logs for leaked tokens or payloads.
    - **ID-5** — Inspect the cutover gate for required staging evidence. Old employee sessions, passwords and reset links fail after cutover, including during recovery.
    - **ID-6** — A dual-role user's customer session still cannot perform an employee write.
  - **Testing Decisions**
    - **TD-3** — Retain a staging record for both migration orders with customer continuity and retired employee credential checks during cutover and recovery.

## Out of Scope

- Replacing the company identity provider.
- Creating employee accounts or changing application roles.
- Changing customer authentication or recovery policy.

## Further Notes

The existing adapter in `shared/identity` illustrates how both apps validate the issuer. The implementation agent can choose how to share the access checks and how operators inspect mapping discrepancies without exposing identity data.
