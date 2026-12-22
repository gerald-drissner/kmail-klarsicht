#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="$(grep -E '^ThemeVersion=' "$ROOT_DIR/klarsicht/header.desktop" | cut -d= -f2 | tr -d '\r\n ')"
OUT_DIR="$ROOT_DIR/dist"
ARCHIVE="$OUT_DIR/klarsicht-${VERSION}.tar.gz"

mkdir -p "$OUT_DIR"
rm -rf "$ROOT_DIR/klarsicht/scripts/__pycache__"
chmod +x "$ROOT_DIR/klarsicht/install.sh" "$ROOT_DIR/klarsicht/scripts/kmail-mailmeta.py" "$ROOT_DIR/install.sh"

tar -czf "$ARCHIVE" -C "$ROOT_DIR" klarsicht
echo "✓ Built KDE Store / GitHub release archive: $ARCHIVE ($(du -h "$ARCHIVE" | cut -f1))"
tar -tzf "$ARCHIVE"
