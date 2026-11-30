#!/usr/bin/env bash
# Bina CLAUDE_PROJECT/edit-video.zip: skill edit-video yang berdiri sendiri
# untuk dimuat naik ke akaun Claude (claude.ai → Settings → Capabilities → Skills).
set -euo pipefail
cd "$(dirname "$0")/.."
T=$(mktemp -d); S="$T/edit-video"; mkdir -p "$S/references"
cp .claude/skills/edit-video/SKILL.md "$S/"
cp TEMPLATES/GAYA_EDIT_RUJUKAN.md TEMPLATES/PROMPT_EDIT.md TEMPLATES/PROMPT_BANK_ASAL.md TEMPLATES/LAGU_TRENDING.md AMWAY_BRAND/BRAND.md AMWAY_BRAND/KEY_SELLING.md PRODUCTION_STANDARD.md "$S/references/"
rm -f CLAUDE_PROJECT/edit-video.zip
(cd "$T" && zip -qr - edit-video) > CLAUDE_PROJECT/edit-video.zip
rm -rf "$T"
echo "Siap: CLAUDE_PROJECT/edit-video.zip"
