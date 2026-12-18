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
F5472_SRC = "https://www.irs.gov/forms-pubs/about-form-5472"
# Wyoming y Nuevo México: hechos oficiales comprobados el 17/12/2026 (tabla de tasas en vigor desde el 1/7/2026).
WYOMING = {
    "fee": "100 US$", "annual": "60 US$", "home": "https://sos.wyo.gov/business/",
    "fees_src": "https://sos.wyo.gov/business/docs/businessfees.pdf",
    "form": "https://sos.wyo.gov/forms/business/llc/llc-articlesorganization.pdf",
    "faq": "https://sos.wyo.gov/faqs.aspx?root=BUS",
}
NEWMEX = {
    "fee": "50 US$", "forms": "https://enterprise.sos.nm.gov/forms/business",
    "law": "https://law.justia.com/codes/new-mexico/chapter-53/article-19/section-53-19-63/",
    "home": "https://www.sos.nm.gov/business-services/",
}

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
li,td,p{overflow-wrap:anywhere}.toc{margin:18px 0}.toc ol{margin-top:6px}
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
    """Página-resumen: el mejor estado para tu LLC según tu caso, con los 5 estados y enlaces a todas las guías."""
    es = lang == "es"
    num = lambda x: float(re.sub(r"[^0-9.]", "", x))
    th = TEXAS["threshold"] if es else TEXAS["threshold_en"]
    cost = {  # solo tasas del estado; fórmulas iguales que en cada comparativa
        "New Mexico": lambda y: num(NEWMEX["fee"]),
        "Wyoming": lambda y: num(WYOMING["fee"]) + num(WYOMING["annual"]) * (y - 1),
        "Texas": lambda y: num(TEXAS["fee"]),
        "Florida": lambda y: num(FLORIDA["fee"]) + num(FLORIDA["annual"]) * (y - 1),
        "Delaware": lambda y: num(DELAWARE["fee"]) + num(DELAWARE["tax"]) * y,
    }

    def money(v):
        t = f"{v:,.0f}" if float(v).is_integer() else f"{v:,.2f}"
        if es:
            t = t.replace(",", "§").replace(".", ",").replace("§", ".")
        return t + " US$"
    nm_es = {"New Mexico": "Nuevo México"}
    nombre = lambda k: nm_es.get(k, k) if es else k
    h = (f"Mejor estado para tu LLC ({SEASON_YEAR}): cuál elegir según tu caso" if es
         else f"Best state for your LLC ({SEASON_YEAR}): pick by your situation")
    d = ("Nuevo México, Wyoming, Texas, Florida o Delaware: costes oficiales a 1, 3 y 5 años, cuál conviene según tu caso y todas las guías paso a paso." if es
         else "New Mexico, Wyoming, Texas, Florida or Delaware: official costs over 1, 3 and 5 years, which fits your situation and every step-by-step guide.")
    filas = sorted(cost, key=lambda k: cost[k](5))
    body = ("<h2>" + ("Tasas del estado en 1, 3 y 5 años" if es else "State fees over 1, 3 and 5 years") + "</h2>"
            + table(["Estado" if es else "State", "1 año" if es else "1 year", "3 años" if es else "3 years", "5 años" if es else "5 years"],
                    [[f"<strong>{nombre(k)}</strong>", money(cost[k](1)), money(cost[k](3)), money(cost[k](5))] for k in filas])
            + "<p class='small m'>" + (f"Solo tasas del estado (sin agente registrado). Texas, con ingresos por debajo de {th}. Fuentes oficiales en cada guía." if es
               else f"State fees only (registered agent not included). Texas, with revenue below {th}. Official sources in each guide.") + "</p>")
    casos = ([("Vives fuera de EE. UU. y vendes online", "Nuevo México (lo más barato, sin informe anual) o Wyoming.", [("llc-wyoming-o-nuevo-mexico", "Wyoming o Nuevo México")]),
              ("Vas a vivir o trabajar en Miami", "Florida: con otro estado tendrías que registrarla también en Florida.", [("llc-florida-o-wyoming", "Florida o Wyoming"), ("llc-texas-o-florida", "Texas o Florida")]),
              ("Vas a operar en Texas", f"Texas: 300 US$ una vez y nada más al estado por debajo de {th}.", [("abrir-llc-texas-paso-a-paso", "Texas paso a paso")]),
              ("Vas a buscar inversores", "Delaware, el estado que más conocen, aunque cuesta más cada año.", [("llc-delaware-o-wyoming", "Delaware o Wyoming")])] if es else
             [("You live outside the US and sell online", "New Mexico (cheapest, no annual report) or Wyoming.", [("wyoming-vs-new-mexico-llc", "Wyoming vs. New Mexico")]),
              ("You will live or work in Miami", "Florida: with another state you would have to register it in Florida too.", [("florida-vs-wyoming-llc", "Florida vs. Wyoming"), ("texas-vs-florida-llc", "Texas vs. Florida")]),
              ("You will operate in Texas", f"Texas: $300 once and nothing more to the state below {th}.", [("texas-llc-step-by-step", "Texas step by step")]),
              ("You plan to raise investment", "Delaware, the state investors know best, though it costs more every year.", [("delaware-vs-wyoming-llc", "Delaware vs. Wyoming")])])
    body += ("<h2>" + ("¿Cuál elegir según tu caso?" if es else "Which one fits your situation?") + "</h2><div class='g'>"
             + "".join(f"<div class='c'><h3>{e(a)}</h3><p class='m'>{e(b_)}</p><p>" + " · ".join(f'<a href="{u}.html">{e(t)} →</a>' for u, t in ls) + "</p></div>" for a, b_, ls in casos)
             + "</div>")
    guias = ([("abrir-llc-nuevo-mexico-paso-a-paso", "Nuevo México"), ("abrir-llc-wyoming-paso-a-paso", "Wyoming"), ("abrir-llc-texas-paso-a-paso", "Texas"),
              ("abrir-llc-florida-miami", "Florida (Miami)"), ("abrir-llc-delaware-paso-a-paso", "Delaware")] if es else
             [("new-mexico-llc-step-by-step", "New Mexico"), ("wyoming-llc-step-by-step", "Wyoming"), ("texas-llc-step-by-step", "Texas"),
              ("florida-llc-miami", "Florida (Miami)"), ("delaware-llc-step-by-step", "Delaware")])
    body += ("<h2>" + ("Guías paso a paso de cada estado" if es else "Step-by-step guide for each state") + "</h2><ul>"
             + "".join(f'<li><a href="{u}.html">{e(t)}</a></li>' for u, t in guias) + "</ul>"
             + "<p>" + (f'Y si no vives en EE. UU., empieza por <a href="llc-estados-unidos-extranjero.html">la LLC siendo extranjero</a> (EIN sin SSN y Formulario 5472).' if es
                        else f'And if you do not live in the US, start with <a href="us-llc-non-resident.html">the LLC as a non-resident</a> (EIN without an SSN and Form 5472).') + "</p>")
    barato = filas[0]
    qas = [(("¿Cuál es el estado más barato para una LLC?" if es else "Which is the cheapest state for an LLC?"),
            (f"{nombre(barato)}: {money(cost[barato](5))} en 5 años solo en tasas del estado." if es else f"{nombre(barato)}: {money(cost[barato](5))} over 5 years in state fees only.")),
           (("¿Cuánto cuesta abrir una LLC en Florida?" if es else "How much does a Florida LLC cost?"),
            (f"{FLORIDA['fee']} al presentarla y {FLORIDA['annual']} de informe anual (fuente: Sunbiz)." if es
             else f"{FLORIDA['fee']} to file and {FLORIDA['annual']} for the annual report (source: Sunbiz).")),
           (("Si vivo en Miami, ¿qué estado elijo?" if es else "If I live in Miami, which state should I pick?"),
            ("Normalmente Florida: si eliges otro estado y trabajas en Florida, tendrás que registrarla también allí." if es
             else "Usually Florida: if you pick another state and do business in Florida, you must register it there too."))]
    return h, d, body, qas, [FLORIDA["src"], WYOMING["fees_src"], NEWMEX["law"], TEXAS["instr"], TEXAS["franchise"], DELAWARE["fees_src"], DELAWARE["tax_src"]]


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


def _steps_html(st):
    return "<ol>" + "".join(f"<li>{e(a)} · {link(u, '↗')}</li>" for a, u in st) + "</ol>"


def _states_vs(lang):
    es = lang == "es"
    rows = [r for r in states_rows(lang) if "New Mexico" in r[0] or "Wyoming" in r[0]]
    return ("<h2>" + ("Wyoming y Nuevo México, lado a lado" if es else "Wyoming and New Mexico side by side") + "</h2>"
            + table(["Estado" if es else "State", "Alta" if es else "Filing", "Cada año" if es else "Yearly", "Fuente" if es else "Source"], rows)
            + "<p class='small m'>" + ("¿Dudas entre los dos? Mira " if es else "Torn between them? See ")
            + f"<a href=\"{'mejor-estado-para-abrir-llc' if es else 'best-state-to-form-llc'}.html\">"
            + ("la comparativa de estados" if es else "the state comparison") + "</a>"
            + (" · <a href=\"llc-wyoming-o-nuevo-mexico.html\">Wyoming o Nuevo México: coste a 3 y 5 años</a>" if es
               else " · <a href=\"wyoming-vs-new-mexico-llc.html\">Wyoming vs. New Mexico: 3- and 5-year cost</a>") + ".</p>")


def p_wyoming(lang):
    es = lang == "es"
    W = WYOMING
    h = (f"LLC en Wyoming paso a paso ({SEASON_YEAR}): coste y plazos" if es
         else f"Wyoming LLC step by step ({SEASON_YEAR}): cost and deadlines")
    d = (f"Alta {W['fee']}, informe anual desde {W['annual']} cada año en el mes en que se creó. Pasos oficiales, también desde fuera de EE. UU." if es
         else f"Filing {W['fee']}, annual report from {W['annual']} every year in your formation month. Official Wyoming Secretary of State steps, also from outside the US.")
    st = ([("Elige el nombre: debe incluir «LLC», «Limited Liability Company» o una abreviatura aceptada; compruébalo en el buscador de empresas", W["home"]),
           ("Nombra un agente registrado con dirección física en Wyoming (recibe las cartas oficiales en nombre de tu LLC)", W["faq"]),
           (f"Presenta los Articles of Organization en línea o por correo ({W['fee']}; el formulario pide un correo electrónico)", W["form"]),
           ("Pide el EIN al IRS (gratis); sin SSN se pide con el formulario SS-4", SS4_SRC),
           (f"Cada año, informe anual antes del día 1 del mes en que se creó la LLC: {W['annual']} o el 0,02 % de los activos en Wyoming, lo que sea mayor", W["fees_src"]),
           ("Si el único socio es extranjero: cada año el Formulario 5472 con un 1120 informativo al IRS", F5472_SRC)] if es else
          [("Pick the name: it must include \"LLC\", \"Limited Liability Company\" or an accepted abbreviation; check it in the business search", W["home"]),
           ("Appoint a registered agent with a physical Wyoming address (it receives official mail for your LLC)", W["faq"]),
           (f"File the Articles of Organization online or by mail ({W['fee']}; the form asks for an email address)", W["form"]),
           ("Get your EIN from the IRS (free); without an SSN you apply with Form SS-4", SS4_SRC),
           (f"Every year, file the annual report by the 1st day of your formation month: {W['annual']} or 0.02% of your Wyoming assets, whichever is greater", W["fees_src"]),
           ("If the only owner is foreign: Form 5472 with a pro forma 1120 to the IRS every year", F5472_SRC)])
    j = jur("us-wy")
    pros = j.get("pros_" + lang, [])
    body = _steps_html(st)
    if pros:
        body += ("<h2>" + ("Por qué Wyoming" if es else "Why Wyoming") + "</h2><div class='g'>"
                 + "".join(f"<div class='c'><p>{e(x)}</p></div>" for x in pros) + "</div>")
    if j.get("tax_" + lang):
        body += f"<p class='m'>{e(j['tax_' + lang])}</p>"
    body += _states_vs(lang)
    qas = [(("¿Cuánto cuesta abrir una LLC en Wyoming?" if es else "How much does a Wyoming LLC cost?"),
            (f"{W['fee']} al presentar los Articles of Organization y, cada año, un informe anual de {W['annual']} como mínimo (más si tienes muchos activos en Wyoming). El agente registrado se paga aparte." if es
             else f"{W['fee']} to file the Articles of Organization and, every year, an annual report of at least {W['annual']} (more if you hold large Wyoming assets). The registered agent is a separate cost.")),
           (("¿Cuándo vence el informe anual de Wyoming?" if es else "When is the Wyoming annual report due?"),
            ("El día 1 del mes en que se creó la LLC. Ejemplo oficial: si se creó el 15 de enero, vence cada 1 de enero." if es
             else "On the 1st day of the month your LLC was formed. Official example: formed on January 15, due every January 1.")),
           (("¿Puedo abrirla sin vivir en EE. UU.?" if es else "Can I form it without living in the US?"),
            ("Sí. Necesitas un agente registrado en Wyoming y presentar el alta en línea; el EIN se pide al IRS con el SS-4." if es
             else "Yes. You need a Wyoming registered agent and file online; the EIN is requested from the IRS with Form SS-4."))]
    return h, d, body, qas, [W["fees_src"], W["form"], W["faq"], W["home"], SS4_SRC, IRS_SRC, F5472_SRC]


def p_newmexico(lang):
    es = lang == "es"
    N = NEWMEX
    h = (f"LLC en Nuevo México paso a paso ({SEASON_YEAR}): {N['fee']}" if es
         else f"New Mexico LLC step by step ({SEASON_YEAR}): {N['fee']}, no annual report")
    d = (f"La LLC más barata de mantener: alta de {N['fee']} y sin informe anual estatal. Pasos oficiales, también desde fuera de EE. UU." if es
         else f"The cheapest LLC to keep: {N['fee']} to file and no state annual report. Official New Mexico Secretary of State steps, also from outside the US.")
    st = ([("Elige el nombre y comprueba que está libre en el portal de empresas de la Secretaría de Estado", N["home"]),
           ("Nombra un agente registrado con dirección en Nuevo México", N["home"]),
           (f"Presenta los «Domestic LLC Articles of Organization» en línea ({N['fee']}, fijado por la ley 53-19-63)", N["forms"]),
           ("Pide el EIN al IRS (gratis); sin SSN se pide con el formulario SS-4", SS4_SRC),
           ("Sin informe anual estatal para la LLC: solo mantén al día el agente registrado", N["home"]),
           ("Si el único socio es extranjero: cada año el Formulario 5472 con un 1120 informativo al IRS", F5472_SRC)] if es else
          [("Pick the name and check it is available on the Secretary of State business portal", N["home"]),
           ("Appoint a registered agent with a New Mexico address", N["home"]),
           (f"File the \"Domestic LLC Articles of Organization\" online ({N['fee']}, set by statute 53-19-63)", N["forms"]),
           ("Get your EIN from the IRS (free); without an SSN you apply with Form SS-4", SS4_SRC),
           ("No state annual report for the LLC: just keep your registered agent current", N["home"]),
           ("If the only owner is foreign: Form 5472 with a pro forma 1120 to the IRS every year", F5472_SRC)])
    j = jur("us-nm")
    pros = j.get("pros_" + lang, [])
    body = _steps_html(st)
    if pros:
        body += ("<h2>" + ("Por qué Nuevo México" if es else "Why New Mexico") + "</h2><div class='g'>"
                 + "".join(f"<div class='c'><p>{e(x)}</p></div>" for x in pros) + "</div>")
    if j.get("tax_" + lang):
        body += f"<p class='m'>{e(j['tax_' + lang])}</p>"
    body += _states_vs(lang)
    qas = [(("¿Cuánto cuesta abrir una LLC en Nuevo México?" if es else "How much does a New Mexico LLC cost?"),
            (f"{N['fee']} al presentar los Articles of Organization. No hay informe anual estatal para LLC; el agente registrado se paga aparte." if es
             else f"{N['fee']} to file the Articles of Organization. There is no state annual report for LLCs; the registered agent is a separate cost.")),
           (("¿Nuevo México o Wyoming?" if es else "New Mexico or Wyoming?"),
            (f"Nuevo México es más barato de abrir ({N['fee']} frente a {WYOMING['fee']}) y no tiene informe anual; Wyoming pide un informe anual desde {WYOMING['annual']} y no tiene impuesto estatal sobre la renta." if es
             else f"New Mexico is cheaper to open ({N['fee']} vs. {WYOMING['fee']}) and has no annual report; Wyoming requires an annual report from {WYOMING['annual']} and has no state income tax.")),
           (("¿Puedo abrirla sin vivir en EE. UU.?" if es else "Can I form it without living in the US?"),
            ("Sí. Necesitas un agente registrado en Nuevo México y presentar el alta en línea; el EIN se pide al IRS con el SS-4." if es
             else "Yes. You need a New Mexico registered agent and file online; the EIN is requested from the IRS with Form SS-4."))]
    return h, d, body, qas, [N["forms"], N["law"], N["home"], SS4_SRC, IRS_SRC, F5472_SRC]


DELAWARE = {
    "fee": "110 US$", "tax": "400 US$", "late": "200 US$",
    "fees_src": "https://corpfiles.delaware.gov/Fee_Schedule/AugustFee2026.pdf",
    "tax_src": "https://corp.delaware.gov/alt-entitytaxinstructions/",
    "form": "https://corpfiles.delaware.gov/LLC_Forms/LLC%20Formation.pdf",
    "search": "https://icis.corp.delaware.gov/ecorp/entitysearch/namesearch.aspx",
    "home": "https://corp.delaware.gov/",
}


def p_delaware(lang):
    es = lang == "es"
    D = DELAWARE
    h = (f"LLC en Delaware paso a paso ({SEASON_YEAR}): coste y plazos" if es
         else f"Delaware LLC step by step ({SEASON_YEAR}): cost and deadlines")
    d = (f"Alta {D['fee']} y un impuesto anual fijo de {D['tax']} antes del 1 de junio, sin informe anual. Pasos oficiales de la División de Sociedades, también desde fuera de EE. UU." if es
         else f"Filing {D['fee']} and a flat annual tax of {D['tax']} due by June 1, with no annual report. Official Division of Corporations steps, also from outside the US.")
    st = ([("Elige el nombre y compruébalo en el buscador oficial de entidades de Delaware", D["search"]),
           ("Nombra un agente registrado con dirección en Delaware (recibe las cartas oficiales de tu LLC)", D["home"]),
           (f"Presenta el «Certificate of Formation» ({D['fee']} según la tabla oficial de tasas)", D["form"]),
           ("Pide el EIN al IRS (gratis); sin SSN se pide con el formulario SS-4", SS4_SRC),
           (f"Cada año, el impuesto fijo de {D['tax']} antes del 1 de junio por el año anterior; no hay informe anual. Si se paga tarde: {D['late']} de recargo más 1,5 % al mes", D["tax_src"]),
           ("Si el único socio es extranjero: cada año el Formulario 5472 con un 1120 informativo al IRS", F5472_SRC)] if es else
          [("Pick the name and check it in the official Delaware entity search", D["search"]),
           ("Appoint a registered agent with a Delaware address (it receives official mail for your LLC)", D["home"]),
           (f"File the Certificate of Formation ({D['fee']} per the official fee schedule)", D["form"]),
           ("Get your EIN from the IRS (free); without an SSN you apply with Form SS-4", SS4_SRC),
           (f"Every year, the flat {D['tax']} tax by June 1 for the previous year; there is no annual report. Late payment: a {D['late']} penalty plus 1.5% per month", D["tax_src"]),
           ("If the only owner is foreign: Form 5472 with a pro forma 1120 to the IRS every year", F5472_SRC)])
    j = jur("us-de")
    body = _steps_html(st)
    if j.get("tax_" + lang):
        body += f"<p class='m'>{e(j['tax_' + lang])}</p>"
    body += _states_vs(lang)
    qas = [(("¿Cuánto cuesta una LLC en Delaware?" if es else "How much does a Delaware LLC cost?"),
            (f"{D['fee']} al presentar el Certificate of Formation y {D['tax']} cada año antes del 1 de junio. El agente registrado se paga aparte." if es
             else f"{D['fee']} to file the Certificate of Formation and {D['tax']} every year by June 1. The registered agent is a separate cost.")),
           (("¿Delaware o Wyoming si vivo fuera?" if es else "Delaware or Wyoming if I live abroad?"),
            ("Delaware es el estado que más conocen los inversores; si no buscas inversores, Wyoming o Nuevo México cuestan bastante menos cada año." if es
             else "Delaware is the state investors know best; if you are not raising money, Wyoming or New Mexico cost much less every year."))]
    return h, d, body, qas, [D["fees_src"], D["tax_src"], D["form"], D["search"], SS4_SRC, IRS_SRC, F5472_SRC]


def p_wy_vs_nm(lang):
    """Comparativa directa Wyoming vs Nuevo México (búsqueda «Wyoming vs New Mexico LLC» en EE. UU.).
    Solo usa los hechos oficiales ya citados arriba (WYOMING, NEWMEX) y data/corporate_guide.json."""
    es = lang == "es"
    W, N = WYOMING, NEWMEX
    wy, nm = jur("us-wy"), jur("us-nm")
    wfee, wann, nfee = (int(re.sub(r"\D", "", x["fee"] if isinstance(x, dict) else x)) for x in (W, W["annual"], N))
    tot = lambda years, f, a: f + a * (years - 1)
    h = (f"LLC en Wyoming o Nuevo México ({SEASON_YEAR}): qué cuesta cada una" if es
         else f"Wyoming vs. New Mexico LLC ({SEASON_YEAR}): cost comparison")
    d = (f"Nuevo México: alta {N['fee']} y sin informe anual. Wyoming: alta {W['fee']} e informe anual desde {W['annual']}. Coste a 3 años, plazos y cuál elegir, con fuentes oficiales." if es
         else f"New Mexico: {N['fee']} to file, no annual report. Wyoming: {W['fee']} to file plus an annual report from {W['annual']}. 3-year cost, deadlines and which to pick, with official sources.")
    si, no = ("Sí", "No") if es else ("Yes", "No")
    rows = [
        ["Alta (Articles of Organization)" if es else "Filing (Articles of Organization)", W["fee"] + " · " + link(W["fees_src"], "↗"), N["fee"] + " · " + link(N["law"], "↗")],
        ["Informe anual estatal" if es else "State annual report",
         (f"Desde {W['annual']} (o el 0,02 % de los activos en Wyoming), el día 1 del mes de creación" if es
          else f"From {W['annual']} (or 0.02% of Wyoming assets), due the 1st of your formation month") + " · " + link(W["fees_src"], "↗"),
         e(nm.get("annual_fee_" + lang) or "") + " · " + link(N["home"], "↗")],
        ["Impuesto estatal sobre la renta" if es else "State income tax", e(wy.get("pros_" + lang, [""])[0]) if wy.get("pros_" + lang) else "", "—"],
        ["Capital mínimo" if es else "Minimum capital", e(wy.get("min_capital_" + lang, "")), e(nm.get("min_capital_" + lang, ""))],
        ["Gestión en remoto" if es else "Remote management", si if wy.get("remote") == "yes" else no, si if nm.get("remote") == "yes" else no],
        ["Agente registrado en el estado" if es else "Registered agent in the state", si, si],
        ["Socio extranjero (IRS)" if es else "Foreign owner (IRS)", "Formulario 5472 + 1120" if es else "Form 5472 + 1120", "Formulario 5472 + 1120" if es else "Form 5472 + 1120"],
    ]
    body = ("<h2>" + ("Las dos, lado a lado" if es else "Side by side") + "</h2>"
            + table(["" , "Wyoming", "Nuevo México" if es else "New Mexico"], [[f"<strong>{r[0]}</strong>", r[1], r[2]] for r in rows]))
    cost_rows = [[(f"{y} año" if y == 1 else f"{y} años") if es else (f"{y} year" if y == 1 else f"{y} years"),
                  f"{tot(y, wfee, wann)} US$", f"{tot(y, nfee, 0)} US$"] for y in (1, 3, 5)]
    body += ("<h2>" + ("Tasas del estado en 1, 3 y 5 años" if es else "State fees over 1, 3 and 5 years") + "</h2>"
             + table(["Plazo" if es else "Period", "Wyoming", "Nuevo México" if es else "New Mexico"], cost_rows)
             + "<p class='small m'>" + ("Solo tasas del estado y con el informe anual mínimo de Wyoming (el primero vence al año de crearla). No incluye el agente registrado, que se paga aparte en los dos." if es
                else "State fees only, using Wyoming's minimum annual report (the first one is due a year after formation). The registered agent is extra in both states.") + "</p>")
    body += ("<h2>" + ("¿Cuál elegir?" if es else "Which one should you pick?") + "</h2><div class='g'>"
             + "<div class='c'><h3>" + ("Nuevo México si…" if es else "New Mexico if…") + "</h3><p>"
             + ("quieres la LLC más barata de abrir y de mantener: sin informe anual estatal que recordar cada año." if es
                else "you want the cheapest LLC to open and keep: no state annual report to remember every year.") + "</p><p><a href=\""
             + ("abrir-llc-nuevo-mexico-paso-a-paso" if es else "new-mexico-llc-step-by-step") + ".html\">" + ("Pasos para Nuevo México" if es else "New Mexico steps") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Wyoming si…" if es else "Wyoming if…") + "</h3><p>"
             + ("prefieres un estado sin impuesto estatal sobre la renta y no te importa el informe anual desde " + W["annual"] + "." if es
                else "you prefer a state with no state income tax and don't mind the annual report from " + W["annual"] + ".") + "</p><p><a href=\""
             + ("abrir-llc-wyoming-paso-a-paso" if es else "wyoming-llc-step-by-step") + ".html\">" + ("Pasos para Wyoming" if es else "Wyoming steps") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Vives en Florida o vendes allí" if es else "You live or sell in Florida") + "</h3><p>"
             + ("Si la LLC va a operar en tu estado, mira también la guía de Florida: puede que tengas que registrarla allí igualmente." if es
                else "If the LLC will operate in your own state, also read the Florida guide: you may have to register there anyway.") + "</p><p><a href=\""
             + ("abrir-llc-florida-miami" if es else "florida-llc-miami") + ".html\">" + ("LLC en Florida" if es else "Florida LLC") + " →</a></p></div></div>")
    qas = [(("¿Qué es más barato, Wyoming o Nuevo México?" if es else "Which is cheaper, Wyoming or New Mexico?"),
            (f"Nuevo México: {N['fee']} de alta y sin informe anual estatal. Wyoming: {W['fee']} de alta y un informe anual desde {W['annual']}. En 3 años, solo en tasas del estado: {tot(3, nfee, 0)} US$ frente a {tot(3, wfee, wann)} US$ como mínimo." if es
             else f"New Mexico: {N['fee']} to file and no state annual report. Wyoming: {W['fee']} to file and an annual report from {W['annual']}. Over 3 years, state fees only: {tot(3, nfee, 0)} US$ vs. at least {tot(3, wfee, wann)} US$.")),
           (("¿Puedo abrir cualquiera de las dos sin vivir en EE. UU.?" if es else "Can I form either one without living in the US?"),
            ("Sí. Las dos se gestionan en remoto con un agente registrado en el estado; el EIN se pide al IRS con el formulario SS-4." if es
             else "Yes. Both can be managed remotely with a registered agent in the state; the EIN is requested from the IRS with Form SS-4.")),
           (("¿Cambian las obligaciones con el IRS según el estado?" if es else "Do IRS filings change by state?"),
            ("No. Si el único socio es extranjero, en los dos casos se presenta cada año el Formulario 5472 con un 1120 informativo." if es
             else "No. If the only owner is foreign, both file Form 5472 with a pro forma 1120 every year."))]
    return h, d, body, qas, [W["fees_src"], W["faq"], N["law"], N["home"], N["forms"], F5472_SRC, SS4_SRC]


def p_de_vs_wy(lang):
    """Comparativa Delaware vs Wyoming (búsqueda «Delaware vs Wyoming LLC»). Solo hechos oficiales ya citados (DELAWARE, WYOMING)."""
    es = lang == "es"
    D, W = DELAWARE, WYOMING
    num = lambda x: int(re.sub(r"\D", "", x))
    dfee, dtax, wfee, wann = num(D["fee"]), num(D["tax"]), num(W["fee"]), num(W["annual"])
    # Delaware cobra el impuesto por cada año en que la LLC existe (aunque sea un día); Wyoming, el primer informe al año de crearla.
    dtot = lambda y: dfee + dtax * y
    wtot = lambda y: wfee + wann * (y - 1)
    h = (f"LLC en Delaware o Wyoming ({SEASON_YEAR}): qué cuesta cada una" if es
         else f"Delaware vs. Wyoming LLC ({SEASON_YEAR}): cost comparison")
    d = (f"Delaware: alta {D['fee']} e impuesto fijo de {D['tax']} al año. Wyoming: alta {W['fee']} e informe anual desde {W['annual']}. Coste a 1, 3 y 5 años y cuál elegir, con fuentes oficiales." if es
         else f"Delaware: {D['fee']} to file and a flat {D['tax']} tax every year. Wyoming: {W['fee']} to file and an annual report from {W['annual']}. 1, 3 and 5-year cost and which to pick, with official sources.")
    rows = [
        ["Alta" if es else "Filing", D["fee"] + " · " + link(D["fees_src"], "↗"), W["fee"] + " · " + link(W["fees_src"], "↗")],
        ["Cada año" if es else "Every year",
         (f"Impuesto fijo de {D['tax']} antes del 1 de junio, sin informe anual" if es else f"Flat {D['tax']} tax by June 1, no annual report") + " · " + link(D["tax_src"], "↗"),
         (f"Informe anual desde {W['annual']} (o el 0,02 % de los activos en Wyoming), el día 1 del mes de creación" if es
          else f"Annual report from {W['annual']} (or 0.02% of Wyoming assets), due the 1st of your formation month") + " · " + link(W["fees_src"], "↗")],
        ["Si pagas tarde" if es else "If you pay late", (f"{D['late']} de recargo + 1,5 % al mes" if es else f"{D['late']} penalty + 1.5% a month") + " · " + link(D["tax_src"], "↗"), "—"],
        ["Agente registrado en el estado" if es else "Registered agent in the state", "Sí" if es else "Yes", "Sí" if es else "Yes"],
        ["Socio extranjero (IRS)" if es else "Foreign owner (IRS)", "Formulario 5472 + 1120" if es else "Form 5472 + 1120", "Formulario 5472 + 1120" if es else "Form 5472 + 1120"],
    ]
    body = ("<h2>" + ("Las dos, lado a lado" if es else "Side by side") + "</h2>"
            + table(["", "Delaware", "Wyoming"], [[f"<strong>{r[0]}</strong>", r[1], r[2]] for r in rows]))
    cost_rows = [[(f"{y} año" if y == 1 else f"{y} años") if es else (f"{y} year" if y == 1 else f"{y} years"), f"{dtot(y)} US$", f"{wtot(y)} US$"] for y in (1, 3, 5)]
    body += ("<h2>" + ("Tasas del estado en 1, 3 y 5 años" if es else "State fees over 1, 3 and 5 years") + "</h2>"
             + table(["Plazo" if es else "Period", "Delaware", "Wyoming"], cost_rows)
             + "<p class='small m'>" + ("Solo tasas del estado. Delaware cobra el impuesto por cada año en que la LLC existe, aunque sea un día; Wyoming, con su informe anual mínimo y el primero al año de crearla. El agente registrado se paga aparte en los dos." if es
                else "State fees only. Delaware charges the tax for every year the LLC exists, even one day; Wyoming uses its minimum annual report, the first due a year after formation. The registered agent is extra in both.") + "</p>")
    body += ("<h2>" + ("¿Cuál elegir?" if es else "Which one should you pick?") + "</h2><div class='g'>"
             + "<div class='c'><h3>" + ("Delaware si…" if es else "Delaware if…") + "</h3><p>"
             + ("vas a buscar inversores o fondos: es el estado que más conocen." if es else "you plan to raise money from investors or funds: it is the state they know best.")
             + "</p><p><a href=\"" + ("abrir-llc-delaware-paso-a-paso" if es else "delaware-llc-step-by-step") + ".html\">" + ("Pasos para Delaware" if es else "Delaware steps") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Wyoming si…" if es else "Wyoming if…") + "</h3><p>"
             + ("vendes online sin inversores y quieres pagar mucho menos cada año." if es else "you sell online without investors and want to pay much less every year.")
             + "</p><p><a href=\"" + ("abrir-llc-wyoming-paso-a-paso" if es else "wyoming-llc-step-by-step") + ".html\">" + ("Pasos para Wyoming" if es else "Wyoming steps") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Lo más barato" if es else "Cheapest option") + "</h3><p>"
             + ("Nuevo México no tiene informe anual estatal." if es else "New Mexico has no state annual report.")
             + "</p><p><a href=\"" + ("llc-wyoming-o-nuevo-mexico" if es else "wyoming-vs-new-mexico-llc") + ".html\">" + ("Wyoming o Nuevo México" if es else "Wyoming vs. New Mexico") + " →</a></p></div></div>")
    qas = [(("¿Qué es más barato, Delaware o Wyoming?" if es else "Which is cheaper, Delaware or Wyoming?"),
            (f"Wyoming. En 3 años, solo en tasas del estado: {wtot(3)} US$ frente a {dtot(3)} US$ en Delaware." if es
             else f"Wyoming. Over 3 years, state fees only: {wtot(3)} US$ vs. {dtot(3)} US$ in Delaware.")),
           (("¿Por qué tantas empresas eligen Delaware?" if es else "Why do so many companies choose Delaware?"),
            ("Porque es el estado que más conocen los inversores; si no vas a buscar inversión, suele salir más caro sin darte ventaja." if es
             else "Because investors know it best; if you are not raising money, it usually costs more without giving you an advantage.")),
           (("¿Puedo abrir cualquiera de las dos sin vivir en EE. UU.?" if es else "Can I form either one without living in the US?"),
            ("Sí: con un agente registrado en el estado y el EIN del IRS (formulario SS-4)." if es else "Yes: with a registered agent in the state and an EIN from the IRS (Form SS-4)."))]
    return h, d, body, qas, [D["fees_src"], D["tax_src"], W["fees_src"], W["faq"], F5472_SRC, SS4_SRC]


def p_fl_vs_wy(lang):
    """Comparativa Florida vs Wyoming para quien vive o trabaja en Miami. Solo hechos oficiales ya citados (FLORIDA, WYOMING)."""
    es = lang == "es"
    F, W = FLORIDA, WYOMING
    num = lambda x: float(re.sub(r"[^0-9.]", "", x))
    ffee, fann, wfee, wann = num(F["fee"]), num(F["annual"]), num(W["fee"]), num(W["annual"])
    fl = lambda y: ffee + fann * (y - 1)          # informe anual de Florida desde el 2.º año (1 de enero a 1 de mayo)
    wy = lambda y: wfee + wann * (y - 1)          # informe anual de Wyoming al año de crearla
    both = lambda y: wy(y) + fl(y)                # LLC de Wyoming que además se registra como «foreign LLC» en Florida
    def money(v):
        t = f"{v:,.0f}" if float(v).is_integer() else f"{v:,.2f}"
        if es:
            t = t.replace(",", "§").replace(".", ",").replace("§", ".")
        return t + " US$"
    h = (f"LLC en Florida o Wyoming ({SEASON_YEAR}): cuál conviene en Miami" if es
         else f"Florida vs. Wyoming LLC ({SEASON_YEAR}): the best pick for Miami")
    d = (f"Florida: alta {F['fee']} e informe anual {F['annual']}. Wyoming: alta {W['fee']} e informe desde {W['annual']}, pero si trabajas en Florida también tendrás que registrarla allí. Costes a 1, 3 y 5 años con fuentes oficiales." if es
         else f"Florida: {F['fee']} to file and a {F['annual']} annual report. Wyoming: {W['fee']} to file and a report from {W['annual']}, but if you do business in Florida you also have to register it there. 1, 3 and 5-year costs with official sources.")
    rows = [
        ["Alta" if es else "Filing", F["fee"] + " · " + link(F["src"], "↗"), W["fee"] + " · " + link(W["fees_src"], "↗")],
        ["Informe anual" if es else "Annual report",
         (f"{F['annual']} del 1 de enero al 1 de mayo; después, {F['late']}" if es else f"{F['annual']} from January 1 to May 1; after that, {F['late']}") + " · " + link(F["src"], "↗"),
         (f"Desde {W['annual']}, el día 1 del mes de creación" if es else f"From {W['annual']}, due the 1st of your formation month") + " · " + link(W["fees_src"], "↗")],
        ["Si vives o trabajas en Florida" if es else "If you live or do business in Florida",
         "Ya está registrada donde trabajas" if es else "Already registered where you operate",
         (f"Además hay que registrarla en Florida como «foreign LLC» ({F['fee']}) y presentar allí su informe anual" if es
          else f"You must also register it in Florida as a foreign LLC ({F['fee']}) and file its Florida annual report") + " · " + link(F["src"], "↗")],
        ["Socio extranjero (IRS)" if es else "Foreign owner (IRS)", "Formulario 5472 + 1120" if es else "Form 5472 + 1120", "Formulario 5472 + 1120" if es else "Form 5472 + 1120"],
    ]
    body = ("<h2>" + ("Las dos, lado a lado" if es else "Side by side") + "</h2>"
            + table(["", "Florida", "Wyoming"], [[f"<strong>{r[0]}</strong>", r[1], r[2]] for r in rows]))
    hdr = ["Plazo" if es else "Period", "Florida", "Wyoming" + (" (vendes fuera de Florida)" if es else " (business outside Florida)"),
           "Wyoming + Florida" + (" (trabajas en Miami)" if es else " (you work in Miami)")]
    cost_rows = [[(f"{y} año" if y == 1 else f"{y} años") if es else (f"{y} year" if y == 1 else f"{y} years"), money(fl(y)), money(wy(y)), money(both(y))] for y in (1, 3, 5)]
    body += ("<h2>" + ("Tasas del estado en 1, 3 y 5 años" if es else "State fees over 1, 3 and 5 years") + "</h2>" + table(hdr, cost_rows)
             + "<p class='small m'>" + ("Solo tasas del estado, con el primer informe anual al año siguiente de crearla. El agente registrado se paga aparte (en el caso de las dos, uno en cada estado)." if es
                else "State fees only, with the first annual report the year after formation. The registered agent is extra (one in each state if you have both).") + "</p>")
    body += ("<h2>" + ("¿Cuál elegir?" if es else "Which one should you pick?") + "</h2><div class='g'>"
             + "<div class='c'><h3>" + ("Florida si…" if es else "Florida if…") + "</h3><p>"
             + ("vas a vivir, tener oficina o clientes en persona en Miami: pagas un solo estado." if es else "you will live, have an office or meet clients in Miami: you pay one state only.")
             + "</p><p><a href=\"" + ("abrir-llc-florida-miami" if es else "florida-llc-miami") + ".html\">" + ("LLC en Florida paso a paso" if es else "Florida LLC steps") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Wyoming si…" if es else "Wyoming if…") + "</h3><p>"
             + ("vives fuera de EE. UU. y vendes online, sin oficina en Florida." if es else "you live outside the US and sell online, with no Florida office.")
             + "</p><p><a href=\"" + ("abrir-llc-wyoming-paso-a-paso" if es else "wyoming-llc-step-by-step") + ".html\">" + ("LLC en Wyoming paso a paso" if es else "Wyoming LLC steps") + " →</a></p></div></div>")
    qas = [(("Si vivo en Miami, ¿me conviene una LLC de Wyoming?" if es else "If I live in Miami, should I form a Wyoming LLC?"),
            (f"Normalmente no: al trabajar en Florida tendrías que registrarla también allí, y en 3 años pagarías unos {money(both(3))} en tasas frente a {money(fl(3))} con una LLC de Florida." if es
             else f"Usually not: doing business in Florida means registering it there too, so over 3 years you would pay about {money(both(3))} in state fees vs. {money(fl(3))} with a Florida LLC.")),
           (("¿Cuándo se presenta el informe anual de Florida?" if es else "When is the Florida annual report due?"),
            (f"Entre el 1 de enero y el 1 de mayo; cuesta {F['annual']} y {F['late']} si se presenta tarde." if es else f"Between January 1 and May 1; it costs {F['annual']}, or {F['late']} if late."))]
    return h, d, body, qas, [F["src"], W["fees_src"], W["faq"], F5472_SRC, SS4_SRC]


TEXAS = {
    "fee": "300 US$", "threshold": "2.650.000 US$", "threshold_en": "$2,650,000",
    "instr": "https://www.sos.state.tx.us/corp/instructions/205.shtml",
    "form": "https://www.sos.state.tx.us/corp/forms/205_boc.pdf",
    "fees": "https://www.sos.state.tx.us/corp/forms/806_boc.pdf",
    "sosdirect": "https://direct.sos.state.tx.us/",
    "franchise": "https://comptroller.texas.gov/taxes/franchise/filing-requirements.php",
    "franchise26": "https://comptroller.texas.gov/taxes/franchise/forms/2026-franchise.php",
}


def p_texas(lang):
    es = lang == "es"
    X = TEXAS
    th = X["threshold"] if es else X["threshold_en"]
    h = (f"LLC en Texas paso a paso ({SEASON_YEAR}): coste y plazos" if es
         else f"Texas LLC step by step ({SEASON_YEAR}): cost and deadlines")
    d = (f"Alta {X['fee']} con el formulario 205. Sin informe anual del Secretario de Estado: cada 15 de mayo, el informe de información al Contralor (y franchise tax solo si facturas más de {th}). Pasos oficiales." if es
         else f"Filing {X['fee']} with Form 205. No Secretary of State annual report: every May 15, an information report to the Comptroller (franchise tax only above {th} in revenue). Official steps.")
    st = ([("Elige el nombre y comprueba que está libre (búsqueda en SOSDirect)", X["sosdirect"]),
           ("Nombra un agente registrado con oficina en Texas: si no lo mantienes, la LLC puede darse de baja de oficio", X["instr"]),
           (f"Presenta el «Certificate of Formation» (formulario 205) en SOSDirect o por correo: {X['fee']}", X["form"]),
           ("Pide el EIN al IRS (gratis); sin SSN se pide con el formulario SS-4", SS4_SRC),
           (f"Cada 15 de mayo (desde el año siguiente): informe de información al Contralor (Public Information Report u Ownership Information Report). Si facturas hasta {th} no pagas franchise tax ni presentas el informe «No Tax Due»", X["franchise"]),
           ("Si el único socio es extranjero: cada año el Formulario 5472 con un 1120 informativo al IRS", F5472_SRC)] if es else
          [("Pick the name and check it is available (SOSDirect search)", X["sosdirect"]),
           ("Appoint a registered agent with a Texas office: failing to keep one can end the LLC involuntarily", X["instr"]),
           (f"File the Certificate of Formation (Form 205) on SOSDirect or by mail: {X['fee']}", X["form"]),
           ("Get your EIN from the IRS (free); without an SSN you apply with Form SS-4", SS4_SRC),
           (f"Every May 15 (from the following year): an information report to the Comptroller (Public Information Report or Ownership Information Report). Up to {th} in revenue you owe no franchise tax and file no No Tax Due Report", X["franchise"]),
           ("If the only owner is foreign: Form 5472 with a pro forma 1120 to the IRS every year", F5472_SRC)])
    body = _steps_html(st) + _states_vs(lang)
    qas = [(("¿Cuánto cuesta abrir una LLC en Texas?" if es else "How much does a Texas LLC cost?"),
            (f"{X['fee']} al presentar el Certificate of Formation (formulario 205). El agente registrado se paga aparte." if es
             else f"{X['fee']} to file the Certificate of Formation (Form 205). The registered agent is a separate cost.")),
           (("¿Una LLC de Texas paga impuesto cada año?" if es else "Does a Texas LLC pay tax every year?"),
            (f"Solo si sus ingresos superan {th} (umbral de 2026 y 2027). Por debajo no paga franchise tax, pero presenta cada 15 de mayo el informe de información." if es
             else f"Only if revenue is above {th} (2026 and 2027 threshold). Below it there is no franchise tax, but the information report is still due every May 15.")),
           (("¿Puedo abrirla sin vivir en EE. UU.?" if es else "Can I form it without living in the US?"),
            ("Sí: con un agente registrado en Texas y presentando el alta en SOSDirect; el EIN se pide al IRS con el SS-4." if es
             else "Yes: with a Texas registered agent and filing on SOSDirect; the EIN is requested from the IRS with Form SS-4."))]
    return h, d, body, qas, [X["instr"], X["form"], X["fees"], X["franchise"], X["franchise26"], SS4_SRC, IRS_SRC, F5472_SRC]


def p_tx_vs_fl(lang):
    """Comparativa Texas vs Florida (búsqueda «Texas vs Florida LLC»). Solo hechos oficiales ya citados (TEXAS, FLORIDA)."""
    es = lang == "es"
    X, F = TEXAS, FLORIDA
    num = lambda x: float(re.sub(r"[^0-9.]", "", x))
    tfee, ffee, fann = num(X["fee"]), num(F["fee"]), num(F["annual"])
    th = X["threshold"] if es else X["threshold_en"]
    tx = lambda y: tfee                            # sin pago anual al estado por debajo del umbral (solo el informe de información)
    fl = lambda y: ffee + fann * (y - 1)
    txfl = lambda y: tx(y) + fl(y)                 # LLC de Texas que además se registra como «foreign LLC» en Florida

    def money(v):
        t = f"{v:,.0f}" if float(v).is_integer() else f"{v:,.2f}"
        if es:
            t = t.replace(",", "§").replace(".", ",").replace("§", ".")
        return t + " US$"
    h = (f"LLC en Texas o Florida ({SEASON_YEAR}): qué cuesta cada una" if es
         else f"Texas vs. Florida LLC ({SEASON_YEAR}): cost comparison")
    d = (f"Texas: alta {X['fee']} y, por debajo de {th} de ingresos, sin pago anual al estado (solo el informe de información del 15 de mayo). Florida: alta {F['fee']} e informe anual {F['annual']}. Costes a 1, 3 y 5 años con fuentes oficiales." if es
         else f"Texas: {X['fee']} to file and, below {th} in revenue, no yearly state payment (only the May 15 information report). Florida: {F['fee']} to file and a {F['annual']} annual report. 1, 3 and 5-year costs with official sources.")
    rows = [
        ["Alta" if es else "Filing", X["fee"] + " · " + link(X["instr"], "↗"), F["fee"] + " · " + link(F["src"], "↗")],
        ["Cada año" if es else "Every year",
         (f"Informe de información al Contralor cada 15 de mayo; franchise tax solo por encima de {th}" if es
          else f"Information report to the Comptroller every May 15; franchise tax only above {th}") + " · " + link(X["franchise"], "↗"),
         (f"Informe anual {F['annual']} del 1 de enero al 1 de mayo; después, {F['late']}" if es
          else f"Annual report {F['annual']} from January 1 to May 1; after that, {F['late']}") + " · " + link(F["src"], "↗")],
        ["Si vives o trabajas en Florida" if es else "If you live or do business in Florida",
         (f"Además hay que registrarla en Florida como «foreign LLC» ({F['fee']}) con su informe anual" if es
          else f"You must also register it in Florida as a foreign LLC ({F['fee']}) with its annual report") + " · " + link(F["src"], "↗"),
         "Ya está registrada donde trabajas" if es else "Already registered where you operate"],
        ["Socio extranjero (IRS)" if es else "Foreign owner (IRS)", "Formulario 5472 + 1120" if es else "Form 5472 + 1120", "Formulario 5472 + 1120" if es else "Form 5472 + 1120"],
    ]
    body = ("<h2>" + ("Las dos, lado a lado" if es else "Side by side") + "</h2>"
            + table(["", "Texas", "Florida"], [[f"<strong>{r[0]}</strong>", r[1], r[2]] for r in rows]))
    hdr = ["Plazo" if es else "Period", "Texas", "Florida", "Texas + Florida" + (" (trabajas en Miami)" if es else " (you work in Miami)")]
    cost_rows = [[(f"{y} año" if y == 1 else f"{y} años") if es else (f"{y} year" if y == 1 else f"{y} years"), money(tx(y)), money(fl(y)), money(txfl(y))] for y in (1, 3, 5)]
    body += ("<h2>" + ("Tasas del estado en 1, 3 y 5 años" if es else "State fees over 1, 3 and 5 years") + "</h2>" + table(hdr, cost_rows)
             + "<p class='small m'>" + (f"Solo tasas del estado y con ingresos por debajo de {th} en Texas; el primer informe anual de Florida, al año siguiente de crearla. El agente registrado se paga aparte." if es
                else f"State fees only, with revenue below {th} in Texas; Florida's first annual report is due the year after formation. The registered agent is extra.") + "</p>")
    body += ("<h2>" + ("¿Cuál elegir?" if es else "Which one should you pick?") + "</h2><div class='g'>"
             + "<div class='c'><h3>" + ("Texas si…" if es else "Texas if…") + "</h3><p>"
             + ("vas a operar en Texas o quieres pagar el alta una vez y nada más al estado mientras facturas por debajo del umbral." if es
                else "you will operate in Texas or want to pay once to file and nothing more to the state while you stay below the threshold.")
             + "</p><p><a href=\"" + ("abrir-llc-texas-paso-a-paso" if es else "texas-llc-step-by-step") + ".html\">" + ("LLC en Texas paso a paso" if es else "Texas LLC steps") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Florida si…" if es else "Florida if…") + "</h3><p>"
             + ("vas a vivir, tener oficina o clientes en persona en Miami: pagas un solo estado." if es else "you will live, have an office or meet clients in Miami: you pay one state only.")
             + "</p><p><a href=\"" + ("abrir-llc-florida-miami" if es else "florida-llc-miami") + ".html\">" + ("LLC en Florida paso a paso" if es else "Florida LLC steps") + " →</a></p></div></div>")
    qas = [(("¿Qué es más barato, Texas o Florida?" if es else "Which is cheaper, Texas or Florida?"),
            (f"A 1 año, Florida ({money(fl(1))} frente a {money(tx(1))}); a partir del 3.er año, Texas ({money(tx(3))} frente a {money(fl(3))}), siempre que factures por debajo de {th}." if es
             else f"For 1 year, Florida ({money(fl(1))} vs. {money(tx(1))}); from year 3, Texas ({money(tx(3))} vs. {money(fl(3))}), as long as revenue stays below {th}.")),
           (("Si vivo en Miami, ¿abro la LLC en Texas?" if es else "If I live in Miami, should I form in Texas?"),
            (f"Normalmente no: trabajando en Florida tendrías que registrarla también allí ({money(txfl(3))} en 3 años frente a {money(fl(3))} con una LLC de Florida)." if es
             else f"Usually not: doing business in Florida means registering it there too ({money(txfl(3))} over 3 years vs. {money(fl(3))} with a Florida LLC)."))]
    return h, d, body, qas, [X["instr"], X["franchise"], X["franchise26"], F["src"], F5472_SRC, SS4_SRC]

I5472_SRC = "https://www.irs.gov/instructions/i5472"
F7004_SRC = "https://www.irs.gov/forms-pubs/about-form-7004"


def p_form5472(lang):
    """Formulario 5472 de la LLC de un solo socio extranjero. Solo lo que dicen las instrucciones oficiales del IRS (rev. 12/2026)."""
    es = lang == "es"
    h = (f"Formulario 5472 para LLC de extranjero ({SEASON_YEAR}): guía" if es
         else f"Form 5472 for a foreign-owned LLC ({SEASON_YEAR}): guide")
    d = ("Si eres extranjero y único socio de una LLC de EE. UU., cada año presentas el Formulario 5472 con un 1120 informativo. Multa de 25.000 US$ si no se presenta a tiempo. Plazos, fax y dirección oficiales del IRS." if es
         else "If you are a foreign single owner of a US LLC, you file Form 5472 with a pro forma 1120 every year. $25,000 penalty for not filing on time. Official IRS deadlines, fax and address.")
    st = ([("Comprueba si te toca: LLC de un solo socio extranjero (para el IRS, «Foreign-owned U.S. DE»)", I5472_SRC),
           ("Rellena el Formulario 5472 con los movimientos entre la LLC y su dueño (por ejemplo, el dinero que aportas o retiras)", F5472_SRC),
           ("Adjúntalo a un Formulario 1120 informativo: solo nombre, dirección y las casillas B y E de la página 1, y escribe «Foreign-owned U.S. DE» arriba", I5472_SRC),
           ("Plazo: el mismo que el del Formulario 1120, con prórrogas incluidas. Si usas el año natural, el 15 de abril del año siguiente", I5472_SRC),
           ("¿Necesitas más tiempo? Presenta el Formulario 7004 antes del plazo, con «Foreign-owned U.S. DE» arriba y por fax o correo a la dirección especial de abajo", F7004_SRC),
           ("Envíalo por fax (300 DPI o más) al 855-887-7737 o por correo a: Internal Revenue Service, 1973 Rulon White Blvd, M/S 6112, Attn: PIN Unit, Ogden, UT 84201. No se puede presentar por internet", I5472_SRC),
           ("Guarda los libros y justificantes de la LLC de forma permanente, sobre todo los movimientos con su dueño", I5472_SRC)] if es else
          [("Check if it applies: a single-member LLC with a foreign owner (to the IRS, a \"Foreign-owned U.S. DE\")", I5472_SRC),
           ("Fill in Form 5472 with the transactions between the LLC and its owner (for example, money you put in or take out)", F5472_SRC),
           ("Attach it to a pro forma Form 1120: only name, address and items B and E on page 1, and write \"Foreign-owned U.S. DE\" across the top", I5472_SRC),
           ("Deadline: the Form 1120 due date, including extensions. On a calendar year, April 15 of the following year", I5472_SRC),
           ("Need more time? File Form 7004 by the due date, with \"Foreign-owned U.S. DE\" across the top, by fax or mail to the special address below", F7004_SRC),
           ("Send it by fax (300 DPI or higher) to 855-887-7737 or by mail to: Internal Revenue Service, 1973 Rulon White Blvd, M/S 6112, Attn: PIN Unit, Ogden, UT 84201. It cannot be filed electronically", I5472_SRC),
           ("Keep the LLC's books and records permanently, especially transactions with its owner", I5472_SRC)])
    body = _steps_html(st)
    body += ("<h2>" + ("Lo que cuesta no presentarlo" if es else "What not filing costs") + "</h2>"
             + table(["" , "IRS"], [
                 ["<strong>" + ("No presentarlo a tiempo" if es else "Not filing on time") + "</strong>", ("25.000 US$" if es else "$25,000") + " · " + link(I5472_SRC, "↗")],
                 ["<strong>" + ("Si sigue sin presentarse 90 días después del aviso del IRS" if es else "Still not filed 90 days after IRS notice") + "</strong>",
                  ("25.000 US$ más, y otra multa por cada 30 días" if es else "Another $25,000, plus more for each 30-day period") + " · " + link(I5472_SRC, "↗")]])
             + "<p class='small m'>" + ("Fuente: instrucciones oficiales del Formulario 5472 del IRS (revisión 12/2026)." if es
                else "Source: official IRS Form 5472 instructions (revision 12/2026).") + "</p>")
    body += ("<h2>" + ("Sigue con tu LLC" if es else "Keep going with your LLC") + "</h2><div class='g'>"
             + "<div class='c'><h3>" + ("¿Aún no la tienes?" if es else "Not formed yet?") + "</h3><p><a href=\"" + ("mejor-estado-para-abrir-llc" if es else "best-state-to-form-llc") + ".html\">" + ("Qué estado te conviene" if es else "Which state suits you") + " →</a></p></div>"
             + "<div class='c'><h3>" + ("Todo el proceso" if es else "The whole process") + "</h3><p><a href=\"" + ("llc-estados-unidos-extranjero" if es else "us-llc-non-resident") + ".html\">" + ("LLC en EE. UU. siendo extranjero" if es else "US LLC as a non-resident") + " →</a></p></div></div>")
    qas = [(("¿Tengo que presentar el Formulario 5472 si la LLC no ha tenido ventas?" if es else "Do I file Form 5472 if the LLC had no sales?"),
            ("Depende de los movimientos, no de las ventas: se presenta si en el año hubo movimientos entre la LLC y su dueño, como aportar o retirar dinero o los pagos por crearla. Si no hubo ninguno, en general no se presenta. Si dudas, consúltalo con un asesor fiscal." if es
             else "It depends on transactions, not sales: you file if during the year there were transactions between the LLC and its owner, such as contributions, distributions or amounts paid to form it. With none at all, generally you do not file. If in doubt, ask a tax adviser.")),
           (("¿Cuál es la multa por no presentarlo?" if es else "What is the penalty for not filing?"),
            ("25.000 US$, y otros 25.000 US$ si sigue sin presentarse 90 días después del aviso del IRS." if es
             else "$25,000, and another $25,000 if it is still not filed 90 days after the IRS notice.")),
           (("¿Se puede presentar por internet?" if es else "Can it be filed online?"),
            ("No: por fax al 855-887-7737 o por correo a la oficina del IRS en Ogden (Utah)." if es
             else "No: by fax to 855-887-7737 or by mail to the IRS office in Ogden, Utah."))]
    return h, d, body, qas, [I5472_SRC, F5472_SRC, F7004_SRC, SS4_SRC]


PAGES = [
    ("us-llc-non-resident", "llc-estados-unidos-extranjero", p_llc),
    ("best-state-to-form-llc", "mejor-estado-para-abrir-llc", p_state),
    ("florida-llc-miami", "abrir-llc-florida-miami", p_florida),
    ("what-to-sell-online", "que-vender-online", p_sell),
    ("best-countries-to-start-a-business", "mejores-paises-para-emprender", p_countries),
    ("luxury-vs-regular-products", "productos-lujo-vs-normales", p_luxury),
    ("sell-on-amazon-us-from-abroad", "vender-en-amazon-usa-desde-fuera", p_amazon),
    ("start-a-b2b-business-from-spain", "abrir-negocio-b2b-desde-espana", p_b2b_spain),
    ("wyoming-llc-step-by-step", "abrir-llc-wyoming-paso-a-paso", p_wyoming),
    ("new-mexico-llc-step-by-step", "abrir-llc-nuevo-mexico-paso-a-paso", p_newmexico),
    ("wyoming-vs-new-mexico-llc", "llc-wyoming-o-nuevo-mexico", p_wy_vs_nm),
    ("delaware-llc-step-by-step", "abrir-llc-delaware-paso-a-paso", p_delaware),
    ("delaware-vs-wyoming-llc", "llc-delaware-o-wyoming", p_de_vs_wy),
    ("florida-vs-wyoming-llc", "llc-florida-o-wyoming", p_fl_vs_wy),
    ("texas-llc-step-by-step", "abrir-llc-texas-paso-a-paso", p_texas),
    ("texas-vs-florida-llc", "llc-texas-o-florida", p_tx_vs_fl),
    ("form-5472-foreign-owned-llc", "formulario-5472-llc-extranjero", p_form5472),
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
