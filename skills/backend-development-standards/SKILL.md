---
name: backend-development-standards
description: Apply the user's backend architecture conventions when designing or implementing backend services, APIs, persistence, middleware, and server-side layers.
metadata:
  short-description: Apply backend architecture conventions
---

# Backend Development Standards

Apply this skill together with [development-standards](../development-standards/SKILL.md). Do not add conventions beyond the user's stated rules.

## Architecture

- Design the backend as a horizontally scalable monolith.
- Keep each layer decoupled from the others.
- Place replaceable infrastructure and third-party capabilities behind interfaces or other explicit abstraction boundaries, following the general development standards.

## Refactoring Backend Types

When backend type designs begin to repeat or a second similar data shape appears, refactor the original design by extracting the shared structure and expressing the differences through a shared abstraction or generics.

## Middleware Decisions

When implementation appears to require middleware, provide the user with a recommendation and explain the middleware's purpose. Let the user decide whether to adopt it before making it part of the implementation.
