#!/usr/bin/env python3
"""Motor de control y distribucion.

1. Revisa que cada archivo de datos sea valido y reciente. Si uno esta roto,
   lo restaura automaticamente desde la ultima version buena guardada en git.
2. Genera sitemap.xml, robots.txt y feed.xml (feed diario que Pinterest, Bing y
   otras plataformas leen solas para publicar automaticamente).
3. Escribe data/status.json con el estado de todos los motores (panel del propietario).
"""
import glob
import json
import os
import subprocess
import sys
from datetime import datetime, timezone, timedelta
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
NOW = datetime.now(timezone.utc)

ENGINES = [
    {"id": "market", "file": "market_intelligence.json", "max_age_h": 30,
     "es": "Analista de mercado", "en": "Market analyst",
     "job_es": "Calcula el Índice de Viabilidad con datos del Banco Mundial",
     "job_en": "Computes the Viability Index with World Bank data"},
    {"id": "news", "file": "news.json", "max_age_h": 30,
     "es": "Redacción de noticias", "en": "Newsroom",
     "job_es": "Recoge titulares de varias fuentes cada día",
     "job_en": "Collects headlines from several sources every day"},
    {"id": "guide", "file": "corporate_guide.json", "max_age_h": None,
     "es": "Guía de estructuración", "en": "Corporate setup guide",
     "job_es": "Jurisdicciones, bancos, direcciones y telefonía con enlaces oficiales",
     "job_en": "Jurisdictions, banks, addresses and phones with official links"},
    {"id": "improve", "file": "improve.json", "max_age_h": 30,
     "es": "Mejora diaria", "en": "Daily improvement",
     "job_es": "Publica un informe nuevo cada día, guarda el historial y calcula qué países suben y bajan",
     "job_en": "Publishes a new report every day, keeps history and tracks which countries rise and fall"},
    {"id": "maintenance", "file": "maintenance.json", "max_age_h": 30,
     "es": "Mantenimiento automático", "en": "Automatic maintenance",
     "job_es": "Busca errores en el código, los datos, la web publicada y los enlaces, y los repara solo",
     "job_en": "Finds errors in code, data, the live site and links, and fixes them automatically"},
    {"id": "premium", "file": "premium.json", "max_age_h": 30,
     "es": "Correo diario Premium", "en": "Premium daily email",
     "job_es": "Envía a cada suscriptor de pago el resumen diario con gráficos y acceso a Telegram",
     "job_en": "Sends every paying subscriber the daily briefing with charts and Telegram access"},
    {"id": "growth", "file": "growth.json", "max_age_h": 30,
     "es": "Crecimiento diario", "en": "Daily growth",
     "job_es": "Añade países nuevos y publica guías nuevas cada día para crecer en Google",
     "job_en": "Adds new countries and publishes new guides every day to grow on Google"},
]


def git_restore(path):
    try:
        subprocess.run(["git", "checkout", "HEAD", "--", path], cwd=ROOT, check=True, capture_output=True)
        return True
    except Exception:
        return False


def check(engine):
    path = os.path.join(DATA, engine["file"])
    st = {"id": engine["id"], "es": engine["es"], "en": engine["en"],
          "job_es": engine["job_es"], "job_en": engine["job_en"], "file": engine["file"]}
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
    except Exception as e:
        repaired = git_restore(os.path.join("data", engine["file"]))
        st.update(state="repaired" if repaired else "error", detail=str(e)[:200])
        return st, None
    upd = d.get("updated")
    st["updated"] = upd
    st["items"] = len(d.get("countries") or d.get("items") or d.get("jurisdictions") or d.get("improvements") or d.get("checks") or [])
    st["errors"] = len(d.get("errors") or [])
    state = "ok"
    if engine["max_age_h"] and upd:
        try:
            t = datetime.strptime(upd.replace(" UTC", ""), "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
            if NOW - t > timedelta(hours=engine["max_age_h"]):
                state = "stale"
        except ValueError:
            pass
    if d.get("total") and d.get("ok", 0) < d["total"]:
        state = "warning"
    if st["items"] == 0:
        state = "error"
    if d.get("state"):
        state = d["state"]
        st["items"] = d.get("subscribers")
    st["state"] = state
    return st, d


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    statuses, docs = [], {}
    for e in ENGINES:
        st, d = check(e)
        statuses.append(st)
        docs[e["id"]] = d

    # ---- Distribucion: sitemap, robots y feed diario ----
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    reports = [f"informes/{os.path.basename(x)}" for x in sorted(glob.glob(os.path.join(ROOT, "informes", "20*.html")))[-400:]]
    reports += [f"guias/{os.path.basename(x)}" for x in sorted(glob.glob(os.path.join(ROOT, "guias", "*-*.html")))]
    reports += [f"en/guides/{os.path.basename(x)}" for x in sorted(glob.glob(os.path.join(ROOT, "en", "guides", "*-*.html")))]
    reports = [f"{lg}/{os.path.basename(x)}" for lg in ("en", "es") for x in sorted(glob.glob(os.path.join(ROOT, lg, "*.html")))] + reports
    for p in ["", "legal.html", "informes/", "guias/", "en/guides/"] + reports:
        sm.append(f"<url><loc>{SITE}/{p}</loc><lastmod>{NOW:%Y-%m-%d}</lastmod></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

    items = []
    m = docs.get("market")
    if m:
        for op in (m.get("top_opportunities") or [])[:3]:
            items.append((f"Oportunidad del día: {op['sector_es']} en {op['country_es']} ({op['score']}/100)",
                          f"Índice de Viabilidad de NichoPro para {op['sector_es']} en {op['country_es']}: "
                          f"{op['score']} sobre 100. Calculado con datos oficiales del Banco Mundial.",
                          f"{SITE}/#mercado"))
    imp = docs.get("improve")
    if imp and imp.get("latest_report"):
        items.insert(0, ("Informe diario de oportunidades de negocio · " + NOW.strftime("%d/%m/%Y"),
                         "Top 10 oportunidades, ranking de países y movimientos del día con datos oficiales.",
                         f"{SITE}/{imp['latest_report']}"))
    n = docs.get("news")
    if n:
        for it in (n.get("items") or [])[:5]:
            items.append((it["title"], f"Fuente: {it['source']}", it["url"]))
    rss = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel>',
           "<title>NichoPro</title>", f"<link>{SITE}/</link>",
           "<description>Inteligencia de negocio global con datos oficiales</description>"]
    for t, desc, link in items:
        rss.append(f"<item><title>{escape(t)}</title><link>{escape(link)}</link>"
                   f"<description>{escape(desc)}</description><pubDate>{NOW:%a, %d %b %Y %H:%M:%S} +0000</pubDate>"
                   f"<guid isPermaLink=\"false\">{escape(t)}-{NOW:%Y%m%d}</guid>"
                   f"<media:content url=\"{SITE}/assets/og-image.png\" medium=\"image\"/></item>")
    rss.append("</channel></rss>")
    write("feed.xml", "\n".join(rss))
    statuses.append({"id": "distribution", "es": "Distribución y escaparate", "en": "Distribution & showcase",
                     "job_es": "Sitemap para Google y Bing y feed diario para Pinterest",
                     "job_en": "Sitemap for Google and Bing and daily feed for Pinterest",
                     "state": "ok", "updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "items": len(items)})

    tg = os.environ.get("TELEGRAM_STATE", "")
    statuses.append({"id": "telegram", "es": "Ventas y avisos por Telegram", "en": "Sales & Telegram alerts",
                     "job_es": "Envía las 3 mejores oportunidades y noticias clave cada día",
                     "job_en": "Sends the top 3 opportunities and key news every day",
                     "state": tg or "waiting", "updated": NOW.strftime("%Y-%m-%d %H:%M UTC")})

    bad = [s for s in statuses if s.get("state") in ("error",)]
    statuses.append({"id": "quality", "es": "Control de calidad", "en": "Quality control",
                     "job_es": "Revisa toda la web a diario y repara sola los datos dañados",
                     "job_en": "Checks the whole site daily and self-repairs damaged data",
                     "state": "ok" if not bad else "warning", "updated": NOW.strftime("%Y-%m-%d %H:%M UTC"),
                     "items": len(statuses)})

    out = {"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "engines": statuses}
    with open(os.path.join(DATA, "status.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False)[:600])


if __name__ == "__main__":
    main()
