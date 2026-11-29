#!/usr/bin/env python3
"""Motor de noticias: titulares reales de varias fuentes (feeds RSS publicos y gratuitos).

Cada noticia guarda titular, medio, fecha y enlace al original. No se inventa ni se
copia el texto completo: solo titular y enlace. Si todo falla, se conserva el archivo anterior.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "news.json")

GN = "https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={gl}:{lang}"

QUERIES = {
    "fiscal": {"es": "fiscalidad internacional empresas impuestos when:7d", "en": "international corporate tax rules when:7d"},
    "soc": {"es": "LLC sociedad limitada normativa empresas extranjeras when:7d", "en": "LLC company formation regulation foreign owners when:7d"},
    "tend": {"es": "tendencias de mercado emprendedores when:7d", "en": "small business market trends when:7d"},
    "opor": {"es": "oportunidades de negocio exportación pymes when:7d", "en": "business opportunities emerging markets SMB when:7d"},
    "banca": {"es": "banca fintech empresas cuentas when:7d", "en": "fintech business banking when:7d"},
}

# Fuentes oficiales directas (RSS publicos)
OFFICIAL = [
    ("fiscal", "en", "IRS", "https://www.irs.gov/newsroom/rss/news-releases"),
    ("fiscal", "en", "OECD", "https://www.oecd.org/en/topics/taxation.rss"),
    ("soc", "en", "U.S. SBA", "https://www.sba.gov/rss/news-releases"),
]


def fetch(url, tries=3):
    last = None
    for n in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 PredecirNegocios/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except Exception as e:
            last = e
            time.sleep(2 * (n + 1))
    raise RuntimeError(f"{url}: {last}")


def parse(xml_bytes, cat, lang, default_source=None):
    items = []
    root = ET.fromstring(xml_bytes)
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        pub = it.findtext("pubDate")
        src_el = it.find("source")
        source = (src_el.text if src_el is not None and src_el.text else default_source) or ""
        if source and title.endswith(" - " + source):
            title = title[: -len(" - " + source)]
        try:
            dt = parsedate_to_datetime(pub).astimezone(timezone.utc) if pub else None
        except Exception:
            dt = None
        if title and link.startswith("http"):
            items.append({"cat": cat, "lang": lang, "title": title, "source": source, "url": link,
                          "date": dt.strftime("%Y-%m-%d %H:%M") if dt else None})
    return items


def main():
    allitems, errors = [], []
    for cat, qs in QUERIES.items():
        for lang, q in qs.items():
            hl, gl = ("es", "ES") if lang == "es" else ("en-US", "US")
            url = GN.format(q=urllib.parse.quote(q), hl=hl, gl=gl, lang=lang)
            try:
                allitems += parse(fetch(url), cat, lang)[:12]
            except Exception as e:
                errors.append(str(e))
    for cat, lang, name, url in OFFICIAL:
        try:
            allitems += parse(fetch(url), cat, lang, name)[:8]
        except Exception as e:
            errors.append(str(e))

    seen, clean = set(), []
    for it in sorted(allitems, key=lambda x: x["date"] or "", reverse=True):
        key = it["title"].lower()[:90]
        if key not in seen:
            seen.add(key)
            clean.append(it)

    if len(clean) < 5:
        print("Pocas noticias, se conserva el archivo anterior.", errors, file=sys.stderr)
        sys.exit(1)

    out = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "items": clean[:150], "errors": errors}
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, OUT)
    print(f"OK: {len(clean)} noticias.")


if __name__ == "__main__":
    main()
