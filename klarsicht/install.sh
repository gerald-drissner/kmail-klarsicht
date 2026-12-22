#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEME_DST="${XDG_DATA_HOME:-$HOME/.local/share}/messageviewer/themes/klarsicht"
BIN_DST="$HOME/.local/bin"
FILTER_FILE="$HOME/klarsicht-kmail-filter.ini"

mkdir -p "$THEME_DST/scripts" "$BIN_DST"

# Install theme files (skip self-copy if already running from inside THEME_DST)
SRC_REAL="$(cd -P "$SRC_DIR" && pwd)"
DST_REAL="$(cd -P "$THEME_DST" && pwd)"
if [ "$SRC_REAL" != "$DST_REAL" ]; then
  cp -f "$SRC_DIR/header.desktop" "$SRC_DIR/header.html" "$SRC_DIR/style.css" "$SRC_DIR/photo.svg" "$THEME_DST/"
  [ -f "$SRC_DIR/README.md" ] && cp -f "$SRC_DIR/README.md" "$THEME_DST/"
  [ -f "$SRC_DIR/install.sh" ] && cp -f "$SRC_DIR/install.sh" "$THEME_DST/" && chmod +x "$THEME_DST/install.sh"
  cp -f "$SRC_DIR/scripts/kmail-mailmeta.py" "$THEME_DST/scripts/kmail-mailmeta.py"
  chmod +x "$THEME_DST/scripts/kmail-mailmeta.py"
else
  chmod +x "$THEME_DST/scripts/kmail-mailmeta.py" 2>/dev/null || true
fi

# Install optional forensic filter helper into ~/.local/bin
cp -f "$SRC_DIR/scripts/kmail-mailmeta.py" "$BIN_DST/kmail-mailmeta.py"
chmod +x "$BIN_DST/kmail-mailmeta.py"

# Generate a ready-to-import KMail filter file with the exact local script path
python3 "$BIN_DST/kmail-mailmeta.py" --export-filter "$FILTER_FILE" >/dev/null

if [[ "${LANG:-}" == de* ]]; then
  echo "✓ Klarsicht-Theme bereit in:    $THEME_DST"
  echo "✓ Forensik-Skript installiert:  $BIN_DST/kmail-mailmeta.py"
  echo "✓ KMail-Filterdatei erstellt:   $FILTER_FILE"
  python3 "$BIN_DST/kmail-mailmeta.py" --cache-stats || true
  echo ""
  echo "Nächste Schritte in KMail (30 Sekunden):"
  echo "  1. KMail neu starten -> Ansicht -> Vorspann -> Klarsicht"
  echo "  2. Filter mit 2 Klicks importieren (empfohlen):"
  echo "     Einstellungen -> Filter einrichten... -> Importieren... -> KMail-Filter"
  echo "     -> Datei auswählen: $FILTER_FILE -> OK -> OK"
  echo "  3. Sofort testen: Alte E-Mail markieren und Strg+Umschalt+M drücken"
  echo "     (neue E-Mails werden ab sofort automatisch geprüft!)."
  echo ""
  echo "Optional für beste VPN-/Tor-/Abuse-Erkennung (kostenloser ipapi.is-Key, ohne Kreditkarte):"
  echo "  Konto bei https://ipapi.is/app/ anlegen -> API-Key kopieren -> ausführen:"
  echo "  ~/.local/bin/kmail-mailmeta.py --set-ipapi-key HIER_KEY_EINFUEGEN"
else
  echo "✓ Klarsicht theme ready in:     $THEME_DST"
  echo "✓ Forensics script installed:   $BIN_DST/kmail-mailmeta.py"
  echo "✓ KMail filter file created:    $FILTER_FILE"
  python3 "$BIN_DST/kmail-mailmeta.py" --cache-stats || true
  echo ""
  echo "Next steps in KMail (30 seconds):"
  echo "  1. Restart KMail -> View -> Headers -> Klarsicht"
  echo "  2. Import the filter in 2 clicks (recommended):"
  echo "     Settings -> Configure Filters... -> Import... -> KMail filters"
  echo "     -> select file: $FILTER_FILE -> OK -> OK"
  echo "  3. Test right away: Select any existing email and press Ctrl+Shift+M"
  echo "     (new incoming emails are analyzed automatically from now on!)."
  echo ""
  echo "Optional for deepest VPN/Tor/Abuse detection (free ipapi.is key, no credit card):"
  echo "  Sign up at https://ipapi.is/app/ -> copy your API key -> run:"
  echo "  ~/.local/bin/kmail-mailmeta.py --set-ipapi-key PASTE_YOUR_KEY_HERE"
fi
