#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEME_DST="${XDG_DATA_HOME:-$HOME/.local/share}/messageviewer/themes/klarsicht"
BIN_DST="$HOME/.local/bin"

mkdir -p "$THEME_DST/scripts" "$BIN_DST"

# Install theme files (skip self-copy if already running from inside THEME_DST)
if [ "$(realpath "$SRC_DIR")" != "$(realpath "$THEME_DST")" ]; then
  cp -f "$SRC_DIR/header.desktop" "$SRC_DIR/header.html" "$SRC_DIR/style.css" "$SRC_DIR/photo.svg" "$THEME_DST/"
  [ -f "$SRC_DIR/README.md" ] && cp -f "$SRC_DIR/README.md" "$THEME_DST/"
  [ -f "$SRC_DIR/install.sh" ] && cp -f "$SRC_DIR/install.sh" "$THEME_DST/" && chmod +x "$THEME_DST/install.sh"
  cp -f "$SRC_DIR/scripts/kmail-mailmeta.py" "$THEME_DST/scripts/kmail-mailmeta.py"
  chmod +x "$THEME_DST/scripts/kmail-mailmeta.py"
fi

# Install optional forensic filter helper into ~/.local/bin
cp -f "$SRC_DIR/scripts/kmail-mailmeta.py" "$BIN_DST/kmail-mailmeta.py"
chmod +x "$BIN_DST/kmail-mailmeta.py"

if [[ "${LANG:-}" == de* ]]; then
  echo "✓ Klarsicht-Theme installiert nach: $THEME_DST"
  echo "✓ Forensik-Filter installiert nach: $BIN_DST/kmail-mailmeta.py"
  "$BIN_DST/kmail-mailmeta.py" --cache-stats || true
  echo ""
  echo "Nächste Schritte in KMail:"
  echo "  1. KMail neu starten -> Ansicht -> Vorspann -> Klarsicht"
  echo "  2. (Optional für Flaggen, Origin-Land, VPN/Tor, Hop-Route, PQ-TLS & Anti-Spoofing):"
  echo "     Einstellungen -> Filter einrichten -> Neu:"
  echo "       Filterkriterien: Auf alle Nachrichten anwenden"
  echo "       Filteraktionen:  Durch Programm leiten -> $BIN_DST/kmail-mailmeta.py"
  echo "       Erweitert:       'Auf eingehende Nachrichten anwenden' und/oder Tastenkürzel setzen."
else
  echo "✓ Klarsicht theme installed to: $THEME_DST"
  echo "✓ Forensics filter installed to: $BIN_DST/kmail-mailmeta.py"
  "$BIN_DST/kmail-mailmeta.py" --cache-stats || true
  echo ""
  echo "Next steps in KMail:"
  echo "  1. Restart KMail -> View -> Headers -> Klarsicht"
  echo "  2. (Optional for country flags, origin, VPN/Tor, hop routes, PQ-TLS & anti-spoofing):"
  echo "     Settings -> Configure Filters -> New:"
  echo "       Filter Criteria: Match all messages"
  echo "       Filter Actions:  Pipe Through -> $BIN_DST/kmail-mailmeta.py"
  echo "       Advanced:        Enable 'Apply to incoming messages' and/or assign a shortcut."
fi
