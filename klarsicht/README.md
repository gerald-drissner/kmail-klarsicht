# Klarsicht — KMail Header Theme (v1.0.2)

Author: Gerald Drißner (drissner.media) · Source: https://github.com/gerald-drissner/kmail-klarsicht · License: MIT

## Beginner-Friendly Setup for the Optional Forensics Script (`kmail-mailmeta.py`)

No extra download, no `pip` packages, and no API key required — works on all Linux distros (Python 3 stdlib only, 100 % DKIM/OpenPGP/S/MIME safe).

### English (Interactive Setup + 2-Click Filter Import)
1. Open **Konsole** (Terminal), paste this command (`Ctrl+Shift+V`), and press Enter:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   - Installs `~/.local/bin/kmail-mailmeta.py` and creates `~/klarsicht-kmail-filter.ini` with your exact home path.
   - Interactively offers to save & live-test an optional free **`ipapi.is`** API key (type **`o` + Enter** to open `https://ipapi.is/app/` directly in your browser, paste your key, or simply press **Enter** to skip!).
2. In KMail: **Settings → Configure Filters… → Import… → KMail filters** → select `klarsicht-kmail-filter.ini` in your Home folder → **OK** → **OK**.
3. New emails are analyzed automatically. For existing emails, select one and press **`Ctrl+Shift+M`**!

### Deutsch (Interaktives Setup + 2-Klick-Filterimport)
1. **Konsole** (Terminal) öffnen, diesen Befehl einfügen (`Strg+Umschalt+V`) und Enter drücken:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   - Installiert `~/.local/bin/kmail-mailmeta.py` und erzeugt `~/klarsicht-kmail-filter.ini` mit deinem genauen Pfad.
   - Fragt direkt interaktiv nach dem optionalen kostenlosen **`ipapi.is`**-API-Key (**`o` + Enter** öffnet `https://ipapi.is/app/` direkt im Browser, Key einfügen zum Speichern & Live-Test, oder einfach **Enter** zum Überspringen!).
2. In KMail: **Einstellungen → Filter einrichten… → Importieren… → KMail-Filter** → `klarsicht-kmail-filter.ini` im Home-Ordner wählen → **OK** → **OK**.
3. Neue Mails laufen ab sofort automatisch; für ältere Mails einfach eine Mail markieren und **`Strg+Umschalt+M`** drücken!
