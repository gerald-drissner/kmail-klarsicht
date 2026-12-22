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
tar -xzf klarsicht-1.0.2.tar.gz
cd klarsicht
./install.sh
```

Danach KMail neu starten und **Ansicht → Vorspann → Klarsicht** auswählen.

---

## Optionales Forensik-Skript (`kmail-mailmeta.py`) einrichten — Anfängerfreundliche Schritt-für-Schritt-Anleitung

Das Klarsicht-Theme läuft direkt nach der Installation komplett ohne Skript. Wenn du zusätzlich **farbige Länderflaggen**, **volle Hop-Routen** (`🇺🇸 US → 🇮🇪 IE → 🇩🇪 DE`), **VPN-/Tor-Erkennung**, **Post-Quanten-TLS-Prüfung**, **DKIM-Schlüsselstärke**, **Zustellzeit**, **fremde Absender-Zeitzonen**, **Anti-Spoofing-Warnungen** und **80+ Mail-Provider** nutzen möchtest, richtest du das in unter einer Minute ein — **auch ohne Linux-Vorkenntnisse**!

Du brauchst **keine zusätzlichen Downloads** und **keine `pip`-Pakete** — `kmail-mailmeta.py` ist **bereits im Theme enthalten** und nutzt nur Python 3 (auf jedem Linux-Desktop vorinstalliert).

### Schritt 1: Einen Befehl im Terminal ausführen (10 Sekunden)

1. Öffne dein Terminal (unter KDE Plasma: **Super-/Windows-Taste** drücken, **`Konsole`** eintippen und **Enter** drücken).
2. Kopiere die folgende Zeile, füge sie in Konsole ein (**`Strg+Umschalt+V`** oder Rechtsklick → *Einfügen*) und drücke **Enter**:
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   *(Falls du direkt von GitHub geklont hast, reicht `./install.sh` im Repo-Ordner.)*

   **Was dabei passiert:**
   - Das Skript installiert `~/.local/bin/kmail-mailmeta.py` und legt automatisch eine fertig konfigurierte KMail-Filterdatei namens **`klarsicht-kmail-filter.ini`** direkt in deinem Home-Ordner an (mit deinem exakten Pfad).
   - **Interaktive API-Key-Abfrage direkt in Konsole:** Drücke einfach **Enter** zum Überspringen (alles funktioniert auch ohne Key!), tippe **`o` + Enter**, um `https://ipapi.is/app/` direkt im Browser zu öffnen, oder füge deinen kostenlosen Key direkt ein — er wird sofort gespeichert und live getestet! *(Mit `--non-interactive` lässt sich die Abfrage überspringen.)*

### Schritt 2: Filter in KMail mit 2 Klicks importieren (kein Tippen!)

1. Öffne **KMail** → **Einstellungen → Filter einrichten…**
2. Klicke unten auf **Importieren…** → wähle **KMail-Filter**.
3. Wähle die Datei **`klarsicht-kmail-filter.ini`** in deinem Home-Ordner → klicke auf **OK**.
4. Klicke noch einmal auf **OK**, um das Filterfenster zu speichern und zu schließen.

Alles ist automatisch fertig eingestellt: *Auf alle Nachrichten anwenden*, *Durch Programm leiten* mit deinem genauen Pfad, automatisch für neue eingehende Mails, Tastenkürzel **`Strg+Umschalt+M`** und *Bearbeitung hier anhalten* **deaktiviert**, damit deine anderen Sortierfilter weiterlaufen!

### Schritt 3: Sofort testen (2 Sekunden)

- **Neue eingehende E-Mails** werden ab sofort vollautomatisch geprüft.
- **Ältere E-Mails im Posteingang:** Markiere eine beliebige E-Mail (oder mehrere gleichzeitig) und drücke **`Strg+Umschalt+M`** (oder **Nachricht → Filter anwenden → Klarsicht Forensik**). Länderflaggen, Hop-Route, Netzwerk-/VPN-Badge und Zustellzeit erscheinen sofort!

<details>
<summary><strong>Alternative: Filter in KMail manuell anlegen (Klick für Klick)</strong></summary>

1. Genauen Pfad in Konsole ausgeben lassen:
   ```bash
   realpath ~/.local/bin/kmail-mailmeta.py
   ```
2. In KMail öffnen: **Einstellungen → Filter einrichten…**
3. Unten links auf **Neu** klicken und den Filter **`Klarsicht Forensik`** nennen.
4. Unter **Filterkriterien** wählen: **Auf alle Nachrichten anwenden**.
5. Unter **Filteraktionen** wählen: **Durch Programm leiten** und den Pfad aus Schritt 1 einfügen.
6. Auf den Reiter **Erweitert** wechseln:
   - **Auf eingehende Nachrichten anwenden** anhaken
   - **Auf manuelle Filterung anwenden** anhaken und z. B. `Strg+Umschalt+M` als Tastenkürzel vergeben
   - **Haken entfernen** bei *Bei Zutreffen dieses Filters Bearbeitung hier anhalten*, damit nachfolgende Sortierfilter weiterlaufen!
7. Mit **OK** speichern.

</details>

---

### Schritt 4 (Optional, empfohlen): Kostenlosen `ipapi.is`-API-Key für beste VPN-/Tor-Erkennung hinzufügen (60 Sekunden)

> **Brauche ich unbedingt einen API-Key?** **Nein!** Länderflaggen, Stadt, ASN, volle Hop-Routen, Post-Quanten-TLS, DKIM-Schlüsselstärke, Zustellzeit, Anti-Spoofing sowie Basis-VPN-/Tor-/Hosting-Erkennung funktionieren **komplett ohne API-Key** (über `ip-api.com`, `ipwho.is` und lokale ASN-Heuristik).

Wenn du aber die **höchstmögliche Genauigkeit** bei kommerziellen VPNs (mit exaktem Anbieter wie *Mullvad* oder *NordVPN*), Tor-Exit-Nodes, Proxies und bekannten Abuse-IPs möchtest, hol dir in 60 Sekunden einen **kostenlosen `ipapi.is`-Key** — **ohne Kreditkarte**, dauerhaft gratis mit **1.000 Abfragen/Tag** (und da jede IP 30 Tage lokal gecacht wird, reicht das locker für Zehntausende Mails):

1. Öffne **[https://ipapi.is/app/](https://ipapi.is/app/)** im Browser (oder tippe einfach **`o` + Enter**, wenn `install.sh` danach fragt!) und erstelle ein kostenloses Konto (E-Mail + Passwort, keine Kreditkarte nötig).
2. Öffne nach dem Login dein **Dashboard / API Keys** und kopiere deinen persönlichen API-Key (eine kurze Kombination aus Buchstaben und Zahlen).
3. Füge den Key direkt in die Abfrage von **`install.sh`** ein — er wird sofort lokal gespeichert und live getestet!
   *(Oder jederzeit später nachtragen / ändern:)*
   ```bash
   ~/.local/bin/kmail-mailmeta.py --set-ipapi-key HIER_KEY_EINFUEGEN
   ```
   *(Dein Key bleibt rein lokal auf deinem Rechner in `~/.config/kmail-mailmeta/config.json` gespeichert und wird nirgends sonst geteilt.)*
4. **Jederzeit manuell prüfen (optional, 2 Sekunden):**
   ```bash
   ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100
   ```
   Wenn dort `"source": "ipapi.is"` und `"country": "Ireland"` steht, läuft alles perfekt! Drücke in KMail einfach **`Strg+Umschalt+M`** auf einer Mail, um sie mit der tieferen Analyse neu zu prüfen.

> **Ist das sicher?** Ja — **100 % DKIM-, OpenPGP- und S/MIME-sicher**. Original-Header und Mail-Inhalt werden bytegenau nicht verändert; das Skript stellt lediglich eigene `X-MailMeta-*`-Header voran. Jede IP wird 30 Tage lokal in `~/.cache/kmail-mailmeta/cache.sqlite` gecacht, mit knappen Timeouts, sodass KMail auch offline nie hängt.

*(Empfohlener Zusatztipp: In KMail unter **Einstellungen → KMail einrichten → Module → Nachrichtenvorschau → DKIM-Prüfung** das interne DKIM-Modul aktivieren.)*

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
