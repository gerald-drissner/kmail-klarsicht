# Klarsicht — KMail Header Theme (v1.0.2)

Author: Gerald Drißner (drissner.media) · Source: https://github.com/gerald-drissner/kmail-klarsicht · License: MIT

## Setup in 3 Steps (English)
1. **Theme:** Restart KMail → **View → Headers → Klarsicht**. *(Stop here if you only want the theme.)*
2. **Script (optional — flags, hop routes, VPN/Tor, PQ-TLS & anti-spoofing):**
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   Type **`o` + Enter** to get a free `ipapi.is` key in your browser, paste it, or press **Enter** to skip (keyless mode still includes flags, routes, PQ-TLS, DKIM strength, transit time & anti-spoofing).
3. **Import filter (required after Step 2, even without an API key):**
   KMail → **Settings → Configure Filters… → Import… → KMail filters** → select `klarsicht-kmail-filter.ini` in your Home folder → **OK** → **OK**.
   New emails run automatically; for older emails, press **`Ctrl+Shift+M`**.

## Einrichtung in 3 Schritten (Deutsch)
1. **Theme:** KMail neu starten → **Ansicht → Vorspann → Klarsicht**. *(Wenn dir das reine Theme reicht, bist du schon fertig.)*
2. **Skript (optional — Flaggen, Hop-Routen, VPN/Tor, PQ-TLS & Anti-Spoofing):**
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   **`o` + Enter** öffnet `https://ipapi.is/app/` für den optionalen Gratis-Key; oder einfach **Enter** drücken (Flaggen, Routen, PQ-TLS, DKIM-Stärke, Zustellzeit & Anti-Spoofing laufen auch ohne Key).
3. **Filter importieren (nach Schritt 2 erforderlich — auch ohne API-Key):**
   KMail → **Einstellungen → Filter einrichten… → Importieren… → KMail-Filter** → `klarsicht-kmail-filter.ini` im Home-Ordner wählen → **OK** → **OK**.
   Neue Mails laufen automatisch; für ältere Mails **`Strg+Umschalt+M`** drücken.
