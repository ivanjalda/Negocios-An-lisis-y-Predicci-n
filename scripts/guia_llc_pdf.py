#!/usr/bin/env python3
"""
GUÍA DE PAGO EN PDF — «How to Open a US LLC as a Non-Resident» / «Cómo abrir una LLC en EE. UU. siendo extranjero».

Monta la guía (inglés y español) con logo, portada e índice a partir de las guías ya publicadas en
nichopro.com (mismos datos oficiales y fuentes que landing_engine.py: Sunbiz, IRS, estados).
El PDF NO se sube a la web pública (es el producto de pago): se guarda en ./salida-guias/ y el flujo
«Guía LLC en PDF» lo deja como archivo descargable de la ejecución para subirlo a Gumroad/Payhip
cuando el dueño apruebe precio y altas.
"""
import html
import os
import re
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import landing_engine as L  # noqa: E402

from reportlab.lib import colors  # noqa: E402
from reportlab.lib.enums import TA_CENTER  # noqa: E402
from reportlab.lib.pagesizes import LETTER  # noqa: E402
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet  # noqa: E402
from reportlab.lib.units import inch  # noqa: E402
from reportlab.platypus import (Image, ListFlowable, ListItem, PageBreak, Paragraph,  # noqa: E402
                                SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = L.ROOT
OUT = os.path.join(ROOT, "salida-guias")
YEAR = str(datetime.now(timezone.utc).year + (1 if datetime.now(timezone.utc).month == 12 else 0))
INK, ACCENT, MUTED = colors.HexColor("#0b0f14"), colors.HexColor("#14a37f"), colors.HexColor("#5b6b7a")

TXT = {
    "en": {"title": f"How to Open a US LLC as a Non-Resident ({YEAR})", "sub": "Best state, New Mexico and Wyoming step by step, Florida (Miami), EIN without an SSN and selling on Amazon — with official sources",
           "toc": "Contents", "src": "Official sources", "disc": "General information, not legal or tax advice. Check each official source before filing; fees change.",
           "by": "By NichoPro · nichopro.com · Community16 LLC, Albuquerque, New Mexico, USA", "upd": "Data checked on"},
    "es": {"title": f"Cómo abrir una LLC en EE. UU. siendo extranjero ({YEAR})", "sub": "Mejor estado, Nuevo México y Wyoming paso a paso, Florida (Miami), EIN sin SSN y vender en Amazon — con fuentes oficiales",
           "toc": "Índice", "src": "Fuentes oficiales", "disc": "Información general, no es asesoría legal ni fiscal. Comprueba cada fuente oficial antes de presentar nada; las tasas cambian.",
           "by": "Por NichoPro · nichopro.com · Community16 LLC, Albuquerque, Nuevo México, EE. UU.", "upd": "Datos comprobados el"},
}
CAPS = [L.p_llc, L.p_state, L.p_wy_vs_nm, L.p_newmexico, L.p_wyoming, L.p_delaware, L.p_texas, L.p_florida, L.p_form5472, L.p_amazon]


def styles():
    ss = getSampleStyleSheet()
    return {
        "h0": ParagraphStyle("h0", parent=ss["Title"], fontSize=26, leading=31, textColor=INK, alignment=TA_CENTER),
        "sub": ParagraphStyle("sub", parent=ss["Normal"], fontSize=13, leading=18, textColor=MUTED, alignment=TA_CENTER),
        "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontSize=19, leading=23, textColor=INK, spaceBefore=6, spaceAfter=8),
        "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontSize=14, leading=18, textColor=ACCENT, spaceBefore=10, spaceAfter=4),
        "p": ParagraphStyle("p", parent=ss["Normal"], fontSize=11, leading=15.5, textColor=INK),
        "small": ParagraphStyle("small", parent=ss["Normal"], fontSize=9, leading=12, textColor=MUTED),
        "cell": ParagraphStyle("cell", parent=ss["Normal"], fontSize=9.5, leading=12.5, textColor=INK),
    }


SRC_WORD = {"en": "source", "es": "fuente"}


def clean(fr, lang="en"):
    """HTML sencillo de las guías → marcado que entiende reportlab."""
    # botones «… →» que llevan a otra página de la web: en el PDF ya está ese capítulo
    fr = re.sub(r'<p><a href="(?!http)[^"]*">[^<]*→</a></p>', "", fr)
    fr = re.sub(r"<span class='m'>|<span class=\"m\">", "<font color='#5b6b7a'>", fr).replace("</span>", "</font>")
    fr = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'<link href="{m.group(1)}" color="#1a73e8">{m.group(2) if m.group(2) != "↗" else SRC_WORD[lang]}</link>', fr)
    fr = re.sub(r"<(?!/?(b|i|font|link|br)\b)[^>]+>", "", fr.replace("<strong>", "<b>").replace("</strong>", "</b>"))
    fr = re.sub(r"<br\s*/?>", "<br/>", fr)
    # frases que solo tienen sentido dentro de la web (pestañas, botones)
    fr = re.sub(r"[^.<>]*\b(tab|pestaña)\b[^.<>]*\.?", "", fr, flags=re.I)
    return fr.replace("↗", "").strip()


def body_to_flow(body, S, lang):
    flow = []
    for m in re.finditer(r"<h2>(.*?)</h2>|<ol>(.*?)</ol>|<div class=\"tw\"><table>(.*?)</table></div>|<p>(.*?)</p>|<div class='g'>(.*?)</div>(?=<h2|$)", body, re.S):
        h2, ol, tb, p, grid = m.groups()
        if h2:
            nxt = body[m.end():m.end() + 400]
            if re.match(r"\s*(<h2>|$)", nxt) or not re.search(r"<(ol|table|p|div class=.g.)", nxt[:60]):
                continue  # título sin contenido (p. ej. tarjetas que solo existen en la web)
            flow.append(Paragraph(clean(h2, lang), S["h2"]))
        elif ol:
            items = re.findall(r"<li>(.*?)</li>", ol, re.S)
            flow.append(ListFlowable([ListItem(Paragraph(clean(i, lang), S["p"]), leftIndent=14) for i in items], bulletType="1", leftIndent=14))
        elif tb:
            rows = [[Paragraph(clean(c, lang), S["cell"]) for c in re.findall(r"<t[hd]>(.*?)</t[hd]>", r, re.S)] for r in re.findall(r"<tr>(.*?)</tr>", tb, re.S)]
            if rows:
                t = Table(rows, repeatRows=1, hAlign="LEFT")
                t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e9f7f2")), ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9d3dc")),
                                       ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
                flow.append(t)
        elif p:
            flow.append(Paragraph(clean(p, lang), S["p"]))
        elif grid:
            for h3, txt in re.findall(r"<h3>(.*?)</h3>(.*?)</div>", grid, re.S):
                flow.append(Paragraph(f"<b>{clean(h3, lang)}</b> — {clean(txt, lang)}", S["p"]))
        flow.append(Spacer(1, 6))
    return flow


def build(lang):
    S, T = styles(), TXT[lang]
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"nichopro-llc-guide-{lang}.pdf")
    caps = [fn(lang) for fn in CAPS]

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(0.75 * inch, 0.5 * inch, "NichoPro · nichopro.com")
        canvas.drawRightString(LETTER[0] - 0.75 * inch, 0.5 * inch, str(doc.page))
        canvas.restoreState()

    st = [Spacer(1, 1.2 * inch), Image(os.path.join(ROOT, "assets", "logo-512.png"), width=1.5 * inch, height=1.5 * inch), Spacer(1, 0.4 * inch),
          Paragraph(T["title"], S["h0"]), Spacer(1, 0.2 * inch), Paragraph(T["sub"], S["sub"]), Spacer(1, 1.6 * inch),
          Paragraph(T["by"], S["small"]), Paragraph(f"{T['upd']} {L.TODAY}", S["small"]), Spacer(1, 6), Paragraph(T["disc"], S["small"]), PageBreak(),
          Paragraph(T["toc"], S["h1"])]
    st.append(ListFlowable([ListItem(Paragraph(html.unescape(c[0]), S["p"])) for c in caps], bulletType="1"))
    st.append(PageBreak())
    srcs = []
    for h, d, body, qas, s in caps:
        st += [Paragraph(html.unescape(h), S["h1"]), Paragraph(html.unescape(d), S["small"]), Spacer(1, 8)]
        st += body_to_flow(body, S, lang)
        for q, a in qas:
            st += [Paragraph(f"<b>{html.escape(q)}</b>", S["p"]), Paragraph(html.escape(a), S["p"]), Spacer(1, 4)]
        srcs += [x for x in s if x]
        st.append(PageBreak())
    st.append(Paragraph(T["src"], S["h1"]))
    for u in dict.fromkeys(srcs):
        st.append(Paragraph(f'<link href="{u}" color="#1a73e8">{html.escape(u)}</link>', S["p"]))
    st += [Spacer(1, 12), Paragraph(T["disc"], S["small"])]
    SimpleDocTemplate(path, pagesize=LETTER, leftMargin=0.8 * inch, rightMargin=0.8 * inch, topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                      title=T["title"], author="NichoPro (Community16 LLC)").build(st, onFirstPage=footer, onLaterPages=footer)
    with open(path, "rb") as f:
        txt = f.read()
    text = txt.decode("latin-1")
    if "Sin datos" in text or "No data" in text:
        print("Aviso: la guía contiene «Sin datos» en", lang)
    return path


if __name__ == "__main__":
    for lg in ("en", "es"):
        p = build(lg)
        print("Guía:", p, round(os.path.getsize(p) / 1024), "KB")
