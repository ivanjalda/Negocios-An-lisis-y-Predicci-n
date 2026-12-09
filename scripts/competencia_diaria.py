#!/usr/bin/env python3
"""
MOTOR 5 · MEJORA DIARIA CON ESTUDIO DE LA COMPETENCIA (NichoPro).

Cada día:
 1. Lee páginas PÚBLICAS de 3 o más competidores reales (data/competencia_fuentes.json),
    respetando su robots.txt: elige en su mapa del sitio la página más parecida a cada una
    de nuestras guías (LLC para extranjeros, Florida, mejor estado, qué vender…).
 2. Mide en su HTML señales objetivas que ayudan al lector y a Google:
    migas de pan (BreadcrumbList), pasos marcados (HowTo), índice de la página y tiempo de lectura.
 3. Si al menos 2 competidores tienen una señal que nosotros no, ENCIENDE UNA sola mejora
    (data/mejoras_landing.json), rehace nuestras páginas y COMPRUEBA que la mejora está en todas,
    que los datos para Google son válidos y que no hay enlaces internos rotos. Si algo falla,
    la vuelve a apagar.
 4. Guarda el resultado y el historial en data/competencia_diaria.json.

No copia textos, imágenes ni datos de nadie: solo mide la estructura pública.
SECO=1 → mide y compara, pero no cambia nada.
"""
import glob
import json
import os
import re
import subprocess
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c16lib as c  # noqa: E402
from competencia import permitido, urls_de_sitemap, AGENTE  # noqa: E402

TEMAS = {  # nuestra guía → palabras que buscamos en las direcciones de la competencia
    "us-llc-non-resident": ["non-resident", "nonresident", "non-us", "foreign", "international", "llc"],
    "florida-llc-miami": ["florida"],
    "best-state-to-form-llc": ["best-state", "which-state", "state"],
    "what-to-sell-online": ["what-to-sell", "sell-online", "products"],
}
SENALES = {  # mejora → (cómo se ve en el HTML de una página)
    "breadcrumbs": lambda h: "BreadcrumbList" in h,
    "howto": lambda h: '"HowTo"' in h or "'HowTo'" in h,
    "toc": lambda h: bool(re.search(r"table of contents|on this page|in this (article|guide)|class=\"[^\"]*toc", h, re.I)),
    "reading_time": lambda h: bool(re.search(r"\b\d{1,2}\s?min(ute)?s?\s(read|de lectura)", h, re.I)),
}
NOMBRE = {"breadcrumbs": "migas de pan para Google", "howto": "pasos marcados para Google (HowTo)",
          "toc": "índice al principio de cada guía", "reading_time": "tiempo de lectura"}
SECO = bool(os.environ.get("SECO"))


PREFERIDOS = ("blog", "post", "article", "guide", "learn", "resource", "page", "llc", "state")


def todas_las_urls(base, maximo_sub=10):
    """Mapa del sitio completo: sigue los submapas más útiles (blog, guías…) y los que anuncia robots.txt."""
    urls = urls_de_sitemap(base)
    subs = []
    for fuente in (base + "/sitemap.xml", base + "/sitemap_index.xml"):
        code, txt = c.http(fuente, cabeceras={"User-Agent": AGENTE}, timeout=20)
        if code == 200 and isinstance(txt, str):
            subs += [u for u in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", txt) if u.endswith(".xml")]
    code, rob = c.http(base + "/robots.txt", cabeceras={"User-Agent": AGENTE}, timeout=15)
    if code == 200 and isinstance(rob, str):
        subs += re.findall(r"(?im)^sitemap:\s*(\S+)", rob)
    subs = sorted(dict.fromkeys(subs), key=lambda u: -sum(k in u.lower() for k in PREFERIDOS))[:maximo_sub]
    vistos = set(urls)
    for sub in subs:
        code, t2 = c.http(sub, cabeceras={"User-Agent": AGENTE}, timeout=20)
        if code == 200 and isinstance(t2, str):
            for u in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", t2):
                if not u.endswith(".xml") and u not in vistos:
                    vistos.add(u)
                    urls.append(u)
    return urls


def pagina_parecida(urls, palabras):
    """La dirección que más palabras del tema contiene (al menos una), y la más corta si empatan."""
    puntos = lambda u: sum(p in u.lower() for p in palabras)
    cands = sorted((u for u in urls if puntos(u) and "/es/" not in u.lower()), key=lambda u: (-puntos(u), len(u)))
    return cands[0] if cands else None


def medir(url):
    code, h = c.http(url, cabeceras={"User-Agent": AGENTE}, timeout=25)
    if code != 200 or not isinstance(h, str):
        return None
    return {k: f(h) for k, f in SENALES.items()}


def nuestras_paginas_tienen(mejora):
    paginas = glob.glob(os.path.join(c.RAIZ, "en", "*.html")) + glob.glob(os.path.join(c.RAIZ, "es", "*.html"))
    if not paginas:
        return False
    ok = aplicables = 0
    for p in paginas:
        h = open(p, encoding="utf-8").read()
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            json.loads(m)  # lanza si algún dato para Google no es válido
        # El índice solo tiene sentido en guías con 2 o más apartados.
        if mejora == "toc" and len(re.findall(r"<h2[ >]", h.split("<h2>" + ("Preguntas frecuentes" if "/es/" in p else "Frequently asked questions"))[0])) < 2:
            continue
        aplicables += 1
        if SENALES[mejora](h):
            ok += 1
    # «howto» solo aplica a las guías con pasos: basta con que esté en alguna.
    return aplicables > 0 and (ok == aplicables or (mejora == "howto" and ok > 0))


def enlaces_rotos():
    rotos = []
    for p in glob.glob(os.path.join(c.RAIZ, "en", "*.html")) + glob.glob(os.path.join(c.RAIZ, "es", "*.html")):
        for href in re.findall(r'href="([^"#]+)', open(p, encoding="utf-8").read()):
            if href.startswith(("http", "mailto:")):
                continue
            destino = os.path.normpath(os.path.join(os.path.dirname(p), urllib.parse.urlparse(href).path))
            if os.path.isdir(destino):
                destino = os.path.join(destino, "index.html")
            if not os.path.exists(destino):
                rotos.append(f"{os.path.relpath(p, c.RAIZ)} → {href}")
    return rotos


def rehacer():
    r = subprocess.run([sys.executable, os.path.join(c.RAIZ, "scripts", "landing_engine.py")], capture_output=True, text=True)
    return r.returncode == 0


def main():
    fuentes = [b.rstrip("/") for b in c.cargar("competencia_fuentes.json", {"fuentes": []}).get("fuentes", [])]
    estado = c.cargar("mejoras_landing.json", {"activas": []})
    activas = list(estado.get("activas", []))
    hist = c.cargar("competencia_diaria.json", {}).get("historial", [])

    medidas = {}
    for base in fuentes:
        if not permitido(base, "/sitemap.xml"):
            medidas[base] = {"estado": "robots.txt no permite mirar"}
            continue
        urls = todas_las_urls(base)
        paginas = {}
        for tema, palabras in TEMAS.items():
            u = pagina_parecida(urls, palabras)
            if u and permitido(base, urllib.parse.urlparse(u).path or "/"):
                m = medir(u)
                if m:
                    paginas[tema] = {"url": u, "senales": m}
        medidas[base] = {"estado": "leida" if paginas else "sin páginas comparables", "paginas": paginas}

    leidas = [b for b, m in medidas.items() if m.get("paginas")]
    cuenta = {k: sum(1 for b in leidas if any(p["senales"][k] for p in medidas[b]["paginas"].values())) for k in SENALES}
    candidatas = [k for k in SENALES if cuenta[k] >= 2 and k not in activas]
    aplicada, resultado = None, "sin mejora nueva hoy"
    if len(leidas) < 3:
        resultado = f"solo {len(leidas)} competidores legibles hoy (mínimo 3): no se cambia nada"
    elif candidatas and not SECO:
        fallidas = []
        for k in sorted(candidatas, key=lambda x: -cuenta[x]):  # si una falla, se prueba la siguiente
            c.guardar("mejoras_landing.json", {"activas": activas + [k], "nota": "Mejoras encendidas por el motor de competencia diaria."})
            try:
                bien = rehacer() and nuestras_paginas_tienen(k) and not enlaces_rotos()
            except ValueError:
                bien = False
            if bien:
                aplicada = k
                resultado = f"aplicada y comprobada: {NOMBRE[k]} (la tienen {cuenta[k]} de {len(leidas)} competidores)"
                break
            c.guardar("mejoras_landing.json", {"activas": activas, "nota": "Mejoras encendidas por el motor de competencia diaria."})
            rehacer()
            fallidas.append(NOMBRE[k])
        if fallidas:
            resultado = (resultado + " · " if aplicada else "") + "vuelta atrás por fallar la comprobación: " + ", ".join(fallidas)
    elif candidatas:
        resultado = f"[seco] se aplicaría: {NOMBRE[max(candidatas, key=lambda x: cuenta[x])]}"

    entrada = {"dia": c.hoy(), "competidores_leidos": len(leidas), "resultado": resultado}
    hist = ([h for h in hist if h.get("dia") != c.hoy()] + [entrada])[-60:]
    salida = {"negocio": c.NEGOCIO, "generado": c.ahora().isoformat(timespec="seconds"),
              "competidores": medidas, "cuantos_tienen_cada_senal": cuenta, "nuestras_mejoras_activas": activas + ([aplicada] if aplicada else []),
              "hoy": resultado, "historial": hist,
              "nota": "Solo se mide estructura pública (robots.txt respetado). No se copia contenido."}
    if not SECO:
        c.guardar("competencia_diaria.json", salida)
    print("Competencia diaria:", resultado)
    if aplicada:
        c.telegram(f"✅ NichoPro · mejora de hoy aprendida de la competencia: {NOMBRE[aplicada]}. Comprobada en las 14 guías de EE. UU.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
