#!/usr/bin/env python3
"""
BOLETÍN SEMANAL GRATIS (NichoPro) — cada lunes, en inglés y español.

Contenido (solo datos de la web, con su fuente): las 3 mejores oportunidades del Índice de
Viabilidad, la guía de la semana (rota entre las guías de búsqueda), un dato de demanda sin
cubrir y la invitación a Premium con el ejemplo del informe.

- Siempre deja la vista previa en data/boletin_preview_es.html y data/boletin_preview_en.html.
- Solo ENVÍA si existen BREVO_API_KEY, BREVO_SENDER, LEADS_URL (servidor de Cloudflare) y
  ANALITICA_CLAVE: pide al servidor los registrados gratis (correo e idioma, guardados en privado)
  y manda uno a uno por Brevo, cada correo con su enlace de baja propio.
- Máximo 250 envíos por ejecución (el plan gratis de Brevo permite 300 al día).
- Guarda solo recuentos en data/boletin.json (nunca correos).
"""
import hashlib
import hmac
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://nichopro.com").rstrip("/")
NOW = datetime.now(timezone.utc)
BREVO, SENDER = os.environ.get("BREVO_API_KEY", "").strip(), os.environ.get("BREVO_SENDER", "").strip()
LEADS_URL, CLAVE = os.environ.get("LEADS_URL", "").strip().rstrip("/"), os.environ.get("ANALITICA_CLAVE", "").strip()
PAY = "https://buy.stripe.com/7sYbJ2cnqcKU1Ma7mu1gZ2K"
MAX_ENVIOS = 250


def load(name, default=None):
    try:
        with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default if default is not None else {}


def guia_de_la_semana(lang):
    pages = [p for p in load("landings.json", {}).get("pages", []) if p.startswith(lang + "/")]
    if not pages:
        return None
    p = pages[NOW.isocalendar()[1] % len(pages)]
    try:
        import re
        h = open(os.path.join(ROOT, p), encoding="utf-8").read()
        t = re.search(r"<h1>(.*?)</h1>", h, re.S)
        d = re.search(r'name="description" content="([^"]*)"', h)
        return {"url": f"{SITE}/{p}", "title": (t.group(1) if t else p), "desc": (d.group(1) if d else "")}
    except Exception:
        return None


def baja(email):
    tok = hmac.new(CLAVE.encode(), email.lower().encode(), hashlib.sha256).hexdigest()[:32] if CLAVE else ""
    return f"{LEADS_URL}/baja?e={urllib.parse.quote(email)}&t={tok}" if LEADS_URL and tok else "mailto:info@nichopro.com?subject=Baja"


def build(lang, email=""):
    es = lang == "es"
    L = lambda a, b: a if es else b
    M = load("market_intelligence.json")
    tops = M.get("top_opportunities", [])[:3]
    ud = (M.get("unmet_demand") or [None])[0]
    g = guia_de_la_semana(lang)
    filas = "".join(f'<tr><td style="padding:8px 0;border-bottom:1px solid #e5e9ef"><b>{i + 1}. {o["sector_" + lang]}</b> · {o["country_" + lang]}</td>'
                    f'<td style="padding:8px 0;border-bottom:1px solid #e5e9ef;text-align:right;font-weight:700;color:#14a37f">{o["score"]}</td></tr>' for i, o in enumerate(tops))
    h2 = lambda t: f'<h2 style="font-size:17px;margin:22px 0 8px;color:#0b0f14">{t}</h2>'
    sample = f"{SITE}/data/{'email_preview' if es else 'email_preview_en'}.html"
    html = f"""<div style="background:#f4f6f9;padding:20px 0;font-family:Arial,Helvetica,sans-serif"><div style="max-width:620px;margin:0 auto;background:#fff;border-radius:12px;overflow:hidden">
<div style="background:#0b0f14;padding:18px 24px"><img src="{SITE}/assets/logo-192.png" width="40" height="40" alt="NichoPro" style="vertical-align:middle;border-radius:8px"> <span style="color:#fff;font-size:20px;font-weight:700;vertical-align:middle">NichoPro</span>
<div style="color:#2fd4a7;font-size:13px;margin-top:6px">{L("Boletín semanal gratis", "Free weekly newsletter")} · {NOW:%d/%m/%Y}</div></div>
<div style="padding:8px 24px 20px;color:#1d2733;font-size:15px;line-height:1.5">
{h2(L("Las 3 mejores oportunidades de esta semana", "This week's top 3 opportunities"))}
<table width="100%" style="border-collapse:collapse;font-size:14px">{filas or L("<tr><td>Sin datos</td></tr>", "<tr><td>No data</td></tr>")}</table>
<p style="font-size:12px;color:#5b6b7a">{L("Índice de Viabilidad de 0 a 100 con datos oficiales del Banco Mundial.", "Viability Index from 0 to 100 built on official World Bank data.")}</p>
{(h2(L("Guía de la semana", "Guide of the week")) + f'<p><a href="{g["url"]}?utm_source=email&utm_campaign=boletin" style="color:#1a73e8;font-weight:700">{g["title"]}</a><br><span style="color:#5b6b7a">{g["desc"]}</span></p>') if g else ""}
{(h2(L("Demanda sin cubrir", "Unmet demand")) + "<p>" + L(f"{ud['country_es']} importa un {ud['share']}% de {ud['group_es'].lower()}, muy por encima de lo normal.", f"{ud['country_en']} imports {ud['share']}% {ud['group_en'].lower()}, far above the usual.") + "</p>") if ud else ""}
<div style="background:#fff8e6;border:1px solid #e8c26a;border-radius:10px;padding:14px 16px;margin-top:22px">
<b>{L("¿Lo quieres cada mañana y completo?", "Want it every morning, in full?")}</b><br>
{L("Premium te envía tu informe personal diario por correo y Telegram. Pago seguro con Stripe y cancelas cuando quieras.", "Premium sends your personal daily report by email and Telegram. Secure Stripe payment, cancel anytime.")}<br>
<a href="{sample}" style="color:#1a73e8">{L("Ver un ejemplo", "See a sample")}</a> ·
<a href="{PAY}?locale={lang}" style="color:#1a73e8;font-weight:700">{L("Hazte Premium", "Go Premium")}</a></div>
</div><div style="background:#eef2f7;padding:16px 24px;color:#5b6b7f;font-size:12px">NichoPro · Community16 LLC · 500 4th St NW, Suite 102 #1327, Albuquerque, NM 87102, USA ·
{L("Recibes este correo porque te registraste gratis en nichopro.com.", "You get this email because you signed up for free at nichopro.com.")}
<a href="{baja(email) if email else '#'}" style="color:#5b6b7f">{L("Darme de baja", "Unsubscribe")}</a> · {L("Información orientativa, no es asesoramiento.", "General information, not advice.")}</div></div></div>"""
    subject = L(f"NichoPro · Tu boletín de la semana ({NOW:%d/%m})", f"NichoPro · Your weekly briefing ({NOW:%m/%d})")
    return subject, html


def leads():
    req = urllib.request.Request(f"{LEADS_URL}/leads", headers={"Authorization": "Bearer " + CLAVE})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode()).get("leads", [])


def send(email, lang):
    subject, html = build(lang, email)
    body = json.dumps({"sender": {"name": "NichoPro", "email": SENDER}, "to": [{"email": email}], "subject": subject, "htmlContent": html,
                       "headers": {"List-Unsubscribe": f"<{baja(email)}>"}}).encode()
    req = urllib.request.Request("https://api.brevo.com/v3/smtp/email", data=body,
                                 headers={"api-key": BREVO, "content-type": "application/json", "accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status < 300


def main():
    for lg in ("es", "en"):
        subject, html = build(lg)
        with open(os.path.join(ROOT, "data", f"boletin_preview_{lg}.html"), "w", encoding="utf-8") as f:
            f.write(f'<!DOCTYPE html><meta charset="utf-8"><title>{subject}</title>\n' + html)
    out = {"generado": NOW.isoformat(timespec="seconds"), "estado": "en_seco", "registrados": None, "enviados": 0, "errores": 0}
    if BREVO and SENDER and LEADS_URL and CLAVE:
        try:
            lista = leads()
            out["registrados"] = len(lista)
            for x in lista[:MAX_ENVIOS]:
                try:
                    out["enviados"] += 1 if send(x["email"], x.get("lang", "es")) else 0
                except Exception:
                    out["errores"] += 1
            out["estado"] = "ok" if not out["errores"] else "con_avisos"
        except Exception as ex:
            out["estado"] = "error"
            out["detalle"] = str(ex)[:120]
    else:
        out["falta"] = "BREVO_API_KEY, BREVO_SENDER, LEADS_URL y ANALITICA_CLAVE (servidor de Cloudflare)"
    with open(os.path.join(ROOT, "data", "boletin.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("Boletín:", out["estado"], "· enviados", out["enviados"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
