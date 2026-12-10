#!/usr/bin/env bash
# Refresh skills/ui-design-standards/vendor from the pinned upstream commit.
# Bump COMMIT, then run this script and update vendor/SOURCE.md in the same change.
set -euo pipefail

REPO="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git"
COMMIT="7a2be2524d438f1b9518172cdefcafde63d8ef9a"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/skills/ui-design-standards/vendor"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

git -C "$TMP" init -q
git -C "$TMP" remote add origin "$REPO"
git -C "$TMP" fetch -q --depth 1 origin "$COMMIT"
git -C "$TMP" checkout -q FETCH_HEAD

SRC="$TMP/.claude/skills/ui-ux-pro-max"
rm -rf "$DEST/data" "$DEST/scripts"
mkdir -p "$DEST/scripts"
cp -R "$SRC/data" "$DEST/data"
for f in core.py design_system.py search.py preview.py reasoning_contract.py validate_data.py; do
  cp "$SRC/scripts/$f" "$DEST/scripts/$f"
done
cp "$TMP/LICENSE" "$DEST/LICENSE"

python3 "$DEST/scripts/validate_data.py"
echo "vendor refreshed from $COMMIT"
