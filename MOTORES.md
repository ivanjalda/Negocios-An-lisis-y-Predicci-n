# MOTORES — NichoPro

Equipo **Atlas** (ALTAIR (Dirección de Producto, Contenido y Portafolio)). Total: **106 motores reales** (23 existentes que ya funcionaban + 83 nuevos). Motores nuevos de ventas/captación: 46 de 83 (al menos la mitad: sí). Todos trabajan solo dentro de este negocio.

Los motores nuevos corren juntos en UNA pasada diaria (`motores/ejecutar.py`, workflow `motores.yml`, menos de 4 minutos); los semanales y mensuales rotan solos por día. Los existentes mantienen sus propios workflows.

Reglas: nada de precios, pagos, Stripe, códigos de descuento, correos a clientes ni publicaciones públicas sin aprobación (quedan como PROPUESTA en `propuestas/` o pasan por el aviso de Telegram «🚫 No publicar»). Sin secretos ni datos personales en el repo.

| # | Motor | Rol | Qué hace | Datos | Frecuencia | Ventas | Estado |
|---|---|---|---|---|---|---|---|
| 1 | indice_viabilidad | Analista de Datos del Índice | Calcula el Índice de Viabilidad de 87 países con datos del Banco Mundial (biz_engine.py) | World Bank Open Data | 2 veces al día (biz_engine.yml) | sí | activo |
| 2 | noticias_negocio | Editor de Inteligencia de Negocio | Noticias de negocio ES/EN con su fuente cada hora (news_engine.py) | RSS y Google News | cada hora (noticias.yml) |  | activo |
| 3 | mejora_diaria | Jefa de SEO y Guías por País | Informes diarios y mejoras de la web (improve_engine.py) | datos propios | 2 veces al día (biz_engine.yml) | sí | activo |
| 4 | guias_por_pais | Jefa de SEO y Guías por País | Publica guías por país y sector (228 hoy) (growth_engine.py) | índice + plantillas | 2 veces al día (biz_engine.yml) | sí | activo |
| 5 | landings | Jefa de SEO y Guías por País | Mantiene las landings de LLC, Amazon y emprender (landing_engine.py) | datos propios | 2 veces al día (biz_engine.yml) | sí | activo |
| 6 | mantenimiento_web | Ingeniería Web | Revisa enlaces y arregla la web (maintenance_engine.py) | web + repo | 2 veces al día (biz_engine.yml) |  | activo |
| 7 | control_calidad | Cumplimiento y Fuentes | Control de calidad de la web antes de publicar (control_engine.py) | HTML del repo | 2 veces al día (biz_engine.yml) |  | activo |
| 8 | premium_alertas | Jefe de Suscripciones Premium | Gestiona las alertas Premium por Telegram (premium_engine.py) | Telegram + estado premium | 2 veces al día (biz_engine.yml) | sí | activo si hay Telegram |
| 9 | avisos_telegram | Responsable de Email y Telegram | Avisos de cambios en el ranking por Telegram (telegram_notifier.py) | Telegram | 2 veces al día (biz_engine.yml) | sí | activo si hay Telegram |
| 10 | publicacion_diaria | Responsable de Redes | Prepara la publicación del día con veto de 2 h (social_posts.py) | datos del día | 2 veces al día (biz_engine.yml) | sí | activo |
| 11 | publicar_redes | Responsable de Redes | Publica en redes lo aprobado o sin veto (publicar_redes.py) | Meta + Telegram | cada hora (social-publicar.yml) | sí | activo si hay token |
| 12 | guia_llc_pdf | Jefe de Suscripciones Premium | Genera cada mes la guía de LLC en PDF (producto de pago, no se publica) (guia_llc_pdf.py) | business_guide + corporate_guide | mensual (guia-pdf.yml) | sí | activo |
| 13 | competencia_semanal | Analista de Conversión | Estudio semanal de señales de venta de la competencia (competencia.py) | páginas públicas | semanal (semanal.yml) | sí | activo |
| 14 | competencia_diaria | Analista de Conversión | Enciende y comprueba mejoras que usa la competencia (competencia_diaria.py) | 8 competidores | 2 veces al día (biz_engine.yml) | sí | activo |
| 15 | accesibilidad_web | Ingeniería Web | Puntuación y arreglos de accesibilidad (accesibilidad.py) | HTML del repo | 2 veces al día (biz_engine.yml) |  | activo |
| 16 | rendimiento_web | Ingeniería Web | Mide el peso de las páginas frente al límite (rendimiento.py) | HTML del repo | 2 veces al día (biz_engine.yml) |  | activo |
| 17 | indexnow | Jefa de SEO y Guías por País | Avisa a Bing/Yandex de páginas nuevas (indexnow.py) | IndexNow | 2 veces al día (biz_engine.yml) | sí | activo |
| 18 | analitica_semanal | Analista de Conversión | Resumen semanal de visitas y clics (analitica_semanal.py) | colector de analítica | semanal (semanal.yml) |  | activo |
| 19 | prediccion_semanal | Analista de Datos del Índice | Previsión semanal sin inventar con pocos datos (prediccion_semanal.py) | histórico propio | semanal (semanal.yml) |  | activo |
| 20 | suscriptores | Responsable de Email y Telegram | Recuento de altas de suscriptores (suscriptores.py) | almacén de altas | diario (motores-diarios.yml) | sí | en seco hasta configurar el almacén |
| 21 | viralidad | Responsable de Redes | Mide qué publicaciones funcionan (viralidad.py) | Meta API | diario (motores-diarios.yml) | sí | en seco hasta tener publicaciones medidas |
| 22 | analitica_inyectada | Ingeniería Web | Mantiene el colector de analítica en todas las páginas (inyectar_analitica.py) | HTML del repo | diario (motores-diarios.yml) |  | activo |
| 23 | director_yarvis | Ingeniería Web | Estado del negocio para YARVIS (yarvis/director.py) | repo + web | cada 3 h (director-yarvis.yml) |  | activo |
| 24 | titulos_meta | Jefa de SEO y Guías por País | Audita títulos y descripciones: longitud, vacíos y duplicados en todas las páginas | HTML del repo | diaria |  | aviso |
| 25 | schema_json | Jefa de SEO y Guías por País | Valida que todo el JSON-LD (schema.org) de cada página sea JSON correcto | HTML del repo | diaria |  | ok |
| 26 | hreflang_pares | Jefa de SEO y Guías por País | Comprueba que cada página con hreflang tenga su par recíproco ES/EN y que apunte a una página que existe | HTML del repo | diaria |  | ok |
| 27 | sitemap_cobertura | Jefa de SEO y Guías por País | Compara las páginas del repo con sitemap.xml (faltan, sobran) y valida robots.txt | sitemap.xml + HTML | diaria | sí | ok |
| 28 | enlaces_rotos | Ingeniería Web | Revisa todos los enlaces internos de todas las páginas y lista los que no llevan a ningún archivo | HTML del repo | diaria |  | ok |
| 29 | alt_imagenes | Jefa de SEO y Guías por País | Pone texto alternativo (alt) a las imágenes sin él en las páginas generadas (accesibilidad + SEO de imágenes) | HTML de páginas de contenido | diaria | sí | ok |
| 30 | encabezados | Jefa de SEO y Guías por País | Revisa que cada página tenga un único H1 y que los niveles H2/H3 sigan un orden lógico | HTML del repo | diaria |  | aviso |
| 31 | accesibilidad | Ingeniería Web | Comprueba lo básico de accesibilidad: idioma, viewport, enlaces vacíos y etiquetas de formulario | HTML del repo | diaria |  | ok |
| 32 | contenido_delgado | Editor de Inteligencia de Negocio | Detecta páginas con muy poco texto (riesgo de contenido pobre para Google) y propone ampliarlas | HTML del repo | diaria |  | ok |
| 33 | claims_cumplimiento | Cumplimiento y Fuentes | Rastrea páginas y datos en busca de promesas de éxito, ingresos, aprobaciones o impuestos «cero» que no se puedan cumplir | HTML + JSON del repo | diaria |  | ok |
| 34 | disclaimers | Cumplimiento y Fuentes | Comprueba que cada guía o informe lleve el aviso «no es asesoramiento legal, fiscal ni de inversión» y la fuente de los datos | HTML del repo | diaria |  | ok |
| 35 | secretos_pii | Cumplimiento y Fuentes | Busca claves, tokens y correos personales en un repositorio público (se avisa sin mostrar el valor) | todo el repo | diaria |  | aviso |
| 36 | email_marca | Cumplimiento y Fuentes | Verifica que el contacto visible sea solo el correo de la marca y que no aparezca ningún gmail personal | HTML del repo | diaria |  | ok |
| 37 | uptime_urls | Ingeniería Web | Comprueba que la portada, las páginas clave y los datos respondan 200 desde internet | web pública | diaria |  | ok |
| 38 | actions_salud | Ingeniería Web | Lee las últimas ejecuciones de GitHub Actions de este repo y avisa de las que fallaron en las últimas 24 h | GitHub API | diaria |  | ok |
| 39 | cobertura_legal | Cumplimiento y Fuentes | Comprueba que las páginas legales existan y estén enlazadas en el pie de las páginas principales | HTML del repo | diaria |  | ok |
| 40 | peso_paginas | Ingeniería Web | Mide el peso de páginas, imágenes y JSON públicos y propone aligerar lo que penaliza la carga | archivos del repo | diaria |  | ok |
| 41 | json_publicos_salud | Ingeniería Web | Valida que todos los JSON públicos sean correctos y que sus fechas de «generado» no estén caducadas | *.json del repo | diaria |  | ok |
| 42 | i18n_pares | Jefa de SEO y Guías por País | Comprueba que cada página tenga su equivalente en el otro idioma y que el selector ES/EN lleve a una página real | HTML del repo | diaria |  | aviso |
| 43 | enlaces_externos | Ingeniería Web | Prueba una muestra rotatoria de enlaces externos (fuentes, tiendas, redes) y avisa de los que devuelven error | web pública | semanal |  | ok · último: 2026-12-09 |
| 44 | canonical_og | Jefa de SEO y Guías por País | Revisa canonical, Open Graph y Twitter Card de cada página (así se ve al compartirla en redes y en buscadores) | HTML del repo | diaria | sí | ok |
| 45 | noindex_accidental | Jefa de SEO y Guías por País | Detecta páginas de contenido marcadas noindex por error (se perderían del buscador) | HTML del repo | diaria |  | ok |
| 46 | contenido_mixto | Ingeniería Web | Busca recursos http:// (no seguros) en páginas https, que el navegador bloquea o marca | HTML del repo | diaria |  | ok |
| 47 | paginas_huerfanas | Jefa de SEO y Guías por País | Encuentra páginas a las que no llega ningún enlace interno (Google las encuentra peor) | HTML del repo | diaria |  | ok |
| 48 | duplicados_texto | Editor de Inteligencia de Negocio | Detecta páginas con el mismo texto (contenido duplicado) para evitar que compitan entre sí | HTML del repo | diaria |  | ok |
| 49 | dimensiones_imagen | Ingeniería Web | Comprueba que las imágenes declaren ancho y alto (evita saltos de diseño al cargar) y usen carga diferida | HTML del repo | diaria |  | aviso |
| 50 | favicon_manifest | Ingeniería Web | Comprueba favicon, manifest y página 404 (señales de una web cuidada y de instalación en móvil) | archivos del repo | diaria |  | aviso |
| 51 | organizacion_schema | Jefa de SEO y Guías por País | Comprueba que la portada declare Organization/WebSite (schema.org) con logo, contacto de marca y redes | HTML de la portada | diaria | sí | ok |
| 52 | llms_txt | Jefa de SEO y Guías por País | Publica /llms.txt (guía para buscadores con IA: qué es la marca y sus páginas clave) sin tocar nada más | HTML del repo | diaria | sí | ok |
| 53 | robots_ia | Jefa de SEO y Guías por País | Revisa robots.txt: que permita a Google/Bing y a los rastreadores de IA y declare el sitemap | robots.txt | diaria | sí | ok |
| 54 | mapa_enlaces_internos | Jefa de SEO y Guías por País | Cuenta los enlaces internos que recibe cada página clave y propone enlaces nuevos hacia las que menos reciben | HTML del repo | diaria | sí | ok |
| 55 | sitemap_reparar | Jefa de SEO y Guías por País | Añade al sitemap.xml las páginas publicadas que faltan (solo añade; nunca quita) | sitemap.xml + HTML | diaria | sí | ok |
| 56 | pinterest_pines | Responsable de Redes | Calendario de 7 pines (título, descripción con palabras clave, tablero) con foto real y logo; formato 2:3 | datos propios del negocio | semanal | sí | ok · último: 2026-12-09 |
| 57 | tiktok_ganchos | Responsable de Redes | Guiones de 20-30 s para TikTok/Reels/Shorts con gancho, 3 puntos y cierre; rotan sin repetirse | datos propios + banco de ganchos | semanal (IA) | sí | ok · último: 2026-12-09 |
| 58 | instagram_carruseles | Responsable de Redes | Carruseles de 6 diapositivas (texto por diapositiva + pie con aviso) con capturas reales y logo | datos propios del negocio | semanal | sí | ok · último: 2026-12-09 |
| 59 | youtube_guiones | Responsable de Redes | Guion de vídeo largo (5-7 min) y 3 Shorts con capítulos y descripción optimizada | datos propios + brechas SEO | semanal | sí | ok · último: 2026-12-09 |
| 60 | x_hilos | Responsable de Redes | Hilos de 5 publicaciones para X con el dato del día y enlace a la página que lo explica | datos propios del negocio | semanal | sí | ok · último: 2026-12-09 |
| 61 | linkedin_post | Responsable de Redes | Dos publicaciones semanales para LinkedIn con tono profesional, datos propios y enlace | datos propios del negocio | semanal (IA) | sí | ok · último: 2026-12-09 |
| 62 | reddit_quora | Responsable de Redes | Borradores de respuestas útiles y transparentes para Reddit/Quora/foros (declara que somos la marca, aporta valor antes de enlazar, cero spam) | datos propios + preguntas típicas | semanal (IA) | sí | ok · último: 2026-12-09 |
| 63 | email_bienvenida | Responsable de Email y Telegram | Secuencia de bienvenida de 5 correos (ES y EN) para Brevo: valor primero, venta suave al final | datos propios + guías | mensual (IA) | sí | ok · último: 2026-12-09 |
| 64 | email_reactivacion | Responsable de Email y Telegram | Correos para suscriptores dormidos (30/60/90 días sin abrir): recordatorio útil, encuesta de una pregunta y despedida amable | datos propios del negocio | mensual | sí | ok · último: 2026-12-09 |
| 65 | newsletter_semanal | Responsable de Email y Telegram | Boletín semanal con los 3 datos de la semana y un solo botón, listo para pegar en Brevo | datos propios del negocio | semanal (IA) | sí | ok · último: 2026-12-09 |
| 66 | lead_magnets | Responsable de Email y Telegram | Imanes de suscriptores (plantillas, listas, calendarios) sacados del contenido real para captar el email a cambio de valor | datos propios del negocio | mensual | sí | ok · último: 2026-12-09 |
| 67 | afiliados_socios | Jefe de Crecimiento | Lista de socios y afiliados objetivo con plantilla de contacto honesta y condiciones transparentes | datos propios + tipos de socio | mensual | sí | ok · último: 2026-12-09 |
| 68 | prensa_pitches | Jefe de Crecimiento | Ángulos de prensa y respuestas a periodistas con datos verificables propios | datos propios del negocio | mensual (IA) | sí | ok · último: 2026-12-09 |
| 69 | directorios_gratis | Jefe de Crecimiento | Fichas listas para directorios gratuitos y comparadores (descripción de 60/160/500 caracteres con la marca) | datos propios + lista de directorios | mensual | sí | ok · último: 2026-12-09 |
| 70 | calendario_estacional | Jefe de Crecimiento | Calendario de campañas por fechas reales del sector, con la fecha de preparación de cada contenido | calendario del sector | semanal | sí | ok · último: 2026-12-09 |
| 71 | backlinks_prospectos | Jefe de Crecimiento | Lista de páginas objetivo para conseguir enlaces (recursos, listados, universidades, medios del sector) y plantilla de contacto | tipos de sitio + datos propios | mensual | sí | ok · último: 2026-12-09 |
| 72 | alianzas_comunidades | Jefe de Crecimiento | Alianzas con clubes, comunidades y creadores pequeños del sector (sesión o recurso gratuito a cambio de difusión) | datos propios + tipos de comunidad | mensual | sí | ok · último: 2026-12-09 |
| 73 | referidos_propuesta | Jefe de Crecimiento | Programa de referidos sin dinero en efectivo (recompensa en acceso o contenido) con reglas anti-abuso; SOLO propuesta | datos propios del negocio | mensual | sí | ok · último: 2026-12-09 |
| 74 | pricing_propuesta | Jefe de Suscripciones Premium | Analiza el precio del plan de pago y propone pruebas (precio, plan anual, prueba gratis) con cálculo de ingresos; SOLO propuesta, nunca toca precios ni Stripe | plan actual + hipótesis | mensual | sí | ok · último: 2026-12-09 |
| 75 | resenas_reales | Jefe de Crecimiento | Gestiona solo opiniones REALES (con permiso, origen y fecha); descarta cualquier otra y prepara la petición honesta | data/opiniones.json | semanal | sí | ok · último: 2026-12-09 |
| 76 | faq_pendientes | Analista de Conversión | Detecta las preguntas frecuentes del negocio que aún no están contestadas en la web y las redacta | FAQ base + texto del sitio | semanal | sí | ok · último: 2026-12-09 |
| 77 | seo_brechas | Jefa de SEO y Guías por País | Compara las búsquedas objetivo del negocio con las páginas que ya tenemos y propone las páginas nuevas que faltan (con esquema y preguntas) | lista de búsquedas + páginas del repo | semanal | sí | ok · último: 2026-12-09 |
| 78 | cro_paginas | Analista de Conversión | Puntúa las páginas clave como un visitante impaciente (titular, botón, prueba, preguntas, contacto, aviso) y ordena las que más conversión pierden | páginas clave del repo | diaria | sí | ok |
| 79 | cta_variantes | Analista de Conversión | Propone variantes de titular y botón para las páginas clave (pruebas A/B honestas, sin urgencia falsa) a partir del texto real actual | titulares actuales del repo | semanal | sí | ok · último: 2026-12-09 |
| 80 | paises_cobertura | Analista de Datos del Índice | Comprueba que los 87 países tengan índice, riesgo, 5 sectores y su guía por sector publicada | data/market_intelligence.json + growth.json | diaria | sí | ok |
| 81 | oportunidades_top | Jefe de Crecimiento | Convierte las 30 mejores oportunidades país×sector del día en fichas de contenido (titular, dato y fuente) para redes y boletín | data/market_intelligence.json | diaria | sí | ok |
| 82 | subidas_bajadas | Responsable de Redes | Redacta el post semanal de los países que más suben y bajan en el índice, con las cifras de antes y ahora | data/trends.json | semanal | sí | ok · último: 2026-12-09 |
| 83 | guias_pendientes | Jefa de SEO y Guías por País | Lista los pares país×sector con mejor índice que aún no tienen guía, para que el motor de guías los haga primero | data/market_intelligence.json + growth.json | diaria | sí | ok |
| 84 | sectores_balance | Analista de Datos del Índice | Compara los 5 sectores: media del índice, mejor y peor país, para detectar sectores con pocos datos útiles | data/market_intelligence.json | diaria |  | ok |
| 85 | indicadores_cobertura | Analista de Datos del Índice | Cuenta qué indicadores del Banco Mundial faltan por país (los países con huecos puntúan peor sin que sea real) | data/market_intelligence.json | diaria |  | ok |
| 86 | calidad_indice | Analista de Datos del Índice | Audita el índice: valores en 0-100, riesgo coherente, sectores completos y países duplicados | data/market_intelligence.json | diaria |  | ok |
| 87 | salto_historial | Analista de Datos del Índice | Mira el historial diario del índice y avisa de saltos de más de 8 puntos en un día (suelen ser fallos de datos, no de la realidad) | data/history.json | diaria |  | ok |
| 88 | noticias_calidad | Editor de Inteligencia de Negocio | Revisa las noticias guardadas: duplicados, idiomas, fuentes distintas y titulares con promesas de dinero fácil | data/news.json | diaria |  | ok |
| 89 | noticias_temas | Responsable de Redes | Agrupa las noticias por categoría (Amazon, emprender, LLC…) y propone 3 temas de contenido que responden a lo que se lee hoy | data/news.json | diaria | sí | ok |
| 90 | jurisdicciones_comparativa | Jefa de SEO y Guías por País | Construye la tabla comparativa de jurisdicciones (coste, capital, informe anual, remoto) para una página de comparación, con fuente oficial | data/corporate_guide.json | diaria | sí | ok |
| 91 | bancos_guia_salud | Cumplimiento y Fuentes | Revisa la lista de bancos y fintech de la guía: campos completos, enlace https y no más de una vez cada uno | data/corporate_guide.json | diaria |  | ok |
| 92 | marketplaces_guia | Cumplimiento y Fuentes | Revisa las plataformas de venta de la guía de Amazon (nombre, texto ES/EN, enlace https) | data/business_guide.json | diaria |  | ok |
| 93 | combos_pais_sector | Jefa de SEO y Guías por País | Propone landings de cola larga «país × sector × idioma» donde la demanda hispana es mayor (México, Colombia, Argentina, España, Chile…) | data/market_intelligence.json | diaria | sí | ok |
| 94 | premium_estado | Jefe de Suscripciones Premium | Comprueba el estado del plan Premium: enlace de pago con formato válido, suscriptores contados y si el motor de alertas está en seco | data/premium.json + yarvis/negocio.json | diaria | sí | ok |
| 95 | suscriptores_estado | Responsable de Email y Telegram | Lee el estado del almacén de suscriptores y de Brevo y avisa de lo que falta para recibir altas reales | data/suscriptores.json | diaria | sí | aviso |
| 96 | competencia_senales | Analista de Conversión | Cruza las señales de venta de 8 competidores (breadcrumbs, how-to, tabla de contenidos…) con las mejoras que ya tenemos y propone las que faltan | data/competencia_diaria.json | diaria | sí | ok |
| 97 | partners_salud | Jefe de Crecimiento | Revisa la lista de sitios aliados: enlace https, texto ES/EN y que respondan | data/partners.json | semanal | sí | aviso · último: 2026-12-09 |
| 98 | landings_salud | Jefa de SEO y Guías por País | Comprueba que cada landing declarada en data/landings.json exista, tenga su par de idioma y salga en el sitemap | data/landings.json + sitemap.xml | diaria | sí | ok |
| 99 | email_preview_calidad | Cumplimiento y Fuentes | Revisa la vista previa del correo diario: enlace de baja, dirección postal, aviso de no asesoramiento y sin promesas | data/email_preview.html | diaria |  | aviso |
| 100 | guia_pdf_producto | Jefe de Suscripciones Premium | Prepara la ficha de venta de la guía LLC en PDF (título, descripción, contenido, FAQ) para Gumroad/Payhip; SOLO propuesta, no crea productos ni cobros | data/business_guide.json + corporate_guide.json | mensual | sí | ok · último: 2026-12-09 |
| 101 | cumplimiento_llc | Cumplimiento y Fuentes | Comprueba que todas las páginas de LLC y Amazon lleven el aviso «no es asesoramiento legal ni fiscal», fuente oficial y fecha | HTML del repo | diaria |  | ok |
| 102 | fuentes_oficiales | Cumplimiento y Fuentes | Verifica que cada indicador de cada país enlace a su fuente oficial del Banco Mundial (https y dominio correcto) | data/market_intelligence.json | diaria |  | ok |
| 103 | guias_antiguas | Editor de Inteligencia de Negocio | Lista las guías por país que llevan más de 30 días sin refrescarse con datos nuevos | data/growth.json | diaria |  | ok |
| 104 | cola_guias | Jefa de SEO y Guías por País | Estima cuántos días faltan para cubrir todos los países×sectores al ritmo actual de guías por día | data/growth.json | diaria | sí | ok |
| 105 | aprendizaje | Analista de Datos del Índice | Puntúa de 0 a 100 la utilidad de cada motor en sus últimas 30 ejecuciones (fiabilidad, productividad, eficiencia y valor de ventas) | estado/*.json + API de Actions | diaria |  | ok |
| 106 | evolucion | Analista de Datos del Índice | Propone sustitutos para el 10 % peor y motores nuevos para los huecos (solo propone: nunca borra ni apaga nada) | estado/aprendizaje.json | diaria |  | ok |
