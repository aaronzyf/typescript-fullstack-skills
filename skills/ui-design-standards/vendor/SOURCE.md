# Vendored dataset

`vendor/` is an unmodified snapshot of the design dataset from
[`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).

| Field | Value |
|---|---|
| Upstream | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| Commit | `7a2be2524d438f1b9518172cdefcafde63d8ef9a` |
| Commit date | 2026-12-09 |
| Vendored on | 2026-12-10 |
| License | MIT, Copyright (c) 2024 Next Level Builder, see `LICENSE` |
| Local modifications | None. `data/` and `scripts/` are byte-identical to upstream. |

## What is included

- `data/` — 12 domain CSV files, 23 stack CSV files, `data-provenance.json`, font and icon source manifests.
- `scripts/` — `core.py`, `design_system.py`, `search.py`, `preview.py`, `reasoning_contract.py`, `validate_data.py`.
- `LICENSE` — the upstream MIT license, kept as the license requires.

## What is excluded

Upstream's own `SKILL.md`, `references/`, CLI, gallery, example projects, tests, and translated READMEs. This repository's `SKILL.md` is the only instruction surface; the dataset is evidence, not a second rulebook.

## Refreshing

Run `scripts/sync-ui-design-data.sh` from the repository root. It fetches the pinned commit into a temporary directory and replaces `vendor/` wholesale, then validates the data. To move to a newer upstream commit, change `COMMIT` in that script and update the table above in the same change.

Do not edit files under `vendor/`. A fix that has to survive a refresh belongs in this repository's own files, not in the snapshot.
