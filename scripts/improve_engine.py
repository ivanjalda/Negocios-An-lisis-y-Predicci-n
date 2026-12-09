#!/usr/bin/env python3
"""Motor de mejora diaria: la web crece sola cada día.

1. Guarda el historial diario del Índice de cada país (hasta 365 días).
2. Calcula los movimientos: qué países suben y bajan frente al día anterior con datos.
3. Publica cada día un informe nuevo (una página nueva para Google y redes) en informes/.
4. Mantiene el índice de informes y registra lo que ha mejorado hoy (data/improve.json).
Todo a partir de los datos reales que ya calculan los otros motores.
"""
import glob
import json
import os
from datetime import datetime, timezone
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
REP = os.path.join(ROOT, "informes")
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
NOW = datetime.now(timezone.utc)
TODAY = NOW.strftime("%Y-%m-%d")


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))


CSS = """:root{--bg:#0b0f14;--panel:#111821;--line:#223041;--text:#e6edf3;--muted:#8b9bb0;--accent:#2fd4a7;--accent2:#4da3ff;--bad:#ff6b6b}
*{box-sizing:border-box;margin:0;padding:0}body{background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;line-height:1.6}
a{color:var(--accent2)}header{border-bottom:1px solid var(--line);padding:14px clamp(16px,3vw,48px);display:flex;justify-content:space-between;align-items:center;gap:10px}
header a.b{display:flex;gap:10px;align-items:center;color:var(--text);text-decoration:none;font-weight:700}header img{width:34px;height:34px;border-radius:9px}
main{padding:28px clamp(16px,3vw,48px) 60px}h1{font-size:clamp(26px,4vw,40px);line-height:1.15;margin-bottom:6px}h2{font-size:21px;margin:26px 0 12px}
.k{font-family:monospace;color:var(--accent);letter-spacing:2px;font-size:12px;text-transform:uppercase}.m{color:var(--muted)}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}.c{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
.r{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)}.r:last-child{border-bottom:none}
.s{font-family:monospace;font-weight:700}.up{color:var(--accent)}.dn{color:var(--bad)}
.cta{display:inline-block;margin-top:24px;background:var(--accent);color:#04120d;font-weight:700;padding:12px 18px;border-radius:10px;text-decoration:none}
footer{border-top:1px solid var(--line);padding:22px clamp(16px,3vw,48px);color:var(--muted);font-size:13px}"""


def ld_json(title, desc, path):
    """Datos para Google (WebPage + migas) de las páginas generadas."""
    url = f"{SITE}/{path}"
    sec = {"guias": ("Guías por país", f"{SITE}/guias/"), "informes": ("Informes diarios", f"{SITE}/informes/")}.get(path.split("/")[0])
    crumbs = [{"@type": "ListItem", "position": 1, "name": "NichoPro", "item": f"{SITE}/"}]
    if sec:
        crumbs.append({"@type": "ListItem", "position": 2, "name": sec[0], "item": sec[1]})
    if not path.endswith("/"):
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": title, "item": url})
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "es",
         "isPartOf": {"@type": "WebSite", "name": "NichoPro", "url": f"{SITE}/"},
         "publisher": {"@type": "Organization", "name": "NichoPro", "legalName": "Community16 LLC", "logo": f"{SITE}/assets/logo-512.png"}},
        {"@type": "BreadcrumbList", "itemListElement": crumbs}]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page(title, desc, body, depth=1, path=""):
    pre = "../" * depth
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="icon" type="image/svg+xml" href="{pre}assets/logo.svg"><meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="{SITE}/assets/og-image.png"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>{(f'<link rel="canonical" href="{SITE}/{path}">' + ld_json(title, desc, path)) if path else ""}</head><body>
<header><a class="b" href="{pre}"><img src="{pre}assets/logo.svg" alt="">NichoPro</a><a href="{pre}informes/">Informes diarios</a></header>
<main>{body}</main>
<footer>© {NOW.year} Community16 LLC · NichoPro · <a href="{pre}legal.html">Aviso legal</a> · Datos: Banco Mundial / FMI. Información orientativa, no es asesoramiento.</footer>
<script src="../assistant.js" defer></script></body></html>"""


def main():
    m = load("market_intelligence.json", {})
    n = load("news.json", {})
    hist = load("history.json", {"days": {}})
    improvements = []
    countries = m.get("countries") or []
    if not countries:
        print("Sin datos de mercado; se mantiene lo anterior.")
        return

    # 1. Historial
    hist["days"][TODAY] = {c["iso"]: c["index"] for c in countries if c.get("index") is not None}
    days = sorted(hist["days"])[-365:]
    hist["days"] = {d: hist["days"][d] for d in days}
    save("history.json", hist)
    improvements.append({"es": f"Historial del índice: {len(days)} días guardados", "en": f"Index history: {len(days)} days stored"})

    # 2. Movimientos frente al día anterior
    prev = days[-2] if len(days) > 1 else None
    names = {c["iso"]: (c["es"], c["en"]) for c in countries}
    moves = []
    if prev:
        for iso, v in hist["days"][TODAY].items():
            p = hist["days"][prev].get(iso)
            if p is not None and v is not None and round(v - p, 1) != 0:
                moves.append({"iso": iso, "es": names[iso][0], "en": names[iso][1], "now": v, "before": p, "change": round(v - p, 1)})
    moves.sort(key=lambda x: -x["change"])
    trends = {"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "compared_with": prev, "risers": moves[:10],
              "fallers": sorted(moves, key=lambda x: x["change"])[:10]}
    save("trends.json", trends)
    if prev:
        improvements.append({"es": f"Movimientos calculados frente a {prev}: {len(moves)} países cambian", "en": f"Moves vs {prev}: {len(moves)} countries changed"})

    # 3. Informe del día
    os.makedirs(REP, exist_ok=True)
    top = (m.get("top_opportunities") or [])[:10]
    rows = "".join(f'<div class="r"><span>{i}. {escape(o["sector_es"])} · {escape(o["country_es"])}</span><span class="s up">{o["score"]}</span></div>' for i, o in enumerate(top, 1))
    ranked = sorted([c for c in countries if c.get("index") is not None], key=lambda c: c.get("rank", 999))[:10]
    rank_rows = "".join(f'<div class="r"><span>{c["rank"]}. {escape(c["es"])}</span><span class="s">{c["index"]}</span></div>' for c in ranked)
    mv = ""
    if moves:
        ups = "".join(f'<div class="r"><span>{escape(x["es"])}</span><span class="s up">+{x["change"]}</span></div>' for x in trends["risers"][:5])
        dns = "".join(f'<div class="r"><span>{escape(x["es"])}</span><span class="s dn">{x["change"]}</span></div>' for x in trends["fallers"][:5] if x["change"] < 0)
        mv = f'<h2>Movimientos del día</h2><div class="g"><div class="c"><h3>Suben</h3>{ups}</div><div class="c"><h3>Bajan</h3>{dns or "<p class=m>Sin bajadas</p>"}</div></div>'
    news = [x for x in (n.get("items") or []) if x.get("lang") == "es"][:8]
    nrows = "".join(f'<div class="r"><a href="{escape(x["url"])}" rel="noopener" target="_blank">{escape(x["title"])}</a><span class="m">{escape(x["source"])}</span></div>' for x in news)
    nice = NOW.strftime("%d/%m/%Y")
    title = f"Oportunidades de negocio del {nice} · NichoPro"
    desc = (f"Informe diario: la mejor oportunidad hoy es {top[0]['sector_es']} en {top[0]['country_es']} ({top[0]['score']}/100). "
            f"Ranking de {len(ranked)} países con datos oficiales.") if top else "Informe diario de oportunidades de negocio."
    body = (f'<div class="k">Informe diario · {nice}</div><h1>Oportunidades de negocio de hoy</h1>'
            f'<p class="m">Calculado con datos oficiales ({escape(m.get("source", ""))}). Actualizado: {escape(m.get("updated", ""))}.</p>'
            f'<div class="g" style="margin-top:20px"><div class="c"><h3>Top 10 oportunidades</h3>{rows}</div><div class="c"><h3>Top 10 países</h3>{rank_rows}</div></div>'
            f'{mv}<h2>Noticias clave</h2><div class="c">{nrows or "<p class=m>Sin noticias</p>"}</div>'
            f'<a class="cta" href="../#planes">Recibe estas alertas cada mañana (Premium)</a>')
    with open(os.path.join(REP, f"{TODAY}.html"), "w", encoding="utf-8") as f:
        f.write(page(title, desc, body, path=f"informes/{TODAY}.html"))
    improvements.append({"es": f"Nuevo informe publicado: informes/{TODAY}.html", "en": f"New report published: informes/{TODAY}.html"})

    # 4. Índice de informes
    files = sorted((os.path.basename(p)[:-5] for p in glob.glob(os.path.join(REP, "20*.html"))), reverse=True)
    items = "".join(f'<div class="r"><a href="{d}.html">Oportunidades de negocio del {d[8:10]}/{d[5:7]}/{d[:4]}</a></div>' for d in files)
    with open(os.path.join(REP, "index.html"), "w", encoding="utf-8") as f:
        f.write(page("Informes diarios de oportunidades de negocio · NichoPro",
                     "Archivo de informes diarios con las mejores oportunidades de negocio por país y sector.",
                     f'<div class="k">Archivo</div><h1>Informes diarios</h1><p class="m">{len(files)} informes publicados.</p><div class="c" style="margin-top:18px">{items}</div>', path="informes/"))

    out = {"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "reports": len(files), "history_days": len(days),
           "improvements": improvements, "latest_report": f"informes/{TODAY}.html"}
    save("improve.json", out)
    print(f"Mejora diaria: {len(improvements)} mejoras, {len(files)} informes.")


if __name__ == "__main__":
    main()
