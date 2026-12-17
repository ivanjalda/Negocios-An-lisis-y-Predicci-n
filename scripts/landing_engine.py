#!/usr/bin/env python3
"""
MOTOR DE PÁGINAS DE BÚSQUEDA (EE. UU., inglés y español) — NichoPro.

Crea páginas para lo que más busca la gente en EE. UU. al emprender:
LLC para no residentes, mejor estado, LLC en Florida, qué vender online,
mejores países para un negocio, lujo vs. normal y vender en Amazon desde fuera.

- Cada página existe en inglés (/en/) y en español (/es/), enlazadas entre sí (hreflang).
- Cifras: solo de nuestros datos diarios (data/*.json) o de fuentes oficiales citadas.
- Se rehace cada día con los datos nuevos. Solo Python estándar.
"""
import html
import json
import re
import os
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
PAY = "https://buy.stripe.com/7sYbJ2cnqcKU1Ma7mu1gZ2K"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
YEAR = TODAY[:4]
# Año de temporada para los títulos de búsqueda: desde el 15 de diciembre la gente ya busca
# «… en 2027», así que esos títulos pasan al año siguiente (el © del pie sigue con el año real).
SEASON_YEAR = str(int(YEAR) + 1) if TODAY[5:] >= "12-15" else YEAR


def load(name):
    try:
        with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


G, M, B = load("corporate_guide.json"), load("market_intelligence.json"), load("business_guide.json")
# Mejoras que el motor de competencia diaria (scripts/competencia_diaria.py) ha encendido y comprobado.
MEJORAS = set((load("mejoras_landing.json") or {}).get("activas", []))
e = html.escape

# Hechos oficiales que no están en los datos diarios (con su fuente).
FLORIDA = {
    "fee": "125 US$", "annual": "138.75 US$", "late": "538.75 US$",
    "src": "https://dos.fl.gov/sunbiz/forms/fees/llc-fees/",
}
WB = "https://data.worldbank.org/"  # Banco Mundial (datos abiertos)
IRS_PHONE = "+1 267-941-1099"
IRS_SRC = "https://www.taxpayeradvocate.irs.gov/get-help/general/getting-an-ein"
SS4_SRC = "https://www.irs.gov/instructions/iss4"

T = {
    "en": {"home": "Home", "guides": "Key guides", "free": "Create your free space", "prem": "Get the daily report · Premium €5/month",
           "trust": "Secure payment with Stripe · Cancel anytime · Community16 LLC, Albuquerque, New Mexico, USA",
           "upd": "Updated", "src": "Official sources", "faq": "Frequently asked questions", "other": "Español",
           "legal": "Legal notice", "disc": "Guidance only, not legal, tax or financial advice.", "related": "More guides",
           "nodata": "No data"},
    "es": {"home": "Inicio", "guides": "Guías clave", "free": "Crea tu espacio gratis", "prem": "Recibe el informe diario · Premium 5 €/mes",
           "trust": "Pago seguro con Stripe · Cancela cuando quieras · Community16 LLC, Albuquerque, Nuevo México, EE. UU.",
           "upd": "Actualizado", "src": "Fuentes oficiales", "faq": "Preguntas frecuentes", "other": "English",
           "legal": "Aviso legal", "disc": "Información orientativa, no es asesoramiento legal, fiscal ni financiero.", "related": "Más guías",
           "nodata": "Sin datos"},
}

CSS = """:root{--bg:#0b0f14;--panel:#111821;--line:#223041;--text:#e6edf3;--muted:#9fb0c0;--accent:#2fd4a7;--accent2:#4da3ff;--gold:#e8c26a}
*{box-sizing:border-box;margin:0;padding:0}body{background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;line-height:1.6}
a{color:var(--accent2)}header{border-bottom:1px solid var(--line);padding:14px clamp(16px,3vw,48px);display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
header a.b{display:flex;gap:10px;align-items:center;color:var(--text);text-decoration:none;font-weight:700}header img{width:34px;height:34px;border-radius:9px}
main{padding:28px clamp(16px,3vw,48px) 60px}h1{font-size:clamp(28px,4.2vw,46px);line-height:1.12;margin-bottom:10px}h2{font-size:22px;margin:30px 0 12px}h3{font-size:17px;margin-bottom:6px}
.k{font-family:monospace;color:var(--accent);letter-spacing:2px;font-size:12px;text-transform:uppercase}.m{color:var(--muted)}.lead{font-size:clamp(17px,1.6vw,20px);color:var(--muted);max-width:980px}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}.c{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
table{width:100%;border-collapse:collapse;background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}th,td{padding:11px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{color:var(--muted);font-size:13px}
.tw{overflow-x:auto}.v{font-family:monospace;font-size:26px;font-weight:800;color:var(--accent)}ol,ul{margin-left:20px}li{margin-bottom:8px}
.box{margin:24px 0;padding:18px;border:1px solid var(--line);border-radius:16px;background:linear-gradient(120deg,#0f1a22,#121b14);display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.cta{display:inline-block;background:var(--accent);color:#04120d;font-weight:700;padding:12px 18px;border-radius:10px;text-decoration:none}.cta.p{background:var(--gold);color:#1a1205}
.small{font-size:13px}details{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:10px}summary{cursor:pointer;font-weight:600}
.toc{margin:18px 0}.toc ol{margin-top:6px}
footer{border-top:1px solid var(--line);padding:22px clamp(16px,3vw,48px);color:var(--muted);font-size:13px}"""


def jur(jid):
    return next((j for j in G.get("jurisdictions", []) if j.get("id") == jid), {})


def cta(L, lang):
    return (f'<div class="box"><a class="cta" href="../?lang={lang}#espacio">{L["free"]}</a>'
            f'<a class="cta p" href="{PAY}?locale={lang}">{L["prem"]}</a><span class="small m">{L["trust"]}</span></div>')


def table(head, rows):
    return ('<div class="tw"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def link(u, txt=None):
    return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(txt or u)}</a>'


def states_rows(lang):
    es = lang == "es"
    rows = []
    for jid, name in (("us-nm", "New Mexico"), ("us-wy", "Wyoming"), ("us-de", "Delaware")):
        j = jur(jid)
        if not j:
            continue
        rows.append([f"<strong>{name}</strong>", e(j.get("formation_fee") or T[lang]["nodata"]),
                     e(j.get("annual_fee_" + lang) or ""), link(j.get("source", ""), "↗")])
    rows.append(["<strong>Florida</strong>", FLORIDA["fee"],
                 (f"Informe anual {FLORIDA['annual']} (antes del 1 de mayo)" if es else f"Annual report {FLORIDA['annual']} (by May 1)"),
                 link(FLORIDA["src"], "↗")])
    return rows


def breadcrumbs_ld(lang, h, url):
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "NichoPro", "item": f"{SITE}/?lang={lang}"},
        {"@type": "ListItem", "position": 2, "name": T[lang]["guides"], "item": f"{SITE}/?lang={lang}#claves"},
        {"@type": "ListItem", "position": 3, "name": h, "item": url}]}, ensure_ascii=False)


def howto_ld(h, body):
    pasos = [re.sub(r"<[^>]+>", " ", x) for x in re.findall(r"<li>(.*?)</li>", body.split("</ol>")[0], re.S)] if "<ol>" in body else []
    pasos = [re.sub(r"\s+", " ", html.unescape(p)).strip(" ·↗") for p in pasos if p.strip()]
    if len(pasos) < 3:
        return ""
    return json.dumps({"@context": "https://schema.org", "@type": "HowTo", "name": h,
                       "step": [{"@type": "HowToStep", "position": i + 1, "text": t[:300]} for i, t in enumerate(pasos)]}, ensure_ascii=False)


def add_toc(body, lang):
    """Índice al principio con enlaces a cada sección (h2)."""
    heads = re.findall(r"<h2>(.*?)</h2>", body)
    if len(heads) < 2:
        return body
    for i, hd in enumerate(heads):
        body = body.replace(f"<h2>{hd}</h2>", f'<h2 id="s{i + 1}">{hd}</h2>', 1)
    t = "En esta guía" if lang == "es" else "In this guide"
    return f'<nav class="c toc" aria-label="{t}"><strong>{t}</strong><ol>' + "".join(
        f'<li><a href="#s{i + 1}">{re.sub(r"<[^>]+>", "", hd)}</a></li>' for i, hd in enumerate(heads)) + "</ol></nav>" + body


def reading_time(body, lang):
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    mins = max(1, round(words / 220))
    return f"{mins} min de lectura" if lang == "es" else f"{mins} min read"


def faq_ld(qas):
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}, ensure_ascii=False)


def paso_d(txt, lang):
    """Los pasos vienen de la web principal, donde hay pestañas. En una guía suelta
    «la pestaña Jurisdicciones / Bancos y pagos» no existe: se cambia por un enlace real."""
    es = lang == "es"
    if "Jurisdic" in txt:
        url = "mejor-estado-para-abrir-llc.html" if es else "best-state-to-form-llc.html"
        return (f"Compara costes y requisitos en la guía <a href=\"{url}\">Mejor estado para abrir una LLC</a>." if es
                else f"Compare costs and requirements in the guide <a href=\"{url}\">Best state to form an LLC</a>.")
    if "Bancos y pagos" in txt or "Banking" in txt:
        url = f"../?lang={lang}#estructura/e-bancos"
        return (f"Consulta <a href=\"{url}\">Bancos y pagos</a> en Montar empresa." if es
                else f"See <a href=\"{url}\">Banking &amp; payments</a> in Start a company.")
    return e(txt)


# ---------- Contenido de cada página ----------
def p_llc(lang):
    es = lang == "es"
    h = ("Cómo abrir una LLC en Estados Unidos siendo extranjero" if es else "How to form a US LLC as a non-resident")
    d = ("Pasos oficiales, costes por estado y cómo pedir el EIN sin número de la Seguridad Social." if es
         else "Official steps, costs by state and how to get an EIN without a Social Security number.")
    steps = (B.get("company_setup") or [{}])
    us = next((s for s in steps if s.get("id") == "us-llc"), {})
    li = "".join(f"<li><strong>{e(s.get(lang, ''))}</strong><br><span class='m'>{paso_d(s.get('d_' + lang, ''), lang)}</span></li>" for s in us.get("steps", []))
    ein = (f"Sin SSN ni ITIN también puedes conseguir el EIN: en el formulario SS-4 escribes «Foreign» en la línea 7b y lo pides por teléfono, fax o correo (no en línea). Teléfono internacional del IRS: {IRS_PHONE}."
           if es else f"You can get an EIN without an SSN or ITIN: write “Foreign” on line 7b of Form SS-4 and apply by phone, fax or mail (not online). IRS international line: {IRS_PHONE}.")
    body = (f"<h2>{'Pasos' if es else 'Steps'}</h2><ol>{li}</ol>"
            f"<h2>EIN</h2><p>{e(ein)}</p>"
            f"<h2>{'Coste por estado' if es else 'Cost by state'}</h2>"
            + table(["Estado" if es else "State", "Alta" if es else "Filing", "Cada año" if es else "Yearly", "Fuente" if es else "Source"], states_rows(lang)))
    qas = [(("¿Puedo abrir una LLC en EE. UU. sin vivir allí?" if es else "Can I form a US LLC without living there?"),
            ("Sí. Necesitas un agente registrado en el estado y presentar los Articles of Organization en línea." if es
             else "Yes. You need a registered agent in the state and file the Articles of Organization online.")),
           (("¿Necesito SSN o ITIN para el EIN?" if es else "Do I need an SSN or ITIN for the EIN?"), ein)]
    return h, d, body, qas, [SS4_SRC, IRS_SRC, FLORIDA["src"]] + [jur(x).get("source", "") for x in ("us-nm", "us-wy", "us-de")]


def p_state(lang):
    es = lang == "es"
    h = ("Mejor estado para abrir una LLC: Nuevo México, Wyoming, Delaware o Florida" if es
         else "Best state to form an LLC: New Mexico, Wyoming, Delaware or Florida")
    d = ("Comparativa con los costes oficiales de alta y de mantenimiento cada año." if es else "Comparison with official filing and yearly costs.")
    tips = ([("Si vives fuera y vendes online", "Nuevo México o Wyoming: alta barata y gestión en remoto."),
             ("Si vas a vivir o tener oficina en Miami", "Florida: tu empresa queda registrada donde operas."),
             ("Si buscas inversores de capital riesgo", "Delaware es el estado que más conocen.")] if es else
            [("If you live abroad and sell online", "New Mexico or Wyoming: cheap filing and remote management."),
             ("If you'll live or have an office in Miami", "Florida: your company is registered where you operate."),
             ("If you want venture investors", "Delaware is the state they know best.")])
    body = (table(["Estado" if es else "State", "Alta" if es else "Filing", "Cada año" if es else "Yearly", "Fuente" if es else "Source"], states_rows(lang))
            + "<h2>" + ("¿Cuál elegir?" if es else "Which one to choose?") + "</h2><div class='g'>"
            + "".join(f"<div class='c'><h3>{e(a)}</h3><p class='m'>{e(b)}</p></div>" for a, b in tips) + "</div>")
    qas = [(("¿Cuánto cuesta abrir una LLC en Florida?" if es else "How much does a Florida LLC cost?"),
            (f"{FLORIDA['fee']} al presentarla y {FLORIDA['annual']} de informe anual (fuente: Sunbiz)." if es
             else f"{FLORIDA['fee']} to file and {FLORIDA['annual']} for the annual report (source: Sunbiz)."))]
    return h, d, body, qas, [FLORIDA["src"]] + [jur(x).get("source", "") for x in ("us-nm", "us-wy", "us-de")]


def p_florida(lang):
    es = lang == "es"
    h = ("Abrir una LLC en Florida (Miami): coste y pasos" if es else "Open an LLC in Florida (Miami): cost and steps")
    d = (f"Alta {FLORIDA['fee']}, informe anual {FLORIDA['annual']} antes del 1 de mayo. Pasos oficiales en Sunbiz." if es
         else f"Filing {FLORIDA['fee']}, annual report {FLORIDA['annual']} by May 1. Official steps on Sunbiz.")
    st = ([("Elige el nombre y comprueba que está libre en Sunbiz", "https://search.sunbiz.org/"),
           ("Nombra un agente registrado con dirección en Florida", FLORIDA["src"]),
           (f"Presenta los Articles of Organization en línea ({FLORIDA['fee']})", "https://dos.fl.gov/sunbiz/"),
           ("Pide el EIN al IRS (gratis)", IRS_SRC),
           (f"Cada año, informe anual antes del 1 de mayo ({FLORIDA['annual']}; después cuesta {FLORIDA['late']})", FLORIDA["src"])] if es else
          [("Pick a name and check it is available on Sunbiz", "https://search.sunbiz.org/"),
           ("Appoint a registered agent with a Florida address", FLORIDA["src"]),
           (f"File the Articles of Organization online ({FLORIDA['fee']})", "https://dos.fl.gov/sunbiz/"),
           ("Get your EIN from the IRS (free)", IRS_SRC),
           (f"Every year, file the annual report by May 1 ({FLORIDA['annual']}; after that it costs {FLORIDA['late']})", FLORIDA["src"])])
    body = "<ol>" + "".join(f"<li>{e(a)} · {link(u, '↗')}</li>" for a, u in st) + "</ol>"
    usa = next((c for c in M.get("countries", []) if c.get("iso") == "USA"), None)
    if usa:
        body += ("<h2>" + ("EE. UU. en nuestro Índice de Viabilidad" if es else "The US in our Viability Index") + "</h2><div class='g'>"
                 + "".join(f"<div class='c'><div class='m small'>{e(s[lang])}</div><div class='v'>{usa['sectors'].get(s['key']) if usa['sectors'].get(s['key']) is not None else T[lang]['nodata']}</div></div>"
                           for s in M.get("sectors", [])) + "</div>")
    qas = [(("¿Cuándo se presenta el informe anual en Florida?" if es else "When is the Florida annual report due?"),
            (f"Entre el 1 de enero y el 1 de mayo; cuesta {FLORIDA['annual']} y después de esa fecha {FLORIDA['late']}." if es
             else f"Between January 1 and May 1; it costs {FLORIDA['annual']} and {FLORIDA['late']} after that date."))]
    return h, d, body, qas, [FLORIDA["src"], IRS_SRC]


def p_sell(lang):
    es = lang == "es"
    h = (f"Qué vender online en {SEASON_YEAR}: demanda real y listas oficiales de más vendidos" if es
         else f"What to sell online in {SEASON_YEAR}: real demand and official best-seller lists")
    d = ("Productos con demanda sin cubrir según datos oficiales y las listas de Amazon, Walmart, TikTok y Google Trends." if es
         else "Products with unmet demand from official data plus Amazon, Walmart, TikTok and Google Trends lists.")
    ud = M.get("unmet_demand", [])[:10]
    rows = [[str(i + 1), e(x.get("group_" + lang, "")), e(x.get("country_" + lang, "")), f"{x.get('share')}%", str(x.get("year", ""))] for i, x in enumerate(ud)]
    lists = [("Amazon Movers & Shakers", "https://www.amazon.com/gp/movers-and-shakers"), ("Walmart Best Sellers", "https://www.walmart.com/shop/best-sellers"),
             ("TikTok Creative Center", "https://ads.tiktok.com/business/creativecenter/top-products/pc/en"), ("Google Trends", "https://trends.google.com/trending")]
    body = ("<h2>" + ("Demanda sin cubrir (Banco Mundial)" if es else "Unmet demand (World Bank)") + "</h2>"
            + (table(["#", "Producto" if es else "Product", "País" if es else "Country", "% importaciones" if es else "% of imports", "Año" if es else "Year"], rows) if rows else f"<p>{T[lang]['nodata']}</p>")
            + "<h2>" + ("Listas oficiales que cambian cada día" if es else "Official lists that change daily") + "</h2><div class='g'>"
            + "".join(f"<div class='c'><h3>{e(n)}</h3>{link(u, '↗')}</div>" for n, u in lists) + "</div>")
    qas = [(("¿Qué producto es más rentable para una tienda online?" if es else "What product is most profitable for an online store?"),
            ("El que se vende al menos a 3 veces su coste, pesa poco, no se rompe y tiene demanda que sube." if es
             else "One that sells for at least 3× its cost, is light, not fragile and has rising demand."))]
    return h, d, body, qas, [WB] + [u for _, u in lists]


def p_countries(lang):
    es = lang == "es"
    h = (f"Mejores países para abrir un negocio en {SEASON_YEAR} (ranking diario)" if es else f"Best countries to start a business in {SEASON_YEAR} (daily ranking)")
    d = ("Índice de Viabilidad por país y sector, calculado cada día con datos oficiales del Banco Mundial." if es
         else "Viability Index by country and sector, computed daily from official World Bank data.")
    tops = M.get("top_opportunities", [])[:15]
    rows = [[str(i + 1), e(o.get("country_" + lang, "")), e(o.get("sector_" + lang, "")), f"<strong>{o.get('score')}</strong>"] for i, o in enumerate(tops)]
    body = table(["#", "País" if es else "Country", "Sector", "Índice" if es else "Index"], rows) if rows else f"<p>{T[lang]['nodata']}</p>"
    if tops:
        best = (f"Según nuestro índice de hoy: {tops[0]['country_es']} en {tops[0]['sector_es']} ({tops[0]['score']}/100)." if es
                else f"According to today's index: {tops[0]['country_en']} in {tops[0]['sector_en']} ({tops[0]['score']}/100).")
    else:
        best = T[lang]["nodata"]
    qas = [(("¿Cuál es el mejor país para abrir un negocio hoy?" if es else "Which is the best country to start a business today?"), best)]
    # EE. UU. (país principal del negocio): puesto y mejor sector con los mismos datos del Banco Mundial.
    paises = M.get("countries", [])
    usa = next((c for c in paises if c.get("iso") == "USA"), None)
    secs = {s["key"]: s for s in M.get("sectors", [])}
    if usa and usa.get("rank") and usa.get("sectors"):
        k, v = max(((k, v) for k, v in usa["sectors"].items() if v is not None and k in secs), key=lambda x: x[1], default=(None, None))
        if k:
            sec = secs[k][lang]
            txt = (f"Estados Unidos es el n.º {usa['rank']} de {len(paises)} países hoy ({usa['index']}/100); su mejor sector es {sec} ({v}/100)." if es
                   else f"The United States is #{usa['rank']} of {len(paises)} countries today ({usa['index']}/100); its strongest sector is {sec} ({v}/100).")
            guia = "llc-estados-unidos-extranjero.html" if es else "us-llc-non-resident.html"
            body += (f"<p><strong>{e(txt)}</strong> "
                     f"<a href='{SITE}/{lang}/{guia}'>{'Cómo abrir tu LLC en EE. UU. →' if es else 'How to form your US LLC →'}</a></p>")
            qas.append((("¿En qué puesto está Estados Unidos?" if es else "Where does the United States rank?"), txt))
    return h, d, body, qas, [WB]


def p_luxury(lang):
    es = lang == "es"
    h = ("Vender productos de lujo vs. productos normales: diferencias y margen" if es else "Selling luxury vs. regular products: differences and margins")
    d = ("Precio, margen, cliente, confianza, dónde vender y riesgos, comparados lado a lado." if es else "Price, margin, customer, trust, where to sell and risks, side by side.")
    rows = ([["Precio", "Alto y estable; casi nunca rebajas", "Competitivo; volumen y ofertas"],
             ["Margen por venta", "Alto por unidad, pocas ventas", "Bajo por unidad, muchas ventas"],
             ["Cliente", "Compra marca, exclusividad y experiencia", "Compra precio, utilidad y rapidez"],
             ["Confianza", "Certificados, factura y devoluciones claras; muchas marcas necesitan permiso en Amazon", "Opiniones y envío rápido"],
             ["Dónde vender", "Tienda propia y redes cuidadas", "Marketplaces y tienda propia"],
             ["Riesgo", "Más dinero en stock; falsificaciones", "Mucha competencia y guerra de precios"]] if es else
            [["Price", "High and stable; rarely discounted", "Competitive; volume and deals"],
             ["Margin per sale", "High per unit, fewer sales", "Low per unit, many sales"],
             ["Customer", "Buys brand, exclusivity and experience", "Buys price, usefulness and speed"],
             ["Trust", "Certificates, invoice, clear returns; many brands need approval on Amazon", "Reviews and fast shipping"],
             ["Where to sell", "Own store and curated social media", "Marketplaces and own store"],
             ["Risk", "More capital in stock; counterfeits", "Heavy competition and price wars"]])
    body = table(["", "Lujo" if es else "Luxury", "Normal" if es else "Regular"], [[f"<strong>{e(a)}</strong>", e(b), e(c)] for a, b, c in rows])
    qas = [(("¿Es más rentable vender lujo?" if es else "Is luxury more profitable?"),
            ("Gana más por unidad, pero necesita más capital, más confianza y menos rebajas. Calcula tu margen con nuestro plan de negocio." if es
             else "It earns more per unit but needs more capital, more trust and fewer discounts. Work out your margin with our business plan."))]
    return h, d, body, qas, ["https://sellercentral.amazon.com/help/hub/reference/external/G200333160"]


def p_amazon(lang):
    es = lang == "es"
    h = ("Cómo vender en Amazon EE. UU. desde fuera del país" if es else "How to sell on Amazon US from outside the country")
    d = ("Pasos oficiales para abrir tu cuenta de vendedor, qué necesitas y dónde ver lo que más se vende." if es
         else "Official steps to open your seller account, what you need and where to see what sells most.")
    li = "".join(f"<li><strong>{e(s.get(lang, ''))}</strong><br><span class='m'>{e(s.get('d_' + lang, ''))}</span></li>" for s in B.get("amazon_steps", []))
    body = (f"<ol>{li}</ol><h2>{'Mercados de Amazon' if es else 'Amazon marketplaces'}</h2><div class='g'>"
            + "".join(f"<div class='c'><h3>{a.get('flag', '')} {e(a.get('market', ''))}</h3>{link(a.get('best', ''), 'Best sellers ↗')}<br>{link(a.get('sell', ''), ('Vender aquí' if es else 'Sell here') + ' ↗')}</div>"
                      for a in B.get("amazon_bestsellers", [])) + "</div>")
    qas = [(("¿Puedo vender en Amazon EE. UU. sin vivir allí?" if es else "Can I sell on Amazon US without living there?"),
            ("Sí: Amazon acepta vendedores de muchos países; con una LLC de EE. UU. y su EIN facilitas cobros e impuestos." if es
             else "Yes: Amazon accepts sellers from many countries; a US LLC with an EIN makes payouts and taxes easier."))]
    return h, d, body, qas, ["https://sell.amazon.com/"]


def p_b2b_spain(lang):
    es = lang == "es"
    c = next((x for x in M.get("countries", []) if x.get("iso") == "ESP"), {})
    sec = c.get("sectors", {})
    nombres = {x["key"]: x[lang] for x in M.get("sectors", [])}
    h = (f"Abrir un negocio B2B desde España en {SEASON_YEAR}: datos oficiales y pasos" if es
         else f"Start a B2B business from Spain in {SEASON_YEAR}: official data and steps")
    d = ("Por qué los servicios entre empresas son la mejor combinación para España en nuestro índice, qué servicios compra el país y cómo abrir la S.L. (o una LLC de EE. UU.)." if es
         else "Why business-to-business services are Spain's best combination in our index, which services the country buys and how to open an S.L. (or a US LLC).")
    filas = sorted(((nombres.get(k, k), v) for k, v in sec.items() if v is not None), key=lambda kv: -kv[1])
    tabla = table(["Sector", "Índice" if es else "Index"], [[e(n), f"<strong>{v}</strong>" if i == 0 else str(v)] for i, (n, v) in enumerate(filas)]) if filas else f"<p>{T[lang]['nodata']}</p>"
    serv = c.get("services", [])
    serv_t = table(["Servicio que compra España" if es else "Service Spain buys", "% de sus importaciones de servicios" if es else "% of its services imports", "Año" if es else "Year"],
                   [[e(x.get(lang, "")), f"{x.get('share')}%", str(x.get("year", ""))] for x in serv]) if serv else f"<p>{T[lang]['nodata']}</p>"
    sl = next((x for x in B.get("company_setup", []) if x.get("id") == "es-sl"), {})
    li = "".join(f"<li><strong>{e(st.get(lang, ''))}</strong><br><span class='m'>{e(st.get('d_' + lang, ''))}</span> {link(st['url'], '↗') if st.get('url') else ''}</li>"
                 for st in sl.get("steps", []))
    body = (f"<h2>{'España por sectores en el Índice de Viabilidad' if es else 'Spain by sector in the Viability Index'}</h2>{tabla}"
            f"<p class='small m'>{'Índice de 0 a 100 calculado con datos oficiales del Banco Mundial; España es la posición' if es else 'Index from 0 to 100 built from official World Bank data; Spain ranks'} {c.get('rank', '—')}.</p>"
            f"<h2>{'Qué servicios compra España' if es else 'Which services Spain buys'}</h2>{serv_t}"
            f"<h2>{'Cómo abrir la S.L. paso a paso' if es else 'How to open the S.L. step by step'}</h2><ol>{li}</ol>"
            f"<h2>{'¿Y si vendes sobre todo a clientes de EE. UU.?' if es else 'What if you sell mostly to US clients?'}</h2>"
            f"<p>{'Una LLC de EE. UU. te da cobros en dólares y acceso directo a ese mercado; mira' if es else 'A US LLC gives you dollar payouts and direct access to that market; see'} "
            f"<a href=\"{'llc-estados-unidos-extranjero' if es else 'us-llc-non-resident'}.html\">{'la guía de LLC para extranjeros' if es else 'the LLC guide for non-residents'}</a>.</p>")
    top = filas[0] if filas else None
    qas = [(("¿Qué negocio tiene más futuro en España?" if es else "Which business has the best outlook in Spain?"),
            (f"En nuestro índice de hoy, {top[0]} con {top[1]}/100, calculado con datos oficiales." if es else f"In today's index, {top[0]} with {top[1]}/100, built from official data.") if top else T[lang]["nodata"]),
           (("¿Puedo abrir una S.L. sin vivir en España?" if es else "Can I open an S.L. without living in Spain?"),
            ("Sí, pero necesitas el NIE (formulario EX-15) antes de firmar en la notaría." if es else "Yes, but you need an NIE (form EX-15) before signing at the notary."))]
    return h, d, body, qas, [WB] + [st.get("url", "") for st in sl.get("steps", [])]


PAGES = [
    ("us-llc-non-resident", "llc-estados-unidos-extranjero", p_llc),
    ("best-state-to-form-llc", "mejor-estado-para-abrir-llc", p_state),
    ("florida-llc-miami", "abrir-llc-florida-miami", p_florida),
    ("what-to-sell-online", "que-vender-online", p_sell),
    ("best-countries-to-start-a-business", "mejores-paises-para-emprender", p_countries),
    ("luxury-vs-regular-products", "productos-lujo-vs-normales", p_luxury),
    ("sell-on-amazon-us-from-abroad", "vender-en-amazon-usa-desde-fuera", p_amazon),
    ("start-a-b2b-business-from-spain", "abrir-negocio-b2b-desde-espana", p_b2b_spain),
]


def page(lang, slug, other_slug, fn, related):
    L = T[lang]
    other = "es" if lang == "en" else "en"
    h, d, body, qas, srcs = fn(lang)
    url = f"{SITE}/{lang}/{slug}.html"
    extra_ld = ""
    if "breadcrumbs" in MEJORAS:
        extra_ld += f'<script type="application/ld+json">{breadcrumbs_ld(lang, h, url)}</script>\n'
    if "howto" in MEJORAS:
        hl = howto_ld(h, body)
        if hl:
            extra_ld += f'<script type="application/ld+json">{hl}</script>\n'
    rt = f" · {reading_time(body, lang)}" if "reading_time" in MEJORAS else ""
    if "toc" in MEJORAS:
        body = add_toc(body, lang)
    alt = f"{SITE}/{other}/{other_slug}.html"
    srcs = [s for s in dict.fromkeys(srcs) if s]
    rel = "".join(f'<li><a href="{s}.html">{e(t)}</a></li>' for s, t in related if s != slug)
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(h)} · NichoPro</title><meta name="description" content="{e(d)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="{lang}" href="{url}"><link rel="alternate" hreflang="{other}" href="{alt}"><link rel="alternate" hreflang="x-default" href="{SITE}/en/{slug if lang == 'en' else other_slug}.html">
<link rel="icon" type="image/svg+xml" href="../assets/logo.svg"><meta property="og:type" content="article"><meta property="og:site_name" content="NichoPro">
<meta property="og:title" content="{e(h)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og-image.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{faq_ld(qas)}</script>
{extra_ld}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": h, "inLanguage": lang, "dateModified": TODAY, "publisher": {"@type": "Organization", "name": "NichoPro", "legalName": "Community16 LLC", "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo-512.png"}}}, ensure_ascii=False)}</script>
<style>{CSS}</style></head><body>
<header><a class="b" href="../?lang={lang}"><img src="../assets/logo.svg" alt="NichoPro">NichoPro</a><span><a href="../?lang={lang}#claves">{L['guides']}</a> · <a href="../?lang={lang}#planes">Premium</a> · <a href="../{other}/{other_slug}.html" hreflang="{other}">{L['other']}</a></span></header>
<main><div class="k">NichoPro · {L['guides']}</div><h1>{e(h)}</h1><p class="lead">{e(d)}</p><p class="small m">{L['upd']}: {TODAY}{rt}</p>
{cta(L, lang)}{body}
<h2>{L['faq']}</h2>{''.join(f'<details><summary>{e(q)}</summary><p class="m">{e(a)}</p></details>' for q, a in qas)}
{cta(L, lang)}
<h2>{L['src']}</h2><ul class="small">{''.join(f'<li>{link(s)}</li>' for s in srcs)}</ul>
<h2>{L['related']}</h2><ul>{rel}</ul></main>
<footer>© {YEAR} Community16 LLC · NichoPro · 500 4th St NW, Suite 102 #1327, Albuquerque, NM 87102, USA · <a href="mailto:info@nichopro.com">info@nichopro.com</a> · <a href="../legal.html?lang={lang}">{L['legal']}</a> · {L['disc']}</footer><script src="../assistant.js" defer></script></body></html>"""


def usd(text, lang):
    """En inglés las cantidades en dólares se escriben como en EE. UU.: $125."""
    return re.sub(r"(\d[\d.,]*) US\$", lambda m: "$" + m.group(1), text) if lang == "en" else text


def main():
    made = []
    for lang in ("en", "es"):
        os.makedirs(os.path.join(ROOT, lang), exist_ok=True)
        related = [((en if lang == "en" else es), fn(lang)[0]) for en, es, fn in PAGES]
        for en, es, fn in PAGES:
            slug, other = (en, es) if lang == "en" else (es, en)
            with open(os.path.join(ROOT, lang, slug + ".html"), "w", encoding="utf-8") as f:
                f.write(usd(page(lang, slug, other, fn, related), lang))
            made.append(f"{lang}/{slug}.html")
    with open(os.path.join(ROOT, "data", "landings.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": TODAY, "pages": made}, f, ensure_ascii=False, indent=1)
    print("Páginas de búsqueda:", len(made))


if __name__ == "__main__":
    main()
