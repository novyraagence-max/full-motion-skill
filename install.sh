#!/usr/bin/env bash
# Installe le skill full-motion et le style byron.
# Usage : bash install.sh [dossier du projet, par défaut /home/user]
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJ="${1:-/home/user}"
SK="$HOME/.claude/skills"
mkdir -p "$SK" "$PROJ/video-agent/styles"
rm -rf "$SK/full-motion" && cp -r "$HERE/skills/full-motion" "$SK/"
mkdir -p "$PROJ/video-agent/styles/byron/assets/sfx"
cp "$HERE/styles/byron/style.json" "$HERE/styles/byron/STYLE.md" "$PROJ/video-agent/styles/byron/"
SFX="$SK/short-editing/assets/sfx/impact-boom.mp3"
[ -f "$SFX" ] && cp "$SFX" "$PROJ/video-agent/styles/byron/assets/sfx/" || echo "impact-boom.mp3 absent : installer d'abord les skills de montage"
if [ -f "$SK/short-editing/engine-linux/short.mjs" ]; then python3 -I "$SK/full-motion/scripts/patch-engine.py"; fi
echo "full-motion installé ($SK/full-motion), style byron dans $PROJ/video-agent/styles/byron"
