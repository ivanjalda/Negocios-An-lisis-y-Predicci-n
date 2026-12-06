#!/usr/bin/env python3
"""
PUBLICACIONES DIARIAS LISTAS (con veto) — NichoPro.

Cada día prepara UNA publicación en inglés y español para Instagram, Facebook, TikTok,
Pinterest y X, con imagen cuadrada con el logo (posts/AAAA-MM-DD.png) y textos en
data/posts/AAAA-MM-DD.json. Tema según el día de la semana (plan del kit de empresa).

- Cifras: solo de los datos diarios de la web (Banco Mundial, guías oficiales).
- No publica nada por sí solo: deja la publicación «lista» para el publicador de redes,
  que solo la sube si el dueño no ha pulsado «🚫 No publicar» en Telegram.
- Si hay TELEGRAM_BOT_TOKEN y TELEGRAM_OWNER_CHAT, manda al dueño la vista previa con ese botón.
"""
import json
import os
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://nichopro.com/").rstrip("/")
NOW = datetime.now(timezone.utc)
DAY = NOW.strftime("%Y-%m-%d")


def load(name):
    try:
        with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


M, G = load("market_intelligence.json"), load("corporate_guide.json")
TAGS_EN = "#startup #entrepreneur #smallbusiness #LLC #ecommerce #businessideas"
TAGS_ES = "#emprender #negocios #emprendedores #LLC #ecommerce #ideasdenegocio"


def theme():
    """Lunes=0 … domingo=6. Devuelve (titular_en, titular_es, cuerpo_en, cuerpo_es, enlace)."""
    wd = NOW.weekday()
    tops = M.get("top_opportunities", [])
    ud = M.get("unmet_demand", [])
    if wd == 0 and tops:
        o = tops[0]
        return (f"Country of the day: {o['country_en']}", f"País del día: {o['country_es']}",
                f"{o['sector_en']} in {o['country_en']} scores {o['score']}/100 in today's Viability Index (official World Bank data).",
                f"{o['sector_es']} en {o['country_es']}: {o['score']}/100 en el Índice de Viabilidad de hoy (datos oficiales del Banco Mundial).",
                f"{SITE}/en/best-countries-to-start-a-business.html")
    if wd == 1 and ud:
        x = ud[0]
        return ("Unmet demand to sell into", "Demanda sin cubrir para vender",
                f"{x['country_en']} imports {x['share']}% {x['group_en'].lower()}, far above the usual. A gap for sellers.",
                f"{x['country_es']} importa un {x['share']}% de {x['group_es'].lower()}, muy por encima de lo normal. Hueco para vender.",
                f"{SITE}/en/what-to-sell-online.html")
    if wd == 2:
        return ("US LLC as a non-resident", "LLC en EE. UU. siendo extranjero",
                "No SSN? You can still get an EIN: write “Foreign” on line 7b of Form SS-4 and apply by phone, fax or mail.",
                "¿Sin SSN? Puedes conseguir el EIN igual: escribe «Foreign» en la línea 7b del formulario SS-4 y pídelo por teléfono, fax o correo.",
                f"{SITE}/en/us-llc-non-resident.html")
    if wd == 3:
        return ("Florida LLC (Miami) in 5 steps", "LLC en Florida (Miami) en 5 pasos",
                "Filing $125, annual report $138.75 by May 1. Official steps on Sunbiz.",
                "Alta 125 US$, informe anual 138,75 US$ antes del 1 de mayo. Pasos oficiales en Sunbiz.",
                f"{SITE}/en/florida-llc-miami.html")
    if wd == 4:
        return ("Luxury vs. regular products", "Lujo vs. productos normales",
                "Luxury: high, stable price and high margin per unit. Regular: competitive price and volume. Which fits you?",
                "Lujo: precio alto y estable, margen alto por unidad. Normal: precio competitivo y volumen. ¿Cuál es el tuyo?",
                f"{SITE}/en/luxury-vs-regular-products.html")
    if wd == 5:
        j = next((j for j in G.get("jurisdictions", []) if j.get("id") == "us-nm"), {})
        return ("Cheapest state to form an LLC?", "¿El estado más barato para una LLC?",
                f"New Mexico LLC filing: {j.get('formation_fee', 'see source')}. {j.get('annual_fee_en', '')}.",
                f"LLC en Nuevo México: alta {j.get('formation_fee', 'ver fuente')}. {j.get('annual_fee_es', '')}.",
                f"{SITE}/en/best-state-to-form-llc.html")
    top3_en = "; ".join(f"{o['sector_en']} · {o['country_en']} {o['score']}" for o in tops[:3]) or "see the ranking"
    top3_es = "; ".join(f"{o['sector_es']} · {o['country_es']} {o['score']}" for o in tops[:3]) or "mira el ranking"
    return ("This week's top 3 opportunities", "Las 3 mejores oportunidades de la semana",
            f"{top3_en}. Get the full daily report with Premium.", f"{top3_es}. Recibe el informe diario completo con Premium.",
            f"{SITE}/?lang=en#planes")


def image(title_en, title_es, path, body=""):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception:
        return None
    W = 1080
    im = Image.new("RGB", (W, W), "#0b0f14")
    d = ImageDraw.Draw(im)
    for y in range(W):  # degradado suave de marca
        c = int(20 * y / W)
        d.line([(0, y), (W, y)], fill=(11, 15 + c, 20 + c))

    def font(size, bold=True):
        for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
            try:
                return ImageFont.truetype(f, size)
            except Exception:
                pass
        return ImageFont.load_default()

    def wrap(text, f, width):
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= width:
                cur = t
            else:
                lines.append(cur); cur = w
        return lines + [cur] if cur else lines

    try:
        logo = Image.open(os.path.join(ROOT, "assets", "logo-192.png")).convert("RGBA").resize((120, 120))
        im.paste(logo, (80, 80), logo)
    except Exception:
        pass
    d.text((220, 105), "NichoPro", font=font(54), fill="#e6edf3")
    d.text((222, 170), "nichopro.com", font=font(30, False), fill="#2fd4a7")
    y = 330
    for line in wrap(title_en, font(68), W - 160):
        d.text((80, y), line, font=font(68), fill="#ffffff"); y += 82
    y += 24
    for line in wrap(title_es, font(44, False), W - 160):
        d.text((80, y), line, font=font(44, False), fill="#9fb0c0"); y += 56
    y += 30
    for line in wrap(body, font(34, False), W - 160)[:5]:
        d.text((80, y), line, font=font(34, False), fill="#2fd4a7"); y += 46
    d.rounded_rectangle((80, W - 190, W - 80, W - 90), radius=24, fill="#e8c26a")
    d.text((110, W - 162), "Free guides · Premium daily report", font=font(38), fill="#1a1205")
    im.save(path, optimize=True)
    return path


def telegram_preview(post):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_OWNER_CHAT")
    if not (tok and chat):
        return "sin_telegram"
    text = (f"📣 NichoPro · publicación de hoy ({DAY})\n\n{post['es']['text']}\n\n"
            "Se publicará sola en las redes de NichoPro. Si no quieres, pulsa el botón.")
    body = json.dumps({"chat_id": chat, "text": text, "disable_web_page_preview": True,
                       "reply_markup": {"inline_keyboard": [[{"text": "🚫 No publicar", "callback_data": f"veto:{DAY}"}]]}}).encode()
    try:
        req = urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage", data=body, headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=20).read()
        return "aviso_enviado"
    except Exception:
        return "aviso_fallido"


def main():
    os.makedirs(os.path.join(ROOT, "data", "posts"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "posts"), exist_ok=True)
    out = os.path.join(ROOT, "data", "posts", DAY + ".json")
    if os.path.exists(out):
        print("Publicación de hoy ya preparada"); return
    ten, tes, ben, bes, url = theme()
    url_es = url.replace("/en/", "/es/").replace("lang=en", "lang=es")
    for en, es in (("best-countries-to-start-a-business", "mejores-paises-para-emprender"), ("what-to-sell-online", "que-vender-online"),
                   ("us-llc-non-resident", "llc-estados-unidos-extranjero"), ("florida-llc-miami", "abrir-llc-florida-miami"),
                   ("luxury-vs-regular-products", "productos-lujo-vs-normales"), ("best-state-to-form-llc", "mejor-estado-para-abrir-llc")):
        url_es = url_es.replace(en, es)
    img = image(ten, tes, os.path.join(ROOT, "posts", DAY + ".png"), ben)
    post = {
        "date": DAY, "status": "lista", "veto": "Telegram «🚫 No publicar»",
        "image": f"{SITE}/posts/{DAY}.png" if img else f"{SITE}/assets/og-image.png",
        "en": {"title": ten, "text": f"{ten}\n\n{ben}\n\n👉 {url}\n\n{TAGS_EN}", "link": url},
        "es": {"title": tes, "text": f"{tes}\n\n{bes}\n\n👉 {url_es}\n\n{TAGS_ES}", "link": url_es},
        "channels": ["instagram", "facebook", "tiktok", "pinterest", "x"],
    }
    post["telegram"] = telegram_preview(post)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=1)
    files = sorted(os.listdir(os.path.join(ROOT, "data", "posts")))
    with open(os.path.join(ROOT, "data", "posts.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": DAY, "latest": DAY, "count": len(files)}, f, ensure_ascii=False)
    print("Publicación preparada:", ten, "·", post["telegram"])


if __name__ == "__main__":
    main()
