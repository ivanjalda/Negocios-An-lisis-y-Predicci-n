#!/usr/bin/env python3
"""
MOTOR · VELOCIDAD (peso de las páginas) — NichoPro.
Mide cada día cuánto pesa cada página y lo que carga (CSS/JS/imágenes propias) y lo compara
con un límite: portada ≤ 600 KB, guías ≤ 120 KB. Guarda data/rendimiento.json con la media,
las 5 más pesadas y cuántas pasan el límite. Avisa a Telegram solo si una página supera el
límite y antes no lo hacía (empeora). Medible: KB por página y % de páginas dentro del límite.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c16lib as c  # noqa: E402

LIMITE_KB = {"index.html": 600}
LIMITE_GUIA_KB = 120


def peso(pagina):
    h = open(pagina, encoding="utf-8", errors="ignore").read()
    total = len(h.encode())
    base = os.path.dirname(pagina)
    for ref in set(re.findall(r'(?:src|href)="([^"#?]+\.(?:js|css|svg|png|jpg|webp))"', h)):
        if ref.startswith("http"):
            continue
        f = os.path.normpath(os.path.join(base, ref))
        if os.path.exists(f):
            total += os.path.getsize(f)
    return round(total / 1024, 1)


def main():
    paginas = [p for p in glob.glob(os.path.join(c.RAIZ, "**", "*.html"), recursive=True)
               if "/data/" not in p and "/.git/" not in p]
    medidas = {os.path.relpath(p, c.RAIZ): peso(p) for p in paginas}
    fuera = {p: kb for p, kb in medidas.items() if kb > LIMITE_KB.get(p, LIMITE_GUIA_KB)}
    habia = os.path.exists(c.ruta("rendimiento.json"))
    previo = c.cargar("rendimiento.json", {}).get("fuera_de_limite", {})
    nuevas = sorted(set(fuera) - set(previo))
    salida = {"negocio": c.NEGOCIO, "generado": c.ahora().isoformat(timespec="seconds"),
              "paginas": len(medidas), "media_kb": round(sum(medidas.values()) / max(1, len(medidas)), 1),
              "dentro_del_limite_pct": round(100 * (len(medidas) - len(fuera)) / max(1, len(medidas)), 1),
              "mas_pesadas": sorted(medidas.items(), key=lambda kv: -kv[1])[:5], "fuera_de_limite": fuera,
              "limites_kb": {"portada": LIMITE_KB["index.html"], "guias": LIMITE_GUIA_KB}}
    c.guardar("rendimiento.json", salida)
    print(f"Velocidad: {salida['paginas']} páginas, media {salida['media_kb']} KB, {salida['dentro_del_limite_pct']}% dentro del límite")
    if nuevas and habia:
        c.telegram("🐢 NichoPro · página más pesada de lo normal: " + ", ".join(f"{p} ({fuera[p]} KB)" for p in nuevas[:3]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
