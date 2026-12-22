<p align="center">
  <img src="assets/klarsicht-logo.png" alt="Klarsicht — KMail Header Theme" width="220" />
</p>

<h1 align="center">Klarsicht</h1>

<p align="center">
  <strong>Forensik- &amp; Privacy-Vorspann-Theme für KDE KMail</strong><br/>
  <a href="https://store.kde.org/p/2385038/">KDE Store (1-Klick-Install)</a> ·
  <a href="https://github.com/gerald-drissner/kmail-klarsicht/releases/latest">Aktuelles Release</a> ·
  <strong>Deutsch</strong> ·
  <a href="README.md">English</a>
</p>

**Klarsicht** ist ein klares, gut lesbares Vorspann-Design für **KDE KMail** (KF6 / Qt 6). Es nutzt deine **nativen KDE-Plasma-Farben und die exakt eingestellte KMail-Schriftgröße** — ohne künstlich geschrumpfte Schrift, ohne starre Fremdfarben — und macht verborgene Sicherheits-, Krypto- und Routing-Daten aus dem E-Mail-Header sofort sichtbar.

Das Theme funktioniert direkt nach der 1-Klick-Installation über den KDE Store und bringt zusätzlich ein **optionales, abhängigkeitsfreies Python-Filter-Skript** (`kmail-mailmeta.py`) mit: für farbige Länderflaggen, VPN-/Tor-Erkennung, vollständige Hop-Routen, Post-Quanten-TLS-Prüfung und Anti-Spoofing.

Passt sich anhand der KMail-Oberfläche automatisch an **Deutsch** und **Englisch** an (und nutzt KMails eigene Übersetzungen für Adressfelder und Anhänge in allen 40+ KDE-Sprachen).

---

## Screenshots

### Dark Theme + aufgeklappte Details (Deutsch)
![Klarsicht Dark Theme mit aufgeklappten Details](screenshots/klarsicht-dark-details-de.png)

### Light Theme (Breeze Light)
![Klarsicht Light Theme](screenshots/klarsicht-light-en.png)

### Anti-Spoofing-, VPN- & Verzögerungs-Warnungen
![Klarsicht Anti-Spoofing und VPN-Warnung](screenshots/klarsicht-warning-dark-en.png)

---

## Theme allein vs. mit optionalem Forensik-Filter

| Funktion | Nur Theme (1-Klick-Install) | + optionaler `kmail-mailmeta.py`-Filter |
| --- | :---: | :---: |
| Native KDE-Plasma-Farben (Dark & Light) & originale KMail-Schriftgröße | ✓ | ✓ |
| Volle Breite, ruhiges `Von:`-Chip, reiner CSS-Anhang-Zähler (`2 Anhänge:`) | ✓ | ✓ |
| `SPF`, `DKIM`, `DMARC` (inkl. `X-Dmarc-Test`), `ARC`, `BIMI` | ✓ | ✓ |
| `S/MIME · SHA-512` / `OpenPGP` / `PGP Inline` / `Autocrypt` | ✓ | ✓ |
| SpamAssassin, Rspamd, M365 & ClamAV Spam-/Viren-Radar | ✓ | ✓ |
| Lesebestätigungs-Radar, Dringend, Auto-Submitted, PHP-Skript, `Face`/`X-Face`, `XMPP`, `Matrix` | ✓ | ✓ |
| Klickbarer `Abmelden`-Link (`List-Unsubscribe`) | Einzel-URL | Beliebige Multi-URL-Header |
| 3 farbcodierte, aufklappbare **Details**-Bereiche (reines HTML5, ohne JS) | ✓ | ✓ |
| **Origin-Landesflagge, Stadt & ASN** (`🇩🇪 DE · Berlin`, `🇦🇹 AT · Wien`) | — | ✓ |
| **Volle Hop-Route & Länder-Reiseweg** (`7 Stationen (🇺🇸 US → 🇮🇪 IE → 🇬🇧 GB → 🇩🇪 DE)`) | Nur letzter Hop | ✓ |
| **VPN / Tor / Proxy / Abuse / Cloud / Mobilfunk / ISP-Erkennung** | — | ✓ |
| **Post-Quanten-TLS-Check über alle Hops** (`TLS 1.3 · PQ`, z. B. `X25519MLKEM768`) & Klartext-Warnung | Nur letzter Hop | ✓ |
| **DKIM-Schlüsselstärke** (`RSA-2048` / `Ed25519` + Warnung bei `1024-Bit` / `SHA-1`) | — | ✓ |
| **Echte Zustellzeit** & **fremde Absender-Zeitzone** (`UTC-5` Anti-Phishing-Chip) | — | ✓ |
| **Anti-Spoofing-Warnleiste** (fremde Adresse im Namen, abweichende `Reply-To`/`Return-Path`-Domain) | — | ✓ |
| **80+ Mail-Provider & 40+ Mail-Clients** (u. a. FairEmail, SimpleLogin, GMX, WEB.DE, Spark, M365) | Basis | ✓ |

---

## Installation

### Weg A: 1-Klick-Installation über den KDE Store (empfohlen)

1. In KMail öffnen: **Ansicht → Vorspann → Neue Designs herunterladen…**
2. Nach **Klarsicht** suchen (oder direkt [store.kde.org/p/2385038](https://store.kde.org/p/2385038/)) und **Installieren** klicken.
3. KMail neu starten → **Ansicht → Vorspann → Klarsicht**.

### Weg B: Über GitHub oder Release-Archiv

```bash
git clone https://github.com/gerald-drissner/kmail-klarsicht.git
cd kmail-klarsicht
./install.sh
```

Oder aus dem heruntergeladenen Archiv:

```bash
tar -xzf klarsicht-1.0.0.tar.gz
cd klarsicht
./install.sh
```

Danach KMail neu starten und **Ansicht → Vorspann → Klarsicht** auswählen.

---

## Optionalen Forensik-Filter (`kmail-mailmeta.py`) einbinden

`kmail-mailmeta.py` liegt **direkt im Theme-Ordner** — kein zusätzlicher Download, **keine externen Python-Pakete** (reine Python-3-Standardbibliothek).

- **100 % DKIM-/OpenPGP-/S/MIME-sicher:** Original-Header und Mail-Inhalt bleiben bytegenau unverändert; neue `X-MailMeta-*`-Zeilen werden nur sauber vorangestellt.
- **Schnell & offline-fest:** Lokaler 30-Tage-SQLite-Cache (`~/.cache/kmail-mailmeta/cache.sqlite`) und knappe Timeouts verhindern jedes Hängen.
- **Kein API-Key nötig:** Arbeitet ab Werk mit `ip-api.com`, `ipwho.is` und lokaler VPN-/Tor-ASN-Heuristik.

### Einrichtung in KMail (60 Sekunden)

1. **Einstellungen → Filter einrichten → Neu**
2. **Name:** `Klarsicht Forensik`
3. **Filterkriterien:** *Auf alle Nachrichten anwenden*
4. **Filteraktionen:** **Durch Programm leiten** → vollständigen Pfad eintragen:
   - Bei KDE-Store-Installation: `/home/DEIN_USER/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`
   - Bei `./install.sh`: `/home/DEIN_USER/.local/bin/kmail-mailmeta.py`
5. **Reiter „Erweitert“:**
   - **Auf eingehende Nachrichten anwenden** aktivieren (für automatische Prüfung aller neuen Mails).
   - Optional **Auf manuelle Filterung anwenden** + ein Tastenkürzel (z. B. `Strg+Umschalt+M`) setzen, um auch ältere Mails per Tastendruck zu prüfen.

*(Zusatztipp: In KMail unter **Einstellungen → KMail einrichten → Module → Nachrichtenvorschau → DKIM-Prüfung** das interne DKIM-Modul aktivieren.)*

### Optional: Noch genauere VPN-/Tor-Erkennung (kostenloser `ipapi.is`-Key)

Mit einem kostenlosen Key von [ipapi.is](https://ipapi.is) (1.000 Abfragen/Tag gratis, lokal 30 Tage gecacht):

```bash
~/.local/bin/kmail-mailmeta.py --set-ipapi-key DEIN_KOSTENLOSER_KEY
```

### Terminal-Befehle & Offline-Modus

```bash
# Einzelne IP prüfen
kmail-mailmeta.py --test-ip 52.101.84.100

# Roh-Mail testen ohne Veränderung
kmail-mailmeta.py --dry-run < mail.eml

# Sprache gezielt wählen (Standard: automatisch aus System-Locale)
kmail-mailmeta.py --lang de --dry-run < mail.eml

# Cache prüfen / leeren
kmail-mailmeta.py --cache-stats
kmail-mailmeta.py --clear-cache
```

---

## Autor & Lizenz

Erstellt von **Gerald Drißner** ([drissner.media](https://drissner.media)).
Veröffentlicht unter der **[MIT-Lizenz](LICENSE)** — frei verwendbar, teilbar und anpassbar.
