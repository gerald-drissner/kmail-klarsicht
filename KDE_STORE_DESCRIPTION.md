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

=== Optional Forensics Script — Beginner-Friendly Setup (All Linux Distros!) ===
Want color country flags, full hop-by-hop routes (7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)), VPN / Tor / Proxy detection, Post-Quantum TLS chain checks (TLS 1.3 · PQ), DKIM key strength (RSA-2048 / Ed25519 + weak 1024-bit warning), delivery transit time, foreign sender timezones (UTC-5), anti-spoofing warnings, and 80+ mail providers / 40+ mail clients?

No extra download, no pip packages, and no API key required — kmail-mailmeta.py is already bundled inside this theme (Python 3 stdlib only, 100% DKIM/OpenPGP/S/MIME safe, 30-day local SQLite cache).

--- Step 1: Run 1 Command in Terminal (10 Seconds) ---
Open Konsole (press Super/Windows key, type "Konsole", press Enter), paste this line (Ctrl+Shift+V or right-click -> Paste), and press Enter:
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh

This installs ~/.local/bin/kmail-mailmeta.py and automatically creates a ready-to-import filter file named klarsicht-kmail-filter.ini right in your Home folder (with your exact path pre-filled!).

--- Step 2: Import the Filter into KMail (2 Clicks, Zero Typing) ---
1. Open KMail -> Settings -> Configure Filters... (DE: Einstellungen -> Filter einrichten...)
2. Click Import... (Importieren...) -> select "KMail filters" (KMail-Filter)
3. Choose klarsicht-kmail-filter.ini in your Home folder -> click OK -> click OK again to save!

(Everything is pre-filled: Match all messages, Pipe Through, incoming + manual, shortcut Ctrl+Shift+M, and "Stop processing here" disabled so your existing sorting filters keep working!)

--- Step 3: Test Immediately ---
New incoming emails are analyzed automatically from now on.
For older emails already in your inbox, click any email and press Ctrl+Shift+M (or Message -> Apply Filter -> Klarsicht Forensics). Flags, hop route, VPN/Tor badge, and transit time appear immediately!

--- Step 4 (Optional, Recommended): Free ipapi.is API Key for Best VPN / Tor Detection (60 Seconds) ---
Country flags, cities, hop routes, PQ-TLS, DKIM strength, transit time, and basic VPN/Tor detection ALREADY WORK WITHOUT ANY API KEY!
Want the deepest commercial VPN (exact provider like Mullvad/NordVPN), Tor exit-node, Proxy, and Abuse detection? Get a permanently free key (1,000 lookups/day, no credit card, cached locally 30 days):
1. Open https://ipapi.is/app/ in your browser and create a free account.
2. Log in, go to Dashboard / API Keys, and copy your API key.
3. In Konsole, paste this command (replace PASTE_YOUR_KEY_HERE with your copied key) and press Enter:
   ~/.local/bin/kmail-mailmeta.py --set-ipapi-key PASTE_YOUR_KEY_HERE
4. Optional 2-second test:
   ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100
   (If you see "source": "ipapi.is" and "country": "Ireland", it works! Your key stays strictly local in ~/.config/kmail-mailmeta/config.json.)

--- Alternative: Manual Filter Setup in KMail ---
1. Settings -> Configure Filters... -> New (name: Klarsicht Forensics)
2. Filter Criteria: Match all messages (Auf alle Nachrichten anwenden)
3. Filter Actions: Pipe Through (Durch Programm leiten) -> /home/YOUR_USER/.local/bin/kmail-mailmeta.py
4. Advanced tab: enable incoming + manual (shortcut Ctrl+Shift+M), and UNCHECK "If this filter matches, stop processing here" -> OK.

Full documentation (English & German) & source code:
https://github.com/gerald-drissner/kmail-klarsicht
