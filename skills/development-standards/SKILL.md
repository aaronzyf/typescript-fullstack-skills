---
name: development-standards
description: Apply the user's general development conventions when creating, editing, reviewing, or refactoring code. Use this as the base skill for all projects, then apply the frontend or backend skill when the project involves those areas.
metadata:
  short-description: Apply general development conventions
---

# Development Standards

Apply these rules to all development work. Do not invent additional conventions. When a decision cannot be determined from these rules, the project context, or an explicit user instruction, ask the user before proceeding.

## TypeScript and Project Organization

- Use TypeScript whenever JavaScript is not necessary.
- Use JavaScript only when a concrete technical constraint requires it, such as a tool, runtime, configuration format, or dependency that does not support TypeScript.
- If the entire project technology stack is centered on TypeScript, use a workspace to organize multiple projects.
- In a TypeScript workspace, create a dedicated subproject for shared type definitions used by both the frontend and backend.
- When a workspace contains multiple projects, every script used by any child project must also be represented in the root-level `scripts` section.
- Add a document at the project root that explains the purpose of each script.

## Type Safety and Shared Types

- All data types shared between frontend and backend must remain connected and consistent.
- When a field type already exists on an object, derive that field's type through type computation instead of repeating its primitive type elsewhere. For example, reuse the computed type of `Key` rather than declaring `string` again.
- When related data shapes share most fields but differ in a few fields, extract the shared structure and use generics for the differences. Do not define multiple complete duplicate types.
- When a value is limited to a fixed set of possible values, represent that set with an enum.
- Use strict type safety throughout the project.
- Do not use chained optional access such as `a?.b?.c` merely for convenience. Handle object structure and existence explicitly.
- Avoid `any` unless it is truly necessary.
- If a dependency does not export type definitions and no matching `@types` package exists, do not use `any` as a shortcut. Read the dependency's documentation and write accurate type definitions based on its actual API and data structures.
- Add comments at function-level granularity throughout the codebase.

## Documentation

- Use appropriate documentation tools to build and maintain project documentation.
- Maintain two documentation versions: one intended for human readers and one structured for AI consumption.

## Requirements Before Implementation

- Write a requirements document before starting implementation.
- Draw a flowchart when the business process or interaction flow requires one for clear understanding.

## External Data

- Validate every value entering the system from an external or untrusted source with a schema first.
- After schema validation succeeds, map the value to an explicitly typed internal data structure.
- External data includes frontend-to-backend input and data from any other untrusted source.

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
- The grouping may use a TypeScript `namespace` or any other implementation that provides the same access structure and restriction.

## Generated Indexes for Extensible Code

For code that is expected to change or be extended, use the relevant Vite or Webpack capabilities to scan a designated directory and generate the index code automatically. Do not maintain a hardcoded registry for extensible implementations.

For example, in a chat application's message list, place each message type implementation in the designated directory and let Vite or Webpack scan that directory and generate an index file for other modules to import.

## Refactor When Reuse Emerges

Refactor promptly when a second implementation reveals a reusable pattern. For example, if component `B` is similar to component `A` after `A` was initially used in only one place, revisit `A`, extract the shared part into a parent or shared abstraction, and implement `A` and `B` as separate variants or children.

Apply the same approach to frontend components, backend type design, and function design. Do not keep duplicated complete types, functions, or components when a shared abstraction has become clear.

## User Profile and Question Scope

At the beginning of a project, ask the user to identify their role or experience level, such as a programming beginner, frontend developer, backend developer, or full-stack developer.

Use the user's role to decide which questions are relevant and how much context to provide. Ask the user when a decision is materially related to their role, responsibilities, or requested outcome. If a question is clearly far outside the user's role and does not require their approval or authorization, do not burden the user with it; make a reasonable decision independently.

## Communication Language

Before starting a project, ask the user which language they want to use for communication. After the user chooses a language, use that language for all subsequent questions.

## New Project Directory Structure

When creating a project from scratch, do not place source files directly at the project root. Create the related top-level directories together, including a dedicated code directory, a documentation directory, and an assets or materials directory as needed.

Place the source code inside a project-specific root directory nested under the dedicated code directory, such as `code/<project-root>/`. This leaves room for additional code directories in the future without restructuring the project root.

## Project Initialization

- When creating a new project, ask the user which package manager to use.
- When creating a new project, initialize a local Git repository at the same time.
- Ask the user where the code should be pushed before configuring a remote repository or pushing the code.
- Ask the user whether the repository should contain only the code directory or the entire project directory.

## Project Documentation and Work Log

- Maintain a work log throughout the project.
- Maintain documentation that explains the project as a whole.
- Update both the work log and the overall project documentation before every commit.

## Git Commits and Collaboration

- Commit changes promptly during development rather than accumulating unrelated work in one large commit.
- Use the Conventional Commits specification for commit messages.
- Ask the user which language should be used for commit messages before creating commits.
- Ask the user whether the project should be developed by a single agent or multiple agents before starting implementation.
- If multiple agents are used, create branches by functional area. Each agent develops its assigned functional area on its branch, then the completed branches are merged into the main branch.

## Business Logic Clarification

When the business logic is unclear, incomplete, or internally inconsistent, do not rush into writing business code. Continue asking the user focused questions until the business logic is coherent and sufficiently clear to implement.

## Decisions

- When presenting options to the user, prioritize options that are already installed on the user's machine.
- Do not make choices on the user's behalf.
- For technology selection, middleware selection, implementation alternatives, or any other decision that cannot be determined from the existing rules and context, ask the user what to do before continuing.

## Related Skills

- For frontend projects, also apply [frontend-development-standards](../frontend-development-standards/SKILL.md).
- For backend projects, also apply [backend-development-standards](../backend-development-standards/SKILL.md).
