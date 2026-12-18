These are fictional titles and descriptions, not project facts. Use only verified sources and skills in a real issue.

# Introduce centralized sign-in for internal applications

## Summary

Employees will use their existing company identity to sign in to the inventory and orders applications.

## Why

Both applications maintain separate accounts. Administrators have to remove access in two places when an employee leaves, and missed accounts remain active.

## Plan

Move sign-in to the company identity provider. Allow the applications to migrate independently while keeping existing users able to work.

## Outcomes

Employees no longer need separate passwords. Administrators can prevent new sign-ins to both applications by disabling one identity.

## Verification

Use `verify-employee-access` to sign in to both applications as a test employee. Disable that identity in the test environment and capture the result of a new sign-in attempt to each application. Both must deny access.

## Scope

### Included

Employee sign-in and migration of existing employee accounts for inventory and orders.

### Excluded

Customer accounts, application roles and replacing the identity provider.

## Dependencies and Decisions

The identity team must register both applications. Keep existing role assignments so the migration doesn't change permissions. Decide how to handle sessions already open at deactivation during specification.

## Sources

- [Access review](https://issues.example.com/browse/OPS-17) — documented accounts missed during offboarding.
- `docs/identity/consumers.md` — identified the supported identity provider and registration owner.

# Replace the archive store without interrupting restores

## Summary

Move historical backups off the retiring archive service while keeping them available for recovery.

## Why

Some backups must remain recoverable beyond the service's shutdown date.

## Plan

Migrate the retained archives and demonstrate recovery from the replacement before retiring the old store.

## Outcomes

Operators can recover every retained backup through their usual restore workflow, even after the original service is unavailable.

## Verification

Reconcile the retained archive inventory against the replacement. In an isolated environment, restore representative backups from each archive format without the old service and compare their checksums with the originals.

## Scope

### Included

Historical production archives and the restore workflow that reads them.

### Excluded

Retention policy changes and development backups.

## Dependencies and Decisions

Operations must keep the old service available until recovery is demonstrated. The team will select the replacement store during specification.

## Sources

- [Retirement notice](https://example.com/archive-retirement) — established the shutdown constraint.
- `operations/retention.md` — identified which archives must outlive the service.
