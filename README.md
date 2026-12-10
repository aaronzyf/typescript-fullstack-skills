# TypeScript Full-Stack Development Standards

**English** | [简体中文](README.zh-CN.md)

A set of skills for coding agents working on TypeScript full-stack projects: development practices, code style, architecture, and project organization. Each skill is a directory with a `SKILL.md`, so any host that loads skills from a directory can use them; Codex is one such host, not a requirement.

## Overview

This project uses a layered structure: general standards provide the foundation, and the remaining standards are applied along three axes, by project type (frontend, backend), by lifecycle stage (testing, delivery), and by visual direction. The rules are based on continuously collected development preferences and may evolve through future use.

## Scope

This set of standards applies when:

- The frontend and the backend are both TypeScript, so shared types pass between them without a language boundary
- One or two people work alongside several agents; there is no review board, release train, or on-call rotation
- The project starts from scratch or reworks an existing repository
- Git is the version control and commands run locally
- Releases go to a single machine or a managed platform, without dedicated operations staff

It does not cover:

- Non-TypeScript stacks such as Go, Rust, or Python, whose conventions sit outside this system
- Multi-person process compliance: review boards, release trains, SLOs, and on-call
- Native projects outside TypeScript: Swift, Kotlin, Rust desktop, embedded
- Progressive migration strategy for a large legacy codebase

## Skills

### `development-standards`

General development standards covering:

- TypeScript full-stack as the premise, switching to a workspace once a second independently buildable or deployable package appears
- One UI-free shared package for data structures and pure functions, neutral across browser, native, and node, with UI components and design tokens kept per application
- Formatting owned by Prettier and lint rules by ESLint, not restated in prose
- Formatting first in the verification command, with the commit hook checking rather than rewriting and ESLint inside the same command
- Identify the user at kickoff, with separate question paths for beginners and professionals
- At most two kickoff rounds: one universal, one conditional on a professional role, with inspection before asking
- An architecture skeleton before the first feature: envelope, error catalog, validation entry point, storage abstraction, database naming, and generated module skeleton
- Requirements documents and necessary flowcharts
- Shared frontend/backend types and generic design
- Strict type safety and schema validation
- Errors that are never swallowed, with structured log fields
- Error codes with typed parameters, resolved to text by the consumer, never by matching a message string
- Abstractions for replaceable infrastructure and environment APIs
- Grouped module exports
- Timely refactoring when reusable patterns emerge
- A comment on every function, with API documentation generated from those comments
- Behavior changes rewrite the comment and regenerate the documentation in the same change
- Fixed value sets defined as `as const` objects with union types, not enums
- A single README serving both humans and agents, with no separate AI version and translation files repeating the same sections
- Extension points indexed from a directory, with shared code never branching on the implementation type
- Plan code, documentation, and assets directories for new projects, with framework layout taking precedence
- Generator first for anything with a standard shape: the smallest generator, run non-interactively, with its output reviewed
- Ask whether the repository should contain the code or the entire project
- Initialize Git for new projects and inspect the package manager
- Update work logs and documentation before a push, a pull request, or a merge
- Git commits split by intent and revertible alone, with every green verification a commit point
- Prioritizing options already installed on the user's machine
- Keep asking until business logic is clear or the remaining unknowns are reversible
- Asking only for decisions outside the stated defaults

### `frontend-development-standards`

Frontend standards covering:

- Separation of UI and business components
- One page per folder with a composing entry component, splitting into page-local components as it grows
- Parent-child component design and reuse
- Co-located component styles with CSS in JS
- Accessibility: real interactive elements, labels, keyboard reach, visible focus
- Error text resolved by code from the UI language pack, never by matching message text
- Abstraction of repeated async request state
- Context Provider composition
- Design System first: semantic tokens defined for both Light and Dark modes
- Design System as a real in-app route: Foundations, a state matrix for every component, and two example pages on mock data; tokens live in one module and publish through a single channel, specified in `references/ui-design.md`
- Light Mode and Dark Mode are both required, never added after the fact
- Asking about multilingual support
- Rendering strategies for consumer-facing and internal products

### `backend-development-standards`

Backend standards covering:

- Horizontally scalable monoliths
- New modules and resources created by the framework's generator, not hand-assembled files
- An error catalog holding only codes, statuses, and parameters, with business errors and defects kept apart
- Passwords stored only as per-user salted Argon2id or bcrypt hashes, never a fast digest, with a test proving equal passwords hash differently
- Database tables and columns in `snake_case`, derived deterministically from the code's own camelCase names
- Decoupled layers
- Server-side permission checks on every endpoint, identity from the session, denying by default
- Unguessable public identifiers, with sequential keys kept internal
- Queries exercised by a test checked against the real execution plan, with a table scan on an indexed column treated as a defect
- Reuse and refactoring in backend type design
- User review before adopting middleware

### `testing-standards`

Testing standards covering:

- A test counts only after it has been observed to fail
- Boundary coverage: external input, persistence, third-party adapters
- Mocking only at the abstraction layer
- Reproduce a defect in a test before fixing it
- Acceptance criteria mapped one-to-one to tests
- Coverage as a diagnostic, not a release gate
- Four restrictions on agent behavior
- A single verification entry command

### `deployment-standards`

Deployment standards covering:

- CI running the same single verification command
- A committed lockfile and a dependency audit in CI
- A `main` branch that is always deployable
- local, preview, and production environments
- Backward-compatible migrations without downtime
- A single-command rollback, exercised before the release
- Production deploys only from tagged commits, with the tag acting as the archive of what is live
- Version numbers and changelogs generated from commits
- Error reporting, business logging, and a health endpoint before launch

### `ui-design-standards`

Visual direction standards covering:

- A direction fixed in order: product type and posture, density, style family, palette, type, motion
- A priority ladder when requirements conflict, with accessibility, touch, and performance ahead of style
- Evidence for every visual choice: the product type it serves, the constraint it satisfies, and the default it rejects
- Review gates: 4.5:1 text contrast in both modes, 44px touch targets, reduced motion, no emoji as icons
- Twelve starting directions by product type, as candidates rather than rules
- A project's own design system and tokens outrank any candidate, and raw hex never enters a component
- A palette built from one accent, a neutral ramp, and status colors, with density bands and a type scale
- An offline snapshot of the ui-ux-pro-max dataset with its search script, pinned by commit, refreshed wholesale, and treated as evidence rather than a second rulebook

## Usage

Use `development-standards` as the base skill, then load additional skills by project type and lifecycle stage.

```text
Base, always loaded:
  development-standards

By project type:
  frontend-development-standards
  backend-development-standards

By lifecycle stage:
  testing-standards
  deployment-standards

By visual direction:
  ui-design-standards
```

## Project Structure

```text
skills/
├── development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── frontend-development-standards/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/ui-design.md
├── backend-development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── testing-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── deployment-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
└── ui-design-standards/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/visual-direction.md
    └── vendor/
        ├── data/
        ├── scripts/
        ├── LICENSE
        └── SOURCE.md
```

## Installation

Install the six directories into the skill directory your agent reads. Codex reads `~/.codex/skills`; other hosts have their own path and only need it pointed at `skills/` in this repository. Restart the session so the new skills are discovered.

```sh
SKILLS_DIR=${SKILLS_DIR:-~/.codex/skills}
mkdir -p "$SKILLS_DIR"
for s in "$PWD"/skills/*; do
  ln -sfn "$s" "$SKILLS_DIR/$(basename "$s")"
done
```

A symbolic link keeps the installed copy identical to this repository, so an edit here takes effect without copying again. If links are not acceptable, copy the directories and re-copy after every change.

## Validation

`python3 scripts/validate_skills.py` checks frontmatter, the companion `agents/openai.yaml`, relative links between skills, the README language links, and whether both README files mention every skill. CI runs it on every push and pull request.

## License

MIT © 2026 aaronzyf. See [LICENSE](LICENSE).

## Language

The skill files are written in English. Documentation is available in English and [Simplified Chinese](README.zh-CN.md), with the two files kept in the same structure.

---

Maintained by Aaron — https://www.aaronzyf.com
