# -*- coding: utf-8 -*-
"""Predecir Negocios · Secciones de cobertura de datos pobladas (motor cobertura_completa, generado por la fábrica el 2026-12-16; solo este negocio)."""
import re
import json
import os
from base import motor, titulo_de, meta_desc
import util_fab as U
import perfil


@motor(id="cobertura_completa", rol="Analista de Datos", desc="Secciones de cobertura de datos pobladas", fuente="data/coverage.json", freq="diaria")
def cobertura_completa(ctx):
    d = ctx.json("data/coverage.json", None)
    if not isinstance(d, dict):
        return U.resultado("ok", "Aún no hay coverage.json")
    vacias = [k for k, v in d.items() if isinstance(v, (list, dict)) and len(v) == 0]
    if vacias:
        return U.resultado("aviso", "%d secciones de cobertura vacías" % len(vacias),
                           ["Revisar las fuentes que alimentan esas secciones"], vacias, n=len(vacias))
    return U.resultado("ok", "coverage.json con todas las secciones pobladas")
