#!/usr/bin/env python3
"""
AVISO DIARIO A BING (IndexNow) — gratis y sin cuenta.
Manda a Bing (y a los buscadores que usan IndexNow) las páginas de nichopro.com
para que las lean pronto. La clave pública está en /41a8b5b95602813780e5cb5f87f23ce4.txt (es pública por diseño).
"""
import json
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
KEY = "41a8b5b95602813780e5cb5f87f23ce4"


def main():
    try:
        sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    except Exception:
        print("indexnow: sin sitemap"); return
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    # Primero las páginas de búsqueda de EE. UU. y la portada; máximo 10.000 por aviso.
    urls = sorted(set(urls), key=lambda u: (not ("/en/" in u or "/es/" in u or u.rstrip("/") == SITE), u))[:10000]
    host = re.sub(r"^https?://", "", SITE).split("/")[0]
    body = json.dumps({"host": host, "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("indexnow:", r.status, len(urls), "páginas")
    except Exception as ex:
        print("indexnow: aviso no aceptado hoy", ex)


if __name__ == "__main__":
    main()
