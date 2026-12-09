---
name: deployment-standards
description: CI scope, environments, backward-compatible migrations, single-command rollback, generated versioning, observability, and dependency audit. Load for CI, environments, migrations, or a release.
metadata:
  short-description: Apply delivery conventions
---

# Deployment Standards

Apply this skill together with [development-standards](../development-standards/SKILL.md). Do not add conventions beyond the user's stated rules.

## CI Scope

- CI performs exactly one task: run the single verification command from [testing-standards](../testing-standards/SKILL.md) in a clean environment.
- Do not add a CI step that cannot be run locally. A check that exists only in CI is not a check, it is a surprise.
- The lockfile is committed and CI installs from it. Do not resolve dependency versions at deploy time.
- A dependency audit runs in CI. A high-severity advisory is either resolved or recorded with a reason before a release.

```yaml
# .github/workflows/verify.yml
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - run: pnpm install --frozen-lockfile
      - run: pnpm verify
```

## Main Branch

- `main` is always deployable. A branch that cannot merge within two days is split by functional area instead of being carried longer.
- Branch lifetime and multi-agent branch splitting follow the general development standards.

## Environments

- Use three environments: local, preview, and production. Every pull request receives its own preview deployment.
- Preview connects to sandbox credentials for third parties, and production uses the real keys. Configuration is read from the environment and never committed to the repository.
- Keep secrets in the platform's secret store. Do not place a real key in a local file that the repository tracks.

## Database Migrations

- Every migration is backward compatible: the previous application version must keep working against the migrated schema. Apply changes by expanding first and contracting later.
- Do not schedule downtime for a migration. If a migration requires downtime, redesign the migration.

## Rollback

- Every release has a rollback that is a single command.
- Exercise the rollback before the release it protects. An unexercised rollback does not exist.

## Deployment Tags

- Every production deployment is made from a tagged commit. Do not deploy to production from an untagged commit.
- Create an annotated tag on the exact commit being deployed, before the deployment starts, named after the version such as `v1.4.2`. The tag message records the environment and the deployment time.
- Push the tag as part of the release. A tag that exists only on one machine is not an archive.
- Never move, delete, or force-update a tag that has been deployed. A rollback deploys an earlier tag; it does not rewrite one.
- Preview and staging deployments are not tagged. The tag set is exactly the set of versions that reached production.

## Versioning and Release Notes

- Version numbers, changelog entries, and tags are generated from Conventional Commits. Do not write them by hand.
- Release only from `main`, and only from a commit on which verification has passed.

## Observability

- Before the first production release, three things exist: error reporting, one business-level log line for the primary user action, and a health endpoint.
- Do not release without error reporting. Without it, every production failure is first suspected to be a local mistake.

## Related Skills

- Verification command, test boundaries, and regression rules: [testing-standards](../testing-standards/SKILL.md).
- Conventional Commits and agent collaboration: [development-standards](../development-standards/SKILL.md).
