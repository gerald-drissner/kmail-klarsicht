# Klarsicht — KMail Header Theme (v1.0.1)

Author: Gerald Drißner (drissner.media) · Source: https://github.com/gerald-drissner/kmail-klarsicht · License: MIT

## 30-Second Setup for the Optional Forensics Script (`kmail-mailmeta.py`)

No extra download, no `pip` packages, no API key required — works on all Linux distros (Python 3 stdlib only, 100 % DKIM/OpenPGP/S/MIME safe).

### English (2-Click Automatic Filter Import)
1. Run this one command in a terminal:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   This installs `~/.local/bin/kmail-mailmeta.py` and creates `~/klarsicht-kmail-filter.ini` with your exact home path.
2. In KMail: **Settings → Configure Filters… → Import… → KMail filters** → select `~/klarsicht-kmail-filter.ini` → **OK**.
3. Test on any email with **`Ctrl+Shift+M`**!

### Deutsch (2-Klick-Filterimport)
1. Diesen einen Befehl im Terminal ausführen:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   Installiert `~/.local/bin/kmail-mailmeta.py` und erzeugt `~/klarsicht-kmail-filter.ini` mit deinem genauen Pfad.
2. In KMail: **Einstellungen → Filter einrichten… → Importieren… → KMail-Filter** → `~/klarsicht-kmail-filter.ini` wählen → **OK**.
3. An beliebiger E-Mail sofort testen mit **`Strg+Umschalt+M`**!
