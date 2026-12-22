<p align="center">
  <img src="assets/klarsicht-logo.png" alt="Klarsicht — KMail Header Theme" width="220" />
</p>

<h1 align="center">Klarsicht</h1>

<p align="center">
  <strong>Security &amp; Forensics Header Theme for KDE KMail</strong><br/>
  <a href="https://store.kde.org/p/2385038/">KDE Store</a> ·
  <a href="https://github.com/gerald-drissner/kmail-klarsicht/releases/latest">Latest Release</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <strong>English</strong>
</p>

**Klarsicht** *(German for "clear view")* is a header theme for **KDE KMail** (KF6 / Qt 6). It follows your KDE Plasma colors and font size, reads authentication and routing headers directly from incoming emails, and switches automatically between English and German.

---

## Setup in 3 Steps

### 1. Install the Theme in KMail
1. Open **View → Headers → Download New Themes…** *(DE: Ansicht → Vorspann → Neue Designs herunterladen…)*
2. Search for **Klarsicht** and click **Install**.
3. Restart KMail and select **View → Headers → Klarsicht**.

*Only want the clean header design with SPF, DKIM, DMARC, TLS, S/MIME, OpenPGP, spam radar, and Details?* **Stop here.** You do not need the terminal, the script, or any filter.

### 2. Run the Bundled Script (Optional — for Flags, Hop Routes, VPN/Tor & Anti-Spoofing)
Open **Konsole** *(press Super/Windows, type `Konsole`, hit Enter)* and run:

```bash
bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
```

The script installs `~/.local/bin/kmail-mailmeta.py`, creates a ready-to-import filter file at `~/klarsicht-kmail-filter.ini`, and asks for an optional free **ipapi.is** API key:

- **Want the deepest VPN, Tor, Proxy & Abuse detection?** Type **`o` + Enter** to open `https://ipapi.is/app/` in your browser (free account, no credit card, 1,000 lookups/day), copy your key from the dashboard, and paste it into Konsole. The script saves it locally and runs a live test.
- **No API key?** Just press **Enter** to skip. Country flags, cities, full hop routes, Post-Quantum TLS, DKIM key strength, transit time, foreign timezones, anti-spoofing, and basic VPN/Tor detection all work without a key.

### 3. Import the Filter into KMail (Required After Step 2)
If you ran Step 2 — **even if you skipped the API key** — import the filter once so KMail actually sends emails through the script:

1. In KMail, open **Settings → Configure Filters…** *(DE: Einstellungen → Filter einrichten…)*
2. Click **Import…** *(Importieren…)* → choose **KMail filters** *(KMail-Filter)*.
3. Select **`klarsicht-kmail-filter.ini`** in your Home folder → click **OK** → click **OK** again.

New emails are checked automatically from now on. For older emails already in your inbox, select them and press **`Ctrl+Shift+M`**.

---

## Screenshots

### Dark Theme (Plasma Dark) + Expanded Details
![Klarsicht Dark Theme with expanded technical details](screenshots/klarsicht-dark-details-en.png)

### Light Theme (Breeze Light)
![Klarsicht Light Theme](screenshots/klarsicht-light-en.png)

### Anti-Spoofing, VPN & Delay Warnings
![Klarsicht Anti-Spoofing and VPN Warning](screenshots/klarsicht-warning-dark-en.png)

### German Interface (Automatic via KMail Locale)
![Klarsicht German Dark Theme](screenshots/klarsicht-dark-details-de.png)

---

## What Klarsicht Shows

| Feature | Theme Only (Step 1) | + Filter Script (Steps 2 & 3) |
| --- | :---: | :---: |
| Native KDE Plasma colors (Dark & Light) & KMail font size | ✓ | ✓ |
| Full-width layout, soft `From:` chip, pure-CSS attachment counter | ✓ | ✓ |
| `SPF`, `DKIM`, `DMARC` (incl. `X-Dmarc-Test`), `ARC`, `BIMI` | ✓ | ✓ |
| `S/MIME · SHA-512`, `OpenPGP`, `PGP Inline`, `Autocrypt` | ✓ | ✓ |
| SpamAssassin, Rspamd, M365 EOP & ClamAV spam/virus badges | ✓ | ✓ |
| Read receipt warning, High Priority, Auto-Submitted, PHP script, `Face`/`X-Face`, `XMPP`, `Matrix` | ✓ | ✓ |
| Clickable `Unsubscribe` link (`List-Unsubscribe`) | Single URL | Any multi-URL header |
| 3 color-coded collapsible **Details** sections (HTML5, no JavaScript) | ✓ | ✓ |
| **Origin country flag, city & ASN** (`🇩🇪 DE · Berlin`, `🇺🇸 US · Redmond`) | — | ✓ |
| **Full hop route & country path** (`7 hops (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)`) | Last hop only | ✓ |
| **VPN / Tor / Proxy / Abuse / Cloud / Mobile / ISP** *(deepest with free `ipapi.is` key)* | — | ✓ |
| **Post-Quantum TLS** (`TLS 1.3 · PQ` with quantum icon, e.g. `X25519MLKEM768` / `ML-KEM` / `Kyber`) & plaintext-hop warning | Last hop only | ✓ |
| **DKIM key strength** (`RSA-2048` / `Ed25519` + weak `1024-bit` / `SHA-1` warning) | — | ✓ |
| **Delivery transit time** & **foreign sender timezone** (`UTC-5` anti-phishing chip) | — | ✓ |
| **Anti-Spoofing alert bar** (forged display name, `Reply-To` / `Return-Path` mismatch) | — | ✓ |
| **80+ mail providers & 40+ clients** (Proton Mail, Tuta Mail, Posteo, Mailbox.org, Fastmail, SimpleLogin, GMX, WEB.DE, FairEmail, Spark, M365) | Basic | ✓ |

---

## How It Works & Privacy

- **Zero external dependencies:** `kmail-mailmeta.py` is bundled right inside the theme folder and uses only the Python 3 standard library. No `pip install`, no extra downloads.
- **DKIM, OpenPGP & S/MIME safe:** The filter never touches original headers or message body bytes. It only prepends `X-MailMeta-*` headers.
- **Fast & offline-safe:** Every IP lookup is cached locally for 30 days in `~/.cache/kmail-mailmeta/cache.sqlite`. Tight HTTP timeouts keep KMail responsive even without internet.
- **Existing KMail filters stay intact:** The imported filter has *Stop processing here* turned off, so your sorting rules keep running normally.
- **Local configuration:** An optional `ipapi.is` key stays strictly in `~/.config/kmail-mailmeta/config.json`.
- **Bonus tip:** Turn on KMail's built-in cryptographic DKIM check under **Settings → Configure KMail → Plugins → Message Viewer → DKIM Check**.

---

## Manual Install, CLI & Offline Mode

<details>
<summary><strong>Install from GitHub or Release Archive</strong></summary>

```bash
git clone https://github.com/gerald-drissner/kmail-klarsicht.git
cd kmail-klarsicht
./install.sh
```

Or from a downloaded archive:

```bash
tar -xzf klarsicht-1.0.3.tar.gz
cd klarsicht
./install.sh
```

Pass `--non-interactive` (or `-y`) to skip the API-key prompt in automated setups.

</details>

<details>
<summary><strong>Create the KMail Filter Manually (Without Import)</strong></summary>

1. Print your exact script path in Konsole:
   ```bash
   realpath ~/.local/bin/kmail-mailmeta.py
   ```
2. In KMail: **Settings → Configure Filters… → New** (name: `Klarsicht Forensics`).
3. **Filter Criteria:** **Match all messages**.
4. **Filter Actions:** **Pipe Through** → paste the path from step 1.
5. **Advanced** tab:
   - Check **Apply this filter to incoming messages**
   - Check **Apply this filter on manual filtering** and assign `Ctrl+Shift+M`
   - **Uncheck** *If this filter matches, stop processing here*
6. Click **OK**.

</details>

<details>
<summary><strong>CLI Commands & 100 % Offline MMDB Mode</strong></summary>

```bash
# Save or update a free ipapi.is key anytime
~/.local/bin/kmail-mailmeta.py --set-ipapi-key YOUR_KEY

# Test a single IP lookup
~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100

# Inspect generated headers for a raw .eml without modifying it
~/.local/bin/kmail-mailmeta.py --dry-run < message.eml

# Override output language (default: auto from system locale)
~/.local/bin/kmail-mailmeta.py --lang en --dry-run < message.eml

# Re-generate ~/klarsicht-kmail-filter.ini
~/.local/bin/kmail-mailmeta.py --export-filter

# Cache stats / clear cache
~/.local/bin/kmail-mailmeta.py --cache-stats
~/.local/bin/kmail-mailmeta.py --clear-cache
```

To run 100 % offline with a local MaxMind / DB-IP `.mmdb` file, edit `~/.config/kmail-mailmeta/config.json`:

```json
{
  "mode": "offline",
  "lang": "auto",
  "ipapi_is_key": "",
  "mmdb_path": "/path/to/GeoLite2-City.mmdb",
  "lookup_all_hops": true
}
```

</details>

---

## Requirements, Author & License

- **KDE KMail** (KF6 / Qt 6 WebEngine), color emoji font (e.g. `fonts-noto-color-emoji`), and **Python 3.9+** for the optional filter script.
- Created by **Gerald Drißner** ([drissner.media](https://drissner.media)) · Released under the **[MIT License](LICENSE)**.
