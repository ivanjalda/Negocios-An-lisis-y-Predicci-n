# -*- coding: utf-8 -*-
"""Perfil del negocio: NichoPro (nichopro.com). Equipo Atlas. Solo este negocio."""
MARCA = "NichoPro"
EQUIPO = "Atlas"
EQUIPO_FIRMA = "Equipo Atlas · NichoPro"
JEFE_EQUIPO = "Jefatura de Atlas"
DIRECCION_TXT = "ALTAIR (Dirección de Producto, Contenido y Portafolio)"
SITE = "https://nichopro.com"
EMAIL = "info@nichopro.com"
REPO = "ivanjalda/Negocios-An-lisis-y-Predicci-n"

MODULOS = ["m_comun", "m_ventas_comun", "m_nichopro", "m_capa"]

REGLAS_IA = ("Eres parte del equipo de NichoPro, inteligencia de negocio global con datos oficiales del Banco Mundial y un Índice de Viabilidad por país y sector, para emprendedores en el extranjero. "
             "Contenido informativo: NO es asesoramiento legal, fiscal, financiero ni de inversión. PROHIBIDO: prometer ingresos, éxito o rentabilidad; garantizar trámites o aprobaciones; "
             "inventar cifras, tarifas o plazos; decir que una jurisdicción es 'la mejor' sin criterio y fecha; consejos personalizados. Usa solo los datos que se te dan y cita la fuente. Tono claro, serio y positivo.")

R = {"seo": "Jefa de SEO y Guías por País", "ed": "Editor de Inteligencia de Negocio", "ing": "Ingeniería Web", "cump": "Cumplimiento y Fuentes",
     "dat": "Analista de Datos del Índice", "red": "Responsable de Redes", "email": "Responsable de Email y Telegram", "conv": "Analista de Conversión",
     "crec": "Jefe de Crecimiento", "ventas": "Jefe de Suscripciones Premium"}

ROLES = {
    R["dat"]: {"persona": "Vigila que el Índice de Viabilidad se calcule con datos oficiales completos, sin saltos raros ni países a medias.", "obsesion": "Que cada cifra tenga fuente y fecha.", "kpis": "países cubiertos, indicadores completos, saltos anómalos = 0"},
    R["seo"]: {"persona": "Convierte búsquedas de emprendedores («abrir LLC desde España», «mejores países para emprender») en guías por país y sector útiles y bilingües.", "obsesion": "Una guía honesta para cada combinación país × sector con demanda.", "kpis": "guías publicadas, brechas cerradas, errores técnicos = 0"},
    R["ed"]: {"persona": "Cuida que las guías, los informes y las noticias de negocio enseñen y no prometan.", "obsesion": "Fuente visible, fecha visible y aviso de que no es asesoramiento.", "kpis": "guías al día, contenido delgado = 0, frescura"},
    R["crec"]: {"persona": "Capta emprendedores hispanos y anglosajones con recursos gratuitos y alianzas, sin promesas.", "obsesion": "Crecer con datos oficiales como argumento.", "kpis": "registros en alertas, premium, alianzas"},
    R["email"]: {"persona": "Escribe los correos, el resumen y los avisos de Telegram que el dueño aprueba.", "obsesion": "Cada mensaje aporta un dato útil o no se envía.", "kpis": "suscriptores, aperturas, clics, bajas"},
    R["red"]: {"persona": "Prepara hilos, carruseles y guiones con el ranking del día; todo pasa por el veto «No publicar».", "obsesion": "Imágenes reales con el logo; nada de renders planos ni promesas.", "kpis": "piezas aprobadas, guardados, clics"},
    R["conv"]: {"persona": "Mide las páginas como un emprendedor escéptico y propone pruebas de titulares y botones.", "obsesion": "Que quede claro qué es gratis, qué es Premium y qué NO es NichoPro.", "kpis": "puntuación de conversión, pruebas lanzadas"},
    R["ventas"]: {"persona": "Responsable de convertir lectores en suscriptores Premium (alertas) y de la guía LLC en PDF; nunca toca precios ni Stripe por su cuenta.", "obsesion": "Valor claro antes de cobrar.", "kpis": "altas gratis→Premium, bajas, guía vendida"},
    R["cump"]: {"persona": "Guardián de las reglas: aviso de no asesoramiento visible, fuentes citadas, sin promesas y sin datos personales en un repo público.", "obsesion": "Cero promesas de éxito y cero datos privados a la vista.", "kpis": "incumplimientos = 0, avisos presentes"},
    R["ing"]: {"persona": "Mantiene la web rápida, accesible y sin enlaces rotos, a coste cero.", "obsesion": "Que todo cargue rápido y nada devuelva error.", "kpis": "enlaces rotos = 0, peso de página, ejecuciones en verde"},
}
ROLES_INTRO = "Roles del equipo Atlas. Reportan a ALTAIR mediante INFORME_AL_DIRECTOR.md. NichoPro vende suscripción Premium (alertas) y una guía LLC en PDF; el resto es gratis."
ROL_DE = {}

NECESITA_DUENO = [
    "Aprobar (o descartar) las propuestas de precio, correos y redes en `propuestas/`; nada de eso se aplica solo.",
    "Si se quiere vender la guía LLC en PDF: decidir plataforma (Gumroad/Payhip/Stripe) y precio; la ficha ya está en `propuestas/guia_pdf_producto.md`.",
    "Cuentas gratuitas por abrir para crecer: Product Hunt, directorios de herramientas para emprendedores y comunidades (las fichas ya están en `propuestas/`).",
]

PERFIL = {"SITE": SITE, "EQUIPO_FIRMA": EQUIPO_FIRMA, "ROL_DE": ROL_DE, "REGLAS_IA": REGLAS_IA, "MARCA": MARCA, "EMAIL": EMAIL}

CFG = {
    "MARCA": MARCA,
    "DESCRIPCION": "NichoPro ofrece inteligencia de negocio global con datos oficiales del Banco Mundial: Índice de Viabilidad por país y sector, guías para abrir una LLC en EE. UU. desde el extranjero y para vender en Amazon.",
    "SKIP": ("googleca", "kit", "tests", "asistente", "cloudflare", "assets"),
    "ALT_PREFIXES": ("es/", "en/", "guias/", "informes/"),
    "DISC_RE": r"asesoramiento|not (legal|tax|financial)|no sustituye|informativ|consult a (qualified|professional)|consulta (con )?un (profesional|abogado|asesor)",
    "DISC_DESC": "Comprueba que cada guía o informe lleve el aviso «no es asesoramiento legal, fiscal ni de inversión» y la fuente de los datos",
    "CLAIMS_EXTRA": [r"ingresos garantizados", r"guaranteed (income|profit|success|approval)", r"[eé]xito (asegurado|garantizado)", r"seguro que (ganas|ganar[aá]s|aprueban)", r"sin (ning[uú]n )?impuesto(s)?\b(?! federal)", r"pay (zero|no) taxes", r"aprobaci[oó]n garantizada"],
    "CLAIMS_DESC": "Rastrea páginas y datos en busca de promesas de éxito, ingresos, aprobaciones o impuestos «cero» que no se puedan cumplir",
    "LEGAL_FILES": ["legal.html"],
    "LEGAL_LINK_RE": r"legal",
    "KEY_PAGES": ["index.html", "es/mejores-paises-para-emprender.html", "en/best-countries-to-start-a-business.html", "es/llc-estados-unidos-extranjero.html", "en/us-llc-non-resident.html",
                  "es/vender-en-amazon-usa-desde-fuera.html", "en/sell-on-amazon-us-from-abroad.html", "es/mejor-estado-para-abrir-llc.html", "en/best-state-to-form-llc.html"],
    "UPTIME": ["/", "/es/mejores-paises-para-emprender.html", "/en/best-countries-to-start-a-business.html", "/en/us-llc-non-resident.html", "/data/market_intelligence.json", "/sitemap.xml", "/legal.html", "/feed.xml"],
    "JSON_EDAD_MAX": 3,
    "MIN_PALABRAS": 120,
    "HASHTAGS": "#emprender #LLC #negocios #startup #ecommerce",
    "TABLERO": "Emprender en el extranjero",
    "AVISO_SOCIAL": "Datos oficiales del Banco Mundial, con fines informativos: no es asesoramiento legal, fiscal ni de inversión.",
    "AVISO_IA": "Cita siempre la fuente (Banco Mundial) y la fecha; no es asesoramiento legal, fiscal ni de inversión.",
    "AVISO_PAG": "aviso de no asesoramiento legal/fiscal y fuente del Banco Mundial",
    "FUENTE_DATOS": "data/market_intelligence.json (Banco Mundial)",
    "CTA_TXT": "Mira el ranking de hoy en NichoPro",
    "POR_QUE": "Porque elegir país y estructura con datos oficiales evita errores caros al empezar.",
    "COMO": "con 20 indicadores oficiales del Banco Mundial ponderados por sector",
    "LIMITE": "Es un índice informativo: no sustituye a un abogado ni a un asesor fiscal.",
    "APRENDIDO": "los datos oficiales ayudan a empezar, pero cada caso necesita un profesional.",
    "GANCHOS": ["{t}: ¿merece la pena según los datos?", "El país que sube en el Índice de Viabilidad: {t}", "Antes de abrir tu LLC mira esto sobre {t}", "{d}: lo que dicen los datos oficiales"],
    "FOROS": ["r/entrepreneur (leer normas)", "r/ecommerce (leer normas)", "Quora", "r/Emprendedores y foros de LLC (leer normas)"],
    "PREGUNTA": "¿Puedo abrir una LLC en EE. UU. siendo extranjero?",
    "LEAD_MAGNETS": ["Checklist «abrir mi LLC desde fuera de EE. UU.» en 12 pasos (PDF con logo)", "Tabla comparativa de estados para una LLC (Nuevo México, Wyoming, Delaware, Florida) con costes y plazos oficiales", "Plantilla de plan de negocio de una página con el Índice de Viabilidad de tu país", "Calendario anual de obligaciones de una LLC con propietario extranjero (con fuentes oficiales)"],
    "SOCIOS": ["Blogs y canales de emprendimiento hispano", "Newsletters de ecommerce y Amazon FBA", "Comunidades de nómadas digitales y expatriados", "Asesorías independientes que quieran un recurso gratuito con datos (siempre con aviso de no asesoramiento)", "Creadores de contenido sobre negocios online"],
    "ANGULOS_PRENSA": ["«El Índice de Viabilidad: datos oficiales del Banco Mundial para elegir dónde emprender»", "«Qué países suben y bajan cada semana para emprender»", "«Cómo abrir una LLC desde el extranjero: costes oficiales comparados»"],
    "DIRECTORIOS": ["Product Hunt", "AlternativeTo", "SaaSHub", "BetaList", "Indie Hackers", "Directorios de recursos para emprendedores", "Listas «awesome» de datos abiertos"],
    "BACKLINKS": ["Listados de recursos para emprendedores y nómadas digitales", "Blogs de ecommerce con sección «herramientas»", "Universidades y bibliotecas con guías de emprendimiento", "Medios de negocios con sección de datos"],
    "ALIANZAS": ["Comunidades de emprendedores hispanos en Telegram y Discord", "Aceleradoras y espacios de coworking", "Cámaras de comercio y asociaciones de emprendedores"],
    "TEMA_MAIL": "emprender en el extranjero con datos oficiales",
    "RECURSO": "un ranking diario de países con datos oficiales del Banco Mundial",
    "RECOMPENSA": "un mes de alertas Premium gratis",
    "PLAN": {"nombre": "Plan Premium (alertas)", "precio": 5, "moneda": "EUR"},
    "CALENDARIO": [("01-02", "Año nuevo, negocio nuevo", "Guía de por dónde empezar con datos"), ("04-15", "Plazo habitual del Formulario 5472 / 1120 (LLC con propietario extranjero)", "Recordatorio con fuente oficial (IRS)"),
                   ("05-01", "Plazo del informe anual de Florida", "Guía LLC Florida"), ("06-01", "Impuesto anual de LLC en Delaware", "Comparativa de estados"), ("07-15", "Amazon Prime Day", "Guía de vender en Amazon USA desde fuera"),
                   ("10-15", "Preparar la temporada alta de ecommerce", "Checklist para vendedores"), ("11-27", "Black Friday", "Qué vender: datos"), ("12-28", "Balance del año y objetivos", "Ranking anual de países")],
    "FAQ_BASE": [("¿NichoPro es asesoramiento legal o fiscal?", "No. Es información con datos oficiales; para tu caso consulta con un abogado o asesor fiscal cualificado.", ["no es asesoramiento", "not legal", "no constituyen asesoramiento"]),
                 ("¿De dónde salen los datos?", "Del Banco Mundial (World Bank Open Data), actualizados cada día; cada indicador enlaza a su fuente.", ["banco mundial", "world bank"]),
                 ("¿Qué es el Índice de Viabilidad?", "Una puntuación de 0 a 100 por país y sector que combina 20 indicadores oficiales ponderados por sector.", ["índice de viabilidad", "viability index"]),
                 ("¿Qué incluye el plan Premium?", "Alertas de cambios en el ranking por Telegram. El resto de la web es gratuita.", ["premium"]),
                 ("¿Puedo abrir una LLC en EE. UU. siendo extranjero?", "En general sí, en varios estados y de forma remota; las obligaciones fiscales dependen de tu caso. Consulta las guías y a un profesional.", ["llc"])],
    "KEYWORDS": [{"q": "how to open an llc as a non resident", "lang": "en"}, {"q": "best state to form an llc", "lang": "en"}, {"q": "abrir llc en florida desde españa", "lang": "es"}, {"q": "vender en amazon usa desde españa", "lang": "es"}, {"q": "best countries to start a business 2026", "lang": "en"},
                 {"q": "llc vs sociedad limitada", "lang": "es"}, {"q": "form 5472 non resident llc", "lang": "en"}, {"q": "ein para no residentes", "lang": "es"}, {"q": "cuenta bancaria llc sin residir en eeuu", "lang": "es"}, {"q": "mercury vs wise llc", "lang": "en"},
                 {"q": "registered agent cost llc", "lang": "en"}, {"q": "amazon fba from abroad", "lang": "en"}, {"q": "mejores países para emprender 2026", "lang": "es"}, {"q": "mejor país para ecommerce", "lang": "es"}, {"q": "índice de viabilidad de negocio por país", "lang": "es"},
                 {"q": "new mexico llc non resident", "lang": "en"}, {"q": "wyoming llc para extranjeros", "lang": "es"}, {"q": "negocios online sin inversión", "lang": "es"}, {"q": "business viability index by country", "lang": "en"}],
}


def TEMAS(ctx):
    """Datos reales de hoy: oportunidades del Índice de Viabilidad y movimientos del ranking (data/*.json de este repo)."""
    out = []
    mi = ctx.json("data/market_intelligence.json", {}) or {}
    for o in (mi.get("top_opportunities") or [])[:16]:
        out.append({"t": "%s en %s" % (o.get("sector_es", ""), o.get("country_es", "")), "d": "Índice de Viabilidad %s/100 (Banco Mundial)" % o.get("score"), "u": "/es/mejores-paises-para-emprender.html"})
    tr = ctx.json("data/trends.json", {}) or {}
    for r in (tr.get("risers") or [])[:5]:
        out.append({"t": "%s sube en el ranking" % r.get("es", ""), "d": "de %s a %s puntos desde %s" % (r.get("before"), r.get("now"), tr.get("compared_with", "")), "u": "/es/mejores-paises-para-emprender.html"})
    for r in (tr.get("fallers") or [])[:3]:
        out.append({"t": "%s baja en el ranking" % r.get("es", ""), "d": "de %s a %s puntos" % (r.get("before"), r.get("now")), "u": "/es/mejores-paises-para-emprender.html"})
    return out


def _l(id, rol, desc, fuente, freq, estado="activo", ventas=False):
    return {"id": id, "rol": rol, "desc": desc, "fuente": fuente, "freq": freq, "estado": estado, "ventas": ventas}


LEGACY = [
    _l("indice_viabilidad", R["dat"], "Calcula el Índice de Viabilidad de 87 países con datos del Banco Mundial (biz_engine.py)", "World Bank Open Data", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("noticias_negocio", R["ed"], "Noticias de negocio ES/EN con su fuente cada hora (news_engine.py)", "RSS y Google News", "cada hora (noticias.yml)"),
    _l("mejora_diaria", R["seo"], "Informes diarios y mejoras de la web (improve_engine.py)", "datos propios", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("guias_por_pais", R["seo"], "Publica guías por país y sector (228 hoy) (growth_engine.py)", "índice + plantillas", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("landings", R["seo"], "Mantiene las landings de LLC, Amazon y emprender (landing_engine.py)", "datos propios", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("mantenimiento_web", R["ing"], "Revisa enlaces y arregla la web (maintenance_engine.py)", "web + repo", "2 veces al día (biz_engine.yml)"),
    _l("control_calidad", R["cump"], "Control de calidad de la web antes de publicar (control_engine.py)", "HTML del repo", "2 veces al día (biz_engine.yml)"),
    _l("premium_alertas", R["ventas"], "Gestiona las alertas Premium por Telegram (premium_engine.py)", "Telegram + estado premium", "2 veces al día (biz_engine.yml)", "activo si hay Telegram", ventas=True),
    _l("avisos_telegram", R["email"], "Avisos de cambios en el ranking por Telegram (telegram_notifier.py)", "Telegram", "2 veces al día (biz_engine.yml)", "activo si hay Telegram", ventas=True),
    _l("publicacion_diaria", R["red"], "Prepara la publicación del día con veto de 2 h (social_posts.py)", "datos del día", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("publicar_redes", R["red"], "Publica en redes lo aprobado o sin veto (publicar_redes.py)", "Meta + Telegram", "cada hora (social-publicar.yml)", "activo si hay token", ventas=True),
    _l("guia_llc_pdf", R["ventas"], "Genera cada mes la guía de LLC en PDF (producto de pago, no se publica) (guia_llc_pdf.py)", "business_guide + corporate_guide", "mensual (guia-pdf.yml)", ventas=True),
    _l("competencia_semanal", R["conv"], "Estudio semanal de señales de venta de la competencia (competencia.py)", "páginas públicas", "semanal (semanal.yml)", ventas=True),
    _l("competencia_diaria", R["conv"], "Enciende y comprueba mejoras que usa la competencia (competencia_diaria.py)", "8 competidores", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("accesibilidad_web", R["ing"], "Puntuación y arreglos de accesibilidad (accesibilidad.py)", "HTML del repo", "2 veces al día (biz_engine.yml)"),
    _l("rendimiento_web", R["ing"], "Mide el peso de las páginas frente al límite (rendimiento.py)", "HTML del repo", "2 veces al día (biz_engine.yml)"),
    _l("indexnow", R["seo"], "Avisa a Bing/Yandex de páginas nuevas (indexnow.py)", "IndexNow", "2 veces al día (biz_engine.yml)", ventas=True),
    _l("analitica_semanal", R["conv"], "Resumen semanal de visitas y clics (analitica_semanal.py)", "colector de analítica", "semanal (semanal.yml)"),
    _l("prediccion_semanal", R["dat"], "Previsión semanal sin inventar con pocos datos (prediccion_semanal.py)", "histórico propio", "semanal (semanal.yml)"),
    _l("suscriptores", R["email"], "Recuento de altas de suscriptores (suscriptores.py)", "almacén de altas", "diario (motores-diarios.yml)", "en seco hasta configurar el almacén", ventas=True),
    _l("viralidad", R["red"], "Mide qué publicaciones funcionan (viralidad.py)", "Meta API", "diario (motores-diarios.yml)", "en seco hasta tener publicaciones medidas", ventas=True),
    _l("analitica_inyectada", R["ing"], "Mantiene el colector de analítica en todas las páginas (inyectar_analitica.py)", "HTML del repo", "diario (motores-diarios.yml)"),
    _l("director_yarvis", R["ing"], "Estado del negocio para YARVIS (yarvis/director.py)", "repo + web", "cada 3 h (director-yarvis.yml)"),
]
