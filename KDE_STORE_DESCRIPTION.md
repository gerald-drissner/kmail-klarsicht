# KDE Store Listing Copy (`store.kde.org`)

**Category:** `KMail Header Theme`
**Name:** `Klarsicht`
**Version:** `1.0.3`
**License:** `MIT`
**Author:** `Gerald Drißner (drissner.media)`
**Source / GitHub URL:** `https://github.com/gerald-drissner/kmail-klarsicht`
**Live KDE Store URL:** `https://store.kde.org/p/2385038/`
**Upload File:** `dist/klarsicht-1.0.3.tar.gz`

---

## Description (ready to paste on store.kde.org)

Klarsicht (German for "clear view") is a header theme for KDE KMail (KF6 / Qt 6). It uses your native KDE Plasma colors and font size, reads authentication and routing signals directly from the email header, and switches automatically between English and German.

=== Setup in 3 Steps ===

1. INSTALL THE THEME IN KMAIL
Open View -> Headers -> Download New Themes... (DE: Ansicht -> Vorspann -> Neue Designs herunterladen...), install Klarsicht, restart KMail, and select View -> Headers -> Klarsicht.
(Only want the theme with SPF, DKIM, DMARC, TLS, S/MIME, OpenPGP, spam radar, and Details? Stop here — no terminal and no filter needed.)

2. RUN THE BUNDLED SCRIPT (optional — adds country flags, full hop routes, VPN/Tor, Post-Quantum TLS & anti-spoofing)
Open Konsole (press Super/Windows, type "Konsole", press Enter) and run:
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh

The script installs ~/.local/bin/kmail-mailmeta.py, generates ~/klarsicht-kmail-filter.ini with your local path, and asks for an optional free ipapi.is API key:
- For deepest VPN, Tor, Proxy & Abuse detection: type "o" + Enter to open https://ipapi.is/app/ in your browser (free account, no credit card, 1,000 lookups/day), copy your key from the dashboard, and paste it into Konsole. The script saves and tests it automatically.
- No API key? Just press Enter to skip. Country flags, cities, hop routes, Post-Quantum TLS, DKIM key strength, transit time, foreign timezones, anti-spoofing, and basic VPN/Tor detection all work without a key.

3. IMPORT THE FILTER INTO KMAIL (required if you ran Step 2 — even if you skipped the API key!)
Without the filter, KMail never runs the script.
- Open Settings -> Configure Filters... (DE: Einstellungen -> Filter einrichten...)
- Click Import... (Importieren...) -> select "KMail filters" (KMail-Filter)
- Pick klarsicht-kmail-filter.ini in your Home folder -> click OK -> click OK again.

New incoming emails are analyzed automatically from now on. For older emails already in your inbox, select them and press Ctrl+Shift+M.

=== What Klarsicht Shows ===

Out of the box (Step 1 only):
- Native KDE Plasma colors (Dark & Light) and exact KMail font size — no hardcoded backgrounds, no shrunk text.
- SPF, DKIM, DMARC (incl. X-Dmarc-Test), ARC, BIMI, TLS 1.3 / 1.2 / No TLS, S/MIME (SHA-512), OpenPGP, PGP Inline, Autocrypt.
- SpamAssassin, Rspamd, Microsoft 365 EOP, ClamAV virus status, Read Receipt warning, High Priority, Auto-Submitted, PHP script origin.
- Clickable Unsubscribe pill, pure-CSS attachment counter (2 Attachments: / 2 Anhänge:), Face & X-Face avatars, XMPP, Matrix, and 3 color-coded collapsible Details sections (pure HTML5, zero JavaScript).

With the bundled filter script (Steps 2 & 3):
- Origin country flag, city & ASN (e.g. 🇩🇪 DE · Berlin, 🇺🇸 US · Redmond).
- Complete hop-by-hop route & country path (e.g. 7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)).
- Network classification: VPN (provider name with ipapi.is key), Tor, Proxy, Abuse, Cloud/Hosting, Mobile, ISP.
- Full-chain Post-Quantum TLS detection (TLS 1.3 · PQ badge with quantum icon for X25519MLKEM768 / ML-KEM / Kyber) and plaintext-hop warning.
- DKIM key strength (RSA-2048 / Ed25519 + warning on weak 1024-bit or SHA-1).
- Real delivery transit time, foreign sender timezone chip (e.g. UTC-5), and anti-spoofing alert bar (forged display name, Reply-To / Return-Path mismatch).
- 80+ mail providers & 40+ mail clients — including Proton Mail, Tuta Mail (Tutanota), Posteo, Mailbox.org, Fastmail, SimpleLogin, addy.io, GMX, WEB.DE, FairEmail, Spark, Apple Mail, and Microsoft 365.

=== How It Works & Safety ===
- Zero dependencies: kmail-mailmeta.py ships inside this theme and uses only the Python 3 standard library.
- 100% DKIM, OpenPGP & S/MIME safe: original headers and message body bytes are never modified; only X-MailMeta-* headers are prepended.
- Fast & offline-safe: IPs are cached locally for 30 days (~/.cache/kmail-mailmeta/cache.sqlite) with short timeouts.
- Existing KMail sorting filters keep running ("Stop processing here" is disabled in the imported filter).
- Any optional ipapi.is key stays strictly local in ~/.config/kmail-mailmeta/config.json.

Manual filter fallback, German docs & source code:
https://github.com/gerald-drissner/kmail-klarsicht
