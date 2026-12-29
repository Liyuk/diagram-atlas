#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${DIAGRAM_ATLAS_REPO:-https://github.com/Liyuk/diagram-atlas.git}"
DEST="${DIAGRAM_ATLAS_HOME:-$HOME/.diagram-atlas}"

echo "→ Installing DiagramAtlas to: $DEST"
if [ -d "$DEST/.git" ]; then
  git -C "$DEST" pull --ff-only
else
  git clone --depth 1 "$REPO_URL" "$DEST"
fi

for SKILL_ROOT in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$SKILL_ROOT"
  rm -rf "$SKILL_ROOT/feishu-diagram-studio"
  cp -r "$DEST/skills/feishu-diagram-studio" "$SKILL_ROOT/feishu-diagram-studio"
  echo "✓ Synced Zero-MCP Skill -> $SKILL_ROOT/feishu-diagram-studio"
done

if command -v python3 >/dev/null 2>&1; then
  python3 "$DEST/pipeline/run_pipeline.py" \
    --input "$DEST/examples/sample_input_prd.md" \
    --mode once \
    --sink svg-file \
    --out /tmp/diagram-atlas-check >/dev/null
  echo "✓ Verified pipeline smoke test -> /tmp/diagram-atlas-check/diagram.svg"
fi

echo ""
echo "Done! Tip: add this to your shell profile:"
echo "  export DIAGRAM_ATLAS_HOME=\"$DEST\""
echo "Local studio preview:"
echo "  python3 -m http.server -d \"$DEST/docs\" 8765"
