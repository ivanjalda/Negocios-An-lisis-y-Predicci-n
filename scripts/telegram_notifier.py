#!/usr/bin/env python3
"""Envia el resumen diario a Telegram (canal Premium en español e inglés).

Usa los secretos de GitHub TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ES y TELEGRAM_CHAT_EN.
Si aun no estan puestos, no hace nada y lo indica (estado "waiting").
"""
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://ivanjalda.github.io/Negocios-An-lisis-y-Predicci-n").rstrip("/")
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
CHATS = {"es": os.environ.get("TELEGRAM_CHAT_ES", "").strip(), "en": os.environ.get("TELEGRAM_CHAT_EN", "").strip()}


def load(name):
    try:
        with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def build(lang):
    m, n = load("market_intelligence.json"), load("news.json")
    es = lang == "es"
    lines = ["<b>Predecir Negocios — " + ("Resumen diario" if es else "Daily briefing") + "</b>", ""]
    ops = (m.get("top_opportunities") or [])[:3]
    if ops:
        lines.append("<b>" + ("Top 3 oportunidades" if es else "Top 3 opportunities") + "</b>")
        for i, o in enumerate(ops, 1):
            lines.append(f"{i}. {o['sector_es' if es else 'sector_en']} · {o['country_es' if es else 'country_en']} — {o['score']}/100")
        lines.append("")
    news = [x for x in (n.get("items") or []) if x.get("lang") == lang][:4]
    if news:
        lines.append("<b>" + ("Noticias clave" if es else "Key news") + "</b>")
        for x in news:
            t = x["title"].replace("<", "").replace(">", "")
            lines.append(f"• <a href=\"{x['url']}\">{t}</a> ({x['source']})")
        lines.append("")
    lines.append(f"<a href=\"{SITE}/\">{'Ver todo en la web' if es else 'See everything on the website'}</a>")
    return "\n".join(lines)


def send(chat, text):
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "parse_mode": "HTML",
                                   "disable_web_page_preview": "true"}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read()).get("ok")


def main():
    if not TOKEN or not any(CHATS.values()):
        print("waiting")
        return
    ok = True
    for lang, chat in CHATS.items():
        if chat:
            try:
                ok = send(chat, build(lang)) and ok
            except Exception as e:
                print(f"Error {lang}: {e}", file=sys.stderr)
                ok = False
    print("ok" if ok else "error")


if __name__ == "__main__":
    main()
