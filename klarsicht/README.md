# Klarsicht — KMail Header Theme (v1.0.1)

Author: Gerald Drißner (drissner.media) · Source: https://github.com/gerald-drissner/kmail-klarsicht · License: MIT

## Beginner-Friendly Setup for the Optional Forensics Script (`kmail-mailmeta.py`)

No extra download, no `pip` packages, and no API key required — works on all Linux distros (Python 3 stdlib only, 100 % DKIM/OpenPGP/S/MIME safe).

### English (1 Command + 2-Click Automatic Filter Import)
1. Open **Konsole** (Terminal), paste this command (`Ctrl+Shift+V`), and press Enter:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   This installs `~/.local/bin/kmail-mailmeta.py` and creates `~/klarsicht-kmail-filter.ini` with your exact home path.
2. In KMail: **Settings → Configure Filters… → Import… → KMail filters** → select `klarsicht-kmail-filter.ini` in your Home folder → **OK** → **OK**.
3. New emails are analyzed automatically. For existing emails, select one and press **`Ctrl+Shift+M`**!
4. **Optional (best VPN / Tor / Abuse detection, free — no credit card):**
   - Create a free account at `https://ipapi.is/app/` (1,000 free lookups/day, cached locally 30 days) and copy your API key from the Dashboard.
   - Run in Konsole (replace `PASTE_YOUR_KEY_HERE`):
     ```bash
     ~/.local/bin/kmail-mailmeta.py --set-ipapi-key PASTE_YOUR_KEY_HERE
     ```
   - Verify with `~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100` (should show `"source": "ipapi.is"`).

### Deutsch (1 Befehl + 2-Klick-Filterimport)
1. **Konsole** (Terminal) öffnen, diesen Befehl einfügen (`Strg+Umschalt+V`) und Enter drücken:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   Installiert `~/.local/bin/kmail-mailmeta.py` und erzeugt `~/klarsicht-kmail-filter.ini` mit deinem genauen Pfad.
2. In KMail: **Einstellungen → Filter einrichten… → Importieren… → KMail-Filter** → `klarsicht-kmail-filter.ini` im Home-Ordner wählen → **OK** → **OK**.
3. Neue Mails laufen ab sofort automatisch; für ältere Mails einfach eine Mail markieren und **`Strg+Umschalt+M`** drücken!
4. **Optional (beste VPN-/Tor-/Abuse-Erkennung, kostenlos — ohne Kreditkarte):**
   - Gratis-Konto bei `https://ipapi.is/app/` anlegen (1.000 Abfragen/Tag, lokal 30 Tage gecacht) und API-Key aus dem Dashboard kopieren.
   - In Konsole ausführen (`HIER_KEY_EINFUEGEN` ersetzen):
     ```bash
     ~/.local/bin/kmail-mailmeta.py --set-ipapi-key HIER_KEY_EINFUEGEN
     ```
   - Testen mit `~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100` (sollte `"source": "ipapi.is"` zeigen).
