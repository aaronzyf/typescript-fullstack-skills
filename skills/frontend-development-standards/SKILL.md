---
name: frontend-development-standards
description: Conventions for business and UI component structure, co-located styles, async request state, context composition, theming and design system, accessibility, and rendering strategy. Load for any frontend application or UI work.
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

## Error Messages

- Branch on the error code returned by the API, never on the message text. Text changes with the language, and matching it makes the branch break on a translation.
- Resolve the sentence from the UI language pack by the code, such as `error.<CODE>`, passing the parameters the response carried. A missing entry is a defect; a typed key set turns it into a compile error.

## Provider Composition

When many Context Providers are required, do not write a large deeply nested JSX block. Aggregate the providers as an ordered array and compose them with a reusable provider aggregation method, such as a `reduceRight` implementation that passes the accumulated child to each provider.

## Theme Modes

- Every frontend design provides both Light Mode and Dark Mode.
- Retrofitting the second mode after pages are built is the main source of theme defects. Both modes are therefore completed at the Design System stage, before the first page.

## Design System

Before designing the full frontend UI, build the Design System as a real route in the application, not as a static document. It has four pages at minimum:

1. Foundations: one page holding the token set — semantic colors in both modes, type families, sizes, line heights, and weights, the spacing scale, radius, elevation, breakpoints, and motion.
2. Components: each component in every state it can take — default, hover, focus-visible, pressed, disabled, loading, error, and empty where it applies — across its sizes and variants, in both themes.
3. Two example pages: realistic compositions built only from those tokens and components, such as a list with its detail view and a form with settings.

Rules for these pages:

- Define semantic color tokens instead of literal colors: surface, elevated surface, text, muted text, border, primary, destructive, and the states of each.
- Every token carries a value in both Light Mode and Dark Mode. A token that exists in only one mode is an unfinished token.
- Components reference tokens only. A literal color inside a component is a defect, not a style choice.
- Check contrast in both modes against the same floor before building pages.
- The pages import the same tokens and components as production. A palette that exists only in a document is decoration.
- The example pages render from local mock data typed against the real domain types. They do not call the backend, so the system can be reviewed before the API exists and every state stays reproducible.
- A component or token added to the system appears on these pages in the same change, with all of its states. A state that interaction cannot reach gets a control that forces it.
- Every interactive state shows a visible focus ring, and every component shows its disabled, loading, and error appearance, not only its happy path.
- Ask the user to evaluate the pages.
- On the professional path, wait for confirmation before the next design step.
- On the beginner path, show the pages with a one-sentence explanation of the layout and color decisions, then continue unless the user objects. A beginner is not asked to approve something they cannot evaluate.

## Localization

Ask the user whether multilingual support is required; do not decide this requirement without the user's answer.

## Accessibility

- Interactive controls are real elements: `button`, `a`, and `input`, not a `div` with a click handler.
- Every input carries a label, and every icon-only control carries an accessible name.
- The interface is reachable by keyboard in a logical order, with a visible focus state.
- Client-side permission checks only hide controls. The server decides, per the backend standards.

## Rendering Strategy

- For consumer-facing products such as websites, prefer Next.js App Router.
- Simple data interfaces that are unrelated to the backend may be written directly in Next.js.
- For internal products such as SaaS and ERP software, prefer pure client-side rendering.
