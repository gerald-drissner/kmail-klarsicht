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

## Optionales Forensik-Skript (`kmail-mailmeta.py`) einrichten — Schritt für Schritt

Das Klarsicht-Theme läuft direkt nach der Installation komplett ohne Skript. Wenn du zusätzlich **farbige Länderflaggen**, **volle Hop-Routen** (`🇺🇸 US → 🇮🇪 IE → 🇩🇪 DE`), **VPN-/Tor-Erkennung**, **Post-Quanten-TLS-Prüfung**, **DKIM-Schlüsselstärke**, **Zustellzeit**, **fremde Absender-Zeitzonen**, **Anti-Spoofing-Warnungen** und **80+ Mail-Provider** nutzen möchtest, schaltest du das mitgelieferte Skript in **2 kurzen Schritten** frei.

Du musst **nichts extra herunterladen**, **keine Python-Pakete (`pip`) installieren** und **keinen API-Key** anlegen — `kmail-mailmeta.py` liegt bereits fertig im Theme-Ordner und nutzt nur die Python-3-Standardbibliothek.

### Schritt 1 — Skript ausführbar machen & genauen Pfad kopieren

Öffne ein Terminal (Konsole) und füge diese zwei Zeilen ein:

- **Wenn du Klarsicht über den KDE Store (1-Klick) installiert hast:**
  ```bash
  chmod +x ~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py
  realpath ~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py
  ```
- **Wenn du Klarsicht über `./install.sh` (GitHub) installiert hast:**
  ```bash
  realpath ~/.local/bin/kmail-mailmeta.py
  ```

Kopiere den Pfad, den das Terminal ausgibt (z. B. `/home/alex/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py`).

### Schritt 2 — Als Filter in KMail eintragen (Klick für Klick)

1. In KMail öffnen: **Einstellungen → Filter einrichten…**
2. Unten links auf **Neu** klicken und den Filter **`Klarsicht Forensik`** nennen.
3. Unter **Filterkriterien** wählen: **Auf alle Nachrichten anwenden**.
4. Unter **Filteraktionen** im Auswahlmenü **Durch Programm leiten** wählen und den **kopierten Pfad** aus Schritt 1 in das Feld einfügen.
5. Auf den Reiter **Erweitert** wechseln:
   - **Auf eingehende Nachrichten anwenden** anhaken — alle neuen Mails werden ab sofort automatisch analysiert.
   - **Auf manuelle Filterung anwenden** anhaken und optional ein **Tastenkürzel** (z. B. `Strg+Umschalt+M`) vergeben — damit kannst du auch ältere Mails per Tastendruck nachprüfen.
6. Mit **OK** speichern — fertig!

### Schritt 3 — Sofort testen (2 Sekunden)

Klicke eine beliebige E-Mail im Posteingang an und drücke dein Tastenkürzel (oder **Nachricht → Filter anwenden → Klarsicht Forensik**). Länderflaggen, Hop-Route, Netzwerk-/VPN-Badge und Zustellzeit erscheinen sofort!

> **Ist das sicher?** Ja — **100 % DKIM-, OpenPGP- und S/MIME-sicher**. Original-Header und Mail-Inhalt werden bytegenau nicht verändert; das Skript stellt lediglich eigene `X-MailMeta-*`-Header voran. Jede IP wird 30 Tage lokal in `~/.cache/kmail-mailmeta/cache.sqlite` gecacht, mit knappen Timeouts, sodass KMail auch offline nie hängt.

*(Empfohlener Zusatztipp: In KMail unter **Einstellungen → KMail einrichten → Module → Nachrichtenvorschau → DKIM-Prüfung** das interne DKIM-Modul aktivieren.)*

### Optional: Noch genauere VPN-/Tor-Erkennung (kostenloser `ipapi.is`-Key)

Ab Werk funktioniert alles komplett ohne API-Key (`ip-api.com`, `ipwho.is` + lokale VPN-/Tor-Heuristik). Mit einem kostenlosen Key von [ipapi.is](https://ipapi.is) (1.000 Abfragen/Tag gratis, lokal 30 Tage gecacht) wird die VPN-/Tor-/Abuse-Erkennung noch tiefer:

```bash
~/.local/share/messageviewer/themes/klarsicht/scripts/kmail-mailmeta.py --set-ipapi-key DEIN_KOSTENLOSER_KEY
```

*(Bei Installation über `./install.sh` geht genauso `~/.local/bin/kmail-mailmeta.py --set-ipapi-key DEIN_KOSTENLOSER_KEY`. Der Key bleibt rein lokal in `~/.config/kmail-mailmeta/config.json`.)*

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
