<p align="center">
  <img src="assets/klarsicht-logo.png" alt="Klarsicht — KMail Header Theme" width="220" />
</p>

<h1 align="center">Klarsicht</h1>

<p align="center">
  <strong>Sicherheits- &amp; Forensik-Vorspann für KDE KMail</strong><br/>
  <a href="https://store.kde.org/p/2385038/">KDE Store</a> ·
  <a href="https://github.com/gerald-drissner/kmail-klarsicht/releases/latest">Aktuelles Release</a> ·
  <strong>Deutsch</strong> ·
  <a href="README.md">English</a>
</p>

**Klarsicht** ist ein Vorspann-Design für **KDE KMail** (KF6 / Qt 6). Es übernimmt die Farben und Schriftgröße von KDE Plasma, liest Sicherheits- und Routing-Daten direkt aus dem E-Mail-Header und wechselt automatisch zwischen Deutsch und Englisch.

---

## Einrichtung in 3 Schritten

### 1. Theme in KMail installieren
1. In KMail öffnen: **Ansicht → Vorspann → Neue Designs herunterladen…**
2. Nach **Klarsicht** suchen und **Installieren** klicken.
3. KMail neu starten und **Ansicht → Vorspann → Klarsicht** wählen.

*Dir reicht das klare Design mit SPF, DKIM, DMARC, TLS, S/MIME, OpenPGP, Spam-Radar und Details?* **Dann bist du schon fertig.** Du brauchst weder Terminal noch Skript noch Filter.

### 2. Mitgeliefertes Skript starten (optional — für Länderflaggen, Hop-Routen, VPN/Tor & Anti-Spoofing)
**Konsole** öffnen *(Super-/Windows-Taste drücken, `Konsole` tippen, Enter)* und diesen einen Befehl ausführen:

```bash
bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
```

Das Skript installiert `~/.local/bin/kmail-mailmeta.py`, erzeugt eine fertige Filterdatei unter `~/klarsicht-kmail-filter.ini` und fragt nach einem optionalen kostenlosen **ipapi.is**-API-Key:

- **Für genaueste VPN-, Tor-, Proxy- & Abuse-Erkennung:** **`o` + Enter** tippen, um `https://ipapi.is/app/` direkt im Browser zu öffnen (Gratis-Konto ohne Kreditkarte, 1.000 Abfragen/Tag), Key aus dem Dashboard kopieren und in Konsole einfügen. Das Skript speichert ihn lokal und prüft die Verbindung sofort.
- **Ohne API-Key:** Einfach **Enter** drücken. Länderflaggen, Stadt, volle Hop-Routen, Post-Quanten-TLS, DKIM-Schlüsselstärke, Zustellzeit, fremde Absender-Zeitzonen, Anti-Spoofing und Basis-VPN/Tor-Erkennung laufen auch ohne Key.

### 3. Filter in KMail importieren (nach Schritt 2 erforderlich)
Wenn du Schritt 2 ausgeführt hast — **auch wenn du den API-Key übersprungen hast** —, importiere einmalig die Filterdatei, damit KMail das Skript auf Mails anwendet:

1. In KMail öffnen: **Einstellungen → Filter einrichten…**
2. Auf **Importieren…** klicken → **KMail-Filter** wählen.
3. Im Home-Ordner **`klarsicht-kmail-filter.ini`** auswählen → **OK** → noch einmal **OK**.

Neue E-Mails laufen ab sofort automatisch durch das Skript. Für ältere Mails im Posteingang: markieren und **`Strg+Umschalt+M`** drücken.

---

## Screenshots

### Dark Theme + aufgeklappte Details (Deutsch)
![Klarsicht Dark Theme mit aufgeklappten Details](screenshots/klarsicht-dark-details-de.png)

### Light Theme (Breeze Light)
![Klarsicht Light Theme](screenshots/klarsicht-light-en.png)

### Anti-Spoofing-, VPN- & Verzögerungs-Warnungen
![Klarsicht Anti-Spoofing und VPN-Warnung](screenshots/klarsicht-warning-dark-en.png)

---

## Was Klarsicht anzeigt

| Funktion | Nur Theme (Schritt 1) | + Filter-Skript (Schritte 2 & 3) |
| --- | :---: | :---: |
| Native KDE-Plasma-Farben (Dark & Light) & originale KMail-Schriftgröße | ✓ | ✓ |
| Volle Breite, ruhiges `Von:`-Chip, reiner CSS-Anhang-Zähler (`2 Anhänge:`) | ✓ | ✓ |
| `SPF`, `DKIM`, `DMARC` (inkl. `X-Dmarc-Test`), `ARC`, `BIMI` | ✓ | ✓ |
| `S/MIME · SHA-512`, `OpenPGP`, `PGP Inline`, `Autocrypt` | ✓ | ✓ |
| SpamAssassin, Rspamd, M365 EOP & ClamAV Spam-/Viren-Badges | ✓ | ✓ |
| Lesebestätigungs-Warnung, Dringend, Auto-Submitted, PHP-Skript, `Face`/`X-Face`, `XMPP`, `Matrix` | ✓ | ✓ |
| Klickbarer `Abmelden`-Link (`List-Unsubscribe`) | Einzel-URL | Beliebige Multi-URL-Header |
| 3 farbcodierte, aufklappbare **Details**-Bereiche (HTML5, ohne JavaScript) | ✓ | ✓ |
| **Origin-Landesflagge, Stadt & ASN** (`🇩🇪 DE · Berlin`, `🇦🇹 AT · Wien`) | — | ✓ |
| **Volle Hop-Route & Länder-Reiseweg** (`7 Stationen (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)`) | Nur letzter Hop | ✓ |
| **VPN / Tor / Proxy / Abuse / Cloud / Mobilfunk / ISP** *(am tiefsten mit kostenlosem `ipapi.is`-Key)* | — | ✓ |
| **Post-Quanten-TLS** (`TLS 1.3 · PQ` mit Quanten-Symbol, z. B. `X25519MLKEM768` / `ML-KEM` / `Kyber`) & Klartext-Warnung | Nur letzter Hop | ✓ |
| **DKIM-Schlüsselstärke** (`RSA-2048` / `Ed25519` + Warnung bei `1024-Bit` / `SHA-1`) | — | ✓ |
| **Echte Zustellzeit** & **fremde Absender-Zeitzone** (`UTC-5` Anti-Phishing-Chip) | — | ✓ |
| **Anti-Spoofing-Warnleiste** (fremde Adresse im Namen, abweichende `Reply-To`/`Return-Path`-Domain) | — | ✓ |
| **80+ Mail-Provider & 40+ Clients** (Proton Mail, Tuta Mail, Posteo, Mailbox.org, Fastmail, SimpleLogin, GMX, WEB.DE, FairEmail, Spark, M365) | Basis | ✓ |

---

## Wie es arbeitet & Datenschutz

- **Keine Zusatzpakete:** `kmail-mailmeta.py` liegt direkt im Theme-Ordner und nutzt nur die Python-3-Standardbibliothek. Kein `pip`, keine weiteren Downloads.
- **DKIM-, OpenPGP- & S/MIME-sicher:** Original-Header und Mail-Inhalt bleiben bytegenau unverändert. Das Skript stellt lediglich `X-MailMeta-*`-Header voran.
- **Schnell & offline-tauglich:** Jede abgefragte IP wird 30 Tage lokal in `~/.cache/kmail-mailmeta/cache.sqlite` zwischengespeichert. Knappe Timeouts sorgen dafür, dass KMail auch ohne Netz nicht hängt.
- **Bestehende Filter bleiben unberührt:** Bei der importierten Regel ist *Bearbeitung hier anhalten* ausgeschaltet — deine bisherigen Sortierfilter laufen normal weiter.
- **Lokaler Key:** Ein optionaler `ipapi.is`-Key liegt ausschließlich lokal in `~/.config/kmail-mailmeta/config.json`.
- **Zusatztipp:** Aktiviere in KMail unter **Einstellungen → KMail einrichten → Module → Nachrichtenvorschau → DKIM-Prüfung** das interne DKIM-Modul.

---

## Manuelle Installation, Terminal-Befehle & Offline-Modus

<details>
<summary><strong>Installation über GitHub oder Release-Archiv</strong></summary>

```bash
git clone https://github.com/gerald-drissner/kmail-klarsicht.git
cd kmail-klarsicht
./install.sh
```

Oder aus dem heruntergeladenen Archiv:

```bash
tar -xzf klarsicht-1.0.3.tar.gz
cd klarsicht
./install.sh
```

Mit `--non-interactive` (oder `-y`) überspringt das Skript die interaktive Key-Abfrage.

</details>

<details>
<summary><strong>KMail-Filter manuell anlegen (ohne Import)</strong></summary>

1. Genauen Pfad in Konsole ausgeben:
   ```bash
   realpath ~/.local/bin/kmail-mailmeta.py
   ```
2. In KMail: **Einstellungen → Filter einrichten… → Neu** (Name: `Klarsicht Forensik`).
3. **Filterkriterien:** **Auf alle Nachrichten anwenden**.
4. **Filteraktionen:** **Durch Programm leiten** → Pfad aus Schritt 1 einfügen.
5. Reiter **Erweitert**:
   - **Auf eingehende Nachrichten anwenden** anhaken
   - **Auf manuelle Filterung anwenden** anhaken und `Strg+Umschalt+M` vergeben
   - **Haken entfernen** bei *Bei Zutreffen dieses Filters Bearbeitung hier anhalten*
6. Mit **OK** speichern.

</details>

<details>
<summary><strong>Terminal-Befehle & Offline-Modus (MMDB)</strong></summary>

```bash
# Kostenlosen ipapi.is-Key jederzeit nachtragen oder ändern
~/.local/bin/kmail-mailmeta.py --set-ipapi-key DEIN_KEY

# Einzelne IP prüfen
~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100

# Roh-Mail testen ohne Veränderung
~/.local/bin/kmail-mailmeta.py --dry-run < mail.eml

# Sprache gezielt wählen (Standard: automatisch aus System-Locale)
~/.local/bin/kmail-mailmeta.py --lang de --dry-run < mail.eml

# ~/klarsicht-kmail-filter.ini neu erzeugen
~/.local/bin/kmail-mailmeta.py --export-filter

# Cache prüfen / leeren
~/.local/bin/kmail-mailmeta.py --cache-stats
~/.local/bin/kmail-mailmeta.py --clear-cache
```

Für 100 % Offline-Betrieb mit einer lokalen MaxMind-/DB-IP-`.mmdb`-Datei in `~/.config/kmail-mailmeta/config.json`:

```json
{
  "mode": "offline",
  "lang": "auto",
  "ipapi_is_key": "",
  "mmdb_path": "/pfad/zu/GeoLite2-City.mmdb",
  "lookup_all_hops": true
}
```

</details>

---

## Voraussetzungen, Autor & Lizenz

- **KDE KMail** (KF6 / Qt 6 WebEngine), Farb-Emoji-Schrift (z. B. `fonts-noto-color-emoji`) und **Python 3.9+** für das optionale Filter-Skript.
- Erstellt von **Gerald Drißner** ([drissner.media](https://drissner.media)) · Veröffentlicht unter der **[MIT-Lizenz](LICENSE)**.
