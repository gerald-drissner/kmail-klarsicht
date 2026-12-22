# Klarsicht — KMail Header Theme (v1.0.0)

Author: Gerald Drißner (drissner.media) · Source: https://github.com/gerald-drissner/kmail-klarsicht · License: MIT

## Quick Setup for the Optional Forensics Filter (`kmail-mailmeta.py`)

The Klarsicht theme already works out of the box (SPF, DKIM, DMARC, ARC, BIMI, TLS, S/MIME & OpenPGP, spam radar, clickable unsubscribe, attachment counter, Face/X-Face, XMPP/Matrix, and color-coded Details).

To unlock **country flags, full hop routes, VPN/Tor detection, Post-Quantum TLS chain inspection, DKIM key strength, transit time, foreign sender timezone, anti-spoofing, and 80+ providers**, connect the bundled zero-dependency Python script in KMail:

### English
1. Open **Settings → Configure Filters… → New**
2. **Criteria:** *Match all messages*
3. **Action:** **Pipe Through** → `/home/YOUR_USER/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`
4. **Advanced:** Enable *Apply to incoming messages* (and optionally assign a shortcut for manual runs).
5. Optional free `ipapi.is` key for deepest VPN/Tor detection:
   `~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py --set-ipapi-key YOUR_KEY`

### Deutsch
1. **Einstellungen → Filter einrichten → Neu**
2. **Filterkriterien:** *Auf alle Nachrichten anwenden*
3. **Filteraktionen:** **Durch Programm leiten** → `/home/DEIN_USER/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`
4. **Erweitert:** *Auf eingehende Nachrichten anwenden* aktivieren (und optional Tastenkürzel für manuelle Prüfung vergeben).
5. Optional kostenloser `ipapi.is`-Key für tiefste VPN-/Tor-Erkennung:
   `~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py --set-ipapi-key DEIN_KEY`

*(DKIM/OpenPGP/S/MIME safe: original headers and body bytes are never modified; `X-MailMeta-*` headers are only prepended.)*
