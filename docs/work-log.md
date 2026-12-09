## Open Items

- Mark each rule as a hard constraint or a personal preference. Rules with an objective cost — no swallowed errors, red-first tests, backward-compatible migrations, unguessable identifiers — stay hard; stylistic choices such as CSS in JS, the root script mirror, or `useCallPromise` are preferences a project may override.
- Attach the origin of each rule: the incident or project that produced it. A rule with no recorded cost is a candidate for removal.
- Run the standards on two or three real projects before the next version tag. The first real violations are the ones worth encoding.

# Work Log

## 2026-12-09

- Removed the two-version documentation rule. One `README.md` serves humans and agents; a second version drifts and a drifted copy is read as an instruction. Architecture notes and decision records live under `docs/` only when needed.
- Moved the documentation gate from every commit to push, pull request, and merge. The work log records one entry per session or milestone rather than one per commit.

- Reworked the new-project directory rule: the framework or build tool decides the layout first, and `code/<project-root>/` applies only when no framework owns the root. A full-stack Next.js project stays a single framework root, and frontend/backend separate deployables use the toolchain's workspace layout.

- Consolidated the kickoff questions into a single `Project Kickoff` section with two profiles: a beginner path that asks only what to build and states the stack with its replacement, and a professional path that asks four questions in one round.
- Replaced the separate user-profile and communication-language questions with inspection: communication language, commit language, package manager, remote, and repository scope are read from the repository, the filesystem, and the conversation.
- Deferred technology selection, middleware, multilingual support, and the push destination to the moment they are needed.
- Added a stopping rule to business-logic clarification: stop once the remaining unknowns are reversible.
- Narrowed `Do not make choices on the user's behalf` to a stated carve-out and defined reversibility as the boundary.

- Added the `testing-standards` skill: red-first test acceptance, boundary coverage, mocking at the abstraction layer, reproduce-before-fix, acceptance criteria mapped to tests, coverage as a diagnostic, agent restrictions, and one verification entry command.
- Added the `deployment-standards` skill: CI limited to the verification command, always-deployable `main`, local/preview/production environments, backward-compatible migrations, a single-command rollback exercised before release, generated versioning, and the observability minimum.
- Split the standards along a second axis: project type (frontend, backend) and lifecycle stage (testing, delivery); updated the general skill's Related Skills section and the bilingual README accordingly.
- Added the requirement to provide exactly two Design System example pages and wait for user confirmation before continuing UI design.
- Added the new-project directory structure requirement for code, documentation, and assets.
- Updated the bilingual README and synchronized the installed development standards skill.
- Added the requirement to ask whether the repository should contain only the code directory or the entire project directory.
- Added the requirement to identify the user at project start and scope questions according to the user's role.
- Finalized the frontend Design System rule to require exactly two example pages and explicit user confirmation before continuing.
- Made the kickoff two rounds by design: a universal first round carrying the role and the goal, and a professional-only second round carrying the stack, repository scope, and agent count. The cap is stated so the role branch and the question budget stop contradicting each other.
- Turned the theme requirement into a Design System constraint: semantic color tokens carry both mode values, components reference tokens only, contrast is checked in both modes, and the two example pages demonstrate both. Dark mode is no longer a later retrofit.
- Moved the multilingual question out of Theme Modes into its own Localization section.
- Made the Design System confirmation profile-aware: confirmation blocks the professional path, while the beginner path shows the pages with a one-sentence explanation and continues unless the user objects.
- Added a formatting and linting section: Prettier owns formatting, ESLint owns lint rules, naming follows the surrounding code, one root configuration with no per-project overrides, staged files formatted by a pre-commit hook, and no `--no-verify` or inline rule disabling to force a commit through.
- Replaced the absolute `Do not invent additional conventions` rule with a governance rule: uncovered situations use the reversibility rule, and a gap that repeats is written into this file and recorded in the work log instead of being applied silently.
- Replaced the `enum` rule with an `as const` object and a derived union type, keeping the fixed-value-set intent while using erasable syntax.
- Replaced the `namespace` option for grouped exports with a plain object or `export * as`, keeping the grouped entry point while staying ESM.
- Removed the ban on optional chaining; it stays available for genuinely optional properties.
- Reworked the function-comment rule: every function carries a comment, and API documentation is generated from those comments in CI rather than written by hand or from memory.
- Added an Errors section: no swallowed errors, context on every boundary crossing, one error taxonomy with one response shape, failures distinguishable from empty results, logging once at the handling layer with structured fields and no personal data.
- Added an Authorization section to the backend standards: server-side checks on every endpoint, identity from the session, resource-level authorization, deny by default, principal-scoped queries, denials recorded as security events.
- Added an Accessibility section to the frontend standards and moved client-side permission checks into it as a cosmetic-only measure.
- Added a comment-currency rule: a behavior change rewrites the comment in the same change and regenerates the documentation.
- Added lockfile and dependency-audit requirements to the CI scope in the deployment standards.
- Added an Exposed Identifiers section to the backend standards: no guessable identifiers in APIs, URLs, filenames, or exports; sequential keys stay internal while a random public identifier is exposed; human-readable numbers carry a cryptographic random suffix; internal identifiers are not echoed back; and an unguessable identifier never substitutes for the permission check.
- Rewrote all five skill descriptions to state scope and load trigger instead of referring back to the user's conventions; filled the three remaining `agents/openai.yaml` placeholders with real short descriptions.
- Added `scripts/validate_skills.py` and a CI workflow: frontmatter, companion yaml, relative links between skills, and README coverage of every skill. Verified that it fails on a broken name and a placeholder description.
- Added installation and validation sections to the README, with a symbolic-link install that removes the manual sync into `~/.codex/skills`.
- Added a Task Self-Check section to the general standards: nine checks run before reporting a task as done, covering verification, tests, input validation, swallowed errors, authorization, identifiers, comment currency, documentation freshness, and silently invented conventions.
- Moved the documentation build inside the verification command, so the API documentation is generated on every run and a comment that no longer builds fails verification.
- Compressed the general standards from 217 to 177 lines without dropping a rule: merged repeated expressions, folded Project Initialization and business-logic clarification into their neighbouring sections, and cut duplicated API-documentation wording.
- Licensed the repository under MIT.
- Added a Deployment Tags section to the deployment standards: no production deploy from an untagged commit, an annotated tag on the exact deployed commit recording environment and time, tags pushed as part of the release, deployed tags never moved or force-updated, and preview and staging left untagged.
- Kept the root script mirror and tightened it instead of removing it: a child script change updates the root mirror in the same commit and is recorded in the work log, a root script pointing at a missing subproject is a defect, and a mirrored name carries the same semantics while aggregates take a distinct name such as `test:all`. Added a self-check that every root script still resolves.
- Scoped the standards explicitly to a TypeScript full-stack stack, with work in other languages outside the system.
- Replaced the workspace trigger "the entire stack is centered on TypeScript" with a second package becoming independently buildable or deployable, such as an app, server, worker, or CLI.
- Added a Scope section to the README: TypeScript full-stack, one or two people with agents, a local Git repository, and platform-hosted releases; explicitly excluding other languages, multi-person process compliance, native projects, and legacy migration strategy.
- Rewrote the generated-index rule as an extension-point contract: each implementation behind one shared interface, a new implementation costs one file and no central registry edit, the index built by the build tool's scan or a generation script inside verification, the generated file never edited by hand, and shared code never branching on the implementation type.
- Extended the no-type-branching rule beyond `switch` to any conditional on the implementation type, including ternaries and `includes` lists, and added the design test: a new implementation touches one new directory and nothing else, now also a self-check item.
- Retitled the README to `TypeScript Full-Stack Development Standards` so the scope reads from the title, and dropped the duplicate scope clause from the opening sentence.
- Renamed the repository to `typescript-fullstack-skills` so the name states the scope and the artifact type; the old URL redirects to the new one.
- Split the README into `README.md` (English, the default rendering) and `README.zh-CN.md` (Simplified Chinese), each linking to the other on its second line. Added a documentation rule for translations: same sections in the same order, a link back to the primary file, and edits in the same commit; a translation may not add or drop content. Extended the validator to require both README files, cross-links, and skill coverage in each, verified by deleting one file and by breaking a link.
- Added the author site at the bottom of both READMEs, printed as a visible URL rather than hidden behind a name.
- Added a Query Indexes section to the backend standards: no assertion about index usage from a mocked database, every test-exercised query read through `EXPLAIN`, a scan on an indexed column fixed in the same change, assertions on the access property rather than an index name, enough seed rows for the optimizer to matter, and a missing index fixed together with its migration.
- Positioned the project as host-agnostic: the skills are plain `SKILL.md` directories, Codex is one host that reads them rather than the definition of the format. Repo description, README lead, and the installation section were reworded; the install snippet now takes a `SKILLS_DIR` variable that defaults to the Codex path.
- Added a Generators section to the general standards: look for the framework CLI, a `gen:` script, or the documented command before writing anything with a standard shape; run the smallest generator non-interactively with the project-local binary and record the command; treat the output as a starting point and review it; commit before regenerating and never hand-edit a generated file; record the check when nothing applies; and fix the template once when the output violates a rule every time. The backend standards now require new modules, providers, and resources to come from `nest g` rather than hand-assembled files — the failure that the flat `projects/` folder exposed.
- Replaced "commit promptly" with a boundary rule: one commit carries one intent and can be reverted alone, and every verification that turns green is a commit point while a red tree stays out of history. The frequency no longer needs a quota, because the rollback property supplies the boundary and the green check supplies the rhythm.
- Added Error Identity and Messages: the code is the identity and the message is a rendering, one catalog file holds the number, status, parameter names, and every language, locale bundles are generated from it inside verification, logs and client branches use the code and never the text, codes are never recycled, and parameters are typed. Added Business Errors and Defects: two roots, 4xx contract errors versus 500 defects, defects never translated or registered or leaked, a defect may not be wrapped into a business error, validation failures converted at the boundary, invariants thrown through an assertion helper, and dispatch on the class rather than a code prefix.
