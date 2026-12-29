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

for SKILL_ROOT in "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.codex/skills"; do
  mkdir -p "$SKILL_ROOT"
  # Remove legacy skill name if present
  rm -rf "$SKILL_ROOT/feishu-diagram-studio" "$SKILL_ROOT/diagram-atlas"
  cp -r "$DEST/skills/diagram-atlas" "$SKILL_ROOT/diagram-atlas"
  echo "✓ Synced Zero-MCP Skill -> $SKILL_ROOT/diagram-atlas"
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
echo "Done! DiagramAtlas is installed at: $DEST"
echo ""
echo "How to invoke in your agent:"
echo "  Claude Code:  /diagram-atlas Read docs/arch.md and draw a system architecture SVG"
echo "  Codex:        \$diagram-atlas Read docs/arch.md and draw a system architecture SVG"
echo "  Cursor / AGY: Mention diagram-atlas or read $DEST/skills/diagram-atlas/SKILL.md"
echo ""
echo "Auto-update (Live Sync) on file save:"
echo "  python3 \"$DEST/pipeline/run_pipeline.py\" --input docs/arch.md --mode watch --sink svg-file --out /tmp/diagrams"
echo ""
echo "Optional shell env (default is already ~/.diagram-atlas):"
echo "  export DIAGRAM_ATLAS_HOME=\"$DEST\""
