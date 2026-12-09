# UI Design

Read this file before starting any interface work. The hard rules stay in `SKILL.md`; this file holds the specification: what the Design System contains, how components are shown, and what the example pages prove.

## Design System

The Design System is a real route inside the application, not a document and not a Figma file. It is where tokens and components are defined, reviewed, and kept honest.

### Foundations

One page holding the token set, split into a sub-page per category once it stops fitting on one screen:

- **Token tiers**: primitive values such as `blue-500` or `space-4`, semantic roles such as `surface`, `text-muted`, `border-strong`, `primary`, and `destructive`, and component-level tokens only when a component needs a variant the semantic layer cannot express. Production code imports the semantic layer; primitives never reach a component.
- **Color**: every semantic role with its Light and Dark values side by side, plus its intended use and its forbidden use.
- **Typography**: font families with their role, the full type scale with size, line height, weight, and letter spacing, and one sample sentence per step.
- **Spacing**: the scale with its step names and where each step applies — inside a component, between components, between sections.
- **Shape and depth**: radius scale, border widths, and elevation levels with their shadow values.
- **Layout**: breakpoints, grid or container widths, and the density the layout assumes.
- **Motion**: durations and easing curves with the intent of each — enter, exit, emphasis.
- **Iconography**: sizes, stroke width, and the rule for labels and decorative icons.

Every entry carries a "use" and a "do not use" line. A palette without usage rules is a paint box, not a system.

### Components

One page holding every component the product uses, each rendered as a state matrix:

- states: default, hover, focus-visible, pressed, disabled, loading, error, and empty where it applies, plus selected or checked for controls that carry state
- sizes and variants as columns
- both themes visible, side by side or through the theme switch

Interaction states are not reachable by hand at scale. Provide a mechanism that forces a state — a `forceState` prop in development builds, or a toolbar that applies the state to the whole page — so focus, hover, and pressed can be inspected without a mouse.

A component is not finished until every state it can enter is shown. The happy path alone is a mock-up.

### Examples

Two example pages, of different density, built only from the tokens and components above:

- one information-dense page, such as a list with a detail view, or a table with filters
- one form-heavy page, such as settings or an editor with validation

They render from local mock data typed against the real domain types. They do not call the backend, so the system can be reviewed before the API exists, and the loading, empty, and error states stay reproducible.

### Governance

- The Design System route reads the same tokens and components as production. A palette that exists only in a document is decoration.
- A new token or component appears on these pages in the same change that introduces it. A component missing from the pages is invisible to review and will drift.
- The route is excluded from the production build or sits behind a development-only flag. It is never a public page.
- The pages are the review target: the professional path waits for confirmation, the beginner path sees them with a one-sentence explanation and continues unless the user objects.
- Further chapters — interaction, motion, content and tone, iconography — are added when they have rules. Do not invent them ahead of need.
