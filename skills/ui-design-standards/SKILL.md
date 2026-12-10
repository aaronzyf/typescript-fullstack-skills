---
name: ui-design-standards
description: Visual direction for interfaces, covering the order in which a direction is fixed, the priority ladder when requirements conflict, the evidence a visual choice has to produce, the review gates that are pass or fail, and the boundary between a candidate direction and a project's own design system. Load before designing or reviewing a page, choosing a palette or type, or explaining why an interface looks generic.
metadata:
  short-description: Set a visual direction
---

# UI Design Standards

Apply this skill with [frontend-development-standards](../frontend-development-standards/SKILL.md). That skill owns tokens, theming, provider composition, and page structure. This skill decides what the interface should feel like before any of that is written.

## Scope

Use it when a page is new, when a page is being redesigned, when a palette, type pairing, or layout direction has to be chosen, when reviewing whether an interface looks generic, or when a design request has no reference and the agent would otherwise invent one.

Skip it when the task is implementing a design that already exists, when the work is backend or infrastructure, when the project already has a design system and the task is only to follow it — there the review gates below still apply, nothing else does.

## Decision Order

Fix a direction in this order, before any component is written. Skipping a step is how a page ends up looking like a template.

1. **Product type and audience**: what the product is, who uses it, and in what posture — working, buying, reading, or playing. The posture decides everything after it.
2. **Density**: how many decisions share a screen, and how much scrolling is acceptable. Marketing pages breathe; internal tools compress.
3. **Style family**: the visual language that fits the product, named once, not mixed. Two families in one product is a defect, not variety.
4. **Palette**: one accent, one neutral ramp, and status colors used only for status.
5. **Typography**: a small number of steps with a clear hierarchy, not one size everywhere.
6. **Motion**: last, and only where it carries meaning. A direction that needs animation to be legible is not settled.

Starting from the palette is the most common failure: it produces a purple gradient hero on every SaaS landing page regardless of the product.

## Priority Ladder

When two wishes conflict, the higher one wins:

1. Accessibility
2. Touch and interaction
3. Performance
4. Style
5. Layout and responsive behavior
6. Typography and color
7. Motion
8. Forms and feedback
9. Navigation patterns
10. Charts and data display

A direction that fails the first three is not a direction. Style preference never outranks a contrast failure, a 44px target, or a layout shift.

## Evidence Rule

Every visual choice answers three questions in one sentence: which product type it serves, which constraint it satisfies, and which default it rejects. "It looks good", "it is modern", and a popular style name are not evidence.

When a recommendation goes to the user, name one rejected alternative and why. A recommendation with no rejected alternative is a guess wearing a label.

## Review Gates

Pass or fail, not taste. The frontend skill carries the interaction rules; these are the visual checks it does not state:

- Text contrast reaches 4.5:1 against its own background in both light and dark mode. Large display text may drop to 3:1, never below.
- Touch targets are at least 44×44 CSS pixels, including icon buttons and list row actions.
- Motion respects `prefers-reduced-motion`, and no animation is the only signal that something changed.
- Interface icons are vector icons, never emoji; no icon carries meaning without a visible or accessible label.
- Density matches the product: no marketing scale inside an application screen, no dashboard compression inside onboarding.
- Light and dark are designed together. A dark mode produced by inverting light values fails on contrast and on hierarchy.

## Candidate and Decision

- [`references/visual-direction.md`](references/visual-direction.md) holds twelve starting directions by product type, plus density, palette, and type defaults. A row is a candidate, never a rule.
- A project's own design system and its tokens outrank any row here. Never adjust a project's tokens to match this table.
- Raw hex never enters a component. Values arrive through the project's token layer, as the frontend skill requires.
- A generated palette, preview, or design document is a draft. It becomes a decision only when the user accepts it, and it never overwrites an existing design system.

## Data

`vendor/` holds an unmodified, pinned snapshot of the ui-ux-pro-max dataset with its BM25 search script. Read [`vendor/SOURCE.md`](vendor/SOURCE.md) for the commit and license. Use it when a concrete answer is cheaper than invention: a palette, a type pairing, a style candidate, a UX guideline, or a chart recommendation.

```bash
python3 vendor/scripts/search.py "<keywords>" --domain <domain>
python3 vendor/scripts/search.py "<keywords>" --design-system
```

- Domains: `style`, `product`, `color`, `typography`, `google-fonts`, `chart`, `ux`, `landing`, `icons`, `gsap`, `react`, `web`; stacks through `--stack <name>`, 23 available.
- Query in English, with one dominant intent and 2–5 terms. The corpus is English; Chinese resolves only through a few product aliases.
- Zero results are retried once with a narrower query. A second miss is reported as no match, never presented as data.
- The dataset is evidence, not a second rulebook. Where a row disagrees with this repository, the repository wins.
- `--design-system` produces a draft. Write drafts under `docs/design/drafts/` and leave them uncommitted; never `--persist` into the repository or overwrite an existing design system.
- `--stack` guidance never overrides the framework's own conventions or the frontend and backend standards.
- Never edit `vendor/`. Refresh it wholesale with `scripts/sync-ui-design-data.sh`.

Attribution: MIT, Copyright (c) 2024 Next Level Builder. The license ships in `vendor/LICENSE`.

## Review Checklist

Before a page is delivered, answer each line with a fact, not an impression:

- The direction names one product type and one style family, and every section belongs to it.
- One primary action per screen, and the eye reaches it first.
- The palette is one accent plus a neutral ramp; status colors appear only on status.
- The type scale has 3–5 steps and a readable body size; data uses tabular numerals.
- Contrast, touch targets, focus, and reduced motion pass in both modes.
- Nothing is copied from a template without a stated reason.

## Related Skills

- [development-standards](../development-standards/SKILL.md) for the base rules.
- [frontend-development-standards](../frontend-development-standards/SKILL.md) for tokens, theming, and page structure.
