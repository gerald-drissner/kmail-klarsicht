# KDE Store Listing Copy (`store.kde.org`)

**Category:** `KMail Header Theme`
**Name:** `Klarsicht`
**Summary / Excerpt (for Browse Grid):**
`Clean, forensics & privacy KMail header theme in native Plasma colors & font size — SPF/DKIM/DMARC/TLS/PGP/S/MIME badges, spam radar, clickable unsubscribe, color-coded Details, plus bundled script for country flags, VPN/Tor, hop routes & anti-spoofing (EN/DE).`
**License:** `MIT`
**Author:** `Gerald Drißner (drissner.media)`
**Source / GitHub URL:** `https://github.com/gerald-drissner/kmail-klarsicht`
**Live KDE Store URL:** `https://store.kde.org/p/2385038/`
**Upload File:** `dist/klarsicht-1.0.0.tar.gz`

---

## Description (ready to paste on store.kde.org)

**Klarsicht** *(German for "clear view")* is a clean, readable, forensics-focused header theme for **KDE KMail** (KF6 / Qt 6).

It adapts natively to your **KDE Plasma colors (Dark & Light)** and **exact KMail font size** — no hardcoded background colors, no tiny unreadable text — while turning hidden email headers into clear security badges and three color-coded collapsible **Details** sections (pure HTML5, zero JavaScript). Automatically switches between **English** and **German** based on KMail's interface language.

### Works Immediately After 1-Click Install (No Setup Needed)
- **Authentication & Crypto:** `SPF`, `DKIM`, `DMARC` (incl. `X-Dmarc-Test`), `ARC`, `BIMI`, `TLS 1.3` / `TLS 1.2` / `No TLS`, `S/MIME · SHA-512` / `OpenPGP` / `PGP Inline` / `Autocrypt`.
- **Spam & Privacy Radar:** SpamAssassin, Rspamd, Microsoft 365 EOP, virus scan status, Read Receipt warning, High Priority, `Auto-Submitted`, PHP script origin.
- **Everyday Polish:** Clickable `Unsubscribe` pill, pure-CSS multilingual attachment counter (`2 Attachments:` / `2 Anhänge:`), `Face` & `X-Face` avatar support, `XMPP`, `Matrix`, `GitHub`/`GitLab`, concise Mail Client badge, and 3 color-coded **Details** sections.

### Optional Forensics Script — Easy 2-Step Setup (Already Included!)
Want **color country flags**, **full hop-by-hop routes** (`7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)`), **VPN / Tor / Proxy detection**, **Post-Quantum TLS chain checks** (`TLS 1.3 · PQ`), **DKIM key strength** (`RSA-2048` / `Ed25519` + weak `1024-bit` warning), **delivery transit time**, **foreign sender timezones** (`UTC-5`), **anti-spoofing warnings**, and **80+ mail providers / 40+ mail clients**?

No extra download, no `pip` packages, and no API key required — `kmail-mailmeta.py` is **already bundled inside the installed theme folder** (Python 3 stdlib only, 100 % DKIM/OpenPGP/S/MIME safe, 30-day local SQLite cache):

**Step 1 — Open Konsole (Terminal) and copy-paste these 2 lines:**
```
chmod +x ~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py
realpath ~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py
```
Copy the full path printed in your terminal (e.g. `/home/alex/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`).

**Step 2 — Add the Filter in KMail (Click by Click):**
1. Open **Settings → Configure Filters…** *(DE: Einstellungen → Filter einrichten…)*
2. Click **New** *(Neu)* and name it `Klarsicht Forensics`
3. **Filter Criteria** *(Filterkriterien)*: select **Match all messages** *(Auf alle Nachrichten anwenden)*
4. **Filter Actions** *(Filteraktionen)*: choose **Pipe Through** *(Durch Programm leiten)* and **paste the path** from Step 1
5. Switch to the **Advanced** tab *(Erweitert)*:
   - Tick **Apply this filter to incoming messages** *(Auf eingehende Nachrichten anwenden)*
   - Tick **Apply this filter on manual filtering** *(Auf manuelle Filterung anwenden)* and assign a shortcut like `Ctrl+Shift+M`
6. Click **OK** — done!

**Test immediately:** Select any email in KMail and press your shortcut (or **Message → Apply Filter → Klarsicht Forensics**). Country flags, hop route, VPN/Tor badge, and delivery time appear right away!

*(Optional: For even deeper commercial VPN/Tor detection, register a free key at ipapi.is and run `~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py --set-ipapi-key YOUR_KEY`.)*

Full documentation (English & German) & source code:
https://github.com/gerald-drissner/kmail-klarsicht
