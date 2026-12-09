---
name: development-standards
description: TypeScript-first conventions for project layout, type safety, documentation, errors, module exports, and agent collaboration. Use as the base skill for any coding task, then add the frontend, backend, testing, or deployment standards by project type and lifecycle stage.
metadata:
  short-description: Apply general development conventions
---

# Development Standards

Apply these rules to all development work. When a situation is not covered by these rules, apply the reversibility rule in `Decisions` instead of inventing a new convention. If the same gap appears repeatedly, add the convention to this file and record it in the work log rather than applying it silently. A reversible decision uses the common default and is stated in one sentence; anything else is asked before proceeding.

## TypeScript and Project Organization

- Use TypeScript whenever JavaScript is not necessary.
- Use JavaScript only when a concrete technical constraint requires it, such as a tool, runtime, configuration format, or dependency that does not support TypeScript.
- If the entire project technology stack is centered on TypeScript, use a workspace to organize multiple projects.
- In a TypeScript workspace, create a dedicated subproject for shared type definitions used by both the frontend and backend.
- When a workspace contains multiple projects, every script used by any child project must also be represented in the root-level `scripts` section.
- Add a document at the project root that explains the purpose of each script.

## Formatting and Linting

- Formatting and naming are not negotiated in prose. Prettier owns formatting and ESLint owns lint rules. These standards do not restate what the tools already enforce.
- Naming follows the conventions already used by the language, the framework, and the surrounding code. Do not introduce a separate naming scheme.
- Keep one Prettier configuration at the repository root and apply it to every subproject without per-project overrides.
- Formatting runs automatically before every commit, on the staged files only.

```json
{
  "lint-staged": {
    "*.{ts,tsx,js,jsx,css,md,json}": "prettier --write"
  }
}
```

- ESLint runs inside the single verification command rather than as a separate manual step.
- Do not commit with `--no-verify` when the hook fails, and do not disable a rule inline to make a commit pass. Fix the code, or change the rule for the whole repository and record the reason.

## Type Safety and Shared Types

- All data types shared between frontend and backend must remain connected and consistent.
- When a field type already exists on an object, derive that field's type through type computation instead of repeating its primitive type elsewhere. For example, reuse the computed type of `Key` rather than declaring `string` again.
- When related data shapes share most fields but differ in a few fields, extract the shared structure and use generics for the differences. Do not define multiple complete duplicate types.
- When a value is limited to a fixed set of possible values, define the set once as a single source of truth and derive the type from it. Use an `as const` object with a derived union type. Do not use a TypeScript `enum`, which carries runtime semantics and cannot be erased.

```ts
const OrderStatus = { Pending: 'pending', Paid: 'paid' } as const;
type OrderStatus = (typeof OrderStatus)[keyof typeof OrderStatus];
```

- Use strict type safety throughout the project.
- Avoid `any` unless it is truly necessary.
- If a dependency does not export type definitions and no matching `@types` package exists, do not use `any` as a shortcut. Read the dependency's documentation and write accurate type definitions based on its actual API and data structures.
- Document every function at its declaration: one sentence on what it does and when to use it, plus parameters and return value when the types alone do not make them clear. The comment is the source of truth for the generated API documentation. Never write API documentation by hand or from memory; generate it from these comments with the project's documentation tool, and build that documentation in CI.
- When a change alters a function's behavior, rewrite its comment in the same change and regenerate the documentation. A comment that describes the previous behavior is a defect, not a stale note.
- Inside a function body, comment only what the code cannot say: an ordering requirement, the origin of a magic value, or a workaround and the defect it avoids.

## Documentation

- Keep one `README.md` at the repository root as the description of the project: what it is, how to build it, how to run verification, and how it is released.
- Humans and agents read the same README. Do not maintain a second version structured for AI consumption. A second copy drifts, and a drifted copy is read by the next agent as an instruction.
- Keep an architecture note and decision records under `docs/` when they are needed. Do not create them as a required scaffold.
- API documentation is generated from function comments. Do not keep a hand-written API reference, and do not let an agent write one from memory.

## Requirements Before Implementation

- Write a requirements document before starting implementation.
- Draw a flowchart when the business process or interaction flow requires one for clear understanding.

## External Data

- Validate every value entering the system from an external or untrusted source with a schema first.
- After schema validation succeeds, map the value to an explicitly typed internal data structure.
- External data includes frontend-to-backend input and data from any other untrusted source.

## Errors

- Never swallow an error. A `catch` block either handles it, adds context and rethrows it, or records it and returns an explicit failure. `catch {}` and `catch (error) { console.log(error) }` are defects.
- Every error crossing a boundary carries context: the operation that failed and the identifiers needed to find it. Do not throw bare strings.
- Define one error taxonomy per project and map it to one response shape at the API edge. Do not leak stack traces, queries, or upstream messages to a client.
- A failed operation must be distinguishable from an empty result. Returning `null`, `[]`, or `undefined` for a failure hides it from the caller.
- Log once, where the error is handled, not at every layer it passes through. Duplicate logging hides the origin.
- Logs use structured fields rather than interpolated sentences: operation, entity identifier, outcome, duration. Never log secrets, tokens, or personal data.

## Abstraction Boundaries

- Put an abstraction layer in front of generic infrastructure capabilities such as network requests, caching, and data persistence.
- Put an abstraction layer in front of third-party capabilities that may be replaced later, such as a third-party CAPTCHA provider like Geetest.
- Business code must not directly depend on the concrete library implementing such a capability. For example, do not call `axios` directly from business code.
- Do not directly use environment-specific APIs such as `localStorage` or `sessionStorage`. Define an interface for the capability and use a concrete implementation of that interface.
- Consider cross-platform reuse when designing these abstractions. Code shared by Web and React Native should be placed in a common project, while platform-specific behavior belongs in platform implementations.

## Module Exports

- Group every module's public exports strictly.
- Callers must use the grouped public entry point instead of importing and calling isolated functions directly.
- For example, order APIs should be exposed as `RestApi.Orders.getList`, not as a standalone `getList()` export.
- The grouping is implemented with a plain object or a module re-export such as `export * as Orders from './orders'`. Do not use a TypeScript `namespace`, which carries runtime semantics and is not ESM.

## Generated Indexes for Extensible Code

For code that is expected to change or be extended, use the relevant Vite or Webpack capabilities to scan a designated directory and generate the index code automatically. Do not maintain a hardcoded registry for extensible implementations.

For example, in a chat application's message list, place each message type implementation in the designated directory and let Vite or Webpack scan that directory and generate an index file for other modules to import.

## Refactor When Reuse Emerges

Refactor promptly when a second implementation reveals a reusable pattern. For example, if component `B` is similar to component `A` after `A` was initially used in only one place, revisit `A`, extract the shared part into a parent or shared abstraction, and implement `A` and `B` as separate variants or children.

Apply the same approach to frontend components, backend type design, and function design. Do not keep duplicated complete types, functions, or components when a shared abstraction has become clear.

## Project Kickoff

Ask at most two rounds of questions before starting work. The first round is identical for every user and asks only what changes the implementation and cannot be read from the repository, the filesystem, or the conversation. The second round exists only on the professional path. Never open a third round.

### Read, do not ask

Determine these by inspection, for both user profiles below:

- Communication language: the language the user is already writing in. Continue in it.
- Commit message language: `git log`.
- Package manager: a lockfile, the `packageManager` field, or what is installed on the machine.
- Remote and push destination: `git remote -v` or `gh repo view`.
- Repository scope: whether the existing repository holds only code or the whole project.

Ask only when no signal exists, such as an empty repository on a machine with several package managers installed.

### Classify the user first

Determine the role from the conversation when it is already established, for example from a stack the user named or a codebase they described. Otherwise ask.

The first round carries two questions for every profile: the user's role or experience level (a programming beginner, a frontend developer, a backend developer, or a full-stack developer), and what the user wants to build.

Use the role to decide how much to explain and which questions are worth asking. A question far outside the user's role that does not require the user's approval is answered independently with the common default.

### Beginner path

- Ask nothing beyond the first round.
- Choose the most common stack for the task, and state the choice in one sentence together with how it can be replaced later.
- Default to a single agent and a repository that holds the entire project.
- Do not ask a beginner to approve decisions they cannot evaluate. Explain the choice and its reversal instead.

### Professional path

- The second round, when the first round left these open, asks the preferred technology stack, whether the repository holds only the code or the whole project, and whether one agent or several will work on it.
- Ask these three in one message, then start work.
- A question that can wait for the moment it matters is asked at that moment. The push destination is asked immediately before the first push.

### Deferred questions

Technology selection, middleware, multilingual support, and the push destination are decided when they are needed, not at kickoff.

## New Project Directory Structure

Decide the layout in this order: first what the framework or build tool requires, then these rules.

- When a framework or build tool defines the project root, keep the source where that tool expects it. Do not move it into `code/` to satisfy a convention. A Next.js application, for example, keeps `app/`, `public/`, and its configuration files at its own root.
- A full-stack Next.js project is one framework root. Do not split it into a frontend directory and a backend directory merely because both kinds of code exist. Split only when the two parts are built and deployed separately.
- When the frontend and the backend are separate deployables, follow the workspace layout the toolchain expects, such as `apps/web` and `apps/api` at the repository root.
- When no framework or build tool owns the root, place the source under `code/<project-root>/` so that additional code directories can be added later without restructuring the repository root.
- Create the remaining top-level directories together from the start: a documentation directory, and an assets or materials directory when the project has such material. Do not scatter source files across the repository root.

## Project Initialization

- When creating a new project, initialize a local Git repository at the same time.
- Ask whether the repository should contain only the code directory or the entire project directory, as part of the single kickoff round.
- Ask for the push destination immediately before the first push, not at kickoff.

## Project Documentation and Work Log

- Maintain a work log at `docs/work-log.md` throughout the project. Write one entry per working session or milestone: what changed and why.
- Do not write a work-log entry per commit. The work log records progress, not the commit history.
- The README and the work log must be current before a push, a pull request, or a merge into the main branch. A commit alone does not require a documentation update.
- Update the README when the shape of the project changes: a new module, a new dependency, a changed command, or a changed interface.

## Git Commits and Collaboration

- Commit changes promptly during development rather than accumulating unrelated work in one large commit.
- Use the Conventional Commits specification for commit messages.
- Use the commit message language found in `git log`. Ask only when the repository has no commits.
- Ask whether the project should be developed by a single agent or multiple agents as part of the single kickoff round. Default to a single agent when the user has no preference.
- If multiple agents are used, create branches by functional area. Each agent develops its assigned functional area on its branch, then the completed branches are merged into the main branch.

## Business Logic Clarification

When the business logic is unclear, incomplete, or internally inconsistent, do not rush into writing business code. Ask focused questions until the logic is coherent enough to implement, then stop: when a wrong guess would cost a small correction rather than a rewrite, proceed and state the assumption.

## Decisions

- When presenting options to the user, prioritize options that are already installed on the user's machine.
- Do not make choices on the user's behalf, except where these standards already assign a default: the inspected package manager, the beginner technology path, a single agent, and a repository holding the entire project.
- For technology selection, middleware selection, or an implementation alternative outside those defaults, ask the user at the point the choice is needed. Ask once, and continue on the answer.
- A decision is reversible when a wrong choice can be corrected in minutes without discarding completed work. Reversible decisions use the common default and are stated in one sentence.

## Task Self-Check

Before reporting a task as done, confirm:

- The verification command passes, and no test or assertion was weakened to make it pass.
- New behavior has a test that was observed to fail before the change.
- Every value entering from an external source is validated by a schema before use.
- No error is swallowed, and a failed operation is distinguishable from an empty result.
- New endpoints check permission on the server, and identity comes from the session.
- Public identifiers are unguessable, and no internal identifier is echoed outward.
- Every function whose behavior changed has an updated comment, and the documentation was regenerated.
- The README and the work log are current if the task will be pushed or merged.
- No convention was invented silently; a gap that repeated was written into this file.

## Related Skills

Apply additional skills along two axes: project type and lifecycle stage. A single project may require more than one.

- Frontend work: [frontend-development-standards](../frontend-development-standards/SKILL.md).
- Backend work: [backend-development-standards](../backend-development-standards/SKILL.md).
- Writing, changing, or evaluating tests: [testing-standards](../testing-standards/SKILL.md).
- CI, environments, migrations, rollback, or a release: [deployment-standards](../deployment-standards/SKILL.md).
