#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${CODEX_HOME:-$HOME/.codex}/skills"

mkdir -p "$TARGET_DIR"
rm -rf "$TARGET_DIR/creative-outreach-writer"
cp -R "$ROOT_DIR/skill/creative-outreach-writer" "$TARGET_DIR/creative-outreach-writer"

echo "Installed creative-outreach-writer to $TARGET_DIR/creative-outreach-writer"

