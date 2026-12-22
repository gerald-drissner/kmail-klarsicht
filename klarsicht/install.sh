#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEME_DST="${XDG_DATA_HOME:-$HOME/.local/share}/messageviewer/themes/klarsicht"
BIN_DST="$HOME/.local/bin"
FILTER_FILE="$HOME/klarsicht-kmail-filter.ini"

NON_INTERACTIVE=0
for arg in "$@"; do
  case "$arg" in
    --non-interactive|-y|--yes)
      NON_INTERACTIVE=1
      ;;
  esac
done

IS_DE=0
if [[ "${LC_MESSAGES:-${LC_ALL:-${LANG:-}}}" == de* ]]; then
  IS_DE=1
fi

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

if [ "$IS_DE" -eq 1 ]; then
  echo "✓ Klarsicht-Theme bereit in:    $THEME_DST"
  echo "✓ Forensik-Skript installiert:  $BIN_DST/kmail-mailmeta.py"
  echo "✓ KMail-Filterdatei erstellt:   $FILTER_FILE"
else
  echo "✓ Klarsicht theme ready in:     $THEME_DST"
  echo "✓ Forensics script installed:   $BIN_DST/kmail-mailmeta.py"
  echo "✓ KMail filter file created:    $FILTER_FILE"
fi
python3 "$BIN_DST/kmail-mailmeta.py" --cache-stats || true

# Check for an existing ipapi.is API key
EXISTING_KEY="$(python3 -c '
import json, os
from pathlib import Path
p = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "kmail-mailmeta" / "config.json"
try:
    print((json.loads(p.read_text(encoding="utf-8")).get("ipapi_is_key") or "").strip())
except Exception:
    pass
' 2>/dev/null || true)"

# Interactive optional ipapi.is API key setup (only when attached to a TTY)
if [ "$NON_INTERACTIVE" -eq 0 ] && { [ -t 0 ] || [ "${KLARSICHT_FORCE_PROMPT:-0}" = "1" ]; }; then
  echo ""
  if [ "$IS_DE" -eq 1 ]; then
    echo "──────────────────────────────────────────────────────────────────────"
    echo "Optional: Kostenloser ipapi.is-API-Key (für beste VPN-/Tor-Erkennung)"
    echo "──────────────────────────────────────────────────────────────────────"
    if [ -n "$EXISTING_KEY" ]; then
      KEY_PREVIEW="${EXISTING_KEY:0:4}…"
      echo "✓ Vorhandener API-Key gefunden ($KEY_PREVIEW) — bleibt automatisch erhalten."
      echo "  (Enter drücken zum Behalten, oder neuen Key einfügen zum Ersetzen)"
    else
      echo "Klarsicht läuft auch KOMPLETT OHNE Key (Länderflaggen, Hop-Route,"
      echo "Post-Quanten-TLS, DKIM, Zustellzeit). Mit einem kostenlosen Key"
      echo "(1.000 Abfragen/Tag, ohne Kreditkarte, 30 Tage lokaler Cache) erkennt"
      echo "es zusätzlich kommerzielle VPNs (Mullvad, NordVPN …), Tor & Abuse."
      echo ""
      echo "  → Gratis-Key beantragen (60 Sek.): https://ipapi.is/app/"
      echo "    (Tipp: 'o' + Enter öffnet die Seite direkt im Browser!)"
    fi
  else
    echo "──────────────────────────────────────────────────────────────────────"
    echo "Optional: Free ipapi.is API Key (for Deepest VPN / Tor Detection)"
    echo "──────────────────────────────────────────────────────────────────────"
    if [ -n "$EXISTING_KEY" ]; then
      KEY_PREVIEW="${EXISTING_KEY:0:4}…"
      echo "✓ Existing API key found ($KEY_PREVIEW) — will be kept automatically."
      echo "  (Press Enter to keep it, or paste a new key to replace it)"
    else
      echo "Klarsicht already works COMPLETELY WITHOUT a key (country flags,"
      echo "hop routes, Post-Quantum TLS, DKIM, transit time). Adding a free key"
      echo "(1,000 lookups/day, no credit card, 30-day local cache) unlocks exact"
      echo "commercial VPN providers (Mullvad, NordVPN …), Tor & abuse detection."
      echo ""
      echo "  → Get your free key (60 sec): https://ipapi.is/app/"
      echo "    (Tip: type 'o' + Enter to open it directly in your browser!)"
    fi
  fi

  echo ""
  INPUT_KEY=""
  for attempt in 1 2; do
    if [ "$IS_DE" -eq 1 ]; then
      if [ -n "$EXISTING_KEY" ]; then
        read -r -p "Neuer API-Key (Enter = behalten): " INPUT_KEY || INPUT_KEY=""
      elif [ "$attempt" -eq 1 ]; then
        read -r -p "API-Key einfügen ('o' = Browser öffnen, Enter = überspringen): " INPUT_KEY || INPUT_KEY=""
      else
        read -r -p "API-Key jetzt einfügen (oder Enter zum Überspringen): " INPUT_KEY || INPUT_KEY=""
      fi
    else
      if [ -n "$EXISTING_KEY" ]; then
        read -r -p "New API key (Enter = keep current): " INPUT_KEY || INPUT_KEY=""
      elif [ "$attempt" -eq 1 ]; then
        read -r -p "Paste API key ('o' = open browser, Enter = skip): " INPUT_KEY || INPUT_KEY=""
      else
        read -r -p "Paste API key now (or press Enter to skip): " INPUT_KEY || INPUT_KEY=""
      fi
    fi

    CLEAN_KEY="$(printf '%s' "$INPUT_KEY" | tr -d "\"' \t\r\n")"
    LOWER_KEY="$(printf '%s' "$CLEAN_KEY" | tr '[:upper:]' '[:lower:]')"

    if [ "$attempt" -eq 1 ] && [ -z "$EXISTING_KEY" ] && { [ "$LOWER_KEY" = "o" ] || [ "$LOWER_KEY" = "open" ]; }; then
      if command -v xdg-open >/dev/null 2>&1; then
        (nohup xdg-open "https://ipapi.is/app/" >/dev/null 2>&1 &) || true
        if [ "$IS_DE" -eq 1 ]; then
          echo "→ Browser geöffnet: https://ipapi.is/app/"
          echo "  Konto anlegen -> im Dashboard den API-Key kopieren -> unten mit Strg+Umschalt+V einfügen."
        else
          echo "→ Browser opened: https://ipapi.is/app/"
          echo "  Create a free account -> copy your API key from the Dashboard -> paste below (Ctrl+Shift+V)."
        fi
      else
        echo "→ https://ipapi.is/app/"
      fi
      INPUT_KEY=""
      continue
    fi
    break
  done

  CLEAN_KEY="$(printf '%s' "$INPUT_KEY" | tr -d "\"' \t\r\n")"
  if [ -n "$CLEAN_KEY" ]; then
    python3 "$BIN_DST/kmail-mailmeta.py" --set-ipapi-key "$CLEAN_KEY" >/dev/null
    if [ "$IS_DE" -eq 1 ]; then
      echo "✓ API-Key gespeichert (~/.config/kmail-mailmeta/config.json). Prüfe Verbindung …"
    else
      echo "✓ API key saved (~/.config/kmail-mailmeta/config.json). Verifying connection …"
    fi

    TEST_OUT="$(python3 "$BIN_DST/kmail-mailmeta.py" --test-ip 52.101.84.100 2>/dev/null || true)"
    TEST_SUMMARY="$(python3 -c '
import json, sys
try:
    d = json.loads(sys.stdin.read())
    if isinstance(d, dict) and d.get("source") == "ipapi.is" and d.get("cc"):
        parts = [p for p in [d.get("cc"), d.get("city"), d.get("org")] if p]
        print("OK:" + " · ".join(parts))
except Exception:
    pass
' <<< "$TEST_OUT" 2>/dev/null || true)"

    if [[ "$TEST_SUMMARY" == OK:* ]]; then
      INFO="${TEST_SUMMARY#OK:}"
      if [ "$IS_DE" -eq 1 ]; then
        echo "✓ Live-Test erfolgreich! (ipapi.is → $INFO)"
      else
        echo "✓ Live test passed! (ipapi.is → $INFO)"
      fi
    else
      if [ "$IS_DE" -eq 1 ]; then
        echo "⚠ Key gespeichert, aber Live-Test erhielt keine ipapi.is-Antwort (Tippfehler, Konto noch unbestätigt oder offline)."
        echo "  Später prüfen mit: ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100"
      else
        echo "⚠ Key saved, but live test got no ipapi.is response (typo, unverified account, or offline)."
        echo "  Verify later with: ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100"
      fi
    fi
  else
    if [ -n "$EXISTING_KEY" ]; then
      if [ "$IS_DE" -eq 1 ]; then
        echo "✓ Bestehender API-Key bleibt unverändert aktiv."
      else
        echo "✓ Keeping your existing API key."
      fi
    else
      if [ "$IS_DE" -eq 1 ]; then
        echo "→ Übersprungen (Klarsicht nutzt den schlüssellosen Modus)."
        echo "  Du kannst später jederzeit install.sh erneut starten oder --set-ipapi-key nutzen."
      else
        echo "→ Skipped (Klarsicht will use the keyless default mode)."
        echo "  You can re-run install.sh anytime later or use --set-ipapi-key."
      fi
    fi
  fi
elif [ -z "$EXISTING_KEY" ]; then
  echo ""
  if [ "$IS_DE" -eq 1 ]; then
    echo "Optional für beste VPN-/Tor-Erkennung (kostenloser ipapi.is-Key): https://ipapi.is/app/"
    echo "  ~/.local/bin/kmail-mailmeta.py --set-ipapi-key HIER_KEY_EINFUEGEN"
  else
    echo "Optional for deepest VPN/Tor detection (free ipapi.is key): https://ipapi.is/app/"
    echo "  ~/.local/bin/kmail-mailmeta.py --set-ipapi-key PASTE_YOUR_KEY_HERE"
  fi
fi

echo ""
if [ "$IS_DE" -eq 1 ]; then
  echo "Nächste Schritte in KMail (2 Klicks — auch ohne API-Key nötig!):"
  echo "  1. KMail neu starten -> Ansicht -> Vorspann -> Klarsicht"
  echo "  2. Filter importieren (damit KMail das Skript ausführt):"
  echo "     Einstellungen -> Filter einrichten... -> Importieren... -> KMail-Filter"
  echo "     -> Datei auswählen: $FILTER_FILE -> OK -> OK"
  echo "  3. Fertig! Neue Mails laufen automatisch; ältere Mails mit Strg+Umschalt+M prüfen."
else
  echo "Next steps in KMail (2 clicks — required even without an API key!):"
  echo "  1. Restart KMail -> View -> Headers -> Klarsicht"
  echo "  2. Import the filter (so KMail runs the script):"
  echo "     Settings -> Configure Filters... -> Import... -> KMail filters"
  echo "     -> select file: $FILTER_FILE -> OK -> OK"
  echo "  3. Done! New emails run automatically; press Ctrl+Shift+M on older emails."
fi
