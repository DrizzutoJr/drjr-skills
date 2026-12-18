These are fictional titles and descriptions, not project facts. Use only verified sources and skills in a real issue.

# Increase development log retention to 90 days

## Summary

Keep development application logs for 90 days instead of 30.

## Why

Engineers need logs from the previous release cycle when investigating regressions.

## Context

Development overrides the shared retention default in `environments/dev/logs.yaml`.

## Acceptance Criteria

- [ ] Effective development retention is 90 days.
- [ ] Staging and production retention are unchanged.

## Verification

Render the logging configuration for all three environments before and after the change. Save the diff showing only the development retention period changed, from 30 to 90 days.

## Scope

### Included

The development application log policy.

### Excluded

Shared defaults and audit logs.

## Sources

- `environments/dev/logs.yaml` — confirmed the existing 30-day override.

# Apply standard authentication to inventory and returns

## Summary

Require the same employee authentication for inventory and returns requests that orders already uses.

## Why

Both APIs currently return internal records to callers without an employee identity.

## Context

Use the existing middleware registration in `services/orders/routes.py` as the reference for both services. The load balancer checks `GET /health` without credentials. Keep that route public and preserve the existing response formats for authenticated callers.

## Acceptance Criteria

- [ ] Every business endpoint on both services rejects missing, invalid and expired credentials with HTTP 401.
- [ ] Valid employee requests return the same status and response shape as before.
- [ ] Unauthenticated `GET /health` still returns HTTP 200 on both services.

## Verification

Run `verify-internal-api` against the business routes of both services for each credential case. Compare successful responses with the existing contract fixtures. The skill skips health checks, so also capture the status of an unsigned `GET /health` on each service.

## Scope

### Included

Route registration and regression coverage for inventory and returns.

### Excluded

New roles, changes to the shared middleware and changes to orders.

## Sources

- `services/orders/routes.py` — established the standard middleware pattern.
- `deploy/probes.yaml` — confirmed both services require unsigned health checks.
