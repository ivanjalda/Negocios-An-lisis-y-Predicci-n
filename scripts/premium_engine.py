#!/usr/bin/env python3
"""Motor Premium: correo diario automático a los suscriptores de pago.

1. Lee en Stripe quién tiene activa la suscripción Premium (enlace de pago de Predecir Negocios).
2. Envía a cada uno, por Brevo, el resumen diario: oportunidades, gráfico, movimientos,
   productos y servicios más demandados, zonas más rentables, noticias y acceso a Telegram.
3. Guarda solo cifras (nunca correos) en data/premium.json para el panel del propietario.

Secretos de GitHub: STRIPE_KEY (clave restringida de solo lectura), BREVO_API_KEY,
BREVO_SENDER (correo remitente verificado en Brevo), TELEGRAM_INVITE_ES y TELEGRAM_INVITE_EN (opcionales).
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
SITE = os.environ.get("SITE_URL", "https://ivanjalda.github.io/Negocios-An-lisis-y-Predicci-n").rstrip("/")
PAYMENT_LINK = "plink_1UgxSPLJVU4oTPuXnpcR72yb"
STRIPE = os.environ.get("STRIPE_KEY", "").strip()
BREVO = os.environ.get("BREVO_API_KEY", "").strip()
SENDER = os.environ.get("BREVO_SENDER", "").strip()
INVITE = {"es": os.environ.get("TELEGRAM_INVITE_ES", "").strip(), "en": os.environ.get("TELEGRAM_INVITE_EN", "").strip()}
NOW = datetime.now(timezone.utc)


def load(name):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def stripe_get(path, params=None):
    url = "https://api.stripe.com/v1/" + path + ("?" + urllib.parse.urlencode(params, doseq=True) if params else "")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {STRIPE}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def subscribers():
    prices = {li["price"]["id"] for li in stripe_get(f"payment_links/{PAYMENT_LINK}/line_items")["data"]}
    out, after = [], None
    while True:
        params = {"status": "active", "limit": 100, "expand[]": "data.customer"}
        if after:
            params["starting_after"] = after
        page = stripe_get("subscriptions", params)
        for s in page["data"]:
            if any(it["price"]["id"] in prices for it in s["items"]["data"]):
                c = s.get("customer") or {}
                if isinstance(c, dict) and c.get("email"):
                    loc = (c.get("preferred_locales") or ["es"])[0]
                    out.append({"email": c["email"], "name": c.get("name") or "", "lang": "en" if loc.startswith("en") else "es"})
        if not page.get("has_more"):
            break
        after = page["data"][-1]["id"]
    return out


def chart_url(m, lang):
    ranked = sorted([c for c in m.get("countries", []) if c.get("index") is not None], key=lambda c: c.get("rank", 999))[:10]
    cfg = {"type": "bar", "data": {"labels": [c[lang] for c in ranked],
           "datasets": [{"label": "Índice de Viabilidad" if lang == "es" else "Viability Index",
                         "data": [c["index"] for c in ranked], "backgroundColor": "#2fd4a7"}]},
           "options": {"plugins": {"legend": {"display": False}}, "scales": {"y": {"min": 0, "max": 100}}}}
    return "https://quickchart.io/chart?w=600&h=300&bkg=white&c=" + urllib.parse.quote(json.dumps(cfg, separators=(",", ":")))


def build(lang, name):
    es = lang == "es"
    m, n, tr, imp = load("market_intelligence.json"), load("news.json"), load("trends.json"), load("improve.json")
    L = lambda a, b: a if es else b
    row = lambda a, b: f'<tr><td style="padding:7px 0;border-bottom:1px solid #e5e9f0">{a}</td><td style="padding:7px 0;border-bottom:1px solid #e5e9f0;text-align:right;font-weight:700;color:#0f9d77">{b}</td></tr>'
    h2 = lambda t: f'<h2 style="font-size:18px;margin:26px 0 8px;color:#13202e">{t}</h2>'
    ops = "".join(row(f'{escape(o["sector_es" if es else "sector_en"])} · {escape(o["country_es" if es else "country_en"])}', o["score"]) for o in (m.get("top_opportunities") or [])[:5])
    regs = "".join(row(escape(r[lang]), r["index"]) for r in (m.get("regions") or [])[:5])
    ups = "".join(row(escape(x[lang]), f'+{x["change"]}') for x in (tr.get("risers") or [])[:5])
    cs = sorted([c for c in m.get("countries", []) if c.get("imports")], key=lambda c: c.get("rank", 999))[:5]
    prods = "".join(row(escape(c[lang]), escape(c["imports"][0][lang]) + f' ({c["imports"][0]["share"]}%)') for c in cs)
    svs = "".join(row(escape(c[lang]), escape(c["services"][0][lang]) + f' ({c["services"][0]["share"]}%)') for c in cs if c.get("services"))
    news = [x for x in (n.get("items") or []) if x.get("lang") == lang][:5]
    nws = "".join(f'<tr><td style="padding:8px 0;border-bottom:1px solid #e5e9f0">'
                  + (f'<img src="{escape(x["image"])}" width="90" style="float:left;margin-right:10px;border-radius:6px">' if x.get("image") else "")
                  + f'<a href="{escape(x["url"])}" style="color:#1f6fd1;font-weight:600;text-decoration:none">{escape(x["title"])}</a><br><span style="color:#5b6b7f;font-size:12px">{escape(x["source"])}</span></td></tr>' for x in news)
    tg = INVITE.get(lang)
    tg_html = (f'<p style="text-align:center;margin:24px 0"><a href="{escape(tg)}" style="background:#229ED9;color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:700">'
               + L("Entrar al canal Premium de Telegram", "Join the Premium Telegram channel") + "</a></p>") if tg else ""
    report = f'{SITE}/{imp.get("latest_report", "informes/")}'
    hello = escape(name.split(" ")[0]) if name else ""
    html = f"""<div style="background:#f4f6f9;padding:20px 0;font-family:Segoe UI,Arial,sans-serif"><div style="max-width:640px;margin:0 auto;background:#fff;border-radius:14px;overflow:hidden">
<div style="background:#0b0f14;padding:18px 24px"><img src="{SITE}/assets/logo-192.png" width="40" style="vertical-align:middle;border-radius:9px"> <span style="color:#e6edf3;font-size:20px;font-weight:700;vertical-align:middle;margin-left:8px">Predecir Negocios</span>
<div style="color:#2fd4a7;font-size:12px;letter-spacing:2px;margin-top:6px">PREMIUM · {NOW:%d/%m/%Y}</div></div>
<div style="padding:22px 24px;color:#13202e">
<p>{L("Hola", "Hi")}{(" " + hello) if hello else ""}, {L("este es tu resumen de negocios de hoy, calculado con datos oficiales.", "here is today's business briefing, computed with official data.")}</p>
{h2(L("Top 5 oportunidades", "Top 5 opportunities"))}<table width="100%" style="border-collapse:collapse;font-size:14px">{ops}</table>
{h2(L("Top 10 países por Índice de Viabilidad", "Top 10 countries by Viability Index"))}<img src="{chart_url(m, lang)}" width="100%" style="max-width:592px">
{(h2(L("Países que más suben hoy", "Biggest risers today")) + '<table width="100%" style="border-collapse:collapse;font-size:14px">' + ups + '</table>') if ups else ""}
{h2(L("Zonas más rentables", "Most profitable regions"))}<table width="100%" style="border-collapse:collapse;font-size:14px">{regs}</table>
{h2(L("Productos que más compran los mejores mercados", "Products the top markets buy most"))}<table width="100%" style="border-collapse:collapse;font-size:14px">{prods}</table>
{(h2(L("Servicios que más compran", "Services they buy most")) + '<table width="100%" style="border-collapse:collapse;font-size:14px">' + svs + '</table>') if svs else ""}
{h2(L("Noticias clave", "Key news"))}<table width="100%" style="border-collapse:collapse;font-size:14px">{nws}</table>
{tg_html}
<p style="text-align:center;margin:20px 0"><a href="{report}" style="background:#2fd4a7;color:#04120d;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:700">{L("Ver el informe completo", "See the full report")}</a></p>
</div><div style="background:#eef2f7;padding:16px 24px;color:#5b6b7f;font-size:12px">Community16 LLC · Albuquerque, New Mexico, USA · {L("Información orientativa, no es asesoramiento.", "For guidance only, not advice.")}
{L("Para cancelar o cambiar tu suscripción escribe a", "To cancel or change your subscription write to")} community16jalda@gmail.com</div></div></div>"""
    subject = L(f"Predecir Negocios · Oportunidades del {NOW:%d/%m/%Y}", f"Predecir Negocios · Opportunities for {NOW:%m/%d/%Y}")
    return subject, html


def send(to, subject, html):
    body = json.dumps({"sender": {"name": "Predecir Negocios", "email": SENDER}, "to": [{"email": to["email"], "name": to["name"] or to["email"]}],
                       "subject": subject, "htmlContent": html}).encode()
    req = urllib.request.Request("https://api.brevo.com/v3/smtp/email", data=body,
                                 headers={"api-key": BREVO, "content-type": "application/json", "accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status < 300


def main():
    out = {"updated": NOW.strftime("%Y-%m-%d %H:%M UTC"), "state": "waiting", "subscribers": None, "sent": 0, "errors": []}
    if STRIPE and BREVO and SENDER:
        try:
            subs = subscribers()
            out["subscribers"] = len(subs)
            out["by_lang"] = {"es": sum(1 for s in subs if s["lang"] == "es"), "en": sum(1 for s in subs if s["lang"] == "en")}
            for s in subs:
                try:
                    subject, html = build(s["lang"], s["name"])
                    out["sent"] += 1 if send(s, subject, html) else 0
                except Exception as e:
                    out["errors"].append(str(e)[:120])
            out["state"] = "ok" if not out["errors"] else "warning"
        except Exception as e:
            out["state"] = "error"
            out["errors"].append(str(e)[:200])
    # vista previa pública del correo (sin datos personales) para revisar el diseño
    subject, html = build("es", "")
    with open(os.path.join(DATA, "email_preview.html"), "w", encoding="utf-8") as f:
        f.write(f"<!DOCTYPE html><meta charset=\"utf-8\"><title>{escape(subject)}</title>\n" + html)
    with open(os.path.join(DATA, "premium.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(out["state"], out["subscribers"], out["sent"])


if __name__ == "__main__":
    main()
