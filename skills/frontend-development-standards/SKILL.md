---
name: frontend-development-standards
description: Apply the user's frontend architecture and component design conventions when building or changing frontend applications, UI components, business components, or frontend rendering flows.
metadata:
  short-description: Apply frontend architecture conventions
---

# Frontend Development Standards

Apply this skill together with [development-standards](../development-standards/SKILL.md). Do not add conventions beyond the user's stated rules.

## Components

- Keep business components and UI components in separate directories.
- When two components share common behavior or structure but also have differences, establish a parent-child component relationship. The parent owns the shared part; the child owns the specific differences.
- Keep styles tightly coupled to the component code. Do not place component-specific styles far away from the component implementation.
- Prefer CSS in JS for styles that are specific to a component.

## Repeated Async State

Do not manage repeated request state with excessive independent `useState` calls. When an async operation needs result, loading state, error state, and the ability to retry or submit again, extract a reusable Hook or equivalent abstraction.

A generic Hook such as `useCallPromise` may accept an async function and return the result, loading state, and submission method:

```ts
const { loading, result: auth, commit } = useCallPromise(
  liveApis.getAnonymousLiveRoomJoinToken,
);
```

## Provider Composition

When many Context Providers are required, do not write a large deeply nested JSX block. Aggregate the providers as an ordered array and compose them with a reusable provider aggregation method, such as a `reduceRight` implementation that passes the accumulated child to each provider.

## Theme Modes

Frontend design must provide both Light Mode and Dark Mode.

Ask the user whether multilingual support is required; do not decide this requirement without the user's answer.

## Design System

Before designing the full frontend UI:

1. Complete the Design System.
2. Provide exactly two example pages that demonstrate the Design System.
3. Ask the user to evaluate and confirm the two example pages.
4. Proceed to the next design step only after the user confirms the examples.

## Rendering Strategy

- For consumer-facing products such as websites, prefer Next.js App Router.
- Simple data interfaces that are unrelated to the backend may be written directly in Next.js.
- For internal products such as SaaS and ERP software, prefer pure client-side rendering.
