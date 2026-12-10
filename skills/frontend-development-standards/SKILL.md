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

## Page Structure

- One page, one folder: the route, its entry component, its page-specific components, hooks, and types live together. Pages do not share a folder.
- The entry component composes. It orders the sections, wires data and permissions, and passes props down. It does not hold a whole section's markup or a form's logic, and the page's structure should be visible at a glance.
- Split when the entry stops fitting on one screen, around 150 lines, and sooner when a section gains its own state or interaction, when the same block appears twice, or when a section takes more props than a reader can hold.
- Split into the page folder, named for what it shows: `order-summary`, `filter-bar`, never `section-one` or `part-a`.
- A component used by one page stays with that page. When a second page uses it, move it up to the shared component layer.
- Follow the framework's own rules first. Next.js fixes the route as `app/orders/[id]/page.tsx` and keeps page-private components in `_components/`; React Router, Vue, and SvelteKit each have their own layout. Use theirs instead of inventing another.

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

Read [`references/ui-design.md`](references/ui-design.md) before starting interface work. It holds the specification: what the Design System pages contain, how component states are shown, and what the example pages prove. When the direction itself is undecided — which style, palette, or type fits the product — start from [ui-design-standards](../ui-design-standards/SKILL.md) and return here to implement it.

- Both Light Mode and Dark Mode are built at the Design System stage, before the first page. Retrofitting the second mode is the main source of theme defects.
- Tokens are defined in one module and published through exactly one channel: the build tool's theme configuration, CSS custom properties, or the UI framework's own theme. When the framework already owns theming, feed it instead of wrapping it.
- Components reference semantic tokens only. A literal color inside a component is a defect, not a style choice.
- Contrast is checked in both modes against the same floor before pages are built.
- The example pages render from mock data typed against the domain types, not from the backend.
- The pages are the review target: the professional path waits for confirmation, the beginner path continues unless the user objects.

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
