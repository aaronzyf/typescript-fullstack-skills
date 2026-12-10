---
name: development-standards
description: TypeScript-first conventions for project layout, type safety, documentation, errors, module exports, and agent collaboration. Use as the base skill for any coding task, then add the frontend, backend, testing, or deployment standards by project type and lifecycle stage.
metadata:
  short-description: Apply general development conventions
---

# Development Standards

Apply these rules to all development work. They assume a TypeScript stack on both the frontend and the backend; work in another language follows that language's own conventions, and these rules are not translated into it. When a situation is not covered, apply the reversibility rule in `Decisions` rather than inventing a convention; if the same gap keeps recurring, write the convention into this file and record it in the work log. A reversible decision takes the common default and is stated in one sentence; anything else is asked before proceeding.

## TypeScript and Project Organization

- Use TypeScript whenever JavaScript is not necessary; use JavaScript only when a concrete constraint requires it, such as a tool, runtime, configuration format, or dependency that does not support TypeScript.
- When a second package becomes independently buildable or deployable — an app, a server, a worker, or a CLI — organize the repository as a workspace, with one shared subproject for the data structures and pure utilities used across projects.
- When a workspace contains multiple projects, every script used by any child project also appears in the root-level `scripts` section, and a document at the project root explains the purpose of each script.
- Adding, renaming, or removing a child script updates the root mirror in the same commit, and that change is recorded in the work log. A root script pointing at a subproject that no longer exists is a defect, not a leftover.
- A root name mirrors one child command with the same semantics. An aggregate spanning every project carries a distinct name such as `test:all`, so a plain `test` never means two things.

## Formatting and Linting

- Formatting and naming are not negotiated in prose: Prettier owns formatting, ESLint owns lint rules, and naming follows the language, the framework, and the surrounding code.
- Keep one Prettier configuration at the repository root and apply it to every subproject without per-project overrides.
- Formatting is the first step of the verification command, ahead of lint, typecheck, and tests. Verification runs on the exact bytes that will be committed.
- Pin the formatter version in devDependencies and commit the configuration together with `.editorconfig`. A format that differs from the repository's intent is a configuration defect, not an agent habit.
- A commit hook checks formatting and refuses the commit on a mismatch. It never rewrites files: a rewrite at commit time changes files after the work was already reasoned about and verified.

```json
{
  "lint-staged": {
    "*.{ts,tsx,js,jsx,css,md,json}": "prettier --check"
  }
}
```

- After the formatter rewrites a file, re-read it before the next edit and re-run the full verification. Never build the next change on a version of the file that no longer exists on disk.
- Formatting changes produced by the current work belong to the same commit. Formatting a file nobody touched is a separate `style:` commit, never mixed into a feature change.
- Do not commit with `--no-verify` when the hook fails, and do not disable a rule inline to make a commit pass. Fix the code, or change the rule for the whole repository and record the reason.

## Type Safety and Shared Types

- All data types shared between frontend and backend must stay connected and consistent.
- Derive a field's type from the object that already owns it instead of repeating its primitive type. Reuse the computed type of `Key` rather than declaring `string` again.
- When related data shapes share most fields and differ in a few, extract the shared structure and express the difference with generics. Do not define multiple complete duplicate types.
- Use strict type safety throughout the project, and avoid `any` unless it is truly necessary. If a dependency ships no type definitions and no matching `@types` package exists, read its documentation and write accurate types rather than reaching for `any`.
- When a value is limited to a fixed set, define the set once as a single source of truth and derive the type from it. Do not use a TypeScript `enum`, which carries runtime semantics and cannot be erased.

```ts
const OrderStatus = { Pending: 'pending', Paid: 'paid' } as const;
type OrderStatus = (typeof OrderStatus)[keyof typeof OrderStatus];
```

- Document every function at its declaration: one sentence on what it does and when to use it, plus parameters and return value when the types alone do not make them clear.
- The comment is the source of truth for the API documentation. Never write that documentation by hand or from memory: generate it from the comments with the project's documentation tool, and build it inside the verification command.
- When a change alters a function's behavior, rewrite its comment in the same change and regenerate the documentation. A comment describing the previous behavior is a defect, not a stale note.
- Inside a function body, comment only what the code cannot say: an ordering requirement, the origin of a magic value, or a workaround and the defect it avoids.

## Documentation

- Keep one `README.md` at the repository root describing the project: what it is, how to build it, how to run verification, and how it is released.
- Humans and agents read the same README. Do not maintain a second version for AI consumption: a second copy drifts, and a drifted copy is read by the next agent as an instruction.
- A translation is allowed as `README.<locale>.md` when it mirrors the same sections in the same order, links back to `README.md`, and changes in the same commit as the primary file. A translation is not a second version: it may not add or drop content.
- Keep architecture notes and decision records under `docs/` when they are needed, not as a required scaffold.

## Requirements Before Implementation

- Write a requirements document before starting implementation, and draw a flowchart when the process or interaction flow needs one to be understood.
- When the business logic is unclear, incomplete, or internally inconsistent, do not write business code. Ask focused questions until the logic is coherent enough to implement, then stop: when a wrong guess would cost a small correction rather than a rewrite, proceed and state the assumption.

## External Data

- Validate every value entering from an external or untrusted source with a schema before use, including frontend-to-backend input and data from any other untrusted source.
- After validation succeeds, map the value to an explicitly typed internal structure.

## Errors

- Never swallow an error. A `catch` block either handles it, adds context and rethrows it, or records it and returns an explicit failure. `catch {}` and `catch (error) { console.log(error) }` are defects.
- Every error crossing a boundary carries context: the operation that failed and the identifiers needed to find it. Do not throw bare strings.
- A failed operation must be distinguishable from an empty result. Returning `null`, `[]`, or `undefined` for a failure hides it from the caller.
- Log once, where the error is handled, never at every layer it passes through. Use structured fields — operation, entity identifier, outcome, duration — and never log secrets, tokens, or personal data.
- An error carries a stable code and typed parameters. The producer sends the code; the consumer resolves the text from its own language pack. Nobody branches on a message string.

## Abstraction Boundaries

- Put an abstraction layer in front of generic infrastructure (network requests, caching, persistence) and in front of any third-party capability that may be replaced, such as a CAPTCHA provider. Business code calls the abstraction, never the library: no `axios` in business code.
- Do not use environment-specific APIs such as `localStorage` or `sessionStorage` directly; define an interface for the capability and use a concrete implementation of it.
- Design these abstractions for cross-platform reuse: code shared by Web and React Native belongs in a common project, and platform-specific behavior belongs in platform implementations.

## Module Exports

- Group every module's public exports and expose a single grouped entry point. Callers import that entry point instead of calling isolated functions; order APIs are exposed as `RestApi.Orders.getList`, not as a standalone `getList()`.
- Implement the grouping with a plain object or a module re-export such as `export * as Orders from './orders'`. Do not use a TypeScript `namespace`, which carries runtime semantics and is not ESM.

## Extensible Implementations

For code expected to grow by adding implementations — message types, plugins, event handlers, payment providers — put each implementation in a designated directory behind one shared interface.

- Adding an implementation requires a new file and nothing else. If it also requires editing a central registry, the extension point is designed wrong.
- Build the index from the directory, either with the build tool's own scan such as Vite `import.meta.glob` or Webpack `require.context`, or with a generation script that runs inside the verification command. Never hand-maintain the index.
- The generated index is a build artifact and is never edited by hand. When it is committed, verification regenerates it and fails if the result differs.
- Shared code does not branch on the implementation type: no `switch`, no `if (type === ...)`, no ternary on the type, and no `includes` list of types. The assembler asks each implementation what it declares — a renderer, a context-menu contribution, a toolbar — and composes the result. Behavior specific to a type lives inside the implementation that owns that type.
- The test of the design: adding one implementation touches one new directory and nothing else. If any file outside it had to change, the extension point leaks, and that file is where future conflicts will collect.

## Refactor When Reuse Emerges

Refactor as soon as a second implementation reveals a reusable pattern: when `B` turns out to resemble `A`, revisit `A`, extract the shared part into a parent or shared abstraction, and implement `A` and `B` as separate variants. Apply this to components, backend types, and functions, and never keep duplicated complete types, functions, or components once the shared abstraction is clear.

## Project Kickoff

Ask at most two rounds of questions before starting work, and never a third. The first round is identical for every user; the second exists only on the professional path. Ask only what changes the implementation and cannot be read from the repository, the filesystem, or the conversation.

### Read, do not ask

- Communication language: the language the user is already writing in. Continue in it.
- Commit message language: `git log`.
- Package manager: a lockfile, the `packageManager` field, or what is installed on the machine.
- Remote and push destination: `git remote -v` or `gh repo view`.
- Repository scope: whether the existing repository holds only code or the whole project.

### Classify the user first

Determine the role from the conversation when it is already established, for example from a stack the user named or a codebase they described; otherwise ask. The first round carries two questions for every profile: the role or experience level (programming beginner, frontend, backend, or full-stack developer) and what the user wants to build. Use the role to decide how much to explain and which questions are worth asking; a question far outside the user's role that needs no approval is answered independently with the common default.

### Beginner path

- Ask nothing beyond the first round.
- Choose the most common stack for the task and state the choice in one sentence, together with how it can be replaced later.
- Default to a single agent and a repository holding the entire project.
- Do not ask a beginner to approve decisions they cannot evaluate. Explain the choice and its reversal instead.

### Professional path

- The second round, when the first left these open, asks the technology stack, whether the repository holds only the code or the whole project, and whether one agent or several will work on it. Ask all three in one message, then start work.
- Anything that can wait for the moment it matters is asked then: the push destination immediately before the first push, technology and middleware choices at the first real fork, and multilingual support at the first translated string.

### After the kickoff

- Initialize a local Git repository at the same time as the project.
- Lay the architecture skeleton before the first feature: the pieces that every later feature assumes are already decided and wired.
  - A unified response envelope, so every success and failure returns the same shape.
  - An error catalog with its statuses and typed parameters, plus the boundary that maps business errors to responses and defects to a generic 500.
  - An input-validation entry point, so no controller parses raw query, params, or bodies by hand.
  - A storage abstraction for tokens, preferences, and other persisted state, without direct `localStorage` or `sessionStorage` calls in features.
  - The database naming convention applied to the initial schema, before migrations accumulate.
  - The module or component generators run, and the generated skeleton compiled, so the framework owns its shape.
- One slice of the skeleton does not block another: envelope, errors, and validation can be laid down in parallel once the contract is frozen. Features start only when the pieces they depend on exist and compile.
- The skeleton is an empty shell with no feature logic. Its value is that a later rule violation is caught where it belongs, instead of surfacing as a batch of `fix` commits after features are built.



## New Project Directory Structure

Decide the layout in this order: first what the framework or build tool requires, then these rules.

- When a framework or build tool defines the project root, keep the source where that tool expects it. Do not move it into `code/` to satisfy a convention; a Next.js application, for example, keeps `app/`, `public/`, and its configuration files at its own root.
- A full-stack Next.js project is one framework root. Do not split it into a frontend directory and a backend directory merely because both kinds of code exist; split only when the two parts are built and deployed separately.
- When the frontend and the backend are separate deployables, follow the workspace layout the toolchain expects, such as `apps/web` and `apps/api` at the repository root.
- When no framework or build tool owns the root, place the source under `code/<project-root>/` so that additional code directories can be added later without restructuring the repository root.
- Create the remaining top-level directories from the start: a documentation directory, and an assets or materials directory when the project has such material. Do not scatter source files across the repository root.

## Workspace Layout

- Keep exactly one shared package, `packages/shared`. It holds only data structures and pure utilities: DTOs, interfaces, domain enums, money, dates, identifiers, validation, and formatting.
- Organize it internally as `types/` and `utils/`. Do not split it into several packages: both halves are plain JavaScript with no environment dependency, so separate release cadence and separate dependencies buy nothing.
- The shared package compiles neutral: `lib: ["ES2022"]`, no `DOM`, no `@types/node`, no React Native types. `window`, `process`, and `fs` must fail the build; that failure is the boundary.
- Its runtime dependencies are none, or plain-JS libraries that every environment can load. A database client, an HTTP library, or a UI framework makes it a defect.
- CI builds every application — browser, native, and node — with the shared package in the dependency graph. The target that breaks shows which boundary leaked.
- Shared types are the contract, not the internal model: request and response DTOs, shared domain enums, pure result types. ORM entities, annotated models, and server-only structures stay out, because anything here is visible to every client and couples table changes to client releases.
- Design never crosses projects, and neither does anything visual: the shared package is UI-agnostic. Colors, font families, spacing, and any brand primitive stay in each application's own design tokens. A hex value in `shared` is a defect even when it compiles.
- The default answer to a new sharing request is no. Duplicate the code unless it is a data structure or a pure function.

## Generators

- Before writing anything with a standard shape — a module, a component, a service, a migration, a project, a client generated from a contract — look for the tool that generates it: the framework CLI, a `gen:` script in the repository, or the command in the tool's documentation. Use it instead of assembling the files by hand.
- Run the smallest generator that covers the change. `nest g resource` for a single module also generates DTOs, CRUD endpoints, tests, and an entity that then have to be deleted again.
- Run it non-interactively with explicit flags and the project-local binary (`npx`, `pnpm exec`, a devDependency), never a global install, and put the command in the work log so it can be re-run. A generator that only offers a prompt is not automatable: write by hand and record why.
- Generated output is a starting point, not a deliverable: review it, delete unused stubs, align names with the project, and run the verification command. The generator owns the shape, not the quality.
- Commit before regenerating, and never hand-edit a file that marks itself as generated.
- When no generator exists, write by hand and record one line naming what was checked and why it did not apply.
- When generated output violates a rule every time, fix the generator's configuration or template once instead of patching the output each time.

## Project Documentation and Work Log

- Maintain a work log at `docs/work-log.md`: one entry per working session or milestone, recording what changed and why. Not one per commit; the work log records progress, not the commit history.
- The README and the work log must be current before a push, a pull request, or a merge into the main branch. A commit alone does not require a documentation update.
- Update the README when the shape of the project changes: a new module, a new dependency, a changed command, or a changed interface.

## Git Commits and Collaboration

- A commit carries one intent and can be reverted on its own. If reverting it would also undo an unrelated change, it was two commits.
- Every verification that turns green is a commit point. A red working tree stays in the working directory and does not enter history.
- Use Conventional Commits, in the language found in `git log`; ask only when the repository has no commits.
- Ask the single-agent or multi-agent choice in the kickoff round, defaulting to a single agent when the user has no preference.
- When several agents work in parallel, each owns a functional area on its own branch, and the branches merge into the main branch.

## Decisions

- When presenting options, prioritize those already installed on the user's machine.
- Do not make choices on the user's behalf, except where these standards already assign a default: the inspected package manager, the beginner technology path, a single agent, and a repository holding the entire project.
- Outside those defaults, ask at the moment the choice is needed, once. A decision is reversible when a wrong choice can be corrected in minutes without discarding completed work; reversible decisions take the common default and are stated in one sentence.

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
- Every root script still resolves after a child script was added, renamed, or removed.
- A new implementation changed no file outside its own directory.
- No convention was invented silently; a gap that repeated was written into this file.

## Related Skills

Apply additional skills along two axes: project type and lifecycle stage. A single project may require more than one.

- Frontend work: [frontend-development-standards](../frontend-development-standards/SKILL.md).
- Backend work: [backend-development-standards](../backend-development-standards/SKILL.md).
- Writing, changing, or evaluating tests: [testing-standards](../testing-standards/SKILL.md).
- CI, environments, migrations, rollback, or a release: [deployment-standards](../deployment-standards/SKILL.md).
