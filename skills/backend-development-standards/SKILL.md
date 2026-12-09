---
name: backend-development-standards
description: Conventions for a horizontally scalable monolith, decoupled layers, server-side authorization, unguessable public identifiers, and middleware review. Load for any backend service, API, or persistence work.
metadata:
  short-description: Apply backend architecture conventions
---

# Backend Development Standards

Apply this skill together with [development-standards](../development-standards/SKILL.md). Do not add conventions beyond the user's stated rules.

## Architecture

- Design the backend as a horizontally scalable monolith.
- Keep each layer decoupled from the others.
- Place replaceable infrastructure and third-party capabilities behind interfaces or other explicit abstraction boundaries, following the general development standards.

## Authorization

- Every endpoint checks permission on the server, whatever the client already checked. Hiding a control in the interface is not a permission check.
- Read the identity from the authenticated session. An identifier supplied in a request body or query string is data, not identity.
- Authorize on the resource, not only on the route: verify that the current principal may act on this specific record, not merely that the principal may call this endpoint.
- Deny by default. A new endpoint starts closed, and each permission is granted explicitly.
- Scope data queries by the principal at the data layer, so a forgotten check cannot return another principal's rows.
- Record authorization denials as security events carrying the principal and the resource, not as generic errors.

## Exposed Identifiers

- Never expose a guessable identifier in an API, a URL, a filename, or an export: no auto-increment keys, no timestamps, no sequential numbering.
- Keep the sequential primary key internal for indexing and joins, and expose a separate public identifier that is unique, indexed, and unguessable. Use UUIDv7 or an equivalent with at least 64 bits of randomness.
- An identifier a human reads, such as an order or invoice number, carries a readable prefix, a date segment, and at least thirteen base32 characters of randomness from a cryptographic source. Do not use `Math.random()`.
- Do not echo internal identifiers in error messages, in responses to clients, in pagination cursors, or in uploaded file names.
- An unguessable identifier reduces enumeration. It never replaces the permission check: authorization is decided by the principal's relationship to the record.

## Refactoring Backend Types

When backend type designs begin to repeat or a second similar data shape appears, refactor the original design by extracting the shared structure and expressing the differences through a shared abstraction or generics.

## Middleware Decisions

When implementation appears to require middleware, provide the user with a recommendation and explain the middleware's purpose. Let the user decide whether to adopt it before making it part of the implementation.
