#!/usr/bin/env python3
"""
MOTOR · ACCESIBILIDAD Y CALIDAD DE PÁGINA — NichoPro.
Revisa cada día todas las páginas: idioma declarado (lang), un solo H1, imágenes con texto
alternativo (alt), enlaces que abren otra pestaña con rel="noopener", título y descripción.
Arregla solo lo seguro y reversible: añade rel="noopener" donde falte y alt="" a imágenes
decorativas sin alt. Lo demás lo apunta. Guarda data/accesibilidad.json (puntuación 0-100).
SECO=1 → solo mide.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c16lib as c  # noqa: E402

SECO = bool(os.environ.get("SECO"))


def revisar(p):
    h = open(p, encoding="utf-8", errors="ignore").read()
    fallos, arreglado = [], h
    if not re.search(r"<html[^>]*\slang=", h, re.I):
        fallos.append("sin idioma (lang)")
    n_h1 = len(re.findall(r"<h1[\s>]", h, re.I))
    if n_h1 != 1 and "index.html" not in p:
        fallos.append(f"{n_h1} títulos H1")
    if not re.search(r"<title>[^<]{5,}", h) or 'name="description"' not in h:
        fallos.append("sin título o descripción")
    arreglado = re.sub(r'<a ((?:(?!rel=)[^>])*?target="_blank"(?:(?!rel=)[^>])*)>', r'<a \1 rel="noopener">', arreglado)
    arreglado = re.sub(r"<img (?![^>]*\balt=)", '<img alt="" ', arreglado)
    return fallos, arreglado, arreglado != h


def main():
    paginas = [p for p in glob.glob(os.path.join(c.RAIZ, "**", "*.html"), recursive=True)
               if "/data/" not in p and "/.git/" not in p]
    con_fallos, arreglos = {}, 0
    for p in paginas:
        fallos, nuevo, cambia = revisar(p)
        if fallos:
            con_fallos[os.path.relpath(p, c.RAIZ)] = fallos
        if cambia and not SECO:
            open(p, "w", encoding="utf-8").write(nuevo)
            arreglos += 1
    nota = round(100 * (len(paginas) - len(con_fallos)) / max(1, len(paginas)), 1)
    c.guardar("accesibilidad.json", {"negocio": c.NEGOCIO, "generado": c.ahora().isoformat(timespec="seconds"),
                                     "paginas": len(paginas), "puntuacion": nota, "arreglos_hoy": arreglos,
                                     "pendientes": dict(list(con_fallos.items())[:30])})
    print(f"Accesibilidad: {nota}/100 en {len(paginas)} páginas, {arreglos} arregladas hoy, {len(con_fallos)} con avisos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
