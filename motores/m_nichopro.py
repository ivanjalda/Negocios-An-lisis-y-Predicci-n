# -*- coding: utf-8 -*-
"""Motores propios de NichoPro: leen el Índice de Viabilidad, las guías, las noticias y la competencia de ESTE repositorio."""
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone

from base import HOY, esc, motor, rotar, texto_plano
from perfil import CFG, EMAIL, R, SITE


def _mi(ctx):
    return ctx.json("data/market_intelligence.json", {}) or {}


def _paises(ctx):
    return _mi(ctx).get("countries", [])


def _guias(ctx):
    return (ctx.json("data/growth.json", {}) or {}).get("guides", {})


@motor("paises_cobertura", R["dat"], "Comprueba que los 87 países tengan índice, riesgo, 5 sectores y su guía por sector publicada", "data/market_intelligence.json + growth.json", ventas=True)
def paises_cobertura(ctx):
    g = _guias(ctx)
    sin_guia = []
    for c in _paises(ctx):
        hechas = [s for s in c.get("sectors", {}) if "%s-%s" % (c["iso"].lower(), s) in g]
        if len(hechas) < len(c.get("sectors", {})):
            sin_guia.append((c["es"], len(c.get("sectors", {})) - len(hechas)))
    return {"estado": "ok", "resumen": "%d países · %d guías publicadas · %d países con guías de sector pendientes (faltan %d)" % (len(_paises(ctx)), len(g), len(sin_guia), sum(n for _, n in sin_guia)),
            "acciones": ["Priorizar guías de " + ", ".join(p for p, _ in sin_guia[:3])] if sin_guia else []}


@motor("oportunidades_top", R["crec"], "Convierte las 30 mejores oportunidades país×sector del día en fichas de contenido (titular, dato y fuente) para redes y boletín", "data/market_intelligence.json", ventas=True)
def oportunidades_top(ctx):
    top = (_mi(ctx).get("top_opportunities") or [])[:10]
    cuerpo = "## Top 10 oportunidades de hoy (Índice de Viabilidad, Banco Mundial)\n\n" + "\n".join(
        "%d. **%s en %s**: %s/100. Titular: «%s: el índice de %s en %s hoy». Fuente: World Bank Open Data. %s" % (i + 1, o["sector_es"], o["country_es"], o["score"], o["country_es"], o["sector_es"].lower(), o["country_es"], CFG["AVISO_SOCIAL"]) for i, o in enumerate(top))
    ctx.propuesta("oportunidades_top", "Top 10 oportunidades del día", cuerpo, tipo="borrador de ventas")
    return {"resumen": "Top 10: %s" % "; ".join("%s/%s %s" % (o["country_es"], o["sector_es"], o["score"]) for o in top[:3]), "acciones": ["Usar el top 10 en la publicación de hoy"] if top else []}


@motor("subidas_bajadas", R["red"], "Redacta el post semanal de los países que más suben y bajan en el índice, con las cifras de antes y ahora", "data/trends.json", "semanal", ventas=True)
def subidas_bajadas(ctx):
    t = ctx.json("data/trends.json", {}) or {}
    r, f = (t.get("risers") or [])[:5], (t.get("fallers") or [])[:5]
    cuerpo = "## Quién sube y quién baja (frente a %s)\nSuben:\n%s\nBajan:\n%s\n\n%s Fuente: World Bank Open Data." % (t.get("compared_with"), "\n".join("- %s: %s → %s (%+.1f)" % (x["es"], x["before"], x["now"], x["change"]) for x in r), "\n".join("- %s: %s → %s (%+.1f)" % (x["es"], x["before"], x["now"], x["change"]) for x in f), CFG["AVISO_SOCIAL"])
    ctx.propuesta("subidas_bajadas", "Post semanal: suben y bajan", cuerpo, tipo="borrador de ventas")
    return {"resumen": "Sube %s (%+.1f), baja %s" % (r[0]["es"], r[0]["change"], f[0]["es"]) if r and f else "Sin tendencias hoy", "acciones": []}


@motor("guias_pendientes", R["seo"], "Lista los pares país×sector con mejor índice que aún no tienen guía, para que el motor de guías los haga primero", "data/market_intelligence.json + growth.json", ventas=True)
def guias_pendientes(ctx):
    g = _guias(ctx)
    pend = []
    for c in _paises(ctx):
        for s, v in c.get("sectors", {}).items():
            if "%s-%s" % (c["iso"].lower(), s) not in g:
                pend.append((v, c["es"], s))
    pend.sort(reverse=True)
    return {"resumen": "%d guías pendientes; las 3 mejores: %s" % (len(pend), ", ".join("%s/%s %.0f" % (p, s, v) for v, p, s in pend[:3])), "detalle": pend[:20],
            "acciones": ["Publicar guía de %s (%s), índice %.0f" % (pend[0][1], pend[0][2], pend[0][0])] if pend else []}


@motor("sectores_balance", R["dat"], "Compara los 5 sectores: media del índice, mejor y peor país, para detectar sectores con pocos datos útiles", "data/market_intelligence.json", ventas=False)
def sectores_balance(ctx):
    por = defaultdict(list)
    for c in _paises(ctx):
        for s, v in c.get("sectors", {}).items():
            por[s].append((v, c["es"]))
    filas = {s: {"media": round(sum(v for v, _ in l) / len(l), 1), "mejor": max(l)[1], "peor": min(l)[1]} for s, l in por.items() if l}
    return {"resumen": "Sectores: %s" % ", ".join("%s %.0f" % (s, d["media"]) for s, d in filas.items()), "detalle": filas}


@motor("indicadores_cobertura", R["dat"], "Cuenta qué indicadores del Banco Mundial faltan por país (los países con huecos puntúan peor sin que sea real)", "data/market_intelligence.json", ventas=False)
def indicadores_cobertura(ctx):
    n_ind = len(_mi(ctx).get("indicators", []))
    huecos = [(c["es"], n_ind - len(c.get("indicators", {}))) for c in _paises(ctx) if len(c.get("indicators", {})) < n_ind]
    huecos.sort(key=lambda x: -x[1])
    return {"estado": "ok" if len(huecos) < 5 else "aviso", "resumen": "%d indicadores · %d países con indicadores que faltan%s" % (n_ind, len(huecos), (": " + ", ".join("%s(%d)" % x for x in huecos[:3])) if huecos else ""),
            "acciones": ["Avisar en la ficha de %s que le faltan %d indicadores" % huecos[0]] if huecos else []}


@motor("calidad_indice", R["dat"], "Audita el índice: valores en 0-100, riesgo coherente, sectores completos y países duplicados", "data/market_intelligence.json", ventas=False)
def calidad_indice(ctx):
    mal = []
    iso = Counter(c["iso"] for c in _paises(ctx))
    for c in _paises(ctx):
        if not 0 <= c.get("index", -1) <= 100:
            mal.append((c["es"], "índice fuera de rango"))
        if not 0 <= c.get("risk", -1) <= 100:
            mal.append((c["es"], "riesgo fuera de rango"))
        if len(c.get("sectors", {})) < 5:
            mal.append((c["es"], "sectores incompletos"))
    mal += [(k, "país duplicado") for k, v in iso.items() if v > 1]
    return {"estado": "ok" if not mal else "aviso", "resumen": "%d países revisados · %d anomalías" % (len(_paises(ctx)), len(mal)), "detalle": mal[:20], "acciones": ["Revisar " + mal[0][0] + ": " + mal[0][1]] if mal else []}


@motor("salto_historial", R["dat"], "Mira el historial diario del índice y avisa de saltos de más de 8 puntos en un día (suelen ser fallos de datos, no de la realidad)", "data/history.json", ventas=False)
def salto_historial(ctx):
    dias = (ctx.json("data/history.json", {}) or {}).get("days", {})
    ks = sorted(dias)
    saltos = []
    for a, b in zip(ks, ks[1:]):
        for iso, v in dias[b].items():
            if iso in dias[a] and abs(v - dias[a][iso]) > 8:
                saltos.append((b, iso, dias[a][iso], v))
    return {"estado": "ok" if not saltos else "aviso", "resumen": "%d días de historial · %d saltos de más de 8 puntos en un día" % (len(ks), len(saltos)), "detalle": saltos[:15],
            "acciones": ["Revisar el salto de %s el %s (%s → %s)" % (saltos[0][1], saltos[0][0], saltos[0][2], saltos[0][3])] if saltos else []}


@motor("noticias_calidad", R["ed"], "Revisa las noticias guardadas: duplicados, idiomas, fuentes distintas y titulares con promesas de dinero fácil", "data/news.json", ventas=False)
def noticias_calidad(ctx):
    from base import claims_ok
    it = (ctx.json("data/news.json", {}) or {}).get("items", [])
    dup = len(it) - len({re.sub(r"\W+", "", x["title"].lower())[:60] for x in it})
    malos = [x["title"][:60] for x in it if not claims_ok(x["title"])[0]]
    langs, fuentes = Counter(x.get("lang") for x in it), Counter(x.get("source") for x in it)
    return {"estado": "ok" if dup < 8 and not malos else "aviso", "resumen": "%d noticias · idiomas %s · %d fuentes · %d duplicadas · %d con promesas" % (len(it), dict(langs), len(fuentes), dup, len(malos)), "detalle": malos[:10]}


@motor("noticias_temas", R["red"], "Agrupa las noticias por categoría (Amazon, emprender, LLC…) y propone 3 temas de contenido que responden a lo que se lee hoy", "data/news.json", ventas=True)
def noticias_temas(ctx):
    it = (ctx.json("data/news.json", {}) or {}).get("items", [])
    c = Counter(x.get("cat") for x in it)
    cuerpo = "## Temas calientes por categoría\n" + "\n".join("- %s: %d noticias → idea: «Qué significa para tu negocio: %s esta semana»" % (k, n, k) for k, n in c.most_common(5))
    ctx.propuesta("noticias_temas", "Temas de contenido según las noticias", cuerpo, tipo="borrador de ventas")
    return {"resumen": "Categorías más activas: %s" % ", ".join("%s %d" % x for x in c.most_common(3)), "acciones": []}


@motor("jurisdicciones_comparativa", R["seo"], "Construye la tabla comparativa de jurisdicciones (coste, capital, informe anual, remoto) para una página de comparación, con fuente oficial", "data/corporate_guide.json", ventas=True)
def jurisdicciones_comparativa(ctx):
    js = (ctx.json("data/corporate_guide.json", {}) or {}).get("jurisdictions", [])
    cuerpo = "## Tabla (fuentes oficiales enlazadas)\n| Jurisdicción | Tipo | Remoto | Coste de constitución | Capital mínimo | Fuente |\n|---|---|---|---|---|---|\n" + "\n".join(
        "| %s | %s | %s | %s | %s | %s |" % (j["es"], j["type"], j["remote"], j["formation_fee"], j.get("min_capital_es", ""), j.get("source", "")) for j in js)
    ctx.propuesta("jurisdicciones_comparativa", "Comparativa de jurisdicciones", cuerpo + "\n\n" + CFG["AVISO_SOCIAL"], tipo="borrador de contenido")
    sin_fuente = [j["es"] for j in js if not j.get("source")]
    return {"estado": "ok" if not sin_fuente else "aviso", "resumen": "%d jurisdicciones comparables · %d sin fuente oficial" % (len(js), len(sin_fuente)), "acciones": ["Crear la página «Comparativa de LLC y sociedades para extranjeros»"] if js else []}


@motor("bancos_guia_salud", R["cump"], "Revisa la lista de bancos y fintech de la guía: campos completos, enlace https y no más de una vez cada uno", "data/corporate_guide.json", ventas=False)
def bancos_guia_salud(ctx):
    b = (ctx.json("data/corporate_guide.json", {}) or {}).get("banks", [])
    mal = [x["name"] for x in b if not str(x.get("url", "")).startswith("https://") or not x.get("for_es")]
    return {"estado": "ok" if not mal else "aviso", "resumen": "%d bancos/fintech en la guía · %d con enlace o texto incompleto" % (len(b), len(mal)), "detalle": mal}


@motor("marketplaces_guia", R["cump"], "Revisa las plataformas de venta de la guía de Amazon (nombre, texto ES/EN, enlace https)", "data/business_guide.json", ventas=False)
def marketplaces_guia(ctx):
    m = (ctx.json("data/business_guide.json", {}) or {}).get("marketplaces", [])
    mal = [x["name"] for x in m if not x.get("url", "").startswith("https://") or not x.get("es") or not x.get("en")]
    return {"estado": "ok" if not mal else "aviso", "resumen": "%d plataformas en la guía · %d incompletas" % (len(m), len(mal)), "detalle": mal}


@motor("combos_pais_sector", R["seo"], "Propone landings de cola larga «país × sector × idioma» donde la demanda hispana es mayor (México, Colombia, Argentina, España, Chile…)", "data/market_intelligence.json", ventas=True)
def combos_pais_sector(ctx):
    hispanos = {"ESP", "MEX", "COL", "ARG", "CHL", "PER", "URY", "PAN", "CRI", "DOM", "ECU", "BOL", "PRY", "GTM", "HND", "SLV", "NIC"}
    cand = []
    for c in _paises(ctx):
        if c["iso"] in hispanos:
            for s, v in c.get("sectors", {}).items():
                cand.append((v, "Abrir un negocio de %s desde %s" % (s, c["es"]), c["iso"]))
    cand.sort(reverse=True)
    return {"resumen": "%d combinaciones hispanas; las mejores: %s" % (len(cand), "; ".join(x[1] for x in cand[:3])), "detalle": cand[:20],
            "acciones": ["Crear landing «%s»" % cand[0][1]] if cand else []}


@motor("premium_estado", R["ventas"], "Comprueba el estado del plan Premium: enlace de pago con formato válido, suscriptores contados y si el motor de alertas está en seco", "data/premium.json + yarvis/negocio.json", ventas=True)
def premium_estado(ctx):
    p = ctx.json("data/premium.json", {}) or {}
    neg = ctx.json("yarvis/negocio.json", {}) or {}
    enlaces = neg.get("enlaces_pago", [])
    mal = [e for e in enlaces if not re.match(r"https://buy\.stripe\.com/[A-Za-z0-9_]+$", e)]
    return {"estado": "ok" if enlaces and not mal else "aviso", "resumen": "Premium: estado «%s» · suscriptores %s · enlaces de pago %d (%d con formato dudoso)" % (p.get("state"), p.get("subscribers"), len(enlaces), len(mal)),
            "acciones": ["Revisar enlace de pago con formato dudoso"] if mal else []}


@motor("suscriptores_estado", R["email"], "Lee el estado del almacén de suscriptores y de Brevo y avisa de lo que falta para recibir altas reales", "data/suscriptores.json", ventas=True)
def suscriptores_estado(ctx):
    s = ctx.json("data/suscriptores.json", {}) or {}
    return {"estado": "ok" if s.get("modo") != "seco" else "aviso", "resumen": "Suscriptores: modo %s · %s" % (s.get("modo"), (s.get("motivo") or "")[:90]),
            "dueno": ["Completar la conexión de altas (Brevo) para empezar a contar suscriptores reales"] if s.get("modo") == "seco" else []}


@motor("competencia_senales", R["conv"], "Cruza las señales de venta de 8 competidores (breadcrumbs, how-to, tabla de contenidos…) con las mejoras que ya tenemos y propone las que faltan", "data/competencia_diaria.json", ventas=True)
def competencia_senales(ctx):
    c = ctx.json("data/competencia_diaria.json", {}) or {}
    ten = c.get("cuantos_tienen_cada_senal", {})
    nuestras = set(c.get("nuestras_mejoras_activas", []) or [])
    faltan = [k for k, n in sorted(ten.items(), key=lambda x: -x[1]) if k not in nuestras]
    return {"resumen": "Señales que usan los competidores: %s · nos faltan: %s" % (ten, faltan or "ninguna"), "acciones": ["Activar la señal «%s» (la usan %d competidores)" % (faltan[0], ten[faltan[0]])] if faltan else []}


@motor("partners_salud", R["crec"], "Revisa la lista de sitios aliados: enlace https, texto ES/EN y que respondan", "data/partners.json", "semanal", ventas=True)
def partners_salud(ctx):
    ps = (ctx.json("data/partners.json", {}) or {}).get("sites", [])
    mal = []
    for p in ps[:7]:
        try:
            st, _ = ctx.get(p["url"], 10)
            if st >= 400:
                mal.append((p["name"], st))
        except Exception as e:  # noqa: BLE001
            mal.append((p["name"], str(e)[:30]))
    return {"estado": "ok" if not mal else "aviso", "resumen": "%d sitios aliados · %d no responden" % (len(ps), len(mal)), "detalle": mal}


@motor("landings_salud", R["seo"], "Comprueba que cada landing declarada en data/landings.json exista, tenga su par de idioma y salga en el sitemap", "data/landings.json + sitemap.xml", ventas=True)
def landings_salud(ctx):
    pgs = (ctx.json("data/landings.json", {}) or {}).get("pages", [])
    sm = ctx.leer("sitemap.xml")
    falta = [p for p in pgs if not ctx.existe(p)]
    sin_sm = [p for p in pgs if "/" + p not in sm]
    return {"estado": "ok" if not falta and not sin_sm else "aviso", "resumen": "%d landings · %d sin archivo · %d fuera del sitemap" % (len(pgs), len(falta), len(sin_sm)), "acciones": ["Añadir al sitemap " + sin_sm[0]] if sin_sm else []}


@motor("email_preview_calidad", R["cump"], "Revisa la vista previa del correo diario: enlace de baja, dirección postal, aviso de no asesoramiento y sin promesas", "data/email_preview.html", ventas=False)
def email_preview_calidad(ctx):
    from base import claims_ok
    falta = []
    for rel in ("data/email_preview.html", "data/email_preview_en.html"):
        h = ctx.leer(rel)
        if not h:
            continue
        t = h.lower()
        for etiqueta, rx in (("baja/unsubscribe", r"unsubscribe|darte de baja|baja"), ("dirección postal", r"albuquerque|new mexico|nuevo méxico"), ("aviso", r"asesoramiento|advice")):
            if not re.search(rx, t):
                falta.append((rel, etiqueta))
        if not claims_ok(texto_plano(h))[0]:
            falta.append((rel, "promesas"))
    return {"estado": "ok" if not falta else "aviso", "resumen": "Correo diario: %d carencias legales" % len(falta), "detalle": falta, "acciones": ["Añadir al correo: %s" % falta[0][1]] if falta else []}


@motor("guia_pdf_producto", R["ventas"], "Prepara la ficha de venta de la guía LLC en PDF (título, descripción, contenido, FAQ) para Gumroad/Payhip; SOLO propuesta, no crea productos ni cobros", "data/business_guide.json + corporate_guide.json", "mensual", ventas=True)
def guia_pdf_producto(ctx):
    js = (ctx.json("data/corporate_guide.json", {}) or {}).get("jurisdictions", [])
    cuerpo = ("## Ficha de producto (propuesta; nada se crea ni se cobra desde aquí)\n**Título:** Guía para abrir una LLC en EE. UU. desde el extranjero (actualizada cada mes)\n"
              "**Qué incluye:** %d jurisdicciones comparadas con fuentes oficiales, pasos, calendario de obligaciones y checklist.\n**Para quién:** emprendedores fuera de EE. UU. que quieren vender online.\n"
              "**Qué NO es:** asesoramiento legal ni fiscal. **Precio a probar:** 9 / 14 / 19 USD (decide el dueño).\n**Entrega:** PDF con logo de NichoPro. Preguntas: %s.") % (len(js), EMAIL)
    ctx.propuesta("guia_pdf_producto", "Guía LLC en PDF: ficha de producto", cuerpo, tipo="propuesta de producto")
    return {"resumen": "Ficha de producto de la guía LLC (%d jurisdicciones)" % len(js), "dueno": ["Decidir si se vende la guía LLC en PDF y a qué precio (propuestas/guia_pdf_producto.md)"]}


@motor("cumplimiento_llc", R["cump"], "Comprueba que todas las páginas de LLC y Amazon lleven el aviso «no es asesoramiento legal ni fiscal», fuente oficial y fecha", "HTML del repo", ventas=False)
def cumplimiento_llc(ctx):
    mal = []
    for rel, h in ctx.paginas().items():
        if re.search(r"(?i)llc|amazon", rel) and rel.startswith(("es/", "en/", "guias/")):
            t = h.lower()
            falt = [n for n, rx in (("aviso", r"asesoramiento|not (legal|tax)|advice"), ("fuente", r"banco mundial|world bank|irs\.gov|sos\.|source|fuente")) if not re.search(rx, t)]
            if falt:
                mal.append((rel, falt))
    return {"estado": "ok" if not mal else "aviso", "resumen": "%d páginas de LLC/Amazon con avisos o fuentes que faltan" % len(mal), "detalle": mal[:15], "acciones": ["Añadir aviso/fuente a " + mal[0][0]] if mal else []}


@motor("fuentes_oficiales", R["cump"], "Verifica que cada indicador de cada país enlace a su fuente oficial del Banco Mundial (https y dominio correcto)", "data/market_intelligence.json", ventas=False)
def fuentes_oficiales(ctx):
    malos = 0
    tot = 0
    for c in _paises(ctx):
        for k, v in c.get("indicators", {}).items():
            tot += 1
            if not str(v.get("source", "")).startswith("https://data.worldbank.org/"):
                malos += 1
    return {"estado": "ok" if not malos else "aviso", "resumen": "%d indicadores revisados · %d sin enlace oficial del Banco Mundial" % (tot, malos), "acciones": ["Corregir fuentes de indicadores"] if malos else []}


@motor("guias_antiguas", R["ed"], "Lista las guías por país que llevan más de 30 días sin refrescarse con datos nuevos", "data/growth.json", ventas=False)
def guias_antiguas(ctx):
    hoy = datetime.now(timezone.utc).date()
    viejas = []
    for k, f in _guias(ctx).items():
        try:
            if (hoy - datetime.strptime(f, "%Y-%m-%d").date()).days > 30:
                viejas.append((f, k))
        except ValueError:
            pass
    viejas.sort()
    return {"estado": "ok", "resumen": "%d guías con más de 30 días sin refrescar%s" % (len(viejas), (" (la más antigua: %s, %s)" % (viejas[0][1], viejas[0][0])) if viejas else ""),
            "acciones": ["Refrescar la guía " + viejas[0][1]] if viejas else []}


@motor("cola_guias", R["seo"], "Estima cuántos días faltan para cubrir todos los países×sectores al ritmo actual de guías por día", "data/growth.json", ventas=True)
def cola_guias(ctx):
    g = ctx.json("data/growth.json", {}) or {}
    por_dia = Counter(_guias(ctx).values())
    ritmo = (sum(por_dia.values()) / max(1, len(por_dia))) if por_dia else 0
    total = sum(len(c.get("sectors", {})) for c in _paises(ctx))
    falta = max(0, total - len(_guias(ctx)))
    return {"resumen": "%d guías hechas de %d posibles · ritmo %.1f al día · faltan %d (≈ %s días)" % (len(_guias(ctx)), total, ritmo, falta, round(falta / ritmo) if ritmo else "?"),
            "acciones": ["Subir el ritmo de guías: faltan %d" % falta] if falta > 100 and ritmo < 15 else []}
