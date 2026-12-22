# KDE Store Listing Copy (`store.kde.org`)

**Category:** `KMail Header Theme`
**Name:** `Klarsicht`
**License:** `MIT`
**Author:** `Gerald Drißner (drissner.media)`
**Source / GitHub URL:** `https://github.com/gerald-drissner/kmail-klarsicht`
**Upload File:** `dist/klarsicht-1.0.0.tar.gz`

---

## Description (ready to paste on store.kde.org)

**Klarsicht** *(German for "clear view")* is a clean, readable, forensics-focused header theme for **KDE KMail** (KF6 / Qt 6).

It adapts natively to your **KDE Plasma colors (Dark & Light)** and **exact KMail font size** — no hardcoded background colors, no tiny unreadable text — while turning hidden email headers into clear visual badges and three color-coded collapsible **Details** sections (pure HTML5, zero JavaScript). Automatically adapts to **English** and **German** based on KMail's language.

### Works Immediately After 1-Click Install (No Setup Needed)
- **Authentication & Crypto:** `SPF`, `DKIM`, `DMARC` (incl. `X-Dmarc-Test`), `ARC`, `BIMI`, `TLS 1.3` / `TLS 1.2` / `No TLS`, `S/MIME · SHA-512` / `OpenPGP` / `PGP Inline` / `Autocrypt`.
- **Spam & Privacy Radar:** SpamAssassin, Rspamd, Microsoft 365 EOP, Virus scan status, Read Receipt warning, High Priority, `Auto-Submitted`, PHP script origin.
- **Everyday Convenience:** Clickable `Unsubscribe` pill, pure-CSS multilingual attachment counter (`2 Attachments:` / `2 Anhänge:`), `Face` & `X-Face` contact avatar support, `XMPP`, `Matrix`, `GitHub`/`GitLab`, concise Mail Client badge, and 3 color-coded **Details** sections.

### Optional Forensics Power-Up (Already Included!)
Want **color country flags**, **VPN / Tor / Proxy detection**, **full hop-by-hop routes** (`7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)`), **Post-Quantum TLS chain checks** (`TLS 1.3 · PQ`), **DKIM key strength** (`RSA-2048` / `Ed25519` + weak `1024-bit` warning), **delivery transit time**, **foreign sender timezones** (`UTC-5`), **anti-spoofing warnings**, and **80+ mail providers / 40+ mail clients**?

The zero-dependency Python 3 companion filter is **already bundled inside the theme folder** (100 % DKIM / OpenPGP / S/MIME safe, 30-day local SQLite cache, works without any API key):

1. In KMail, open **Settings → Configure Filters… → New**
2. **Filter Criteria:** *Match all messages*
3. **Filter Actions:** **Pipe Through** → `/home/YOUR_USER/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`
4. **Advanced:** Enable *Apply to incoming messages* (and/or assign a shortcut for manual runs).

Full documentation, optional free `ipapi.is` key setup, and source code: **https://github.com/gerald-drissner/kmail-klarsicht**
