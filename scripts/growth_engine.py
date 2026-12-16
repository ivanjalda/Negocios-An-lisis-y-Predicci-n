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
GUIDES_EN = os.path.join(ROOT, "en", "guides")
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
.cta.g2{background:var(--gold);color:#1a1205}.cta.g3{background:transparent;color:var(--accent);border:1px solid var(--accent)}footer{border-top:1px solid var(--line);padding:22px clamp(16px,3vw,48px);color:var(--muted);font-size:13px}"""


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def ld_json(title, desc, path, lang="es"):
    """Datos para Google (WebPage + migas) de las páginas generadas."""
    url = f"{SITE}/{path}"
    secs = {"guias": ("Guías por país", f"{SITE}/guias/"), "informes": ("Informes diarios", f"{SITE}/informes/")}
    if path.startswith("en/guides"):
        sec = ("Country guides", f"{SITE}/en/guides/")
    else:
        sec = secs.get(path.split("/")[0])
    crumbs = [{"@type": "ListItem", "position": 1, "name": "NichoPro", "item": f"{SITE}/"}]
    if sec:
        crumbs.append({"@type": "ListItem", "position": 2, "name": sec[0], "item": sec[1]})
    if not path.endswith("/"):
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": title, "item": url})
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": lang,
         "isPartOf": {"@type": "WebSite", "name": "NichoPro", "url": f"{SITE}/"},
         "publisher": {"@type": "Organization", "name": "NichoPro", "legalName": "Community16 LLC", "logo": f"{SITE}/assets/logo-512.png"}},
        {"@type": "BreadcrumbList", "itemListElement": crumbs}]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def alternates(es_path, en_path):
    """Enlaces hreflang entre la guía en español y su versión en inglés."""
    return (f'<link rel="alternate" hreflang="es" href="{SITE}/{es_path}"><link rel="alternate" hreflang="en" href="{SITE}/{en_path}">'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}/{en_path}">')


def page(title, desc, body, canonical, alt_path=None):
    """Página en español (guias/). alt_path = su versión en inglés (en/guides/)."""
    alt = alternates(canonical, alt_path) if alt_path else ""
    en_link = f' · <a href="../{alt_path}" hreflang="en">English</a>' if alt_path else ""
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{SITE}/{canonical}">{alt}
<link rel="icon" type="image/svg+xml" href="../assets/logo.svg"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/og-image.png"><meta name="twitter:card" content="summary_large_image"><style>{CSS}</style>{ld_json(title, desc, canonical)}</head><body>
<header><a class="b" href="../"><img src="../assets/logo.svg" alt="">NichoPro</a><span><a href="../guias/">Guías por país</a> · <a href="../informes/">Informes diarios</a> · <a href="../#plan">Plan de negocio</a>{en_link}</span></header>
<main>{body}</main>
<footer>© {NOW.year} Community16 LLC · NichoPro · <a href="../legal.html">Aviso legal</a> · Datos oficiales del Banco Mundial. Información orientativa, no es asesoramiento.</footer><script src="../assistant.js" defer></script></body></html>"""


def page_en(title, desc, body, canonical, alt_path=None):
    """English page (en/guides/), two folders below the root. alt_path = Spanish version."""
    alt = alternates(alt_path, canonical) if alt_path else ""
    es_link = f' · <a href="../../{alt_path}" hreflang="es">Español</a>' if alt_path else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{SITE}/{canonical}">{alt}
<link rel="icon" type="image/svg+xml" href="../../assets/logo.svg"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/og-image.png"><meta property="og:locale" content="en_US"><meta name="twitter:card" content="summary_large_image"><style>{CSS}</style>{ld_json(title, desc, canonical, "en")}</head><body>
<header><a class="b" href="../../?lang=en"><img src="../../assets/logo.svg" alt="">NichoPro</a><span><a href="./">Country guides</a> · <a href="../../?lang=en#claves">Key guides</a> · <a href="../../?lang=en#plan">Business plan</a>{es_link}</span></header>
<main>{body}</main>
<footer>© {NOW.year} Community16 LLC · NichoPro · <a href="mailto:info@nichopro.com">info@nichopro.com</a> · <a href="../../legal.html?lang=en">Legal notice</a> · Official World Bank data. Guidance only, not legal, tax or financial advice.</footer><script src="../../assistant.js" defer></script><script defer src="/analitica.js"></script></body></html>"""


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
    extra_es, cta_free_es = extras("es", c, sector, m, rank, total, score)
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
            + extra_es + cta_free_es +
            f'<a class="cta g3" href="../#plan">Crea tu plan de negocio gratis</a><a class="cta g2" href="../#planes">Alertas diarias Premium</a>')
    slug = f"{c['iso'].lower()}-{sk}"
    return title, desc, page(title, desc, body, f"guias/{slug}.html", f"en/guides/{slug}.html")


def extras(lang, c, sector, m, rank, total, score, the=""):
    """Preguntas frecuentes (con datos reales de la propia guía), guías relacionadas y botón de alta gratis."""
    en = lang == "en"
    sk, iso = sector["key"], c["iso"].lower()
    cname = c["en"] if en else c["es"]
    sname = sector["en"] if en else sector["es"]
    low = sname if sname[:3].isupper() else sname[0].lower() + sname[1:]
    ranked = sorted([x for x in m["countries"] if x["sectors"].get(sk) is not None], key=lambda x: -x["sectors"][sk])
    top = ranked[0] if ranked else None
    top_n = (top["en"] if en else top["es"]) if top else ""
    if en:
        art = "an" if low[:1].lower() in "aeiou" else "a"
        q1 = f"Is {the}{cname} a good country to start {art} {low} business?"
        a1 = (f"On NichoPro's Viability Index, {the}{cname} scores {score}/100 for {low}, rank {rank} of {total} countries. "
              f"Country risk is {c.get('risk')} (0 = very low, 100 = very high). It is an indicator based on official World Bank data, not a guarantee.")
        q2 = f"Which country ranks first for {low}?"
        a2 = f"{top_n} ranks first for {low} with {top['sectors'][sk]}/100 in the current ranking." if top else ""
        rel_h, rel_p, same, faq_h = "Keep exploring", "Other sectors in this country and key steps for the US:", "in " + the + cname, "Frequently asked questions"
        free, free_href = "Create my free space", "../../?lang=en#espacio"
        keys = [("../us-llc-non-resident.html", "How to form a US LLC as a non-resident"), ("../best-state-to-form-llc.html", "Best state to form an LLC"),
                ("../best-countries-to-start-a-business.html", "Best countries to start a business")]
        sec_of = {x["key"]: x["en"] for x in m["sectors"]}
    else:
        q1 = f"¿Es {cname} un buen país para abrir un negocio de {low}?"
        a1 = (f"En el Índice de Viabilidad de NichoPro, {cname} obtiene {score}/100 en {low}, puesto {rank} de {total} países. "
              f"El riesgo del país es {c.get('risk')} (0 = muy bajo, 100 = muy alto). Es un indicador basado en datos oficiales del Banco Mundial, no una garantía.")
        q2 = f"¿Qué país lidera el ranking de {low}?"
        a2 = f"{top_n} ocupa el primer puesto en {low} con {top['sectors'][sk]}/100 en el ranking actual." if top else ""
        rel_h, rel_p, same, faq_h = "Sigue explorando", "Otros sectores en este país y pasos clave para EE. UU.:", "en " + cname, "Preguntas frecuentes"
        free, free_href = "Crear mi espacio gratis", "../#espacio"
        keys = [("../es/llc-estados-unidos-extranjero.html", "Abrir una LLC en EE. UU. siendo extranjero"), ("../es/mejor-estado-para-abrir-llc.html", "Mejor estado para abrir una LLC"),
                ("../es/mejores-paises-para-emprender.html", "Mejores países para emprender")]
        sec_of = {x["key"]: x["es"] for x in m["sectors"]}
    faq = [(q1, a1)] + ([(q2, a2)] if a2 else [])
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    ld_s = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    faq_html = f'<h2>{faq_h}</h2>' + "".join(f'<div class="c" style="margin-bottom:10px"><h3>{escape(q)}</h3><p class="m" style="margin-top:6px">{escape(a)}</p></div>' for q, a in faq)
    sibl = [x for x in m["sectors"] if x["key"] != sk and c["sectors"].get(x["key"]) is not None
            and os.path.exists(os.path.join(GUIDES, f"{iso}-{x['key']}.html"))]
    sib = "".join(f'<div class="r"><a href="{iso}-{x["key"]}.html">{escape(sec_of[x["key"]])} {escape(same)}</a><span>{c["sectors"][x["key"]]}</span></div>' for x in sibl)
    ks = "".join(f'<div class="r"><a href="{h}">{escape(t)}</a></div>' for h, t in keys)
    rel = (f'<h2>{rel_h}</h2><p class="m">{escape(rel_p)}</p><div class="g" style="margin-top:12px">'
           + (f'<div class="c">{sib}</div>' if sib else "") + f'<div class="c">{ks}</div></div>')
    return ld_s + faq_html + rel, f'<a class="cta" href="{free_href}">{free}</a>'


LEGAL_EN = {"ESP": "a Sociedad Limitada (S.L.)", "GBR": "a LTD at Companies House",
            "EST": "an OÜ with e-Residency", "USA": "an LLC"}
KEY_GUIDE_EN = {"USA": ("us-llc-non-resident.html", "How to form a US LLC as a non-resident")}


def guide_en(c, sector, m, rank, total):
    """English twin of guide(): same official data, same numbers, for visitors from the US."""
    sk, sen = sector["key"], sector["en"]
    score = c["sectors"].get(sk)
    best = sorted([x for x in m["countries"] if x["sectors"].get(sk) is not None], key=lambda x: -x["sectors"][sk])[:5]
    ind = c["indicators"]
    facts = "".join(f'<div class="r"><span>{escape(ind[k]["en"])}</span><span>{ind[k]["value"]:,.1f} <span class="m">({ind[k]["year"]})</span></span></div>'
                    for k in ("gdp_pc", "growth", "inflation", "internet", "unemployment", "urban") if ind.get(k, {}).get("value") is not None)
    prods = "".join(f'<div style="margin-top:8px">{escape(p["en"])} · {p["share"]}%{bar(p["share"])}</div>' for p in c.get("imports", []))
    servs = "".join(f'<div style="margin-top:8px">{escape(p["en"])} · {p["share"]}%{bar(p["share"])}</div>' for p in c.get("services", []))
    legal = LEGAL_EN.get(c["iso"])
    cname = c["en"]
    the = "the " if cname in ("United States", "United Kingdom", "Netherlands", "Philippines", "United Arab Emirates", "Czech Republic", "Dominican Republic") else ""
    legal_txt = (f"To operate in {the}{escape(cname)} the usual route is to form {legal}. The site has the steps with the official forms and links."
                 if legal else f"To operate in {the}{escape(cname)} you can register the company with its official business registry or, if you only sell online, use a US LLC or an Estonian OÜ.")
    key = KEY_GUIDE_EN.get(c["iso"])
    if key:
        legal_txt += f' <a href="../{key[0]}">{escape(key[1])}</a>.'
    verdict = "very favourable" if (score or 0) >= 70 else "favourable" if (score or 0) >= 50 else "proceed with caution" if (score or 0) >= 35 else "unfavourable"
    low = sen if sen[:3].isupper() else sen[0].lower() + sen[1:]
    art = "an" if low[0] in "aeiouAEIOU" else "a"
    extra_en, cta_free_en = extras("en", c, sector, m, rank, total, score, the)
    title = f"Starting {art} {low} business in {the}{cname} ({NOW.year}): viability, demand and steps"
    desc = f"{sen} in {the}{cname}: score {score}/100 (rank {rank} of {total}), risk, what the country buys and how to set up the company. Up-to-date official data."
    body = (f'<div class="k">Guide · {escape(c.get("region_en", ""))}</div><h1>{escape(title)}</h1>'
            f'<p class="m">Updated {NOW:%Y-%m-%d} with official World Bank data.</p>'
            f'<div class="g" style="margin-top:20px"><div class="c"><div class="m">Viability Index · {escape(sen)}</div><div class="v">{score}</div>{bar(score)}<p class="m" style="margin-top:6px">Rating: <strong>{verdict}</strong></p></div>'
            f'<div class="c"><div class="m">World rank in this sector</div><div class="v">{rank} / {total}</div></div>'
            f'<div class="c"><div class="m">Country risk</div><div class="v" style="color:var(--gold)">{c.get("risk")}</div><p class="m">0 = very low · 100 = very high</p></div></div>'
            f'<h2>Key data for {the}{escape(cname)}</h2><div class="c">{facts}</div>'
            f'<div class="g" style="margin-top:14px"><div class="c"><h3>Top goods it imports</h3>{prods or "<p class=m>No data</p>"}</div>'
            f'<div class="c"><h3>Top services it imports</h3>{servs or "<p class=m>No data</p>"}</div></div>'
            f'<h2>Best countries for {escape(low)}</h2><div class="c">'
            + "".join(f'<div class="r"><span>{i}. {escape(x["en"])}</span><span>{x["sectors"][sk]}</span></div>' for i, x in enumerate(best, 1)) +
            f'</div><h2>How to get started</h2><div class="c"><p>{legal_txt}</p></div>'
            + extra_en + cta_free_en +
            f'<a class="cta g3" href="../../?lang=en#plan">Build your free business plan</a><a class="cta g2" href="../../?lang=en#planes">Daily Premium alerts</a>')
    slug = f"{c['iso'].lower()}-{sk}"
    return title, desc, page_en(title, desc, body, f"en/guides/{slug}.html", f"guias/{slug}.html")


def index_lead(lang, sec, slugs):
    """Cabecera del índice de guías: EE. UU. primero (mercado principal) y el camino al plan gratis y a Premium."""
    usa = sorted(sl for sl in slugs if sl.startswith("usa-"))
    if lang == "en":
        keys = [("../us-llc-non-resident.html", "Form a US LLC as a non-resident"), ("../best-state-to-form-llc.html", "Best state to form an LLC"),
                ("../florida-llc-miami.html", "Open an LLC in Florida (Miami)"), ("../sell-on-amazon-us-from-abroad.html", "Sell on Amazon US from abroad")]
        head, sub, kt = "Start in the United States", "Our main market: the 5 US sector guides and the key steps to set up your company.", "Key steps"
        cta = ('<a class="cta" href="../../?lang=en#plan">Build your free business plan</a>'
               '<a class="cta g2" href="../../?lang=en#planes">Daily Premium alerts</a>')
    else:
        keys = [("../es/llc-estados-unidos-extranjero.html", "Abrir una LLC en EE. UU. siendo extranjero"), ("../es/mejor-estado-para-abrir-llc.html", "Mejor estado para abrir una LLC"),
                ("../es/abrir-llc-florida-miami.html", "Abrir una LLC en Florida (Miami)"), ("../es/vender-en-amazon-usa-desde-fuera.html", "Vender en Amazon EE. UU. desde fuera")]
        head, sub, kt = "Empieza en Estados Unidos", "Nuestro mercado principal: las 5 guías por sector de EE. UU. y los pasos clave para abrir tu empresa.", "Pasos clave"
        cta = ('<a class="cta" href="../#plan">Crea tu plan de negocio gratis</a>'
               '<a class="cta g2" href="../#planes">Alertas diarias Premium</a>')
    if not usa:
        return cta, cta
    guides = "".join(f'<div class="r"><a href="{sl}.html">{escape(sec.get(sl[4:], sl[4:]))}</a></div>' for sl in usa)
    steps = "".join(f'<div class="r"><a href="{h}">{escape(t)}</a></div>' for h, t in keys)
    lead = (f'<h2>🇺🇸 {escape(head)}</h2><p class="m">{escape(sub)}</p><div class="g" style="margin-top:12px">'
            f'<div class="c" style="border-color:var(--accent)">{guides}</div><div class="c"><h3>{escape(kt)}</h3>{steps}</div></div>'
            f'<div>{cta}</div><h2>{"All countries" if lang == "en" else "Todos los países"}</h2>')
    return lead, f'<div style="margin-top:10px">{cta}</div>'


def write_en_guides(m, combos):
    """Writes the English version of every Spanish guide that exists, plus the English index."""
    os.makedirs(GUIDES_EN, exist_ok=True)
    have = {os.path.basename(p)[:-5] for p in glob.glob(os.path.join(GUIDES, "*-*.html"))}
    n = 0
    for c, s, pos, total in combos:
        slug = f'{c["iso"].lower()}-{s["key"]}'
        if slug not in have:
            continue
        _, _, html = guide_en(c, s, m, pos, total)
        with open(os.path.join(GUIDES_EN, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(html)
        n += 1
    names = {c["iso"].lower(): c["en"] for c in m["countries"]}
    sec = {s["key"]: s["en"] for s in m["sectors"]}
    by_c = {}
    for p in sorted(glob.glob(os.path.join(GUIDES_EN, "*-*.html"))):
        slug = os.path.basename(p)[:-5]
        iso, sk = slug.split("-", 1)
        by_c.setdefault(names.get(iso, iso.upper()), []).append((sk, slug))
    blocks = "".join(f'<div class="c"><h3>{escape(cn)}</h3>' + "".join(f'<div class="r"><a href="{sl}.html">{escape(sec.get(sk, sk))}</a></div>' for sk, sl in sorted(v)) + "</div>"
                     for cn, v in sorted(by_c.items()))
    total = sum(len(v) for v in by_c.values())
    lead, tail = index_lead("en", sec, [sl for v in by_c.values() for _, sl in v])
    with open(os.path.join(GUIDES_EN, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_en("Guides to starting a business by country and sector · NichoPro",
                        "Guides built on official data for starting a business in each country: viability, demand, risk and legal steps.",
                        f'<div class="k">Guides</div><h1>Start a business by country and sector</h1><p class="m">{total} guides published · new ones every day.</p>{lead}<div class="g" style="margin-top:18px">{blocks}</div>{tail}',
                        "en/guides/", "guias/"))
    return n


def all_combos(m):
    countries = [c for c in m.get("countries", []) if c.get("index") is not None]
    combos = []
    for s in m.get("sectors", []):
        ranked = sorted([c for c in countries if c["sectors"].get(s["key"]) is not None], key=lambda c: -c["sectors"][s["key"]])
        for pos, c in enumerate(ranked, 1):
            combos.append((c, s, pos, len(ranked)))
    return combos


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
        lead, tail = index_lead("es", sec, [sl for v in by_c.values() for _, sl in v])
        with open(os.path.join(GUIDES, "index.html"), "w", encoding="utf-8") as f:
            f.write(page("Guías para abrir un negocio por país y sector · NichoPro",
                         "Guías con datos oficiales para abrir un negocio en cada país: viabilidad, demanda, riesgo y pasos legales.",
                         f'<div class="k">Guías</div><h1>Abrir un negocio por país y sector</h1><p class="m">{len(files)} guías publicadas · crecen cada día.</p>{lead}<div class="g" style="margin-top:18px">{blocks}</div>{tail}',
                         "guias/", "en/guides/"))
        state["total_guides"] = len(files)
        # 4. Versión en inglés de todas las guías (mercado principal: EE. UU.)
        n_en = write_en_guides(m, combos)
        if n_en:
            done.append({"es": f"{n_en} guías en inglés al día", "en": f"{n_en} English guides up to date"})

    state.update({"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "improvements": done,
                  "countries_covered": len(have) + len(new), "queue_left": len([q for q in QUEUE if q[0] not in have]) - len(new),
                  "latest_report": "guias/"})
    save("growth.json", state)
    print(f"Crecimiento: {len(new)} países nuevos, {len(made)} guías.")


if __name__ == "__main__":
    main()
