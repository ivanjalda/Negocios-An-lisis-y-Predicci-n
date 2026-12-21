# MOTORES — Predecir Negocios

Equipo **Equipo de Motores · Predecir Negocios**. Total: **151 motores reales** de la fábrica (tope 200). Corren juntos cada noche (`motores/ejecutar.py`, workflow `fabrica-motores.yml`). Trabajan solo dentro de este negocio; no tocan precios ni pagos y no publican nada solos.

| # | Motor | Rol | Qué vigila | Frecuencia | Último estado |
|---|---|---|---|---|---|
| 1 | ancho_completo_data | Ingeniería Web | Ancho completo (regla del dueno) en la seccion data | semanal | pendiente ·  |
| 2 | ancho_completo_en | Ingeniería Web | Ancho completo (regla del dueno) en la seccion en | semanal | pendiente ·  |
| 3 | ancho_completo_es | Ingeniería Web | Ancho completo (regla del dueno) en la seccion es | semanal | pendiente ·  |
| 4 | ancho_completo_guias | Ingeniería Web | Ancho completo (regla del dueno) en la seccion guias | semanal | pendiente ·  |
| 5 | ancho_completo_informes | Ingeniería Web | Ancho completo (regla del dueno) en la seccion informes | semanal | ok · Sin anchos fijos en px en informes |
| 6 | ancho_completo_raiz | Ingeniería Web | Ancho completo (regla del dueno) en la seccion (raíz) | semanal | pendiente ·  |
| 7 | canonical_absoluto_data | Jefa de SEO | Canonical absoluto (https) en la seccion data | semanal | pendiente ·  |
| 8 | canonical_absoluto_en | Jefa de SEO | Canonical absoluto (https) en la seccion en | semanal | pendiente ·  |
| 9 | canonical_absoluto_es | Jefa de SEO | Canonical absoluto (https) en la seccion es | semanal | pendiente ·  |
| 10 | canonical_absoluto_guias | Jefa de SEO | Canonical absoluto (https) en la seccion guias | semanal | ok · Canonical absoluto en guias |
| 11 | canonical_absoluto_informes | Jefa de SEO | Canonical absoluto (https) en la seccion informes | semanal | pendiente ·  |
| 12 | canonical_absoluto_raiz | Jefa de SEO | Canonical absoluto (https) en la seccion (raíz) | semanal | aviso · 1 paginas con canonical ausente o no absoluto en (raíz) |
| 13 | canonical_data | Jefa de SEO | Enlace canónico en la sección data | semanal | aviso · 4 páginas sin enlace canónico en data |
| 14 | canonical_en | Jefa de SEO | Enlace canónico en la sección en | semanal | pendiente ·  |
| 15 | canonical_es | Jefa de SEO | Enlace canónico en la sección es | semanal | pendiente ·  |
| 16 | canonical_guias | Jefa de SEO | Enlace canónico en la sección guias | semanal | pendiente ·  |
| 17 | canonical_informes | Jefa de SEO | Enlace canónico en la sección informes | semanal | ok · Canónico presente en informes |
| 18 | canonical_raiz | Jefa de SEO | Enlace canónico en la sección (raíz) | semanal | aviso · 1 páginas sin enlace canónico en (raíz) |
| 19 | cobertura_completa | Analista de Datos | Secciones de cobertura de datos pobladas | diaria | ok · coverage.json con todas las secciones pobladas |
| 20 | datos_frescos | Analista de Datos | Datos que llevan demasiado tiempo sin actualizarse | diaria | aviso · 3 archivos de datos llevan más de 10 días parados |
| 21 | datos_validos | Analista de Datos | Archivos de datos con JSON válido | diaria | ok · Todos los data/*.json son JSON válido |
| 22 | enlace_externo_seguro_data | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion data | semanal | pendiente ·  |
| 23 | enlace_externo_seguro_en | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion en | semanal | ok · Enlaces externos seguros en en |
| 24 | enlace_externo_seguro_es | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion es | semanal | pendiente ·  |
| 25 | enlace_externo_seguro_guias | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion guias | semanal | pendiente ·  |
| 26 | enlace_externo_seguro_informes | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion informes | semanal | pendiente ·  |
| 27 | enlace_externo_seguro_raiz | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion (raíz) | semanal | pendiente ·  |
| 28 | enlaces_externos_https | Ingeniería Web | Enlaces que usan http:// en vez de https:// | semanal | pendiente ·  |
| 29 | enlaces_rotos_data | Ingeniería Web | Enlaces internos rotos en la sección data | diaria | ok · Sin enlaces internos rotos en data |
| 30 | enlaces_rotos_en | Ingeniería Web | Enlaces internos rotos en la sección en | diaria | ok · Sin enlaces internos rotos en en |
| 31 | enlaces_rotos_es | Ingeniería Web | Enlaces internos rotos en la sección es | diaria | ok · Sin enlaces internos rotos en es |
| 32 | enlaces_rotos_guias | Ingeniería Web | Enlaces internos rotos en la sección guias | diaria | ok · Sin enlaces internos rotos en guias |
| 33 | enlaces_rotos_informes | Ingeniería Web | Enlaces internos rotos en la sección informes | diaria | ok · Sin enlaces internos rotos en informes |
| 34 | enlaces_rotos_raiz | Ingeniería Web | Enlaces internos rotos en la sección (raíz) | diaria | ok · Sin enlaces internos rotos en (raíz) |
| 35 | favicon | Ingeniería Web | Favicon declarado en todas las páginas | mensual | pendiente ·  |
| 36 | feed_valido | Analista de Datos | Feeds RSS/Atom con XML válido | semanal | pendiente ·  |
| 37 | h1_unico_data | Jefa de SEO | Un H1 único por página en la sección data | semanal | pendiente ·  |
| 38 | h1_unico_en | Jefa de SEO | Un H1 único por página en la sección en | semanal | pendiente ·  |
| 39 | h1_unico_es | Jefa de SEO | Un H1 único por página en la sección es | semanal | ok · Un H1 por página en es |
| 40 | h1_unico_guias | Jefa de SEO | Un H1 único por página en la sección guias | semanal | pendiente ·  |
| 41 | h1_unico_informes | Jefa de SEO | Un H1 único por página en la sección informes | semanal | pendiente ·  |
| 42 | h1_unico_raiz | Jefa de SEO | Un H1 único por página en la sección (raíz) | semanal | pendiente ·  |
| 43 | h2_presente_data | Jefa de SEO | Subtitulos H2 presentes en la seccion data | semanal | pendiente ·  |
| 44 | h2_presente_en | Jefa de SEO | Subtitulos H2 presentes en la seccion en | semanal | ok · Subtitulos H2 presentes en en |
| 45 | h2_presente_es | Jefa de SEO | Subtitulos H2 presentes en la seccion es | semanal | pendiente ·  |
| 46 | h2_presente_guias | Jefa de SEO | Subtitulos H2 presentes en la seccion guias | semanal | ok · Subtitulos H2 presentes en guias |
| 47 | h2_presente_informes | Jefa de SEO | Subtitulos H2 presentes en la seccion informes | semanal | aviso · 1 paginas sin ningun <h2> en informes |
| 48 | h2_presente_raiz | Jefa de SEO | Subtitulos H2 presentes en la seccion (raíz) | semanal | pendiente ·  |
| 49 | heading_orden_data | Jefa de SEO | Orden de encabezados sin saltos en la seccion data | semanal | pendiente ·  |
| 50 | heading_orden_en | Jefa de SEO | Orden de encabezados sin saltos en la seccion en | semanal | pendiente ·  |
| 51 | heading_orden_es | Jefa de SEO | Orden de encabezados sin saltos en la seccion es | semanal | pendiente ·  |
| 52 | heading_orden_guias | Jefa de SEO | Orden de encabezados sin saltos en la seccion guias | semanal | pendiente ·  |
| 53 | heading_orden_informes | Jefa de SEO | Orden de encabezados sin saltos en la seccion informes | semanal | pendiente ·  |
| 54 | heading_orden_raiz | Jefa de SEO | Orden de encabezados sin saltos en la seccion (raíz) | semanal | pendiente ·  |
| 55 | html_lang_data | Ingeniería Web | Atributo lang en <html> en la seccion data | mensual | pendiente ·  |
| 56 | html_lang_en | Ingeniería Web | Atributo lang en <html> en la seccion en | mensual | pendiente ·  |
| 57 | html_lang_es | Ingeniería Web | Atributo lang en <html> en la seccion es | mensual | pendiente ·  |
| 58 | html_lang_guias | Ingeniería Web | Atributo lang en <html> en la seccion guias | mensual | pendiente ·  |
| 59 | html_lang_informes | Ingeniería Web | Atributo lang en <html> en la seccion informes | mensual | pendiente ·  |
| 60 | html_lang_raiz | Ingeniería Web | Atributo lang en <html> en la seccion (raíz) | mensual | pendiente ·  |
| 61 | img_alt_data | Ingeniería Web | Imágenes con texto alternativo en la sección data | semanal | pendiente ·  |
| 62 | img_alt_en | Ingeniería Web | Imágenes con texto alternativo en la sección en | semanal | pendiente ·  |
| 63 | img_alt_es | Ingeniería Web | Imágenes con texto alternativo en la sección es | semanal | pendiente ·  |
| 64 | img_alt_guias | Ingeniería Web | Imágenes con texto alternativo en la sección guias | semanal | pendiente ·  |
| 65 | img_alt_informes | Ingeniería Web | Imágenes con texto alternativo en la sección informes | semanal | pendiente ·  |
| 66 | img_alt_raiz | Ingeniería Web | Imágenes con texto alternativo en la sección (raíz) | semanal | pendiente ·  |
| 67 | img_src_existe_data | Ingeniería Web | Imagenes internas que existen en la seccion data | diaria | ok · Todas las imagenes internas existen en data |
| 68 | img_src_existe_en | Ingeniería Web | Imagenes internas que existen en la seccion en | diaria | ok · Todas las imagenes internas existen en en |
| 69 | img_src_existe_es | Ingeniería Web | Imagenes internas que existen en la seccion es | diaria | ok · Todas las imagenes internas existen en es |
| 70 | img_src_existe_guias | Ingeniería Web | Imagenes internas que existen en la seccion guias | diaria | ok · Todas las imagenes internas existen en guias |
| 71 | img_src_existe_informes | Ingeniería Web | Imagenes internas que existen en la seccion informes | diaria | ok · Todas las imagenes internas existen en informes |
| 72 | img_src_existe_raiz | Ingeniería Web | Imagenes internas que existen en la seccion (raíz) | diaria | ok · Todas las imagenes internas existen en (raíz) |
| 73 | jsonld_data | Jefa de SEO | Datos estructurados (schema.org) en la sección data | semanal | pendiente ·  |
| 74 | jsonld_en | Jefa de SEO | Datos estructurados (schema.org) en la sección en | semanal | pendiente ·  |
| 75 | jsonld_es | Jefa de SEO | Datos estructurados (schema.org) en la sección es | semanal | pendiente ·  |
| 76 | jsonld_guias | Jefa de SEO | Datos estructurados (schema.org) en la sección guias | semanal | ok · Datos estructurados presentes en guias |
| 77 | jsonld_informes | Jefa de SEO | Datos estructurados (schema.org) en la sección informes | semanal | pendiente ·  |
| 78 | jsonld_raiz | Jefa de SEO | Datos estructurados (schema.org) en la sección (raíz) | semanal | pendiente ·  |
| 79 | lang_html | Cumplimiento y Transparencia | Atributo lang en <html> de todas las páginas | mensual | pendiente ·  |
| 80 | logo_marca_data | Ingeniería Web | Logo o nombre de marca visible en la seccion data | semanal | pendiente ·  |
| 81 | logo_marca_en | Ingeniería Web | Logo o nombre de marca visible en la seccion en | semanal | pendiente ·  |
| 82 | logo_marca_es | Ingeniería Web | Logo o nombre de marca visible en la seccion es | semanal | ok · Marca o logo presente en es |
| 83 | logo_marca_guias | Ingeniería Web | Logo o nombre de marca visible en la seccion guias | semanal | pendiente ·  |
| 84 | logo_marca_informes | Ingeniería Web | Logo o nombre de marca visible en la seccion informes | semanal | ok · Marca o logo presente en informes |
| 85 | logo_marca_raiz | Ingeniería Web | Logo o nombre de marca visible en la seccion (raíz) | semanal | ok · Marca o logo presente en (raíz) |
| 86 | meta_charset_data | Ingeniería Web | Codificacion <meta charset> en la seccion data | mensual | pendiente ·  |
| 87 | meta_charset_en | Ingeniería Web | Codificacion <meta charset> en la seccion en | mensual | ok · charset declarado en en |
| 88 | meta_charset_es | Ingeniería Web | Codificacion <meta charset> en la seccion es | mensual | pendiente ·  |
| 89 | meta_charset_guias | Ingeniería Web | Codificacion <meta charset> en la seccion guias | mensual | pendiente ·  |
| 90 | meta_charset_informes | Ingeniería Web | Codificacion <meta charset> en la seccion informes | mensual | pendiente ·  |
| 91 | meta_charset_raiz | Ingeniería Web | Codificacion <meta charset> en la seccion (raíz) | mensual | pendiente ·  |
| 92 | metas_duplicadas | Jefa de SEO | Meta descripciones repetidas en varias páginas | semanal | pendiente ·  |
| 93 | metas_unicas_data | Jefa de SEO | Meta descripciones unicas dentro de la seccion data | semanal | pendiente ·  |
| 94 | metas_unicas_en | Jefa de SEO | Meta descripciones unicas dentro de la seccion en | semanal | pendiente ·  |
| 95 | metas_unicas_es | Jefa de SEO | Meta descripciones unicas dentro de la seccion es | semanal | pendiente ·  |
| 96 | metas_unicas_guias | Jefa de SEO | Meta descripciones unicas dentro de la seccion guias | semanal | pendiente ·  |
| 97 | metas_unicas_informes | Jefa de SEO | Meta descripciones unicas dentro de la seccion informes | semanal | pendiente ·  |
| 98 | metas_unicas_raiz | Jefa de SEO | Meta descripciones unicas dentro de la seccion (raíz) | semanal | pendiente ·  |
| 99 | og_imagen_data | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion data | semanal | aviso · 4 paginas con og:image ausente o rota en data |
| 100 | og_imagen_en | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion en | semanal | pendiente ·  |
| 101 | og_imagen_es | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion es | semanal | ok · og:image correcto en es |
| 102 | og_imagen_guias | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion guias | semanal | pendiente ·  |
| 103 | og_imagen_informes | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion informes | semanal | pendiente ·  |
| 104 | og_imagen_raiz | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion (raíz) | semanal | pendiente ·  |
| 105 | open_graph_data | Jefa de SEO | Open Graph para compartir en redes en la sección data | semanal | pendiente ·  |
| 106 | open_graph_en | Jefa de SEO | Open Graph para compartir en redes en la sección en | semanal | pendiente ·  |
| 107 | open_graph_es | Jefa de SEO | Open Graph para compartir en redes en la sección es | semanal | pendiente ·  |
| 108 | open_graph_guias | Jefa de SEO | Open Graph para compartir en redes en la sección guias | semanal | pendiente ·  |
| 109 | open_graph_informes | Jefa de SEO | Open Graph para compartir en redes en la sección informes | semanal | ok · Open Graph completo en informes |
| 110 | open_graph_raiz | Jefa de SEO | Open Graph para compartir en redes en la sección (raíz) | semanal | pendiente ·  |
| 111 | robots_sitemap | Cumplimiento y Transparencia | robots.txt presente y con el sitemap indicado | semanal | pendiente ·  |
| 112 | seo_meta_data | Jefa de SEO | Meta descripción en la sección data | semanal | pendiente ·  |
| 113 | seo_meta_en | Jefa de SEO | Meta descripción en la sección en | semanal | pendiente ·  |
| 114 | seo_meta_es | Jefa de SEO | Meta descripción en la sección es | semanal | pendiente ·  |
| 115 | seo_meta_guias | Jefa de SEO | Meta descripción en la sección guias | semanal | pendiente ·  |
| 116 | seo_meta_informes | Jefa de SEO | Meta descripción en la sección informes | semanal | pendiente ·  |
| 117 | seo_meta_raiz | Jefa de SEO | Meta descripción en la sección (raíz) | semanal | pendiente ·  |
| 118 | seo_titulos_data | Jefa de SEO | Títulos <title> mejorables en la sección data | semanal | pendiente ·  |
| 119 | seo_titulos_en | Jefa de SEO | Títulos <title> mejorables en la sección en | semanal | pendiente ·  |
| 120 | seo_titulos_es | Jefa de SEO | Títulos <title> mejorables en la sección es | semanal | pendiente ·  |
| 121 | seo_titulos_guias | Jefa de SEO | Títulos <title> mejorables en la sección guias | semanal | pendiente ·  |
| 122 | seo_titulos_informes | Jefa de SEO | Títulos <title> mejorables en la sección informes | semanal | pendiente ·  |
| 123 | seo_titulos_raiz | Jefa de SEO | Títulos <title> mejorables en la sección (raíz) | semanal | pendiente ·  |
| 124 | sin_placeholder_data | Jefa de SEO | Sin texto de relleno en la seccion data | semanal | pendiente ·  |
| 125 | sin_placeholder_en | Jefa de SEO | Sin texto de relleno en la seccion en | semanal | pendiente ·  |
| 126 | sin_placeholder_es | Jefa de SEO | Sin texto de relleno en la seccion es | semanal | pendiente ·  |
| 127 | sin_placeholder_guias | Jefa de SEO | Sin texto de relleno en la seccion guias | semanal | pendiente ·  |
| 128 | sin_placeholder_informes | Jefa de SEO | Sin texto de relleno en la seccion informes | semanal | pendiente ·  |
| 129 | sin_placeholder_raiz | Jefa de SEO | Sin texto de relleno en la seccion (raíz) | semanal | aviso · 1 paginas con texto de relleno o pendiente en (raíz) |
| 130 | sitemap_cobertura | Jefa de SEO | Páginas públicas que faltan en el sitemap | semanal | pendiente ·  |
| 131 | sitemap_huerfanos | Jefa de SEO | URLs del sitemap que ya no tienen página | semanal | pendiente ·  |
| 132 | texto_pobre_data | Analista de Conversión | Páginas con poco contenido en la sección data | semanal | pendiente ·  |
| 133 | texto_pobre_en | Analista de Conversión | Páginas con poco contenido en la sección en | semanal | ok · Contenido suficiente en en |
| 134 | texto_pobre_es | Analista de Conversión | Páginas con poco contenido en la sección es | semanal | pendiente ·  |
| 135 | texto_pobre_guias | Analista de Conversión | Páginas con poco contenido en la sección guias | semanal | ok · Contenido suficiente en guias |
| 136 | texto_pobre_informes | Analista de Conversión | Páginas con poco contenido en la sección informes | semanal | pendiente ·  |
| 137 | texto_pobre_raiz | Analista de Conversión | Páginas con poco contenido en la sección (raíz) | semanal | ok · Contenido suficiente en (raíz) |
| 138 | titulos_duplicados | Jefa de SEO | Títulos repetidos en varias páginas | semanal | pendiente ·  |
| 139 | titulos_unicos_data | Jefa de SEO | Titulos unicos dentro de la seccion data | semanal | ok · Titulos unicos en data |
| 140 | titulos_unicos_en | Jefa de SEO | Titulos unicos dentro de la seccion en | semanal | pendiente ·  |
| 141 | titulos_unicos_es | Jefa de SEO | Titulos unicos dentro de la seccion es | semanal | pendiente ·  |
| 142 | titulos_unicos_guias | Jefa de SEO | Titulos unicos dentro de la seccion guias | semanal | pendiente ·  |
| 143 | titulos_unicos_informes | Jefa de SEO | Titulos unicos dentro de la seccion informes | semanal | pendiente ·  |
| 144 | titulos_unicos_raiz | Jefa de SEO | Titulos unicos dentro de la seccion (raíz) | semanal | pendiente ·  |
| 145 | twitter_card_data | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion data | semanal | pendiente ·  |
| 146 | twitter_card_en | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion en | semanal | pendiente ·  |
| 147 | twitter_card_es | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion es | semanal | pendiente ·  |
| 148 | twitter_card_guias | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion guias | semanal | ok · twitter:card en todas las paginas de guias |
| 149 | twitter_card_informes | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion informes | semanal | pendiente ·  |
| 150 | twitter_card_raiz | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion (raíz) | semanal | aviso · 3 paginas sin twitter:card en (raíz) |
| 151 | viewport | Ingeniería Web | Meta viewport para móvil en todas las páginas | mensual | pendiente ·  |
