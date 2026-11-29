#!/usr/bin/env python3
"""Motor de noticias: titulares reales de varias fuentes, con foto cuando la fuente la publica.

Fuentes: Bing News (con fotos), Google News y organismos oficiales (IRS, OCDE, SBA).
Cada noticia guarda titular, medio, fecha, enlace al original y foto si existe.
Se ejecuta cada hora. Si todo falla, se conserva el archivo anterior.
"""
import json
import os
import re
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
BING = "https://www.bing.com/news/search?q={q}&format=rss&setlang={lang}&cc={cc}"

QUERIES = {
    "fiscal": {"es": "fiscalidad empresas impuestos", "en": "corporate tax small business"},
    "soc": {"es": "crear empresa sociedad limitada autónomos", "en": "LLC company formation startups"},
    "tend": {"es": "tendencias de consumo comercio electrónico", "en": "ecommerce consumer trends"},
    "opor": {"es": "oportunidades de negocio emprendedores", "en": "business opportunities entrepreneurs"},
    "banca": {"es": "banca fintech pagos empresas", "en": "fintech business banking payments"},
    "amazon": {"es": "Amazon vendedores marketplace", "en": "Amazon sellers marketplace"},
}

OFFICIAL = [
    ("fiscal", "en", "IRS", "https://www.irs.gov/newsroom/rss/news-releases"),
    ("soc", "en", "U.S. SBA", "https://www.sba.gov/rss/news-releases"),
]


def fetch(url, tries=3):
    last = None
    for n in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 PredecirNegocios/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as e:
            last = e
            time.sleep(2 * (n + 1))
    raise RuntimeError(f"{url}: {last}")


def local(tag):
    return tag.rsplit("}", 1)[-1].lower()


def find_image(it):
    for el in it.iter():
        name = local(el.tag)
        if name in ("image", "thumbnail", "content", "enclosure"):
            url = el.get("url") or (el.text or "").strip()
            if url.startswith("http") and (name != "enclosure" or "image" in (el.get("type") or "image")):
                return "https://" + url[7:] if url.startswith("http://") else url
    desc = it.findtext("description") or ""
    m = re.search(r'<img[^>]+src="(https?://[^"]+)"', desc)
    if m:
        u = m.group(1)
        return "https://" + u[7:] if u.startswith("http://") else u
    return None


def clean_link(link):
    # Bing envuelve el enlace: extraer la URL original del medio
    if "bing.com/news/apiclick" in link:
        q = urllib.parse.parse_qs(urllib.parse.urlparse(link).query)
        if q.get("url"):
            return q["url"][0]
    return link


def parse(xml_bytes, cat, lang, default_source=None):
    items = []
    root = ET.fromstring(xml_bytes)
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = clean_link((it.findtext("link") or "").strip())
        pub = it.findtext("pubDate")
        source = default_source or ""
        for el in it:
            if local(el.tag) == "source" and el.text:
                source = el.text.strip()
        if not source:
            source = urllib.parse.urlparse(link).netloc.replace("www.", "")
        if source and title.endswith(" - " + source):
            title = title[: -len(" - " + source)]
        try:
            dt = parsedate_to_datetime(pub).astimezone(timezone.utc) if pub else None
        except Exception:
            dt = None
        if title and link.startswith("http"):
            items.append({"cat": cat, "lang": lang, "title": title, "source": source, "url": link,
                          "image": find_image(it), "date": dt.strftime("%Y-%m-%d %H:%M") if dt else None})
    return items


def main():
    allitems, errors = [], []
    for cat, qs in QUERIES.items():
        for lang, q in qs.items():
            cc = "ES" if lang == "es" else "US"
            for name, url in (("bing", BING.format(q=urllib.parse.quote(q), lang=lang, cc=cc)),
                              ("google", GN.format(q=urllib.parse.quote(q + " when:3d"), hl="es" if lang == "es" else "en-US", gl=cc, lang=lang))):
                try:
                    allitems += parse(fetch(url), cat, lang)[:12]
                except Exception as e:
                    errors.append(f"{name} {cat}/{lang}: {str(e)[:100]}")
    for cat, lang, name, url in OFFICIAL:
        try:
            allitems += parse(fetch(url), cat, lang, name)[:6]
        except Exception as e:
            errors.append(str(e)[:120])

    seen, clean = set(), []
    # primero las que tienen foto, luego por fecha
    for it in sorted(allitems, key=lambda x: (x["date"] or "", bool(x["image"])), reverse=True):
        key = re.sub(r"\W+", "", it["title"].lower())[:70]
        if key not in seen:
            seen.add(key)
            clean.append(it)

    if len(clean) < 5:
        print("Pocas noticias, se conserva el archivo anterior.", errors, file=sys.stderr)
        sys.exit(1)

    out = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "items": clean[:200],
           "with_photo": sum(1 for x in clean[:200] if x["image"]), "errors": errors}
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, OUT)
    print(f"OK: {len(clean)} noticias, {out['with_photo']} con foto.")


if __name__ == "__main__":
    main()
