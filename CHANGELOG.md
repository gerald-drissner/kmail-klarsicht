# Changelog

## 1.0.3 — 2026-12-22

- **Dedicated Post-Quantum TLS Icon:** The `TLS 1.3 · PQ` badge now displays a crisp quantum/atom icon so Post-Quantum key exchanges (`X25519MLKEM768`, `ML-KEM`, `Kyber`) stand out visually from standard `TLS 1.3`.
- **Docs:** Explicitly highlighted privacy mail providers (Proton Mail, Tuta Mail, Posteo, Mailbox.org, Fastmail, SimpleLogin) and Post-Quantum TLS detection across GitHub READMEs and the KDE Store listing.

## 1.0.2 — 2026-12-22

- **Interactive `install.sh` API-Key Setup & Live Test:** Running `install.sh` now interactively offers to enter an optional free `ipapi.is` API key right in Konsole — with **`o` + Enter** to open `https://ipapi.is/app/` directly in your browser, **Enter** to skip (keyless default), automatic preservation of existing keys on upgrades, and an immediate live verification check. Supports `--non-interactive` / `-y` for unattended runs.
- **Bilingual CLI Messages:** Localized `--set-ipapi-key` and `--clear-cache` confirmations in `kmail-mailmeta.py` (DE/EN) and automatically strips accidental quotes around pasted keys.

## 1.0.1 — 2026-12-22

- **2-Click KMail Filter Import (`--export-filter`):** Added `kmail-mailmeta.py --export-filter` and updated `install.sh` to automatically generate a personalized, ready-to-import `~/klarsicht-kmail-filter.ini` (with exact `$HOME` path, `Match all messages`, `Pipe Through`, `StopProcessingHere=false` so existing filters keep running, incoming + manual filtering, and `Ctrl+Shift+M` shortcut).
- **Clearer Setup Guides:** Simplified cross-distro copy-paste setup instructions in `README.md`, `README.de.md`, `klarsicht/README.md`, the subtle Details panel tip, and the KDE Store description.
- **Official Vector Logo:** Added the Klarsicht "Kristall-Kuvert" vector logo (`assets/klarsicht-logo.svg` & `assets/klarsicht-logo.png`).

## 1.0.0 — 2026-12-22

Initial public release of **Klarsicht** for KDE KMail (KF6 / Qt 6).

### Theme (`klarsicht/`)
- Native KDE Plasma color surfaces (`--kcolorscheme-*`) and exact KMail font family/size inheritance (full-width edge-to-edge layout).
- Adaptive `color-mix(in oklab, ...)` semantic badges balanced for both Dark and Light Plasma themes (unaffected by custom Plasma accent hues).
- Soft matte inverse `From:` chip, deep-contrast recipient chips, auto-fitting avatar grid with `Face` / `X-Face` detection, and pure-CSS multilingual attachment counter (`2 Attachments:` / `2 Anhänge:`).
- Authentication & crypto badges: `SPF`, `DKIM` (including `Ed25519` and weak `1024-bit` / `SHA-1` warnings), `DMARC` (including `X-Dmarc-Test`), `ARC`, `BIMI`, `TLS 1.3 · PQ` (Post-Quantum key exchange) & unencrypted-hop warnings, `S/MIME · SHA-512` / `OpenPGP` / `PGP Inline` / `Autocrypt`.
- Spam & privacy radar: SpamAssassin, Rspamd, Microsoft 365 EOP, ClamAV, read-receipt detection, high priority, PHP script origin, `Auto-Submitted`, clickable `Unsubscribe`, `XMPP`, `Matrix`, `GitHub`/`GitLab`, `Archived-At`.
- 3 color-coded collapsible **Details** sections (*Origin, Route & Delivery*, *Authentication, Spam & Security*, *Client, Routing & Metadata*) in pure HTML5 `<details>` (zero JavaScript).
- Automatic **English & German** UI adaptation based on KMail's locale, plus subtle tip in **Details** pointing to the bundled optional companion filter (automatically hidden once enabled).

### Optional Companion Filter (`scripts/kmail-mailmeta.py`)
- Zero external dependencies (Python 3 standard library only), 30-day local SQLite IP cache, byte-for-byte preservation of original headers and MIME body (100 % DKIM/OpenPGP/S/MIME safe).
- Color country flags & city/ASN lookup (IPv4/IPv6), keyless by default (`ip-api.com` + `ipwho.is` + local VPN/Tor heuristics) with optional free `ipapi.is` API key and offline `.mmdb` support.
- Full `Received` hop chain with country route (`🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE`), safely ignoring Microsoft Exchange build numbers (`id 15.21.x.x`) and recipient-side internal `LMTP`/`LMTPS` hops.
- Full-chain Post-Quantum TLS (`X25519MLKEM768` / ML-KEM / Kyber), DKIM key strength, delivery transit time, foreign sender timezone (`UTC-5`), anti-spoofing checks, 80+ mail providers, and 40+ mail clients.
- Automatic German/English output based on system locale (`--lang de|en` override supported).
