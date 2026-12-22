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
tar -xzf klarsicht-1.0.0.tar.gz
cd klarsicht
./install.sh
```

Restart KMail and choose **View → Headers → Klarsicht**.

---

## Enabling the Optional Forensics Script (`kmail-mailmeta.py`) — Step-by-Step

The Klarsicht theme works on its own right after installation. To also unlock **color country flags**, **full hop routes** (`🇺🇸 US → 🇮🇪 IE → 🇩🇪 DE`), **VPN / Tor detection**, **Post-Quantum TLS chain checks**, **DKIM key strength**, **transit time**, **foreign timezone radar**, **anti-spoofing warnings**, and **80+ mail providers**, enable the companion script in **2 quick steps**.

You do **not** need to download anything extra, install Python packages (`pip`), or sign up for an API key — `kmail-mailmeta.py` is **already bundled inside the theme folder** and uses only the Python 3 standard library.

### Step 1 — Make the Script Executable & Copy Its Exact Path

Open a terminal (Konsole) and paste these two lines:

- **If you installed Klarsicht via the KDE Store (1-Click):**
  ```bash
  chmod +x ~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py
  realpath ~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py
  ```
- **If you installed Klarsicht via `./install.sh` (GitHub):**
  ```bash
  realpath ~/.local/bin/kmail-mailmeta.py
  ```

Copy the path printed in your terminal (for example `/home/alex/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`).

### Step 2 — Connect It as a KMail Filter (Click by Click)

1. In KMail, open **Settings → Configure Filters…** *(German: Einstellungen → Filter einrichten…)*
2. Click **New** *(Neu)* at the bottom left and name the filter **`Klarsicht Forensics`**.
3. Under **Filter Criteria** *(Filterkriterien)*, select **Match all messages** *(Auf alle Nachrichten anwenden)*.
4. Under **Filter Actions** *(Filteraktionen)*, pick **Pipe Through** *(Durch Programm leiten)* from the dropdown and **paste the exact path** from Step 1 into the text field.
5. Open the **Advanced** tab *(Erweitert)*:
   - Check **Apply this filter to incoming messages** *(Auf eingehende Nachrichten anwenden)* — every new email will now be analyzed automatically.
   - Check **Apply this filter on manual filtering** *(Auf manuelle Filterung anwenden)* and assign a **Shortcut** *(Tastenkürzel)* such as `Ctrl+Shift+M` so you can also analyze older emails with one keypress.
6. Click **OK** to save.

### Step 3 — Test It Immediately (2 Seconds)

Click any email in your inbox and press your shortcut (or choose **Message → Apply Filter → Klarsicht Forensics**). Country flags, hop route, network/VPN badge, and delivery time appear instantly!

> **Is it safe?** Yes — 100 % **DKIM, OpenPGP & S/MIME safe**. The script never alters original headers or message body bytes; it only prepends `X-MailMeta-*` headers. Every IP is cached locally for 30 days in `~/.cache/kmail-mailmeta/cache.sqlite`, with short timeouts so KMail never hangs even offline.

*(Recommended bonus in KMail: also turn on KMail's built-in cryptographic DKIM check under **Settings → Configure KMail → Plugins → Message Viewer → DKIM Check**.)*

### Optional: Even Deeper VPN / Tor Detection (Free `ipapi.is` Key)

Out of the box, Klarsicht works without any API key (using `ip-api.com`, `ipwho.is`, and local VPN/Tor ASN heuristics). If you want deeper commercial VPN, Tor, Proxy, and Abuse detection (1,000 free lookups/day, cached locally for 30 days), grab a free key at [ipapi.is](https://ipapi.is) and save it locally with one command:

```bash
~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py --set-ipapi-key YOUR_FREE_KEY
```

*(If installed via `./install.sh`, you can also call `~/.local/bin/kmail-mailmeta.py --set-ipapi-key YOUR_FREE_KEY`. Your key stays strictly local in `~/.config/kmail-mailmeta/config.json`.)*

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
