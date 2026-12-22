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
tar -xzf klarsicht-1.0.1.tar.gz
cd klarsicht
./install.sh
```

Danach KMail neu starten und **Ansicht → Vorspann → Klarsicht** auswählen.

---

## Optionales Forensik-Skript (`kmail-mailmeta.py`) einrichten — für alle Linux-Distributionen

Das Klarsicht-Theme läuft direkt nach der Installation komplett ohne Skript. Wenn du zusätzlich **farbige Länderflaggen**, **volle Hop-Routen** (`🇺🇸 US → 🇮🇪 IE → 🇩🇪 DE`), **VPN-/Tor-Erkennung**, **Post-Quanten-TLS-Prüfung**, **DKIM-Schlüsselstärke**, **Zustellzeit**, **fremde Absender-Zeitzonen**, **Anti-Spoofing-Warnungen** und **80+ Mail-Provider** nutzen möchtest, richtest du das Skript in **30 Sekunden** ein.

Du brauchst **keine zusätzlichen Downloads**, **keine `pip`-Pakete** und **keinen API-Key** — `kmail-mailmeta.py` ist **bereits im Theme enthalten** und nutzt nur die Python-3-Standardbibliothek.

### Schnellster Weg: 1 Befehl + 2-Klick-Filterimport (empfohlen)

1. **Diesen einen Befehl in der Konsole / im Terminal ausführen** (Copy & Paste — funktioniert auf Ubuntu, Kubuntu, Fedora, Arch, openSUSE, Debian, Manjaro, NixOS usw.):
   ```bash
   bash ~/.local/share/messageviewer/themes/klarsicht/install.sh
   ```
   *(Falls du direkt von GitHub geklont hast, reicht `./install.sh` im Repo-Ordner.)*

   Das installiert `~/.local/bin/kmail-mailmeta.py` und erzeugt automatisch eine fertig konfigurierte KMail-Filterdatei unter **`~/klarsicht-kmail-filter.ini`** mit deinem exakten Home-Pfad.

2. **Filter in KMail mit 2 Klicks importieren:**
   - Öffne **Einstellungen → Filter einrichten…**
   - Klicke auf **Importieren…** → wähle **KMail-Filter**
   - Wähle **`klarsicht-kmail-filter.ini`** aus deinem Home-Ordner → klicke auf **OK**!

   Alles ist automatisch fertig eingestellt: *Auf alle Nachrichten anwenden*, *Durch Programm leiten* mit deinem genauen Pfad, eingehend + manuell, Tastenkürzel `Strg+Umschalt+M` und *Bearbeitung hier anhalten* **deaktiviert**, damit deine anderen Sortierfilter weiterlaufen!

3. **Sofort testen (2 Sekunden):**
   Markiere eine beliebige E-Mail in KMail und drücke **`Strg+Umschalt+M`** (oder **Nachricht → Filter anwenden → Klarsicht Forensik**). Länderflaggen, Hop-Route, VPN-/Netzwerk-Badge und Zustellzeit erscheinen sofort!

<details>
<summary><strong>Alternative: Filter in KMail manuell anlegen (Klick für Klick)</strong></summary>

1. Genauen Pfad im Terminal ausgeben lassen:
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

> **Ist das sicher?** Ja — **100 % DKIM-, OpenPGP- und S/MIME-sicher**. Original-Header und Mail-Inhalt werden bytegenau nicht verändert; das Skript stellt lediglich eigene `X-MailMeta-*`-Header voran. Jede IP wird 30 Tage lokal in `~/.cache/kmail-mailmeta/cache.sqlite` gecacht, mit knappen Timeouts, sodass KMail auch offline nie hängt.

*(Empfohlener Zusatztipp: In KMail unter **Einstellungen → KMail einrichten → Module → Nachrichtenvorschau → DKIM-Prüfung** das interne DKIM-Modul aktivieren.)*

### Optional: Noch genauere VPN-/Tor-Erkennung (kostenloser `ipapi.is`-Key)

Ab Werk funktioniert alles komplett ohne API-Key (`ip-api.com`, `ipwho.is` + lokale VPN-/Tor-Heuristik). Mit einem kostenlosen Key von [ipapi.is](https://ipapi.is) (1.000 Abfragen/Tag gratis, lokal 30 Tage gecacht) wird die VPN-/Tor-/Abuse-Erkennung noch tiefer:

```bash
~/.local/bin/kmail-mailmeta.py --set-ipapi-key DEIN_KOSTENLOSER_KEY
```

*(Der Key bleibt rein lokal in `~/.config/kmail-mailmeta/config.json`.)*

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
