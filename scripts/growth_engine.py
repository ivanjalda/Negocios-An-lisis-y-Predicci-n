#!/usr/bin/env python3
"""Motor de crecimiento: hace la web más grande y mejor cada día, solo.

Cada día:
1. Amplía la cobertura: añade 3 países nuevos al análisis (el motor de mercado
   los calcula con datos oficiales en su siguiente vuelta).
2. Publica 12 guías nuevas "Abrir un negocio de X en País Y" con datos reales
   (viabilidad, puesto, demanda, riesgo, pasos legales). Cuando todas existen,
   actualiza las más antiguas con los datos del día.
3. Mantiene el índice de guías y registra lo mejorado en data/growth.json
   (se ve en el panel del propietario).
"""
import glob
import json
import os
from datetime import datetime, timezone
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
GUIDES = os.path.join(ROOT, "guias")
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
NOW = datetime.now(timezone.utc)
NEW_COUNTRIES_PER_DAY = 3
GUIDES_PER_DAY = 12

QUEUE = [
    ("BGR", "Bulgaria", "Bulgaria", "Europa"), ("HRV", "Croacia", "Croatia", "Europa"), ("HUN", "Hungría", "Hungary", "Europa"),
    ("SVK", "Eslovaquia", "Slovakia", "Europa"), ("SVN", "Eslovenia", "Slovenia", "Europa"), ("LTU", "Lituania", "Lithuania", "Europa"),
    ("LVA", "Letonia", "Latvia", "Europa"), ("LUX", "Luxemburgo", "Luxembourg", "Europa"), ("MLT", "Malta", "Malta", "Europa"),
    ("CYP", "Chipre", "Cyprus", "Europa"), ("ISL", "Islandia", "Iceland", "Europa"), ("SRB", "Serbia", "Serbia", "Europa"),
    ("UKR", "Ucrania", "Ukraine", "Europa"), ("GEO", "Georgia", "Georgia", "Europa"), ("ALB", "Albania", "Albania", "Europa"),
    ("ECU", "Ecuador", "Ecuador", "Latinoamérica"), ("BOL", "Bolivia", "Bolivia", "Latinoamérica"), ("PRY", "Paraguay", "Paraguay", "Latinoamérica"),
    ("GTM", "Guatemala", "Guatemala", "Latinoamérica"), ("HND", "Honduras", "Honduras", "Latinoamérica"), ("SLV", "El Salvador", "El Salvador", "Latinoamérica"),
    ("NIC", "Nicaragua", "Nicaragua", "Latinoamérica"), ("JAM", "Jamaica", "Jamaica", "Latinoamérica"), ("TTO", "Trinidad y Tobago", "Trinidad and Tobago", "Latinoamérica"),
    ("QAT", "Catar", "Qatar", "Oriente Medio y África"), ("KWT", "Kuwait", "Kuwait", "Oriente Medio y África"), ("BHR", "Baréin", "Bahrain", "Oriente Medio y África"),
    ("OMN", "Omán", "Oman", "Oriente Medio y África"), ("JOR", "Jordania", "Jordan", "Oriente Medio y África"), ("TUN", "Túnez", "Tunisia", "Oriente Medio y África"),
    ("DZA", "Argelia", "Algeria", "Oriente Medio y África"), ("GHA", "Ghana", "Ghana", "Oriente Medio y África"), ("CIV", "Costa de Marfil", "Cote d'Ivoire", "Oriente Medio y África"),
    ("SEN", "Senegal", "Senegal", "Oriente Medio y África"), ("ETH", "Etiopía", "Ethiopia", "Oriente Medio y África"), ("TZA", "Tanzania", "Tanzania", "Oriente Medio y África"),
    ("UGA", "Uganda", "Uganda", "Oriente Medio y África"), ("RWA", "Ruanda", "Rwanda", "Oriente Medio y África"), ("CMR", "Camerún", "Cameroon", "Oriente Medio y África"),
    ("BGD", "Bangladés", "Bangladesh", "Asia-Pacífico"), ("PAK", "Pakistán", "Pakistan", "Asia-Pacífico"), ("LKA", "Sri Lanka", "Sri Lanka", "Asia-Pacífico"),
    ("NPL", "Nepal", "Nepal", "Asia-Pacífico"), ("KAZ", "Kazajistán", "Kazakhstan", "Asia-Pacífico"), ("UZB", "Uzbekistán", "Uzbekistan", "Asia-Pacífico"),
    ("KHM", "Camboya", "Cambodia", "Asia-Pacífico"), ("MNG", "Mongolia", "Mongolia", "Asia-Pacífico"), ("FJI", "Fiyi", "Fiji", "Asia-Pacífico"),
]

LEGAL = {"ESP": ("es-sl", "una Sociedad Limitada (S.L.)"), "GBR": ("uk-ltd", "una LTD en Companies House"),
         "EST": ("ee-ou", "una OÜ con e-Residency"), "USA": ("us-llc", "una LLC")}

CSS = """:root{--bg:#0b0f14;--panel:#111821;--line:#223041;--text:#e6edf3;--muted:#8b9bb0;--accent:#2fd4a7;--accent2:#4da3ff;--bad:#ff6b6b;--gold:#e8c26a}
*{box-sizing:border-box;margin:0;padding:0}body{background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;line-height:1.6}
a{color:var(--accent2)}header{border-bottom:1px solid var(--line);padding:14px clamp(16px,3vw,48px);display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
header a.b{display:flex;gap:10px;align-items:center;color:var(--text);text-decoration:none;font-weight:700}header img{width:34px;height:34px;border-radius:9px}
main{padding:28px clamp(16px,3vw,48px) 60px}h1{font-size:clamp(26px,4vw,40px);line-height:1.15;margin-bottom:8px}h2{font-size:21px;margin:26px 0 12px}
.k{font-family:monospace;color:var(--accent);letter-spacing:2px;font-size:12px;text-transform:uppercase}.m{color:var(--muted)}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}.c{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
.v{font-family:monospace;font-size:30px;font-weight:800;color:var(--accent)}.r{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)}.r:last-child{border-bottom:none}
.bar{height:8px;border-radius:5px;background:#16202c;overflow:hidden;margin-top:4px}.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2))}
.cta{display:inline-block;margin:24px 10px 0 0;background:var(--accent);color:#04120d;font-weight:700;padding:12px 18px;border-radius:10px;text-decoration:none}
.cta.g2{background:var(--gold);color:#1a1205}footer{border-top:1px solid var(--line);padding:22px clamp(16px,3vw,48px);color:var(--muted);font-size:13px}"""


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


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


def page(title, desc, body, canonical):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{SITE}/{canonical}">
<link rel="icon" type="image/svg+xml" href="../assets/logo.svg"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/og-image.png"><meta name="twitter:card" content="summary_large_image"><style>{CSS}</style>{ld_json(title, desc, canonical)}</head><body>
<header><a class="b" href="../"><img src="../assets/logo.svg" alt="">NichoPro</a><span><a href="../guias/">Guías por país</a> · <a href="../informes/">Informes diarios</a> · <a href="../#plan">Plan de negocio</a></span></header>
<main>{body}</main>
<footer>© {NOW.year} Community16 LLC · NichoPro · <a href="../legal.html">Aviso legal</a> · Datos oficiales del Banco Mundial. Información orientativa, no es asesoramiento.</footer><script src="../assistant.js" defer></script></body></html>"""


def bar(v):
    return f'<div class="bar"><i style="width:{v or 0}%"></i></div>'


def guide(c, sector, m, rank, total):
    sk, ses = sector["key"], sector["es"]
    score = c["sectors"].get(sk)
    best = sorted([x for x in m["countries"] if x["sectors"].get(sk) is not None], key=lambda x: -x["sectors"][sk])[:5]
    ind = c["indicators"]
    facts = "".join(f'<div class="r"><span>{escape(ind[k]["es"])}</span><span>{ind[k]["value"]:,.1f} <span class="m">({ind[k]["year"]})</span></span></div>'
                    for k in ("gdp_pc", "growth", "inflation", "internet", "unemployment", "urban") if ind.get(k, {}).get("value") is not None)
    prods = "".join(f'<div style="margin-top:8px">{escape(p["es"])} · {p["share"]}%{bar(p["share"])}</div>' for p in c.get("imports", []))
    servs = "".join(f'<div style="margin-top:8px">{escape(p["es"])} · {p["share"]}%{bar(p["share"])}</div>' for p in c.get("services", []))
    legal = LEGAL.get(c["iso"])
    legal_txt = (f"Para operar en {escape(c['es'])} lo habitual es constituir {legal[1]}. En la web tienes los pasos con los formularios y enlaces oficiales."
                 if legal else f"Para operar en {escape(c['es'])} puedes constituir la empresa en su registro mercantil oficial o, si vendes solo online, usar una LLC de EE. UU. o una OÜ de Estonia.")
    verdict = "muy favorable" if (score or 0) >= 70 else "favorable" if (score or 0) >= 50 else "con cautela" if (score or 0) >= 35 else "poco favorable"
    title = f"Abrir un negocio de {ses.lower()} en {c['es']} ({NOW.year}): viabilidad, demanda y pasos"
    desc = f"{ses} en {c['es']}: nota {score}/100 (puesto {rank} de {total}), riesgo, qué compra el país y cómo crear la empresa. Datos oficiales actualizados."
    body = (f'<div class="k">Guía · {escape(c.get("region_es", ""))}</div><h1>{escape(title)}</h1>'
            f'<p class="m">Actualizado el {NOW:%d/%m/%Y} con datos oficiales del Banco Mundial.</p>'
            f'<div class="g" style="margin-top:20px"><div class="c"><div class="m">Índice de Viabilidad · {escape(ses)}</div><div class="v">{score}</div>{bar(score)}<p class="m" style="margin-top:6px">Valoración: <strong>{verdict}</strong></p></div>'
            f'<div class="c"><div class="m">Puesto mundial en este sector</div><div class="v">{rank} / {total}</div></div>'
            f'<div class="c"><div class="m">Riesgo del país</div><div class="v" style="color:var(--gold)">{c.get("risk")}</div><p class="m">0 = muy bajo · 100 = muy alto</p></div></div>'
            f'<h2>Datos clave de {escape(c["es"])}</h2><div class="c">{facts}</div>'
            f'<div class="g" style="margin-top:14px"><div class="c"><h3>Productos que más compra al exterior</h3>{prods or "<p class=m>Sin datos</p>"}</div>'
            f'<div class="c"><h3>Servicios que más compra</h3>{servs or "<p class=m>Sin datos</p>"}</div></div>'
            f'<h2>Mejores países para {escape(ses.lower())}</h2><div class="c">'
            + "".join(f'<div class="r"><span>{i}. {escape(x["es"])}</span><span>{x["sectors"][sk]}</span></div>' for i, x in enumerate(best, 1)) +
            f'</div><h2>Cómo empezar</h2><div class="c"><p>{legal_txt}</p></div>'
            f'<a class="cta" href="../#plan">Crea tu plan de negocio gratis</a><a class="cta g2" href="../#planes">Alertas diarias Premium</a>')
    return title, desc, page(title, desc, body, f"guias/{c['iso'].lower()}-{sk}.html")


def main():
    m = load("market_intelligence.json", {})
    cov = load("coverage.json", {"added": []})
    state = load("growth.json", {"guides": {}})
    done = []

    # 1. Más países cada día
    have = {c["iso"] for c in m.get("countries", [])} | {c["iso"] for c in cov["added"]}
    added_today = any(c.get("since") == NOW.strftime("%Y-%m-%d") for c in cov["added"])
    new = [] if added_today else [q for q in QUEUE if q[0] not in have][:NEW_COUNTRIES_PER_DAY]
    for iso, es, en, reg in new:
        cov["added"].append({"iso": iso, "es": es, "en": en, "region": reg, "since": NOW.strftime("%Y-%m-%d")})
    if new:
        save("coverage.json", cov)
        done.append({"es": f"Cobertura ampliada: {', '.join(x[1] for x in new)}", "en": f"Coverage expanded: {', '.join(x[2] for x in new)}"})

    # 2. Guías nuevas o actualizadas
    countries = [c for c in m.get("countries", []) if c.get("index") is not None]
    os.makedirs(GUIDES, exist_ok=True)
    made = []
    if countries:
        combos = []
        for s in m["sectors"]:
            ranked = sorted([c for c in countries if c["sectors"].get(s["key"]) is not None], key=lambda c: -c["sectors"][s["key"]])
            for pos, c in enumerate(ranked, 1):
                combos.append((c, s, pos, len(ranked)))
        guides = state.setdefault("guides", {})
        pending = [x for x in combos if f'{x[0]["iso"].lower()}-{x[1]["key"]}' not in guides]
        pending.sort(key=lambda x: -x[0]["sectors"][x[1]["key"]])
        if len(pending) < GUIDES_PER_DAY:
            older = sorted([x for x in combos if f'{x[0]["iso"].lower()}-{x[1]["key"]}' in guides], key=lambda x: guides[f'{x[0]["iso"].lower()}-{x[1]["key"]}'])
            pending += older[:GUIDES_PER_DAY - len(pending)]
        for c, s, pos, total in pending[:GUIDES_PER_DAY]:
            slug = f'{c["iso"].lower()}-{s["key"]}'
            title, desc, html = guide(c, s, m, pos, total)
            with open(os.path.join(GUIDES, slug + ".html"), "w", encoding="utf-8") as f:
                f.write(html)
            guides[slug] = NOW.strftime("%Y-%m-%d")
            made.append(title)
        if made:
            done.append({"es": f"{len(made)} guías publicadas o actualizadas hoy", "en": f"{len(made)} guides published or refreshed today"})

        # 3. Índice de guías
        files = sorted(glob.glob(os.path.join(GUIDES, "*-*.html")))
        by_c = {}
        names = {c["iso"].lower(): c["es"] for c in m["countries"]}
        sec = {s["key"]: s["es"] for s in m["sectors"]}
        for p in files:
            slug = os.path.basename(p)[:-5]
            iso, sk = slug.split("-", 1)
            by_c.setdefault(names.get(iso, iso.upper()), []).append((sk, slug))
        blocks = "".join(f'<div class="c"><h3>{escape(cn)}</h3>' + "".join(f'<div class="r"><a href="{sl}.html">{escape(sec.get(sk, sk))}</a></div>' for sk, sl in sorted(v)) + "</div>"
                         for cn, v in sorted(by_c.items()))
        with open(os.path.join(GUIDES, "index.html"), "w", encoding="utf-8") as f:
            f.write(page("Guías para abrir un negocio por país y sector · NichoPro",
                         "Guías con datos oficiales para abrir un negocio en cada país: viabilidad, demanda, riesgo y pasos legales.",
                         f'<div class="k">Guías</div><h1>Abrir un negocio por país y sector</h1><p class="m">{len(files)} guías publicadas · crecen cada día.</p><div class="g" style="margin-top:18px">{blocks}</div>',
                         "guias/"))
        state["total_guides"] = len(files)

    state.update({"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "improvements": done,
                  "countries_covered": len(have) + len(new), "queue_left": len([q for q in QUEUE if q[0] not in have]) - len(new),
                  "latest_report": "guias/"})
    save("growth.json", state)
    print(f"Crecimiento: {len(new)} países nuevos, {len(made)} guías.")


if __name__ == "__main__":
    main()
