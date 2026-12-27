#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/Himan-D/crack-sde-skill.git"
SKILL_NAME="crack-sde"

# Detect installed agent skill directories or install into universal ~/.agents/skills
TARGETS=(
  "$HOME/.agents/skills"
  "$HOME/.claude/skills"
  "$HOME/.codex/skills"
  "$HOME/.cursor/skills"
  "$HOME/.gemini/antigravity/skills"
  "$HOME/.gemini/skills"
  "$HOME/.codeium/windsurf/skills"
  "$HOME/.config/opencode/skills"
  "$HOME/.cline/skills"
  "$HOME/.roo/skills"
  "$HOME/.copilot/skills"
)

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Cloning $REPO_URL..."
git clone --depth 1 --quiet "$REPO_URL" "$TMP_DIR/$SKILL_NAME"
rm -rf "$TMP_DIR/$SKILL_NAME/.git"

installed=0
for base in "${TARGETS[@]}"; do
  parent_dir="$(dirname "$base")"
  if [[ -d "$parent_dir" || "$base" == "$HOME/.agents/skills" ]]; then
    mkdir -p "$base"
    if [[ -f "$base/$SKILL_NAME/sde-prep-progress.md" ]]; then
      cp "$base/$SKILL_NAME/sde-prep-progress.md" "$TMP_DIR/saved-progress.md"
    fi
    rm -rf "$base/$SKILL_NAME"
    cp -R "$TMP_DIR/$SKILL_NAME" "$base/$SKILL_NAME"
    if [[ -f "$TMP_DIR/saved-progress.md" ]]; then
      mv "$TMP_DIR/saved-progress.md" "$base/$SKILL_NAME/sde-prep-progress.md"
    fi
    echo "✓ Installed to $base/$SKILL_NAME"
    installed=$((installed + 1))
  fi
done

echo ""
echo "Done! Installed $SKILL_NAME into $installed agent skill directory(ies)."
echo "Try asking your agent: \"Mock interview me on System Design\" or \"Build me a 4-week P0 SDE prep plan.\""
