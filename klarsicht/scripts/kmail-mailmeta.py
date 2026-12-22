#!/usr/bin/env python3
"""
kmail-mailmeta.py — Optional local forensics companion filter for Klarsicht (KDE KMail)
Enriches incoming emails with non-invasive X-MailMeta-* headers:
  - Origin country flag, code, city, ASN & provider (IPv4/IPv6)
  - VPN / Proxy / Tor / Datacenter / Mobile / ISP / Abuser classification
  - Complete hop-by-hop mailserver route & country path across all Received headers
  - Full-chain Post-Quantum TLS (ML-KEM/Kyber) & plaintext intermediate hop checks
  - DKIM key-strength & algorithm analysis (RSA-2048/Ed25519 vs weak 1024-bit/SHA-1)
  - Real delivery transit time & foreign sender timezone detection
  - Anti-spoofing checks (From vs Reply-To / Return-Path / Display-Name)
  - 80+ ESP / mail provider & 40+ mail client fingerprints (deduplicated)

Zero external pip dependencies (Python 3 stdlib only).
Uses a local 30-day SQLite cache (~/.cache/kmail-mailmeta/cache.sqlite).
Works out of the box without any API key (optional free ipapi.is key supported).
Preserves original headers and MIME body BYTE-FOR-BYTE (DKIM/OpenPGP/S/MIME safe).
Automatically outputs German or English labels based on system locale (or --lang).

License: MIT — Copyright (c) 2026 Gerald Drißner (drissner.media)
"""

from __future__ import annotations

import argparse
import email.header
import email.parser
import email.utils
import ipaddress
import json
import os
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

VERSION = "1.0.3"

CACHE_DIR = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "kmail-mailmeta"
CONFIG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "kmail-mailmeta"
CACHE_DB = CACHE_DIR / "cache.sqlite"
CONFIG_FILE = CONFIG_DIR / "config.json"

CACHE_TTL_SECONDS = 30 * 24 * 3600  # 30 days
HTTP_TIMEOUT = 2.2
MAX_TOTAL_BUDGET = 4.2
MAX_LIVE_LOOKUPS_PER_MAIL = 3

# Common multi-part public suffixes for registrable-domain comparison
MULTI_PART_TLDS = {
    "co.uk", "org.uk", "ac.uk", "gov.uk", "me.uk",
    "co.at", "or.at", "gv.at", "ac.at",
    "com.au", "net.au", "org.au", "edu.au",
    "co.nz", "co.jp", "ne.jp", "or.jp",
    "com.br", "com.mx", "com.tr", "com.cn", "com.sg", "com.hk",
    "co.za", "co.il", "co.in", "com.pl", "com.ua", "com.es", "co.kr",
}

IPV4_RE = re.compile(
    r"(?<![0-9.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![0-9.])"
)
# Matches bracketed or whitespace-delimited IPv6 addresses (incl. IPv6: prefix from RFC 5321)
IPV6_RE = re.compile(
    r"(?:IPv6:)?(?<![0-9A-Fa-f:])([0-9A-Fa-f]{0,4}(?::[0-9A-Fa-f]{0,4}){2,7})(?![0-9A-Fa-f:])"
)

HOST_FROM_RE = re.compile(r"\bfrom\s+([A-Za-z0-9][A-Za-z0-9._-]{1,120})", re.I)
HOST_BY_RE = re.compile(r"\bby\s+([A-Za-z0-9][A-Za-z0-9._-]{1,120})", re.I)
CIP_RE = re.compile(r"\bCIP:([0-9a-fA-F:.]+)")

ESP_PATTERNS: List[Tuple[str, str]] = [
    # --- Transactional, Newsletter & SaaS ESPs (most specific first) ---
    ("amazonses.com", "Amazon SES"),
    ("sendgrid.net", "SendGrid"),
    ("mcsv.net", "Mailchimp"),
    ("rsgsv.net", "Mailchimp"),
    ("mcdlv.net", "Mailchimp"),
    ("mandrillapp.com", "Mailchimp / Mandrill"),
    ("mailgun.org", "Mailgun"),
    ("mailgun.net", "Mailgun"),
    ("sendinblue.com", "Brevo"),
    ("brevo.com", "Brevo"),
    ("sendibtd.com", "Brevo"),
    ("newsletter2go.com", "Brevo"),
    ("pm.mtasv.net", "Postmark"),
    ("mtasv.net", "Postmark"),
    ("postmarkapp.com", "Postmark"),
    ("sparkpostmail.com", "SparkPost"),
    ("mailjet.com", "Mailjet"),
    ("resend.dev", "Resend"),
    ("resend.com", "Resend"),
    ("mailerlite.com", "MailerLite"),
    ("mlsend.com", "MailerLite"),
    ("convertkit.com", "Kit / ConvertKit"),
    ("ck.page", "Kit / ConvertKit"),
    ("activehosted.com", "ActiveCampaign"),
    ("emsd1.com", "ActiveCampaign"),
    ("klaviyomail.com", "Klaviyo"),
    ("klaviyo.com", "Klaviyo"),
    ("hubspotemail.net", "HubSpot"),
    ("hs-send.com", "HubSpot"),
    ("pardot.com", "Salesforce Pardot"),
    ("exacttarget.com", "Salesforce"),
    ("salesforce.com", "Salesforce"),
    ("emarsys.net", "Emarsys"),
    ("cleverreach.com", "CleverReach"),
    ("rapidmail.de", "Rapidmail"),
    ("emailsys1a.net", "Rapidmail"),
    ("emailsys2a.net", "Rapidmail"),
    ("createsend.com", "Campaign Monitor"),
    ("cmail19.com", "Campaign Monitor"),
    ("cmail20.com", "Campaign Monitor"),
    ("constantcontact.com", "Constant Contact"),
    ("ccsend.com", "Constant Contact"),
    ("customeriomail.com", "Customer.io"),
    ("customer.io", "Customer.io"),
    ("braze.com", "Braze"),
    ("iterable.com", "Iterable"),
    ("intercom-mail.com", "Intercom"),
    ("zendesk.com", "Zendesk"),
    ("freshdesk.com", "Freshdesk"),
    ("shopify.com", "Shopify"),
    ("shopifyemail.com", "Shopify"),
    ("substack.com", "Substack"),
    ("ghost.org", "Ghost"),
    ("ghost.io", "Ghost"),
    ("beehiiv.com", "Beehiiv"),
    ("buttondown.email", "Buttondown"),
    ("stripe.com", "Stripe"),
    ("paypal.com", "PayPal"),
    ("paypal.de", "PayPal"),
    ("slack.com", "Slack"),
    ("atlassian.net", "Atlassian"),
    ("atlassian.com", "Atlassian"),
    ("email.teams.microsoft.com", "Microsoft Teams"),
    (".expiry@letsencrypt.org", "Let's Encrypt"),
    ("@fritz.box", "FRITZ!Box"),
    # --- Major Cloud & Global Mail Providers ---
    ("protection.outlook.com", "Microsoft 365"),
    ("outbound.protection.outlook.com", "Microsoft 365"),
    ("mail-eop", "Microsoft 365"),
    ("mail.google.com", "Google Workspace"),
    (".google.com", "Google"),
    ("@notifications.google.com", "Google"),
    ("mail.yahoo.com", "Yahoo"),
    ("yahoodns.net", "Yahoo"),
    ("yahoo.co.jp", "Yahoo"),
    ("yahoo-inc.com", "Yahoo"),
    ("zohomail.com", "Zoho Mail"),
    ("zoho.eu", "Zoho Mail"),
    ("transmail.net", "Zoho Mail"),
    ("yandex.ru", "Yandex"),
    ("yandex.net", "Yandex"),
    ("icloud.com", "Apple iCloud"),
    # --- Privacy & Independent Mail / Aliasing ---
    ("protonmail.ch", "Proton Mail"),
    ("proton.me", "Proton Mail"),
    ("protonmail.com", "Proton Mail"),
    ("tutanota.com", "Tuta Mail"),
    ("tuta.com", "Tuta Mail"),
    ("tuta.io", "Tuta Mail"),
    ("fastmail.com", "Fastmail"),
    ("messagingengine.com", "Fastmail"),
    ("mailbox.org", "Mailbox.org"),
    ("posteo.de", "Posteo"),
    ("posteo.net", "Posteo"),
    ("infomaniak.ch", "Infomaniak"),
    ("startmail.com", "StartMail"),
    ("migadu.com", "Migadu"),
    ("simplelogin.co", "SimpleLogin"),
    ("simplelogin.io", "SimpleLogin"),
    ("addy.io", "addy.io"),
    ("anonaddy.me", "addy.io"),
    # --- DACH & European Freemailers & Hosters (inspired by Display MUA) ---
    ("gmx.net", "GMX"),
    ("gmx.de", "GMX"),
    ("gmx.ch", "GMX"),
    ("gmx.at", "GMX"),
    ("gmx-gmbh.de", "GMX"),
    ("3c-app-gmx-", "GMX"),
    ("msvc-mesg-gmx", "GMX"),
    (".web.de", "WEB.DE"),
    ("@web.de", "WEB.DE"),
    ("3c-app-webde-", "WEB.DE"),
    ("msvc-mesg-web", "WEB.DE"),
    ("t-online.de", "T-Online"),
    ("kundenserver.de", "IONOS / 1&1"),
    ("1und1.de", "IONOS / 1&1"),
    ("1and1.com", "IONOS / 1&1"),
    ("ionos.", "IONOS / 1&1"),
    ("kasserver.com", "ALL-INKL"),
    ("netcup.net", "Netcup"),
    ("your-server.de", "Hetzner"),
    ("strato.de", "STRATO"),
    ("rzone.de", "STRATO"),
    ("hosteurope.de", "Host Europe"),
    ("ispgateway.de", "DomainFactory"),
    ("mittwaldserver.info", "Mittwald"),
    ("mittwald.de", "Mittwald"),
    ("world4you.com", "World4You"),
    ("easyname.eu", "Easyname"),
    ("bluewin.ch", "Swisscom Bluewin"),
    ("swisscom.ch", "Swisscom"),
    ("chello.at", "Magenta / Chello"),
    ("a1.net", "A1 Telekom"),
    ("aon.at", "A1 Telekom"),
    ("arcor-online.net", "Vodafone / Arcor"),
    ("vodafone.de", "Vodafone"),
    ("freenet.de", "Freenet"),
    ("ovh.net", "OVHcloud"),
    ("seznam.cz", "Seznam"),
    ("libero.it", "Libero"),
    ("mail.ru", "Mail.ru"),
    ("orange.fr", "Orange"),
    ("orange.sk", "Orange"),
]

# Known commercial VPN & Tor ASN/organization fingerprints (for keyless/offline fallback)
KNOWN_VPN_ORGS: List[Tuple[str, str]] = [
    ("mullvad", "Mullvad"),
    ("nordvpn", "NordVPN"),
    ("packethub", "NordVPN / PacketHub"),
    ("protonvpn", "ProtonVPN"),
    ("surfshark", "Surfshark"),
    ("expressvpn", "ExpressVPN"),
    ("private internet access", "PIA"),
    ("cyberghost", "CyberGhost"),
    ("ivpn", "IVPN"),
    ("airvpn", "AirVPN"),
    ("windscribe", "Windscribe"),
    ("hide.me", "hide.me"),
    ("perfect privacy", "Perfect Privacy"),
    ("m247", "M247 / VPN-Hosting"),
    ("datacamp limited", "Datacamp / VPN-Hosting"),
    ("cdn77", "Datacamp / VPN-Hosting"),
]

KNOWN_TOR_ORGS: List[str] = [
    "f3 netze",
    "zwiebelfreunde",
    "emerald onion",
    "torservers",
    "nos-oignons",
    "frantech",
    "quintex",
    "artikel10",
    "calyx institute",
    "applied privacy",
    "foundation for applied privacy",
]


def country_flag(cc: str) -> str:
    """Converts a 2-letter ISO-3166 country code (e.g. 'DE') into its Regional Indicator flag emoji."""
    code = (cc or "").strip().upper()
    if len(code) == 2 and code.isascii() and code.isalpha():
        return chr(0x1F1E6 + ord(code[0]) - ord("A")) + chr(0x1F1E6 + ord(code[1]) - ord("A"))
    return ""


def format_cc_flag(cc: str) -> str:
    code = (cc or "").strip().upper()
    if not code:
        return ""
    fl = country_flag(code)
    return f"{fl} {code}" if fl else code


def resolve_lang(cfg: Dict[str, Any]) -> str:
    """Resolves output language ('de' or 'en') from config, env, or system locale."""
    pref = (cfg.get("lang") or os.environ.get("MAILMETA_LANG") or "auto").strip().lower()
    if pref.startswith("de"):
        return "de"
    if pref.startswith("en"):
        return "en"
    env_lang = (
        os.environ.get("LC_MESSAGES")
        or os.environ.get("LC_ALL")
        or os.environ.get("LANG")
        or ""
    ).lower()
    return "de" if env_lang.startswith("de") else "en"


def load_config() -> Dict[str, Any]:
    cfg: Dict[str, Any] = {
        "mode": "auto",  # "auto" | "offline"
        "lang": "auto",  # "auto" | "de" | "en"
        "ipapi_is_key": os.environ.get("IPAPI_IS_KEY", ""),
        "mmdb_path": os.environ.get("MAILMETA_MMDB", ""),
        "lookup_all_hops": True,
    }
    try:
        if CONFIG_FILE.is_file():
            user_cfg = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(user_cfg, dict):
                cfg.update(user_cfg)
    except Exception:
        pass
    return cfg


def decode_mime_header(val: Optional[str]) -> str:
    if not val:
        return ""
    try:
        parts = email.header.decode_header(val)
        out = []
        for chunk, enc in parts:
            if isinstance(chunk, bytes):
                out.append(chunk.decode(enc or "utf-8", errors="replace"))
            else:
                out.append(chunk)
        return "".join(out).strip()
    except Exception:
        return str(val).strip()


def is_public_ip(ip_str: str) -> Optional[str]:
    try:
        ip_obj = ipaddress.ip_address(ip_str.strip("[] "))
        if (
            ip_obj.is_private
            or ip_obj.is_loopback
            or ip_obj.is_link_local
            or ip_obj.is_multicast
            or ip_obj.is_reserved
            or ip_obj.is_unspecified
        ):
            return None
        # Exclude RFC 6598 CGNAT 100.64.0.0/10
        if isinstance(ip_obj, ipaddress.IPv4Address) and ip_obj in ipaddress.IPv4Network("100.64.0.0/10"):
            return None
        return str(ip_obj)
    except ValueError:
        return None


def extract_ips_from_text(text: str) -> List[str]:
    found: List[str] = []
    # Strip Exchange/MTA build or version numbers like "id 15.21.159.19" or "version=15.20.1234.12"
    cleaned = re.sub(
        r"\b(?:id|version|ver|build)\s*[=:/]?\s*\d{1,3}(?:\.\d{1,3}){3}\b",
        " ",
        text,
        flags=re.I,
    )
    for m in IPV4_RE.finditer(cleaned):
        pub = is_public_ip(m.group(0))
        if pub and pub not in found:
            found.append(pub)
    for m in IPV6_RE.finditer(cleaned):
        cand = m.group(1)
        if cand.count(":") >= 2 and not re.fullmatch(r"[0-9a-fA-F]{1,2}:[0-9a-fA-F]{2}:[0-9a-fA-F]{2}", cand):
            pub = is_public_ip(cand)
            if pub and pub not in found:
                found.append(pub)
    return found


def extract_ips_from_received(unfolded: str) -> List[str]:
    """
    Extracts public IPv4/IPv6 addresses ONLY from the sending host ('from ...')
    clause of a Received: header — never from Exchange build IDs ('id 15.21.159.19'),
    software version strings, timestamps, or the receiving 'by ...' server clause.
    """
    head = unfolded.split(";", 1)[0]
    if re.search(r"(?:^|\s)from\s+", head, re.I):
        target = re.split(r"\s+by\s+", head, maxsplit=1, flags=re.I)[0]
    else:
        target = head
    target = re.split(r"\s+(?:with|id|via|for)\s+", target, maxsplit=1, flags=re.I)[0]
    return extract_ips_from_text(target)


def base_domain(domain: str) -> str:
    d = domain.strip().lower().rstrip(".")
    parts = [p for p in d.split(".") if p]
    if len(parts) <= 2:
        return ".".join(parts)
    last2 = ".".join(parts[-2:])
    if last2 in MULTI_PART_TLDS and len(parts) >= 3:
        return ".".join(parts[-3:])
    return last2


def extract_email_domain(addr: str) -> str:
    if not addr or "@" not in addr:
        return ""
    return addr.rsplit("@", 1)[-1].strip().strip(">").lower()


# ---------------- SQLite Cache ----------------

def init_cache() -> Optional[sqlite3.Connection]:
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(CACHE_DB), timeout=1.5)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS ip_cache (
                ip TEXT PRIMARY KEY,
                data TEXT NOT NULL,
                ts INTEGER NOT NULL
            )
            """
        )
        conn.commit()
        return conn
    except Exception:
        return None


def cache_get(conn: Optional[sqlite3.Connection], ip: str) -> Optional[Dict[str, Any]]:
    if conn is None:
        return None
    try:
        row = conn.execute("SELECT data, ts FROM ip_cache WHERE ip = ?", (ip,)).fetchone()
        if not row:
            return None
        data_str, ts = row
        if time.time() - ts > CACHE_TTL_SECONDS:
            return None
        return json.loads(data_str)
    except Exception:
        return None


def cache_put(conn: Optional[sqlite3.Connection], ip: str, data: Dict[str, Any]) -> None:
    if conn is None:
        return
    try:
        conn.execute(
            "INSERT OR REPLACE INTO ip_cache (ip, data, ts) VALUES (?, ?, ?)",
            (ip, json.dumps(data, ensure_ascii=False), int(time.time())),
        )
        conn.commit()
    except Exception:
        pass


# ---------------- IP Lookup Providers ----------------

def http_get_json(url: str, timeout: float = HTTP_TIMEOUT) -> Optional[Dict[str, Any]]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": f"kmail-mailmeta/{VERSION} (KDE KMail local header helper)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return None
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except Exception:
        return None


def as_dict(val: Any) -> Dict[str, Any]:
    return val if isinstance(val, dict) else {}


def query_ipapi_is(ip: str, api_key: str = "", timeout: float = HTTP_TIMEOUT) -> Optional[Dict[str, Any]]:
    try:
        params = {"q": ip}
        if api_key:
            params["key"] = api_key
        url = f"https://api.ipapi.is/?{urllib.parse.urlencode(params)}"
        raw = http_get_json(url, timeout=timeout)
        if not isinstance(raw, dict) or "error" in raw or not raw.get("ip"):
            return None

        loc = as_dict(raw.get("location"))
        asn_raw = raw.get("asn")
        asn = as_dict(asn_raw)
        comp = as_dict(raw.get("company"))
        vpn_raw = raw.get("vpn")
        vpn = as_dict(vpn_raw)
        dc_raw = raw.get("datacenter")
        dc = as_dict(dc_raw)

        asn_num = asn.get("asn")
        if asn_num:
            asn_str = str(asn_num) if str(asn_num).upper().startswith("AS") else f"AS{asn_num}"
        elif isinstance(asn_raw, str) and asn_raw.strip().upper().startswith("AS"):
            asn_str = asn_raw.strip().split()[0]
        else:
            asn_str = ""

        dc_name = str(dc.get("datacenter") or (dc_raw if isinstance(dc_raw, str) else "") or "")
        is_vpn = bool(raw.get("is_vpn"))
        vpn_svc = str(vpn.get("service") or (vpn_raw if is_vpn and isinstance(vpn_raw, str) else "") or "") if is_vpn else ""
        comp_raw = raw.get("company")
        org = str(comp.get("name") or (comp_raw if isinstance(comp_raw, str) else "") or asn.get("org") or dc_name or "")
        net_type = str(comp.get("type") or asn.get("type") or "")

        return {
            "source": "ipapi.is",
            "ip": ip,
            "cc": str(loc.get("country_code") or "").upper(),
            "country": str(loc.get("country") or ""),
            "city": str(loc.get("city") or ""),
            "asn": asn_str,
            "org": org,
            "net_type": net_type,
            "is_vpn": is_vpn,
            "vpn_service": vpn_svc,
            "is_tor": bool(raw.get("is_tor")),
            "is_proxy": bool(raw.get("is_proxy")),
            "is_datacenter": bool(raw.get("is_datacenter")),
            "datacenter": dc_name,
            "is_abuser": bool(raw.get("is_abuser")),
            "is_mobile": bool(raw.get("is_mobile")),
        }
    except Exception:
        return None


def query_ipwho_is(ip: str, timeout: float = HTTP_TIMEOUT) -> Optional[Dict[str, Any]]:
    try:
        url = f"https://ipwho.is/{urllib.parse.quote(ip)}"
        raw = http_get_json(url, timeout=timeout)
        if not isinstance(raw, dict) or not raw.get("success"):
            return None

        conn_info = as_dict(raw.get("connection"))
        sec = as_dict(raw.get("security"))
        asn_num = conn_info.get("asn")
        asn_str = f"AS{asn_num}" if asn_num else ""
        org = str(conn_info.get("org") or conn_info.get("isp") or "")

        return {
            "source": "ipwho.is",
            "ip": ip,
            "cc": str(raw.get("country_code") or "").upper(),
            "country": str(raw.get("country") or ""),
            "city": str(raw.get("city") or ""),
            "asn": asn_str,
            "org": org,
            "net_type": "hosting" if sec.get("hosting") else "",
            "is_vpn": bool(sec.get("vpn")),
            "vpn_service": "",
            "is_tor": bool(sec.get("tor")),
            "is_proxy": bool(sec.get("proxy")),
            "is_datacenter": bool(sec.get("hosting")),
            "datacenter": "",
            "is_abuser": False,
            "is_mobile": False,
        }
    except Exception:
        return None


def query_ip_api_com(ip: str, timeout: float = HTTP_TIMEOUT) -> Optional[Dict[str, Any]]:
    try:
        url = (
            f"http://ip-api.com/json/{urllib.parse.quote(ip)}"
            "?fields=status,countryCode,country,city,isp,org,as,proxy,hosting,mobile"
        )
        raw = http_get_json(url, timeout=timeout)
        if not isinstance(raw, dict) or raw.get("status") != "success":
            return None

        as_field = str(raw.get("as") or "")
        asn_str = as_field.split()[0] if as_field.startswith("AS") else ""
        org = str(raw.get("org") or raw.get("isp") or "")

        return {
            "source": "ip-api.com",
            "ip": ip,
            "cc": str(raw.get("countryCode") or "").upper(),
            "country": str(raw.get("country") or ""),
            "city": str(raw.get("city") or ""),
            "asn": asn_str,
            "org": org,
            "net_type": "hosting" if raw.get("hosting") else "isp",
            "is_vpn": False,
            "vpn_service": "",
            "is_tor": False,
            "is_proxy": bool(raw.get("proxy")),
            "is_datacenter": bool(raw.get("hosting")),
            "datacenter": "",
            "is_abuser": False,
            "is_mobile": bool(raw.get("mobile")),
        }
    except Exception:
        return None


def query_local_mmdb(ip: str, mmdb_path: str) -> Optional[Dict[str, Any]]:
    if not mmdb_path or not Path(mmdb_path).is_file():
        return None
    try:
        import maxminddb  # type: ignore

        with maxminddb.open_database(mmdb_path) as reader:
            rec = reader.get(ip)
            if not rec:
                return None
            cc = ((rec.get("country") or {}).get("iso_code") or "").upper()
            country = ((rec.get("country") or {}).get("names") or {}).get("de") or (
                (rec.get("country") or {}).get("names") or {}
            ).get("en", "")
            city = ((rec.get("city") or {}).get("names") or {}).get("de") or (
                (rec.get("city") or {}).get("names") or {}
            ).get("en", "")
            return {
                "source": "mmdb",
                "ip": ip,
                "cc": cc,
                "country": country,
                "city": city,
                "asn": "",
                "org": "",
                "net_type": "",
                "is_vpn": False,
                "vpn_service": "",
                "is_tor": False,
                "is_proxy": False,
                "is_datacenter": False,
                "datacenter": "",
                "is_abuser": False,
                "is_mobile": False,
            }
    except Exception:
        return None


def apply_local_vpn_tor_heuristics(info: Dict[str, Any]) -> Dict[str, Any]:
    """Enrich keyless API responses with well-known Tor/VPN ASN/org heuristics."""
    org_low = f"{info.get('org', '')} {info.get('datacenter', '')}".lower()
    if not info.get("is_tor"):
        for needle in KNOWN_TOR_ORGS:
            if needle in org_low:
                info["is_tor"] = True
                break
    if not info.get("is_vpn") and not info.get("is_tor"):
        for needle, label in KNOWN_VPN_ORGS:
            if needle in org_low:
                info["is_vpn"] = True
                info["vpn_service"] = label
                break
    return info


def lookup_ip(
    ip: str,
    conn: Optional[sqlite3.Connection],
    cfg: Dict[str, Any],
    budget_state: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    cached = cache_get(conn, ip)
    if cached and cached.get("cc"):
        return cached

    if cfg.get("mmdb_path"):
        local = query_local_mmdb(ip, cfg["mmdb_path"])
        if local and cfg.get("mode") == "offline":
            return local

    if cfg.get("mode") == "offline":
        return cached

    now = time.monotonic()
    remaining = budget_state["deadline"] - now
    if remaining < 0.6 or budget_state["live_count"] >= MAX_LIVE_LOOKUPS_PER_MAIL:
        return cached

    budget_state["live_count"] += 1
    t = min(HTTP_TIMEOUT, max(0.8, remaining - 0.1))

    res: Optional[Dict[str, Any]] = None
    api_key = (cfg.get("ipapi_is_key") or "").strip()

    # 1. With a free ipapi.is API key: full precision (location + VPN + Tor + Proxy + Abuse + Hosting)
    if api_key:
        res = query_ipapi_is(ip, api_key=api_key, timeout=t)

    # 2. Keyless default (or if ipapi.is returned no country_code):
    #    ip-api.com (country, city, AS, org, proxy, hosting, mobile — no key needed!)
    #    with HTTPS fallback to ipwho.is!
    if not res or not res.get("cc"):
        rem2 = budget_state["deadline"] - time.monotonic()
        if rem2 >= 0.8:
            alt = query_ip_api_com(ip, timeout=min(HTTP_TIMEOUT, rem2))
            if not alt:
                rem3 = budget_state["deadline"] - time.monotonic()
                if rem3 >= 0.8:
                    alt = query_ipwho_is(ip, timeout=min(HTTP_TIMEOUT, rem3))
            if alt:
                if res:
                    # Merge missing geo/hosting fields from alt into res
                    for k in ("cc", "country", "city", "asn", "org", "net_type"):
                        if not res.get(k) and alt.get(k):
                            res[k] = alt[k]
                    for k in ("is_proxy", "is_datacenter", "is_mobile", "is_vpn", "is_tor"):
                        if alt.get(k):
                            res[k] = True
                else:
                    res = alt

    if res:
        res = apply_local_vpn_tor_heuristics(res)
        if res.get("cc") or res.get("org"):
            cache_put(conn, ip, res)
    return res or cached


def classify_network(info: Dict[str, Any], lang: str = "de") -> Tuple[str, str]:
    """Returns (compact_human_label, risk_token)."""
    is_de = lang == "de"
    if info.get("is_tor"):
        return ("Tor Exit-Node" if is_de else "Tor Exit Node", "tor")
    if info.get("is_vpn"):
        svc = info.get("vpn_service") or ""
        label = f"VPN ({svc})" if svc else "VPN"
        return (label, "vpn")
    if info.get("is_proxy"):
        return ("Proxy", "proxy")
    if info.get("is_abuser"):
        return ("Abuse-IP" if is_de else "Abuse IP", "abuser")
    if info.get("is_mobile"):
        return ("Mobilfunk" if is_de else "Mobile", "ok")
    if info.get("is_datacenter") or info.get("net_type") == "hosting":
        return ("Cloud / Hosting", "ok")

    nt = (info.get("net_type") or "").lower()
    if is_de:
        mapping = {
            "isp": "ISP / Festnetz",
            "business": "Unternehmen",
            "education": "Uni / Forschung",
            "government": "Behörde",
        }
    else:
        mapping = {
            "isp": "ISP / Residential",
            "business": "Business",
            "education": "Education / Research",
            "government": "Government",
        }
    return (mapping.get(nt, ""), "ok")


# ---------------- Email Analysis ----------------

def parse_received_timestamp(received_val: str) -> Optional[datetime]:
    if ";" not in received_val:
        return None
    date_part = received_val.rsplit(";", 1)[-1].strip()
    # Strip trailing comments like "(CET)" or "(UTC)" safely — parsedate_to_datetime handles them usually,
    # but fallback by removing parenthesized comments if needed.
    for cand in (date_part, re.sub(r"\([^)]*\)", "", date_part).strip()):
        try:
            dt = email.utils.parsedate_to_datetime(cand)
            if dt is not None:
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                return dt
        except Exception:
            continue
    return None


def analyze_sender_timezone(msg: email.message.Message, lang: str = "de") -> Tuple[str, str, str]:
    """
    Extracts sender timezone from Date: header.
    Returns (full_label_for_details, short_badge_if_foreign, status: 'local'|'utc'|'foreign'|'').
    """
    date_hdr = msg.get("Date")
    if not date_hdr:
        return ("", "", "")
    try:
        dt = email.utils.parsedate_to_datetime(date_hdr.strip())
        if dt is None or dt.tzinfo is None:
            return ("", "", "")
        off = dt.utcoffset()
        if off is None:
            return ("", "", "")
        total_min = int(off.total_seconds() // 60)
        sign = "+" if total_min >= 0 else "-"
        abs_min = abs(total_min)
        h, m = divmod(abs_min, 60)
        tz_short = f"UTC{sign}{h}" if m == 0 else f"UTC{sign}{h}:{m:02d}"
        if total_min == 0:
            tz_short = "UTC"
        local_time = dt.strftime("%H:%M")
        time_word = "Ortszeit" if lang == "de" else "local time"
        full_label = f"{tz_short} ({local_time} {time_word})"

        # Compare against local system timezone (respects CET/CEST automatically)
        local_off = datetime.now().astimezone().utcoffset()
        local_min = int(local_off.total_seconds() // 60) if local_off is not None else 60
        if total_min == local_min:
            return (full_label, "", "local")
        if total_min == 0:
            return (full_label, "", "utc")
        return (full_label, tz_short, "foreign")
    except Exception:
        return ("", "", "")


def analyze_tls_chain(msg: email.message.Message, lang: str = "de") -> Tuple[str, str]:
    """
    Inspects ALL Received headers for Post-Quantum TLS (ML-KEM / Kyber),
    TLS versions, ciphers, and unencrypted external hops.
    Returns (details_summary, status: 'pq'|'ok'|'weak'|'plain'|'').
    """
    received_all = msg.get_all("Received") or []
    if not received_all:
        return ("", "")

    pq_algo = ""
    best_tls = ""
    cipher_found = ""
    has_weak_tls = False
    has_plain_external = False
    any_tls = False

    pq_re = re.compile(r"\b((?:X25519|SecP\d+r1)?(?:MLKEM|Kyber)\d*)\b", re.I)
    cipher_re = re.compile(r"\bcipher[=\s]+([A-Z0-9_-]{6,})", re.I)

    for rec in received_all:
        unfolded = re.sub(r"\s+", " ", rec).strip()
        low = unfolded.lower()

        m_pq = pq_re.search(unfolded)
        if m_pq and not pq_algo:
            pq_algo = m_pq.group(1)

        m_c = cipher_re.search(unfolded)
        if m_c and not cipher_found:
            cipher_found = m_c.group(1)

        hop_has_tls = False
        if any(k in low for k in ("tls1_3", "tlsv1.3", "tls1.3", "tls 1.3")):
            hop_has_tls = True
            any_tls = True
            best_tls = "TLS 1.3"
        elif any(k in low for k in ("tls1_2", "tlsv1.2", "tls1.2", "tls 1.2")):
            hop_has_tls = True
            any_tls = True
            if best_tls != "TLS 1.3":
                best_tls = "TLS 1.2"
        elif any(k in low for k in ("tls1_0", "tlsv1.0", "tls1.0", "tls1_1", "tlsv1.1", "tls1.1")):
            hop_has_tls = True
            any_tls = True
            has_weak_tls = True
            if not best_tls:
                best_tls = "TLS 1.0/1.1"
        elif any(k in low for k in ("esmtps", "smtps", "lmtps", "using tls", "tls", "ssl")):
            hop_has_tls = True
            any_tls = True
            if not best_tls:
                best_tls = "TLS"

        # Check for unencrypted external SMTP hop (ignore pure localhost/internal-only hops)
        if not hop_has_tls and re.search(r"\bwith\s+e?smtp\b", low):
            if extract_ips_from_received(unfolded):
                has_plain_external = True

    if has_plain_external:
        if lang == "de":
            base = f"{best_tls} — Warnung: unverschlüsselter Zwischen-Hop" if any_tls else "Unverschlüsselter SMTP-Hop (kein TLS)"
        else:
            base = f"{best_tls} — Warning: unencrypted intermediate hop" if any_tls else "Unencrypted SMTP hop (no TLS)"
        return (base, "plain")

    if has_weak_tls:
        lbl = "veraltet" if lang == "de" else "obsolete"
        return (f"{best_tls} ({lbl} — TLS 1.0/1.1)", "weak")

    if pq_algo:
        tls_ver = best_tls or "TLS 1.3"
        extra = f" · {cipher_found}" if cipher_found else ""
        return (f"{tls_ver} · Post-Quantum ({pq_algo}){extra}", "pq")

    if any_tls:
        extra = f" ({cipher_found})" if cipher_found else ""
        return (f"{best_tls}{extra}", "ok")

    return ("", "")


def analyze_dkim_crypto(msg: email.message.Message, lang: str = "de") -> Tuple[str, str]:
    """
    Extracts DKIM algorithm, signing domain, and key bit-size from DKIM-Signature
    and Authentication-Results. Flags weak <=1024-bit RSA or SHA-1 keys.
    Returns (summary_string, weak_flag: 'yes'|'').
    """
    sig = decode_mime_header(msg.get("DKIM-Signature"))
    auth_all = " ".join(decode_mime_header(a) for a in (msg.get_all("Authentication-Results") or []))

    if not sig and "dkim=" not in auth_all.lower():
        return ("", "")

    if not sig and re.search(r"\bdkim=none\b", auth_all, re.I) and not re.search(r"\bdkim=(?:pass|fail|neutral|temperror|permerror)\b", auth_all, re.I):
        return ("", "")

    algo = ""
    domain = ""
    bits = 0

    if sig:
        m_a = re.search(r"\ba\s*=\s*([a-z0-9-]+)", sig, re.I)
        if m_a and m_a.group(1).lower() not in ("none", "null", "-"):
            algo = m_a.group(1).lower()
        m_d = re.search(r"\bd\s*=\s*([a-z0-9._-]+)", sig, re.I)
        if m_d and "." in m_d.group(1) and m_d.group(1).lower() not in ("none", "null", "-"):
            domain = m_d.group(1).lower()

    if not algo:
        m_ha = re.search(r"header\.a\s*=\s*([a-z0-9-]+)", auth_all, re.I)
        if m_ha and m_ha.group(1).lower() not in ("none", "null", "-"):
            algo = m_ha.group(1).lower()
    if not domain:
        m_hd = re.search(r"header\.d\s*=\s*([a-z0-9._-]+)", auth_all, re.I)
        if m_hd and "." in m_hd.group(1) and m_hd.group(1).lower() not in ("none", "null", "-"):
            domain = m_hd.group(1).lower()

    m_bits = re.search(r"\((\d{3,4})-bit\s+key", auth_all, re.I)
    if m_bits:
        try:
            bits = int(m_bits.group(1))
        except ValueError:
            bits = 0

    weak = ""
    parts: List[str] = []

    if "ed25519" in algo:
        parts.append("Ed25519")
    elif "rsa" in algo:
        if bits:
            parts.append(f"RSA-{bits}")
            if bits < 2048:
                weak = "yes"
        else:
            parts.append("RSA")
    elif bits:
        parts.append(f"{bits}-Bit")
        if bits < 2048:
            weak = "yes"

    if "sha256" in algo:
        parts.append("SHA-256")
    elif "sha1" in algo:
        parts.append("SHA-1 (veraltet)" if lang == "de" else "SHA-1 (obsolete)")
        weak = "yes"

    if not parts and not domain:
        return ("", "")

    summary = " · ".join(parts)
    if domain:
        summary = f"{summary} ({domain})" if summary else domain
    if weak and bits and bits < 2048:
        summary += " — schwacher Schlüssel" if lang == "de" else " — weak key"
    return (summary, weak)


def compute_transit(msg: email.message.Message, lang: str = "de") -> Tuple[str, str]:
    date_hdr = msg.get("Date")
    received_hdrs = msg.get_all("Received") or []
    if not date_hdr or not received_hdrs:
        return ("", "")
    try:
        sent_dt = email.utils.parsedate_to_datetime(date_hdr.strip())
        if sent_dt is None:
            return ("", "")
        if sent_dt.tzinfo is None:
            sent_dt = sent_dt.replace(tzinfo=timezone.utc)
    except Exception:
        return ("", "")

    recv_dt = parse_received_timestamp(received_hdrs[0])
    if recv_dt is None:
        return ("", "")

    delta = int((recv_dt - sent_dt).total_seconds())
    is_de = lang == "de"
    if delta < -120:
        mins = abs(delta) // 60
        lbl = "Uhrenversatz" if is_de else "Clock skew"
        return (f"{lbl} (-{mins} min)", "skew")
    if delta < 0:
        delta = 0

    if delta == 0:
        return ("< 1 s", "ok")
    if delta < 60:
        return (f"{delta} s", "ok")
    if delta < 300:
        m, s = divmod(delta, 60)
        return (f"{m} min {s} s", "ok")
    if delta < 1800:
        m = delta // 60
        lbl = "verzögert" if is_de else "delayed"
        return (f"{m} min ({lbl})", "slow")
    if delta < 86400:
        h, rem = divmod(delta, 3600)
        m = rem // 60
        lbl = "stark verzögert" if is_de else "heavily delayed"
        return (f"{h} h {m} min ({lbl})", "delayed")
    d = delta // 86400
    h = (delta % 86400) // 3600
    lbl = "stark verzögert" if is_de else "heavily delayed"
    return (f"{d} d {h} h ({lbl})", "delayed")


def detect_spoofing(msg: email.message.Message, lang: str = "de") -> str:
    warnings: List[str] = []
    is_de = lang == "de"

    from_raw = decode_mime_header(msg.get("From"))
    from_name, from_addr = email.utils.parseaddr(from_raw)
    from_dom = base_domain(extract_email_domain(from_addr))

    # 1. Display name pretends to be a different email address
    if from_name and "@" in from_name and from_dom:
        m = re.search(r"([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})", from_name)
        if m:
            fake_dom = base_domain(extract_email_domain(m.group(1)))
            if fake_dom and fake_dom != from_dom:
                if is_de:
                    warnings.append(f"Absendername nennt fremde Adresse ({m.group(1)} statt @{from_dom})")
                else:
                    warnings.append(f"Display name mentions foreign address ({m.group(1)} instead of @{from_dom})")

    # 2. Reply-To domain mismatch
    reply_raw = decode_mime_header(msg.get("Reply-To"))
    if reply_raw and from_dom:
        _, reply_addr = email.utils.parseaddr(reply_raw)
        reply_dom = base_domain(extract_email_domain(reply_addr))
        if reply_dom and reply_dom != from_dom:
            if is_de:
                warnings.append(f"Reply-To-Domain weicht ab ({reply_dom} ≠ {from_dom})")
            else:
                warnings.append(f"Reply-To domain differs ({reply_dom} ≠ {from_dom})")

    # 3. Return-Path mismatch when DKIM didn't pass for From domain
    rp_raw = msg.get("Return-Path") or ""
    _, rp_addr = email.utils.parseaddr(rp_raw)
    rp_dom = base_domain(extract_email_domain(rp_addr))
    auth_res = (msg.get("Authentication-Results") or "").lower()
    has_aligned_dkim = "dkim=pass" in auth_res and (from_dom in auth_res if from_dom else False)
    if rp_dom and from_dom and rp_dom != from_dom and not has_aligned_dkim:
        # Only warn if not a standard automated list/ESP or if SPF/DMARC didn't pass
        if "dmarc=pass" not in auth_res:
            if is_de:
                warnings.append(f"Envelope-Absender weicht ab ({rp_dom} ≠ {from_dom})")
            else:
                warnings.append(f"Envelope sender differs ({rp_dom} ≠ {from_dom})")

    return "; ".join(warnings)


def clean_client_name(raw: str) -> str:
    """Shortens verbose User-Agent / X-Mailer strings cleanly (with Display MUA patterns)."""
    s = re.sub(r"\s+", " ", raw).strip()
    low = s.lower()

    # Yahoo Mail's ugly internal WebService / hermes_yahoo strings
    if "hermes_yahoo" in low or "yahoomail" in low or (low.startswith("webservice/") and "yahoo" in low):
        return "Yahoo Mail"
    if low.startswith("apple mail"):
        return "Apple Mail"
    if low.startswith("iphone mail"):
        return "iPhone Mail"
    if low.startswith("ipad mail"):
        return "iPad Mail"
    if "icloud mailclient" in low:
        return "Apple iCloud Mail"
    if "fairemail" in low:
        return "FairEmail"
    if "k-9" in low or "k9mail" in low:
        return "K-9 Mail"
    if "aquamail" in low or "aqua mail" in low:
        return "AquaMail"
    if "em client" in low:
        return "eM Client"
    if "mailmate" in low:
        return "MailMate"
    if "airmail" in low:
        return "Airmail"
    if "mailspring" in low:
        return "Mailspring"
    if "mailbird" in low:
        return "Mailbird"
    if "postbox" in low:
        return "Postbox"
    if "canary mail" in low:
        return "Canary Mail"
    if "mimestream" in low:
        return "Mimestream"
    if "bluemail" in low:
        return "BlueMail"
    if "samsung mail" in low:
        return "Samsung Mail"
    if "the bat!" in low:
        return "The Bat!"
    if "foxmail" in low:
        return "Foxmail"
    if "geary" in low:
        return "Geary"
    if "sylpheed" in low:
        return "Sylpheed"
    if "seamonkey" in low:
        return "SeaMonkey"
    if "alpine" in low:
        return "Alpine"
    if "aerc" in low:
        return "aerc"
    if "snappymail" in low:
        return "SnappyMail"
    if "rainloop" in low:
        return "RainLoop"
    if "sogomail" in low or "sogo" in low:
        return "SOGo Webmail"
    if "nextcloud mail" in low:
        return "Nextcloud Mail"
    if "horde" in low:
        return "Horde Webmail"
    if "squirrelmail" in low:
        return "SquirrelMail"
    if "open-xchange" in low:
        return "Open-Xchange"
    if "zimbra" in low:
        return "Zimbra"
    if "kopano" in low:
        return "Kopano"
    if "kerio" in low:
        return "Kerio Connect"
    if "hcl notes" in low:
        return "HCL Notes"
    if "lotus notes" in low or "ibm notes" in low:
        return "Lotus Notes"
    if "gmx mail" in low or "gmx.com" in low or "global mail exchange" in low or "global message exchange" in low:
        return "GMX Mail"
    if "web.de" in low:
        return "WEB.DE Mail"
    if "t-online" in low:
        return "T-Online Mail"
    if "zoho mail" in low:
        return "Zoho Mail"
    if "zoho campaigns" in low:
        return "Zoho Campaigns"
    if "mailchimp mailer" in low:
        return "Mailchimp"
    if "zendesk mailer" in low:
        return "Zendesk"
    if "nodemailer" in low:
        return "Nodemailer"
    if "swiftmailer" in low:
        return "SwiftMailer"
    if "symfony" in low:
        return "Symfony Mailer"
    if "wordpress" in low or "wpforms" in low:
        return "WordPress"
    if "drupal" in low:
        return "Drupal"
    if "typo3" in low:
        return "TYPO3"

    m = re.match(r"kmail/(\d+\.\d+)", s, re.I)
    if m:
        return f"KMail {m.group(1)}"
    m = re.search(r"(?:mozilla\s+)?thunderbird[/\s](\d+)", s, re.I)
    if m:
        return f"Thunderbird {m.group(1)}"
    m = re.search(r"betterbird[/\s](\d+)", s, re.I)
    if m:
        return f"Betterbird {m.group(1)}"
    m = re.search(r"roundcube\s+webmail[/\s](\d+\.\d+)", s, re.I)
    if m:
        return f"Roundcube {m.group(1)}"
    m = re.search(r"phpmailer\s+(\d+\.\d+)", s, re.I)
    if m:
        return f"PHPMailer {m.group(1)}"
    m = re.search(r"microsoft\s+outlook(?:\s+express)?\s*(\d+(?:\.\d+)?)?", s, re.I)
    if m:
        return f"Outlook {m.group(1)}".strip() if m.group(1) else "Microsoft Outlook"
    m = re.search(r"evolution\s+(\d+\.\d+)", s, re.I)
    if m:
        return f"Evolution {m.group(1)}"
    m = re.search(r"claws\s+mail\s+(\d+\.\d+)", s, re.I)
    if m:
        return f"Claws Mail {m.group(1)}"
    m = re.search(r"(neo)?mutt[/\s](\d+\.\d+)", s, re.I)
    if m:
        prefix = "NeoMutt" if m.group(1) else "Mutt"
        return f"{prefix} {m.group(2)}"
    if "x-mimeole" in low or "microsoft mimeole" in low:
        return "Microsoft Exchange / Outlook"
    # Generic cleanup: strip parenthesized build/OS bloat if very long
    short = re.sub(r"\s*\([^)]{8,}\)", "", s).strip()
    return short[:32] if short else s[:32]


def detect_client(msg: email.message.Message) -> str:
    """
    Returns clean short mail client name from User-Agent / X-Mailer / X-Mail-Agent /
    X-Newsreader / X-MimeOLE, or infers clients using Display Mail User Agent heuristics.
    """
    for hname in ("User-Agent", "X-Mailer", "X-Mail-Agent", "X-Newsreader"):
        val = decode_mime_header(msg.get(hname))
        if val:
            return clean_client_name(val)

    mimeole = decode_mime_header(msg.get("X-MimeOLE"))
    if mimeole:
        return clean_client_name(mimeole)

    mid_raw = (msg.get("Message-ID") or msg.get("Message-Id") or "").strip()
    mid = mid_raw.lower()
    hdr_keys = {k.lower() for k in msg.keys()}

    # FairEmail signature (from Display Mail User Agent T): X-Correlation-ID equals Message-ID
    corr_id = (msg.get("X-Correlation-ID") or "").strip()
    if corr_id and mid_raw and corr_id == mid_raw:
        return "FairEmail"

    if "x-kmail-transport" in hdr_keys or "x-kmail-fcc" in hdr_keys or "kmail" in mid:
        return "KDE KMail"
    if "x-universally-unique-identifier" in hdr_keys or any(k.startswith("x-apple-mail") for k in hdr_keys):
        return "Apple Mail"
    if "x-evolution-source" in hdr_keys or "x-evolution-account" in hdr_keys:
        return "GNOME Evolution"
    if "x-roundcube-sender" in hdr_keys:
        return "Roundcube"
    if "x-pm-origin" in hdr_keys or "x-proton-original-message-id" in hdr_keys or "@proton.me>" in mid or "@protonmail." in mid:
        return "Proton Mail"
    if "@mail.gmail.com>" in mid or ("x-google-smtp-source" in hdr_keys and "x-gm-message-state" in hdr_keys):
        return "Gmail"
    if "@email.teams.microsoft.com>" in mid or (msg.get("X-OriginatorOrg") or "").strip().lower() == "email.teams.microsoft.com":
        return "Microsoft Teams"
    if (
        (msg.get("X-MS-Exchange-CrossTenant-FromEntityHeader") or "").strip().lower() == "internet"
        and (msg.get("X-OriginatorOrg") or "").strip().lower() == "outlook.com"
    ):
        return "Outlook.com"
    if (
        "prod.outlook.com>" in mid
        or "prod.exchangelabs.com>" in mid
        or "outlook.com" in (msg.get("X-ClientProxiedBy") or "").lower()
        or ("x-ms-has-attach" in hdr_keys and "thread-topic" in hdr_keys)
    ):
        return "Outlook / M365"
    if "@tutanota.com>" in mid or "@tuta.com>" in mid or "@tuta.io>" in mid:
        return "Tuta Mail"
    if "@fastmail." in mid or "@messagingengine.com>" in mid:
        return "Fastmail"
    if "@icloud.com>" in mid or "@me.com>" in mid:
        return "Apple iCloud Mail"
    if "@spark>" in mid:
        return "Spark"
    if "@email.android.com>" in mid:
        return "Android Mail"
    if "3c-app-gmx-" in mid or "msvc-mesg-gmx" in mid:
        return "GMX Mail"
    if "3c-app-webde-" in mid or "msvc-mesg-web" in mid:
        return "WEB.DE Mail"
    if "@fritz.box>" in mid:
        return "FRITZ!Box"
    if "<mdaemon-" in mid:
        return "MDaemon"
    if "<pine." in mid:
        return "Pine"
    if "<rt-" in mid:
        return "Request Tracker"
    if ".javamail." in mid:
        return "JavaMail"
    return ""


def extract_unsubscribe_url(msg: email.message.Message) -> str:
    """Extracts best clickable URL (prefers https/http over mailto) from List-Unsubscribe."""
    raw = decode_mime_header(msg.get("List-Unsubscribe"))
    if not raw:
        return ""
    candidates = [c.strip() for c in re.findall(r"<([^>]+)>", raw) if c.strip()]
    if not candidates:
        candidates = [c.strip() for c in raw.split(",") if c.strip()]
    http_url = ""
    mailto_url = ""
    for cand in candidates:
        low = cand.lower()
        if low.startswith("https://") or low.startswith("http://"):
            if not http_url:
                http_url = cand
        elif low.startswith("mailto:"):
            if not mailto_url:
                mailto_url = cand
    return http_url or mailto_url


def detect_provider(msg: email.message.Message) -> str:
    # Only inspect the SENDING side ('from ...' before ' by ') of external SMTP Received
    # headers — NEVER recipient-side internal local delivery hops (LMTP/LMTPS/local,
    # e.g. Mailbox.org's 'from mx3.mailbox.org by director-21.heinlein-hosting.de with LMTPS')!
    from_clauses: List[str] = []
    for rec in msg.get_all("Received") or []:
        unfolded = re.sub(r"\s+", " ", rec).strip()
        if re.search(r"\bwith\s+(?:lmtps?|local|dovecot)\b", unfolded, re.I):
            continue
        before_by = re.split(r"\s+by\s+", unfolded, maxsplit=1, flags=re.I)[0]
        # Skip inbound MX servers acting as internal forwarders (mx1.*, mx3.* etc.)
        m_fh = HOST_FROM_RE.search(before_by)
        if m_fh and re.match(r"^mx\d*[-.]", m_fh.group(1), re.I):
            continue
        from_clauses.append(before_by)

    haystack = " ".join(
        [
            " ".join(from_clauses),
            msg.get("Return-Path") or "",
            msg.get("DKIM-Signature") or "",
            msg.get("Message-ID") or "",
            msg.get("X-Mailer") or "",
            msg.get("Feedback-ID") or "",
        ]
    ).lower()

    is_simplelogin = bool(msg.get("X-SimpleLogin-Type") or msg.get("X-SimpleLogin-EmailLog-ID"))

    detected = ""
    if msg.get("X-SES-Outgoing"):
        detected = "Amazon SES"
    elif msg.get("X-SG-EID"):
        detected = "SendGrid"
    elif msg.get("X-MC-User"):
        detected = "Mailchimp"
    elif msg.get("X-PM-Message-Id"):
        detected = "Postmark"
    elif msg.get("X-Sib-Id") or msg.get("X-Mailin-EID"):
        detected = "Brevo"
    elif msg.get("X-Pardot-Route") and msg.get("X-Pardot-LB"):
        detected = "Salesforce Pardot"
    elif msg.get("X-Mailgun-Sending-Ip") or msg.get("X-Mailgun-Sid"):
        detected = "Mailgun"
    elif msg.get("X-MailerLite-ID") or msg.get("X-ML-ID"):
        detected = "MailerLite"
    elif msg.get("X-HubSpot-MID"):
        detected = "HubSpot"
    elif msg.get("X-Klaviyo-Message-Id"):
        detected = "Klaviyo"
    elif msg.get("X-CampaignMonitor-ID"):
        detected = "Campaign Monitor"
    elif msg.get("X-Intercom-Notification"):
        detected = "Intercom"
    elif msg.get("X-Zendesk-Ticket-Id"):
        detected = "Zendesk"
    elif msg.get("X-eBay-MailTracker"):
        detected = "eBay"
    elif msg.get("X-Bugzilla-Reason"):
        detected = "Bugzilla"
    elif msg.get("X-Forefront-Antispam-Report"):
        detected = "Microsoft 365"
    else:
        for needle, label in ESP_PATTERNS:
            if needle in haystack:
                if is_simplelogin and label == "SimpleLogin":
                    continue
                detected = label
                break

    if is_simplelogin:
        return f"{detected} · SimpleLogin" if detected else "SimpleLogin"
    return detected


def parse_hops(msg: email.message.Message) -> List[Dict[str, str]]:
    """
    Walks Received headers oldest -> newest and extracts hostnames & public IPs.
    Also considers X-Originating-IP and Forefront CIP as earliest origin IP.
    """
    hops: List[Dict[str, str]] = []
    seen_ips: set[str] = set()

    # Check explicit originating IP headers first
    for hname in ("X-Originating-IP", "X-Sender-IP"):
        val = msg.get(hname)
        if val:
            for ip in extract_ips_from_text(val):
                if ip not in seen_ips:
                    seen_ips.add(ip)
                    hops.append({"host": hname, "ip": ip})

    forefront = msg.get("X-Forefront-Antispam-Report") or ""
    m_cip = CIP_RE.search(forefront)
    if m_cip:
        pub = is_public_ip(m_cip.group(1))
        if pub and pub not in seen_ips:
            seen_ips.add(pub)
            hops.append({"host": "M365-Origin", "ip": pub})

    # Walk Received headers oldest (bottom) -> newest (top)
    received_all = list(reversed(msg.get_all("Received") or []))
    for rec in received_all:
        unfolded = re.sub(r"\s+", " ", rec).strip()
        ips = extract_ips_from_received(unfolded)
        m_from = HOST_FROM_RE.search(unfolded)
        m_by = HOST_BY_RE.search(unfolded)
        host = ""
        if m_from:
            host = m_from.group(1).strip("[]();,")
        elif m_by:
            host = m_by.group(1).strip("[]();,")

        # Keep hop if it has a new public IP or a distinct external hostname
        chosen_ip = ""
        for ip in ips:
            if ip not in seen_ips:
                chosen_ip = ip
                seen_ips.add(ip)
                break
        if chosen_ip or (host and host.lower() not in ("localhost", "127.0.0.1")):
            hops.append({"host": host or chosen_ip, "ip": chosen_ip})

    return hops


def encode_header_line(name: str, value: str, eol: bytes) -> bytes:
    clean = re.sub(r"[\r\n]+", " ", value).strip()
    if not clean:
        return b""
    try:
        clean.encode("ascii")
        return f"{name}: {clean}".encode("ascii") + eol
    except UnicodeEncodeError:
        encoded = email.header.Header(clean, "utf-8", maxlinelen=998).encode()
        return f"{name}: {encoded}".encode("ascii") + eol


def strip_existing_mailmeta_headers(header_block: bytes, eol: bytes) -> bytes:
    """Removes any pre-existing X-MailMeta-* headers (idempotent re-runs), preserving all other bytes."""
    lines = header_block.split(eol)
    out: List[bytes] = []
    skipping = False
    for line in lines:
        if line.lower().startswith(b"x-mailmeta-"):
            skipping = True
            continue
        if skipping and (line.startswith(b" ") or line.startswith(b"\t")):
            continue
        skipping = False
        out.append(line)
    return eol.join(out)


def analyze_message(raw: bytes, cfg: Dict[str, Any]) -> Dict[str, str]:
    parser = email.parser.BytesHeaderParser()
    msg = parser.parsebytes(raw)
    conn = init_cache()

    budget_state = {
        "deadline": time.monotonic() + MAX_TOTAL_BUDGET,
        "live_count": 0,
    }

    lang = resolve_lang(cfg)
    headers: Dict[str, str] = {"X-MailMeta-Version": VERSION}

    # 1. Hops + IP Geolocation / VPN / Tor / Hosting
    hops = parse_hops(msg)
    public_hops = [h for h in hops if h.get("ip")]

    # Determine which IPs to look up: Origin IP first, then last external relay IP
    lookup_targets: List[str] = []
    if public_hops:
        lookup_targets.append(public_hops[0]["ip"])
        if len(public_hops) > 1 and public_hops[-1]["ip"] not in lookup_targets:
            lookup_targets.append(public_hops[-1]["ip"])
        if cfg.get("lookup_all_hops") and len(public_hops) > 2:
            for h in public_hops[1:-1]:
                if h["ip"] not in lookup_targets:
                    lookup_targets.append(h["ip"])

    ip_infos: Dict[str, Dict[str, Any]] = {}
    for ip in lookup_targets:
        info = lookup_ip(ip, conn, cfg, budget_state)
        if info:
            ip_infos[ip] = info

    origin_ip = public_hops[0]["ip"] if public_hops else ""
    origin_info = ip_infos.get(origin_ip) if origin_ip else None

    if origin_ip:
        headers["X-MailMeta-Origin-IP"] = origin_ip

    if origin_info:
        cc = origin_info.get("cc") or ""
        city = origin_info.get("city") or ""
        org = origin_info.get("org") or ""
        asn = origin_info.get("asn") or ""

        cc_flag = country_flag(cc) if cc else ""
        cc_disp = format_cc_flag(cc) if cc else ""

        if cc:
            headers["X-MailMeta-Country"] = cc
        if cc_flag:
            headers["X-MailMeta-Flag"] = cc_flag

        loc_short = " · ".join(p for p in [cc, city] if p)
        if loc_short:
            headers["X-MailMeta-Location"] = loc_short

        parts = [p for p in [cc_disp, city, org] if p]
        origin_summary = " · ".join(parts)
        if asn:
            origin_summary = f"{origin_summary} ({asn})" if origin_summary else asn
        if origin_summary:
            headers["X-MailMeta-Origin"] = origin_summary

        # Deduplicated ASN/Org summary for the bottom bar (doesn't repeat CC/City from badge!)
        asn_org = " · ".join(p for p in [asn, org] if p)
        if asn_org:
            headers["X-MailMeta-ASN"] = asn_org

        net_label, risk = classify_network(origin_info, lang)
        # Also escalate risk if ANY public hop is Tor or VPN!
        if risk == "ok":
            for h in public_hops[1:]:
                hi = ip_infos.get(h["ip"])
                if hi:
                    hl, hr = classify_network(hi, lang)
                    if hr in ("tor", "vpn", "proxy", "abuser"):
                        net_label = f"{net_label} / Hop: {hl}" if net_label else hl
                        risk = hr
                        break

        if net_label:
            headers["X-MailMeta-Network"] = net_label
        headers["X-MailMeta-Risk"] = risk

    # Hop count, country path (e.g. "2 Stationen (🇮🇪 IE → 🇩🇪 DE)") & readable route string
    if hops:
        n_hops = len(hops)
        if lang == "de":
            hop_word = "1 Station" if n_hops == 1 else f"{n_hops} Stationen"
        else:
            hop_word = "1 hop" if n_hops == 1 else f"{n_hops} hops"
        headers["X-MailMeta-Hops-Count"] = hop_word

        cc_seq: List[str] = []
        route_parts: List[str] = []
        for idx, h in enumerate(hops, 1):
            host = h.get("host") or ""
            ip = h.get("ip") or ""
            hi = ip_infos.get(ip) if ip else None
            tag_bits: List[str] = []
            if hi and hi.get("cc"):
                cc_tag = format_cc_flag(hi["cc"])
                tag_bits.append(cc_tag)
                if not cc_seq or cc_seq[-1] != cc_tag:
                    cc_seq.append(cc_tag)
            if hi and hi.get("is_tor"):
                tag_bits.append("TOR")
            elif hi and hi.get("is_vpn"):
                tag_bits.append(f"VPN:{hi['vpn_service']}" if hi.get("vpn_service") else "VPN")
            elif hi and hi.get("org"):
                tag_bits.append(hi["org"][:26])
            label = host if host else ip
            if ip and ip != host:
                label = f"{label} [{ip}]"
            if tag_bits:
                label = f"{label} ({', '.join(tag_bits)})"
            route_parts.append(f"{idx}) {label}")
        headers["X-MailMeta-Route"] = " → ".join(route_parts)

        # Build country path (e.g. "IE → DE" or "DE")
        if cc_seq:
            cc_path = " → ".join(cc_seq)
            headers["X-MailMeta-Country-Path"] = cc_path
            headers["X-MailMeta-Hops-Summary"] = f"{hop_word} ({cc_path})"
        else:
            headers["X-MailMeta-Hops-Summary"] = hop_word

    # 2. Delivery Transit Time & Sender Timezone
    transit_text, transit_status = compute_transit(msg, lang)
    if transit_text:
        headers["X-MailMeta-Transit"] = transit_text
        headers["X-MailMeta-Transit-Status"] = transit_status

    tz_full, tz_short, tz_status = analyze_sender_timezone(msg, lang)
    if tz_full:
        headers["X-MailMeta-TZ"] = tz_full
    if tz_short:
        headers["X-MailMeta-TZ-Short"] = tz_short
    if tz_status:
        headers["X-MailMeta-TZ-Status"] = tz_status

    # 3. Full-Chain TLS / Post-Quantum & DKIM Key Strength Analysis
    tls_info, tls_status = analyze_tls_chain(msg, lang)
    if tls_info:
        headers["X-MailMeta-TLS"] = tls_info
    if tls_status:
        headers["X-MailMeta-TLS-Status"] = tls_status

    dkim_info, dkim_weak = analyze_dkim_crypto(msg, lang)
    if dkim_info:
        headers["X-MailMeta-DKIM-Info"] = dkim_info
    if dkim_weak:
        headers["X-MailMeta-DKIM-Weak"] = dkim_weak

    # 4. Anti-Spoofing Check
    spoof = detect_spoofing(msg, lang)
    if spoof:
        headers["X-MailMeta-Spoof"] = spoof

    # 4. Mail Provider / ESP & Mail Client Detection (deduplicated!)
    provider = detect_provider(msg)
    client = detect_client(msg)

    # Avoid redundant Provider + Client pairs like "Google" + "Gmail", "GMX" + "GMX Mail",
    # "Microsoft 365" + "Outlook / M365", or exact duplicates.
    redundant_pairs = {
        ("google", "gmail"),
        ("google workspace", "gmail"),
        ("microsoft 365", "outlook / m365"),
        ("microsoft 365", "outlook.com"),
        ("microsoft 365", "microsoft teams"),
        ("microsoft teams", "microsoft teams"),
        ("proton mail", "proton mail"),
        ("tuta mail", "tuta mail"),
        ("fastmail", "fastmail"),
        ("apple icloud", "apple icloud mail"),
        ("gmx", "gmx mail"),
        ("web.de", "web.de mail"),
        ("t-online", "t-online mail"),
        ("yahoo", "yahoo mail"),
        ("zoho mail", "zoho mail"),
        ("fritz!box", "fritz!box"),
    }
    pl, cl = provider.lower(), client.lower()
    if provider and pl != cl and (pl, cl) not in redundant_pairs:
        headers["X-MailMeta-Provider"] = provider

    if client:
        headers["X-MailMeta-Client"] = client

    unsub = extract_unsubscribe_url(msg)
    if unsub:
        headers["X-MailMeta-Unsubscribe"] = unsub

    if conn is not None:
        try:
            conn.close()
        except Exception:
            pass

    return headers


def enrich_raw_email(raw: bytes, cfg: Dict[str, Any]) -> bytes:
    if not raw:
        return raw

    # Detect header/body separator & line ending without modifying body bytes
    sep_crlf = raw.find(b"\r\n\r\n")
    sep_lf = raw.find(b"\n\n")
    if sep_crlf != -1 and (sep_lf == -1 or sep_crlf < sep_lf):
        eol = b"\r\n"
        split_idx = sep_crlf
    elif sep_lf != -1:
        eol = b"\n"
        split_idx = sep_lf
    else:
        eol = b"\r\n" if b"\r\n" in raw else b"\n"
        split_idx = len(raw)

    header_block = raw[:split_idx]
    rest = raw[split_idx:]

    new_headers = analyze_message(raw, cfg)
    cleaned_headers = strip_existing_mailmeta_headers(header_block, eol)

    prefix = b"".join(
        encode_header_line(k, v, eol) for k, v in new_headers.items() if v
    )
    return prefix + cleaned_headers + rest


def generate_kmail_filter_ini(script_path: str, lang: str = "en") -> str:
    """Generates a ready-to-import KMail filter file (FilterImporterExporter KConfig format)."""
    name = "Klarsicht Forensik" if lang == "de" else "Klarsicht Forensics"
    return (
        "[General]\n"
        "filters=1\n"
        "\n"
        "[Filter #0]\n"
        "Applicability=0\n"
        "AutomaticName=false\n"
        "ConfigureShortcut=true\n"
        "ConfigureToolbar=false\n"
        "Enabled=true\n"
        "Icon=security-high\n"
        "Shortcut=Ctrl+Shift+M\n"
        "StopProcessingHere=false\n"
        f"ToolbarName={name}\n"
        f"action-args-0={script_path}\n"
        "action-name-0=filter app\n"
        "actions=1\n"
        "apply-on=check-mail,manual-filtering\n"
        "identifier=klarsicht-forensics-v1\n"
        f"name={name}\n"
        "operator=all\n"
        "rules=0\n"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Klarsicht companion filter for KDE KMail (GeoIP flags, VPN/Tor, Hops, PQ-TLS, DKIM, Transit, Anti-Spoofing)")
    ap.add_argument("--test-ip", help="Test IP lookup (prints JSON result and exits)")
    ap.add_argument("--dry-run", action="store_true", help="Read email from stdin and print only generated X-MailMeta-* headers")
    ap.add_argument("--offline", action="store_true", help="Offline mode (SQLite cache / local MMDB only, no HTTP requests)")
    ap.add_argument("--lang", choices=["auto", "de", "en"], help="Override output language (default: auto from system locale)")
    ap.add_argument("--export-filter", nargs="?", const=str(Path.home() / "klarsicht-kmail-filter.ini"), metavar="PATH", help="Export a ready-to-import KMail filter file (default: ~/klarsicht-kmail-filter.ini)")
    ap.add_argument("--cache-stats", action="store_true", help="Show local SQLite cache statistics")
    ap.add_argument("--clear-cache", action="store_true", help="Clear local SQLite IP cache")
    ap.add_argument("--set-ipapi-key", help="Save a free ipapi.is API key into ~/.config/kmail-mailmeta/config.json and clear cache")
    args = ap.parse_args()

    cfg = load_config()
    if args.offline:
        cfg["mode"] = "offline"
    if args.lang:
        cfg["lang"] = args.lang

    if args.export_filter:
        out_path = Path(args.export_filter).expanduser()
        script_real = str(Path(__file__).resolve())
        lang = resolve_lang(cfg)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(generate_kmail_filter_ini(script_real, lang), encoding="utf-8")
        if lang == "de":
            print(f"✓ KMail-Filterdatei erstellt: {out_path}")
            print("  In KMail importieren: Einstellungen → Filter einrichten… → Importieren… → KMail-Filter → Datei auswählen → OK")
        else:
            print(f"✓ KMail filter file created: {out_path}")
            print("  Import in KMail: Settings → Configure Filters… → Import… → KMail filters → pick file → OK")
        return 0

    if args.set_ipapi_key is not None:
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        cfg["ipapi_is_key"] = args.set_ipapi_key.strip().strip("'\"")
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        conn = init_cache()
        if conn is not None:
            conn.execute("DELETE FROM ip_cache")
            conn.commit()
            conn.close()
        lang = resolve_lang(cfg)
        if lang == "de":
            print(f"✓ API-Key gespeichert in {CONFIG_FILE} (IP-Cache geleert)")
            print("  Jetzt testen: ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100")
        else:
            print(f"✓ API key saved to {CONFIG_FILE} (IP cache cleared)")
            print("  Test now: ~/.local/bin/kmail-mailmeta.py --test-ip 52.101.84.100")
        return 0

    if args.clear_cache:
        conn = init_cache()
        if conn is None:
            print("Cache database unavailable.")
            return 1
        conn.execute("DELETE FROM ip_cache")
        conn.commit()
        conn.close()
        lang = resolve_lang(cfg)
        if lang == "de":
            print(f"✓ Cache geleert: {CACHE_DB}")
        else:
            print(f"✓ Cache cleared: {CACHE_DB}")
        return 0

    if args.cache_stats:
        conn = init_cache()
        if conn is None:
            print("Cache database unavailable.")
            return 1
        cnt = conn.execute("SELECT COUNT(*) FROM ip_cache").fetchone()[0]
        print(f"Cache: {CACHE_DB} ({cnt} cached IPs)")
        return 0

    if args.test_ip:
        conn = init_cache()
        budget = {"deadline": time.monotonic() + 8.0, "live_count": 0}
        res = lookup_ip(args.test_ip, conn, cfg, budget)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res else 1

    raw = sys.stdin.buffer.read()
    if args.dry_run:
        hdrs = analyze_message(raw, cfg)
        for k, v in hdrs.items():
            print(f"{k}: {v}")
        return 0

    try:
        enriched = enrich_raw_email(raw, cfg)
        sys.stdout.buffer.write(enriched)
        sys.stdout.buffer.flush()
    except Exception:
        # Fail-safe: NEVER lose or corrupt an email
        sys.stdout.buffer.write(raw)
        sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
