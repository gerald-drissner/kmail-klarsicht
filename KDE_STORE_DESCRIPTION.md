# KDE Store Listing Copy (`store.kde.org`)

**Category:** `KMail Header Theme`
**Name:** `Klarsicht`
**Version:** `1.0.1`
**License:** `MIT`
**Author:** `Gerald Drißner (drissner.media)`
**Source / GitHub URL:** `https://github.com/gerald-drissner/kmail-klarsicht`
**Live KDE Store URL:** `https://store.kde.org/p/2385038/`
**Upload File:** `dist/klarsicht-1.0.1.tar.gz`

---

## Description (ready to paste on store.kde.org)

Klarsicht (German for "clear view") is a clean, readable, forensics-focused header theme for KDE KMail (KF6 / Qt 6).

It adapts natively to your KDE Plasma colors (Dark & Light) and exact KMail font size — no hardcoded background colors, no tiny unreadable text — while turning hidden email headers into clear security badges and three color-coded collapsible Details sections (pure HTML5, zero JavaScript). Automatically switches between English and German based on KMail's interface language.

=== Works Immediately After 1-Click Install (No Setup Needed) ===
- Authentication & Crypto: SPF, DKIM, DMARC (incl. X-Dmarc-Test), ARC, BIMI, TLS 1.3 / TLS 1.2 / No TLS, S/MIME (SHA-512) / OpenPGP / PGP Inline / Autocrypt.
- Spam & Privacy Radar: SpamAssassin, Rspamd, Microsoft 365 EOP, virus scan status, Read Receipt warning, High Priority, Auto-Submitted, PHP script origin.
- Everyday Polish: Clickable Unsubscribe pill, pure-CSS multilingual attachment counter (2 Attachments: / 2 Anhänge:), Face & X-Face avatar support, XMPP, Matrix, GitHub/GitLab, concise Mail Client badge, and 3 color-coded Details sections.

=== Optional Forensics Script — 1 Command + 2-Click Import (All Linux Distros!) ===
Want color country flags, full hop-by-hop routes (7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)), VPN / Tor / Proxy detection, Post-Quantum TLS chain checks (TLS 1.3 · PQ), DKIM key strength (RSA-2048 / Ed25519 + weak 1024-bit warning), delivery transit time, foreign sender timezones (UTC-5), anti-spoofing warnings, and 80+ mail providers / 40+ mail clients?

No extra download, no pip packages, and no API key required — kmail-mailmeta.py is already bundled inside this theme (Python 3 stdlib only, 100% DKIM/OpenPGP/S/MIME safe, 30-day local SQLite cache).

--- Fastest Setup (Automatic Filter Import — 30 Seconds) ---
1. Open Konsole (Terminal) and run this single copy-paste command (works on Ubuntu, Fedora, Arch, openSUSE, Debian, Manjaro, etc.):
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh

   This installs ~/.local/bin/kmail-mailmeta.py and automatically creates a ready-to-import filter file at ~/klarsicht-kmail-filter.ini with your exact home path!

2. Import the filter into KMail (2 clicks):
   - Open Settings -> Configure Filters... (DE: Einstellungen -> Filter einrichten...)
   - Click Import... (Importieren...) -> select "KMail filters" (KMail-Filter)
   - Choose klarsicht-kmail-filter.ini in your home folder -> click OK!

   (Everything is pre-filled: Match all messages, Pipe Through, incoming + manual, shortcut Ctrl+Shift+M, and "Stop processing here" disabled so your existing sorting filters keep working!)

3. Test right away: Select any email in KMail and press Ctrl+Shift+M (or Message -> Apply Filter -> Klarsicht Forensics). Flags, hop route, VPN/Tor badge, and transit time appear immediately!

--- Alternative: Manual Filter Setup in KMail ---
1. Settings -> Configure Filters... -> New (name: Klarsicht Forensics)
2. Filter Criteria: Match all messages (Auf alle Nachrichten anwenden)
3. Filter Actions: Pipe Through (Durch Programm leiten) -> /home/YOUR_USER/.local/bin/kmail-mailmeta.py
4. Advanced tab: enable incoming + manual (shortcut Ctrl+Shift+M), and UNCHECK "If this filter matches, stop processing here" -> OK.

Optional free ipapi.is key (for deepest commercial VPN/Tor detection):
~/.local/bin/kmail-mailmeta.py --set-ipapi-key YOUR_FREE_KEY

Full documentation (English & German) & source code:
https://github.com/gerald-drissner/kmail-klarsicht
