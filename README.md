<p align="center">
  <img src="assets/klarsicht-logo.png" alt="Klarsicht — KMail Header Theme" width="220" />
</p>

<h1 align="center">Klarsicht</h1>

<p align="center">
  <strong>Forensics &amp; Privacy Header Theme for KDE KMail</strong><br/>
  <a href="https://store.kde.org/p/2385038/">KDE Store (1-Click Install)</a> ·
  <a href="https://github.com/gerald-drissner/kmail-klarsicht/releases/latest">Latest Release</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <strong>English</strong>
</p>

**Klarsicht** *(German for "clear view")* is a clean, high-readability header theme for **KDE KMail** (KF6 / Qt 6). It uses your native **KDE Plasma colors and font size** — no hardcoded background colors, no shrunk text — and turns opaque email headers into clear security, transport, and routing signals at a glance.

It works immediately after 1-click installation from the KDE Store, and ships with an **optional, zero-dependency Python companion filter** (`kmail-mailmeta.py`) for country flags, VPN/Tor detection, full hop routes, Post-Quantum TLS inspection, and anti-spoofing.

Automatically adapts to **German** and **English** based on KMail's interface language (and uses KMail's native translations for address fields and attachments across all 40+ KDE languages).

---

## Screenshots

### Dark Theme (Breeze / Custom Plasma Dark) + Expanded Details
![Klarsicht Dark Theme with expanded technical details](screenshots/klarsicht-dark-details-en.png)

### Light Theme (Breeze Light)
![Klarsicht Light Theme](screenshots/klarsicht-light-en.png)

### Anti-Spoofing, VPN & Delay Warnings
![Klarsicht Anti-Spoofing and VPN Warning](screenshots/klarsicht-warning-dark-en.png)

### German UI (Automatic via KMail Locale)
![Klarsicht German Dark Theme](screenshots/klarsicht-dark-details-de.png)

---

## What Works Out of the Box vs. Optional Forensics Filter

| Feature | Theme Only (1-Click Install) | + Optional `kmail-mailmeta.py` Filter |
| --- | :---: | :---: |
| Native KDE Plasma colors (Dark & Light) & exact KMail font size | ✓ | ✓ |
| Full-width layout, soft inverse `From:` chip, pure-CSS attachment counter | ✓ | ✓ |
| `SPF`, `DKIM`, `DMARC` (incl. `X-Dmarc-Test`), `ARC`, `BIMI` badges | ✓ | ✓ |
| `S/MIME · SHA-512` / `OpenPGP` / `PGP Inline` / `Autocrypt` badges | ✓ | ✓ |
| SpamAssassin, Rspamd, M365 EOP & ClamAV spam/virus radar | ✓ | ✓ |
| Read receipt radar, High Priority, Auto-Submitted, PHP script, `Face`/`X-Face`, `XMPP`, `Matrix` | ✓ | ✓ |
| Clickable `Unsubscribe` pill (`List-Unsubscribe`) | Single URL | Any multi-URL header |
| 3 color-coded collapsible **Details** sections (pure HTML5, zero JS) | ✓ | ✓ |
| **Origin country flag, city & ASN** (`🇺🇸 US · Redmond`) | — | ✓ |
| **Full server hop route & country path** (`7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)`) | Last hop only | ✓ |
| **VPN / Tor / Proxy / Abuse / Cloud / Mobile / ISP classification** | — | ✓ |
| **Full-chain Post-Quantum TLS** (`TLS 1.3 · PQ`, e.g. `X25519MLKEM768`) & plaintext-hop warning | Last hop only | ✓ |
| **DKIM key strength** (`RSA-2048` / `Ed25519` + weak `1024-bit` / `SHA-1` warning) | — | ✓ |
| **Delivery transit time** & **foreign sender timezone** (`UTC-5` anti-phishing chip) | — | ✓ |
| **Anti-Spoofing alert banner** (forged display name, `Reply-To` / `Return-Path` mismatch) | — | ✓ |
| **80+ mail providers & 40+ mail clients** (incl. FairEmail, SimpleLogin, GMX, WEB.DE, Spark, M365) | Basic | ✓ |

---

## Installation

### Option A: 1-Click Install via KDE Store (Recommended)

1. In KMail, open **View → Headers → Download New Themes…**
2. Search for **Klarsicht** (or visit [store.kde.org/p/2385038](https://store.kde.org/p/2385038/)) and click **Install**.
3. Restart KMail and select **View → Headers → Klarsicht**.

### Option B: Install from GitHub / Release Archive

```bash
git clone https://github.com/gerald-drissner/kmail-klarsicht.git
cd kmail-klarsicht
./install.sh
```

Or from a downloaded release tarball:

```bash
tar -xzf klarsicht-1.0.2.tar.gz
cd klarsicht
./install.sh
```

Restart KMail and choose **View → Headers → Klarsicht**.

---

## Enabling the Optional Forensics Script (`kmail-mailmeta.py`) — Beginner-Friendly Guide (All Linux Distros)

The Klarsicht theme works on its own right after installation. To also unlock **color country flags**, **full hop routes** (`🇺🇸 US → 🇮🇪 IE → 🇩🇪 DE`), **VPN / Tor detection**, **Post-Quantum TLS chain checks**, **DKIM key strength**, **transit time**, **foreign timezone radar**, **anti-spoofing warnings**, and **80+ mail providers**, follow these simple steps — **no Linux expertise needed**!

You do **not** need extra downloads or `pip` packages — `kmail-mailmeta.py` is **already included in the theme folder** and uses only Python 3 (pre-installed on every Linux desktop).

### Step 1: Run One Command in the Terminal (10 Seconds)

1. Open your terminal app (on KDE Plasma: press the **Super / Windows key**, type **`Konsole`**, and press **Enter**).
2. Copy the command below, paste it into Konsole (**`Ctrl+Shift+V`** or right-click → *Paste*), and press **Enter**:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   *(If you cloned from GitHub instead of installing via the KDE Store, run `./install.sh` inside the cloned folder instead.)*

   **What this does:**
   - Installs `~/.local/bin/kmail-mailmeta.py` and creates a ready-to-import filter file named **`klarsicht-kmail-filter.ini`** right in your Home folder (with your exact path pre-filled).
   - **Interactively asks for an optional free `ipapi.is` API key** right in the terminal: press **Enter** to skip (everything already works without a key!), type **`o` + Enter** to open `https://ipapi.is/app/` directly in your browser, or paste your key to save and live-test it automatically! *(Pass `--non-interactive` to skip the prompt.)*

### Step 2: Import the Filter into KMail (2 Clicks, Zero Typing)

1. Open **KMail** and go to **Settings → Configure Filters…** *(German: Einstellungen → Filter einrichten…)*
2. Click **Import…** *(Importieren…)* at the bottom → select **KMail filters** *(KMail-Filter)*.
3. Pick the file **`klarsicht-kmail-filter.ini`** in your Home folder → click **OK**.
4. Click **OK** again to save and close the Filters window.

Everything is pre-configured automatically: *Match all messages*, *Pipe Through* with your exact path, automatic filtering on new incoming emails, manual shortcut **`Ctrl+Shift+M`**, and *Stop processing here* **unchecked** so all your existing sorting filters keep working!

### Step 3: Test It Right Away (2 Seconds)

- **New incoming emails** are analyzed automatically from now on.
- **Older emails already in your inbox:** click any email (or select several) and press **`Ctrl+Shift+M`** (or **Message → Apply Filter → Klarsicht Forensics**). Country flags, hop route, network/VPN badge, and transit time appear immediately!

<details>
<summary><strong>Alternative: Create the KMail Filter Manually (Click by Click)</strong></summary>

1. Print your exact script path in Konsole:
   ```bash
   realpath ~/.local/bin/kmail-mailmeta.py
   ```
2. In KMail, open **Settings → Configure Filters…** *(DE: Einstellungen → Filter einrichten…)*
3. Click **New** *(Neu)* at the bottom left and name it **`Klarsicht Forensics`**.
4. Under **Filter Criteria** *(Filterkriterien)*, select **Match all messages** *(Auf alle Nachrichten anwenden)*.
5. Under **Filter Actions** *(Filteraktionen)*, pick **Pipe Through** *(Durch Programm leiten)* and paste the path from step 1.
6. Open the **Advanced** tab *(Erweitert)*:
   - Check **Apply this filter to incoming messages** *(Auf eingehende Nachrichten anwenden)*
   - Check **Apply this filter on manual filtering** *(Auf manuelle Filterung anwenden)* and assign a shortcut like `Ctrl+Shift+M`
   - **Uncheck** *If this filter matches, stop processing here* *(Bei Zutreffen dieses Filters Bearbeitung hier anhalten)* so your other sorting filters still run!
7. Click **OK** to save.

</details>

---

### Step 4 (Optional, Recommended): Add a Free `ipapi.is` API Key for Deepest VPN / Tor Detection (60 Seconds)

> **Do I need an API key?** **No!** Country flags, cities, ASN, full hop routes, Post-Quantum TLS, DKIM key strength, transit time, anti-spoofing, and basic VPN/Tor/Hosting detection already work **completely without an API key** (via `ip-api.com`, `ipwho.is`, and local ASN heuristics).

However, if you want **maximum accuracy** for commercial VPNs (showing the exact provider like *Mullvad* or *NordVPN*), Tor exit nodes, residential proxies, and known abuser IPs, adding a **free `ipapi.is` key** takes 60 seconds — **no credit card required**, permanently free with **1,000 lookups/day** (and because every IP is cached locally for 30 days, that easily covers tens of thousands of emails):

1. Open **[https://ipapi.is/app/](https://ipapi.is/app/)** in your browser (or simply type **`o` + Enter** when `install.sh` asks!) and create a free account (email + password, no credit card).
2. After signing in, open your **Dashboard / API Keys** section and copy your personal API key (a short string of letters and numbers).
3. Paste your key directly into the **`install.sh`** prompt — it saves the key locally and runs an automatic live verification right away!
   *(Or add/change it anytime later via terminal:)*
   ```bash
   ~/.local/bin/kmail-mailmeta.py --set-ipapi-key PASTE_YOUR_KEY_HERE
   ```
   *(Your key stays strictly local on your computer in `~/.config/kmail-mailmeta/config.json` and is never shared anywhere else.)*
4. **Verify anytime (optional 2-second check):**
   ```bash
   ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100
   ```
   If the output shows `"source": "ipapi.is"` and `"country": "Ireland"`, you're all set! Press **`Ctrl+Shift+M`** on any email in KMail to refresh it with the upgraded lookup.

> **Is this script safe?** Yes — **100 % DKIM, OpenPGP & S/MIME safe**. Original headers and message body bytes are never modified; it only prepends `X-MailMeta-*` headers. Every IP is cached locally for 30 days in `~/.cache/kmail-mailmeta/cache.sqlite`, with short timeouts so KMail never freezes even without internet.

*(Recommended bonus in KMail: also turn on KMail's built-in cryptographic DKIM check under **Settings → Configure KMail → Plugins → Message Viewer → DKIM Check**.)*

### CLI Options & Offline Mode

```bash
# Test a single IP lookup
kmail-mailmeta.py --test-ip 52.101.84.100

# Inspect generated headers for a raw .eml without modifying it
kmail-mailmeta.py --dry-run < message.eml

# Override output language (default: auto from system locale)
kmail-mailmeta.py --lang en --dry-run < message.eml

# Cache stats / clear cache
kmail-mailmeta.py --cache-stats
kmail-mailmeta.py --clear-cache
```

You can also run 100 % offline with a local MaxMind/DB-IP `.mmdb` file by editing `~/.config/kmail-mailmeta/config.json`:

```json
{
  "mode": "offline",
  "lang": "auto",
  "ipapi_is_key": "",
  "mmdb_path": "/path/to/GeoLite2-City.mmdb",
  "lookup_all_hops": true
}
```

---

## Requirements

- **KDE KMail** (KF6 / Qt 6 WebEngine)
- For color country flags: any standard color emoji font such as `fonts-noto-color-emoji` (pre-installed on most Linux desktops)
- For the optional companion filter: **Python 3.9+** (standard library only)

---

## Author & License

Created by **Gerald Drißner** ([drissner.media](https://drissner.media)).
Released under the **[MIT License](LICENSE)** — free to use, share, fork, and customize.
