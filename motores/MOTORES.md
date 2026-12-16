# MOTORES — Predecir Negocios

Equipo **Equipo de Motores · Predecir Negocios**. Total: **151 motores reales** de la fábrica (tope 200). Corren juntos cada noche (`motores/ejecutar.py`, workflow `fabrica-motores.yml`). Trabajan solo dentro de este negocio; no tocan precios ni pagos y no publican nada solos.

| # | Motor | Rol | Qué vigila | Frecuencia | Último estado |
|---|---|---|---|---|---|
| 1 | ancho_completo_data | Ingeniería Web | Ancho completo (regla del dueno) en la seccion data | semanal | aviso · 2 paginas con ancho fijo en px en data (regla: ocupar todo el ancho) |
| 2 | ancho_completo_en | Ingeniería Web | Ancho completo (regla del dueno) en la seccion en | semanal | aviso · 7 paginas con ancho fijo en px en en (regla: ocupar todo el ancho) |
| 3 | ancho_completo_es | Ingeniería Web | Ancho completo (regla del dueno) en la seccion es | semanal | aviso · 7 paginas con ancho fijo en px en es (regla: ocupar todo el ancho) |
| 4 | ancho_completo_guias | Ingeniería Web | Ancho completo (regla del dueno) en la seccion guias | semanal | ok · Sin anchos fijos en px en guias |
| 5 | ancho_completo_informes | Ingeniería Web | Ancho completo (regla del dueno) en la seccion informes | semanal | ok · Sin anchos fijos en px en informes |
| 6 | ancho_completo_raiz | Ingeniería Web | Ancho completo (regla del dueno) en la seccion (raíz) | semanal | aviso · 2 paginas con ancho fijo en px en (raíz) (regla: ocupar todo el ancho) |
| 7 | canonical_absoluto_data | Jefa de SEO | Canonical absoluto (https) en la seccion data | semanal | aviso · 2 paginas con canonical ausente o no absoluto en data |
| 8 | canonical_absoluto_en | Jefa de SEO | Canonical absoluto (https) en la seccion en | semanal | ok · Canonical absoluto en en |
| 9 | canonical_absoluto_es | Jefa de SEO | Canonical absoluto (https) en la seccion es | semanal | ok · Canonical absoluto en es |
| 10 | canonical_absoluto_guias | Jefa de SEO | Canonical absoluto (https) en la seccion guias | semanal | ok · Canonical absoluto en guias |
| 11 | canonical_absoluto_informes | Jefa de SEO | Canonical absoluto (https) en la seccion informes | semanal | ok · Canonical absoluto en informes |
| 12 | canonical_absoluto_raiz | Jefa de SEO | Canonical absoluto (https) en la seccion (raíz) | semanal | ok · Canonical absoluto en (raíz) |
| 13 | canonical_data | Jefa de SEO | Enlace canónico en la sección data | semanal | aviso · 2 páginas sin enlace canónico en data |
| 14 | canonical_en | Jefa de SEO | Enlace canónico en la sección en | semanal | ok · Canónico presente en en |
| 15 | canonical_es | Jefa de SEO | Enlace canónico en la sección es | semanal | ok · Canónico presente en es |
| 16 | canonical_guias | Jefa de SEO | Enlace canónico en la sección guias | semanal | ok · Canónico presente en guias |
| 17 | canonical_informes | Jefa de SEO | Enlace canónico en la sección informes | semanal | ok · Canónico presente en informes |
| 18 | canonical_raiz | Jefa de SEO | Enlace canónico en la sección (raíz) | semanal | ok · Canónico presente en (raíz) |
| 19 | cobertura_completa | Analista de Datos | Secciones de cobertura de datos pobladas | diaria | ok · coverage.json con todas las secciones pobladas |
| 20 | datos_frescos | Analista de Datos | Datos que llevan demasiado tiempo sin actualizarse | diaria | ok · Los datos con fecha están frescos (<=10 días) |
| 21 | datos_validos | Analista de Datos | Archivos de datos con JSON válido | diaria | ok · Todos los data/*.json son JSON válido |
| 22 | enlace_externo_seguro_data | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion data | semanal | ok · Enlaces externos seguros en data |
| 23 | enlace_externo_seguro_en | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion en | semanal | ok · Enlaces externos seguros en en |
| 24 | enlace_externo_seguro_es | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion es | semanal | ok · Enlaces externos seguros en es |
| 25 | enlace_externo_seguro_guias | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion guias | semanal | ok · Enlaces externos seguros en guias |
| 26 | enlace_externo_seguro_informes | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion informes | semanal | ok · Enlaces externos seguros en informes |
| 27 | enlace_externo_seguro_raiz | Ingeniería Web | Enlaces externos en nueva pestana seguros en la seccion (raíz) | semanal | ok · Enlaces externos seguros en (raíz) |
| 28 | enlaces_externos_https | Ingeniería Web | Enlaces que usan http:// en vez de https:// | semanal | ok · Ningún enlace usa http:// inseguro |
| 29 | enlaces_rotos_data | Ingeniería Web | Enlaces internos rotos en la sección data | diaria | ok · Sin enlaces internos rotos en data |
| 30 | enlaces_rotos_en | Ingeniería Web | Enlaces internos rotos en la sección en | diaria | ok · Sin enlaces internos rotos en en |
| 31 | enlaces_rotos_es | Ingeniería Web | Enlaces internos rotos en la sección es | diaria | ok · Sin enlaces internos rotos en es |
| 32 | enlaces_rotos_guias | Ingeniería Web | Enlaces internos rotos en la sección guias | diaria | ok · Sin enlaces internos rotos en guias |
| 33 | enlaces_rotos_informes | Ingeniería Web | Enlaces internos rotos en la sección informes | diaria | ok · Sin enlaces internos rotos en informes |
| 34 | enlaces_rotos_raiz | Ingeniería Web | Enlaces internos rotos en la sección (raíz) | diaria | ok · Sin enlaces internos rotos en (raíz) |
| 35 | favicon | Ingeniería Web | Favicon declarado en todas las páginas | mensual | aviso · 3 páginas sin favicon declarado |
| 36 | feed_valido | Analista de Datos | Feeds RSS/Atom con XML válido | semanal | ok · 1 feed(s) válidos con 9 entradas |
| 37 | h1_unico_data | Jefa de SEO | Un H1 único por página en la sección data | semanal | aviso · 2 páginas sin un H1 único en data |
| 38 | h1_unico_en | Jefa de SEO | Un H1 único por página en la sección en | semanal | ok · Un H1 por página en en |
| 39 | h1_unico_es | Jefa de SEO | Un H1 único por página en la sección es | semanal | ok · Un H1 por página en es |
| 40 | h1_unico_guias | Jefa de SEO | Un H1 único por página en la sección guias | semanal | ok · Un H1 por página en guias |
| 41 | h1_unico_informes | Jefa de SEO | Un H1 único por página en la sección informes | semanal | ok · Un H1 por página en informes |
| 42 | h1_unico_raiz | Jefa de SEO | Un H1 único por página en la sección (raíz) | semanal | ok · Un H1 por página en (raíz) |
| 43 | h2_presente_data | Jefa de SEO | Subtitulos H2 presentes en la seccion data | semanal | ok · Subtitulos H2 presentes en data |
| 44 | h2_presente_en | Jefa de SEO | Subtitulos H2 presentes en la seccion en | semanal | ok · Subtitulos H2 presentes en en |
| 45 | h2_presente_es | Jefa de SEO | Subtitulos H2 presentes en la seccion es | semanal | ok · Subtitulos H2 presentes en es |
| 46 | h2_presente_guias | Jefa de SEO | Subtitulos H2 presentes en la seccion guias | semanal | ok · Subtitulos H2 presentes en guias |
| 47 | h2_presente_informes | Jefa de SEO | Subtitulos H2 presentes en la seccion informes | semanal | aviso · 1 paginas sin ningun <h2> en informes |
| 48 | h2_presente_raiz | Jefa de SEO | Subtitulos H2 presentes en la seccion (raíz) | semanal | ok · Subtitulos H2 presentes en (raíz) |
| 49 | heading_orden_data | Jefa de SEO | Orden de encabezados sin saltos en la seccion data | semanal | ok · Orden de encabezados correcto en data |
| 50 | heading_orden_en | Jefa de SEO | Orden de encabezados sin saltos en la seccion en | semanal | ok · Orden de encabezados correcto en en |
| 51 | heading_orden_es | Jefa de SEO | Orden de encabezados sin saltos en la seccion es | semanal | ok · Orden de encabezados correcto en es |
| 52 | heading_orden_guias | Jefa de SEO | Orden de encabezados sin saltos en la seccion guias | semanal | ok · Orden de encabezados correcto en guias |
| 53 | heading_orden_informes | Jefa de SEO | Orden de encabezados sin saltos en la seccion informes | semanal | aviso · 18 paginas que saltan niveles de encabezado en informes |
| 54 | heading_orden_raiz | Jefa de SEO | Orden de encabezados sin saltos en la seccion (raíz) | semanal | aviso · 1 paginas que saltan niveles de encabezado en (raíz) |
| 55 | html_lang_data | Ingeniería Web | Atributo lang en <html> en la seccion data | mensual | aviso · 2 paginas sin atributo lang en <html> en data |
| 56 | html_lang_en | Ingeniería Web | Atributo lang en <html> en la seccion en | mensual | ok · Atributo lang presente en en |
| 57 | html_lang_es | Ingeniería Web | Atributo lang en <html> en la seccion es | mensual | ok · Atributo lang presente en es |
| 58 | html_lang_guias | Ingeniería Web | Atributo lang en <html> en la seccion guias | mensual | ok · Atributo lang presente en guias |
| 59 | html_lang_informes | Ingeniería Web | Atributo lang en <html> en la seccion informes | mensual | ok · Atributo lang presente en informes |
| 60 | html_lang_raiz | Ingeniería Web | Atributo lang en <html> en la seccion (raíz) | mensual | ok · Atributo lang presente en (raíz) |
| 61 | img_alt_data | Ingeniería Web | Imágenes con texto alternativo en la sección data | semanal | aviso · 2 páginas con imágenes sin alt en data |
| 62 | img_alt_en | Ingeniería Web | Imágenes con texto alternativo en la sección en | semanal | aviso · 397 páginas con imágenes sin alt en en |
| 63 | img_alt_es | Ingeniería Web | Imágenes con texto alternativo en la sección es | semanal | ok · Todas las imágenes con alt en es |
| 64 | img_alt_guias | Ingeniería Web | Imágenes con texto alternativo en la sección guias | semanal | aviso · 397 páginas con imágenes sin alt en guias |
| 65 | img_alt_informes | Ingeniería Web | Imágenes con texto alternativo en la sección informes | semanal | aviso · 19 páginas con imágenes sin alt en informes |
| 66 | img_alt_raiz | Ingeniería Web | Imágenes con texto alternativo en la sección (raíz) | semanal | aviso · 2 páginas con imágenes sin alt en (raíz) |
| 67 | img_src_existe_data | Ingeniería Web | Imagenes internas que existen en la seccion data | diaria | ok · Todas las imagenes internas existen en data |
| 68 | img_src_existe_en | Ingeniería Web | Imagenes internas que existen en la seccion en | diaria | ok · Todas las imagenes internas existen en en |
| 69 | img_src_existe_es | Ingeniería Web | Imagenes internas que existen en la seccion es | diaria | ok · Todas las imagenes internas existen en es |
| 70 | img_src_existe_guias | Ingeniería Web | Imagenes internas que existen en la seccion guias | diaria | ok · Todas las imagenes internas existen en guias |
| 71 | img_src_existe_informes | Ingeniería Web | Imagenes internas que existen en la seccion informes | diaria | ok · Todas las imagenes internas existen en informes |
| 72 | img_src_existe_raiz | Ingeniería Web | Imagenes internas que existen en la seccion (raíz) | diaria | ok · Todas las imagenes internas existen en (raíz) |
| 73 | jsonld_data | Jefa de SEO | Datos estructurados (schema.org) en la sección data | semanal | aviso · 2 páginas sin datos estructurados en data |
| 74 | jsonld_en | Jefa de SEO | Datos estructurados (schema.org) en la sección en | semanal | ok · Datos estructurados presentes en en |
| 75 | jsonld_es | Jefa de SEO | Datos estructurados (schema.org) en la sección es | semanal | ok · Datos estructurados presentes en es |
| 76 | jsonld_guias | Jefa de SEO | Datos estructurados (schema.org) en la sección guias | semanal | ok · Datos estructurados presentes en guias |
| 77 | jsonld_informes | Jefa de SEO | Datos estructurados (schema.org) en la sección informes | semanal | ok · Datos estructurados presentes en informes |
| 78 | jsonld_raiz | Jefa de SEO | Datos estructurados (schema.org) en la sección (raíz) | semanal | ok · Datos estructurados presentes en (raíz) |
| 79 | lang_html | Cumplimiento y Transparencia | Atributo lang en <html> de todas las páginas | mensual | aviso · 2 páginas sin atributo lang en <html> |
| 80 | logo_marca_data | Ingeniería Web | Logo o nombre de marca visible en la seccion data | semanal | ok · Marca o logo presente en data |
| 81 | logo_marca_en | Ingeniería Web | Logo o nombre de marca visible en la seccion en | semanal | ok · Marca o logo presente en en |
| 82 | logo_marca_es | Ingeniería Web | Logo o nombre de marca visible en la seccion es | semanal | ok · Marca o logo presente en es |
| 83 | logo_marca_guias | Ingeniería Web | Logo o nombre de marca visible en la seccion guias | semanal | ok · Marca o logo presente en guias |
| 84 | logo_marca_informes | Ingeniería Web | Logo o nombre de marca visible en la seccion informes | semanal | ok · Marca o logo presente en informes |
| 85 | logo_marca_raiz | Ingeniería Web | Logo o nombre de marca visible en la seccion (raíz) | semanal | ok · Marca o logo presente en (raíz) |
| 86 | meta_charset_data | Ingeniería Web | Codificacion <meta charset> en la seccion data | mensual | ok · charset declarado en data |
| 87 | meta_charset_en | Ingeniería Web | Codificacion <meta charset> en la seccion en | mensual | ok · charset declarado en en |
| 88 | meta_charset_es | Ingeniería Web | Codificacion <meta charset> en la seccion es | mensual | ok · charset declarado en es |
| 89 | meta_charset_guias | Ingeniería Web | Codificacion <meta charset> en la seccion guias | mensual | ok · charset declarado en guias |
| 90 | meta_charset_informes | Ingeniería Web | Codificacion <meta charset> en la seccion informes | mensual | ok · charset declarado en informes |
| 91 | meta_charset_raiz | Ingeniería Web | Codificacion <meta charset> en la seccion (raíz) | mensual | ok · charset declarado en (raíz) |
| 92 | metas_duplicadas | Jefa de SEO | Meta descripciones repetidas en varias páginas | semanal | aviso · 5 meta descripciones repetidas |
| 93 | metas_unicas_data | Jefa de SEO | Meta descripciones unicas dentro de la seccion data | semanal | ok · Meta descripciones unicas en data |
| 94 | metas_unicas_en | Jefa de SEO | Meta descripciones unicas dentro de la seccion en | semanal | ok · Meta descripciones unicas en en |
| 95 | metas_unicas_es | Jefa de SEO | Meta descripciones unicas dentro de la seccion es | semanal | ok · Meta descripciones unicas en es |
| 96 | metas_unicas_guias | Jefa de SEO | Meta descripciones unicas dentro de la seccion guias | semanal | ok · Meta descripciones unicas en guias |
| 97 | metas_unicas_informes | Jefa de SEO | Meta descripciones unicas dentro de la seccion informes | semanal | aviso · 5 meta descripciones repetidas en informes |
| 98 | metas_unicas_raiz | Jefa de SEO | Meta descripciones unicas dentro de la seccion (raíz) | semanal | ok · Meta descripciones unicas en (raíz) |
| 99 | og_imagen_data | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion data | semanal | aviso · 2 paginas con og:image ausente o rota en data |
| 100 | og_imagen_en | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion en | semanal | ok · og:image correcto en en |
| 101 | og_imagen_es | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion es | semanal | ok · og:image correcto en es |
| 102 | og_imagen_guias | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion guias | semanal | ok · og:image correcto en guias |
| 103 | og_imagen_informes | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion informes | semanal | ok · og:image correcto en informes |
| 104 | og_imagen_raiz | Jefa de SEO | Imagen social (og:image) declarada y real en la seccion (raíz) | semanal | aviso · 1 paginas con og:image ausente o rota en (raíz) |
| 105 | open_graph_data | Jefa de SEO | Open Graph para compartir en redes en la sección data | semanal | aviso · 2 páginas sin Open Graph completo en data |
| 106 | open_graph_en | Jefa de SEO | Open Graph para compartir en redes en la sección en | semanal | ok · Open Graph completo en en |
| 107 | open_graph_es | Jefa de SEO | Open Graph para compartir en redes en la sección es | semanal | ok · Open Graph completo en es |
| 108 | open_graph_guias | Jefa de SEO | Open Graph para compartir en redes en la sección guias | semanal | ok · Open Graph completo en guias |
| 109 | open_graph_informes | Jefa de SEO | Open Graph para compartir en redes en la sección informes | semanal | ok · Open Graph completo en informes |
| 110 | open_graph_raiz | Jefa de SEO | Open Graph para compartir en redes en la sección (raíz) | semanal | aviso · 1 páginas sin Open Graph completo en (raíz) |
| 111 | robots_sitemap | Cumplimiento y Transparencia | robots.txt presente y con el sitemap indicado | semanal | ok · robots.txt presente y con el sitemap indicado |
| 112 | seo_meta_data | Jefa de SEO | Meta descripción en la sección data | semanal | aviso · 2 páginas sin meta descripción útil en data |
| 113 | seo_meta_en | Jefa de SEO | Meta descripción en la sección en | semanal | aviso · 1 páginas sin meta descripción útil en en |
| 114 | seo_meta_es | Jefa de SEO | Meta descripción en la sección es | semanal | ok · Meta descripción presente en 7 páginas de es |
| 115 | seo_meta_guias | Jefa de SEO | Meta descripción en la sección guias | semanal | ok · Meta descripción presente en 397 páginas de guias |
| 116 | seo_meta_informes | Jefa de SEO | Meta descripción en la sección informes | semanal | ok · Meta descripción presente en 19 páginas de informes |
| 117 | seo_meta_raiz | Jefa de SEO | Meta descripción en la sección (raíz) | semanal | ok · Meta descripción presente en 3 páginas de (raíz) |
| 118 | seo_titulos_data | Jefa de SEO | Títulos <title> mejorables en la sección data | semanal | ok · Títulos correctos en 2 páginas de data |
| 119 | seo_titulos_en | Jefa de SEO | Títulos <title> mejorables en la sección en | semanal | aviso · 400 páginas con el título mejorable en en |
| 120 | seo_titulos_es | Jefa de SEO | Títulos <title> mejorables en la sección es | semanal | aviso · 4 páginas con el título mejorable en es |
| 121 | seo_titulos_guias | Jefa de SEO | Títulos <title> mejorables en la sección guias | semanal | aviso · 396 páginas con el título mejorable en guias |
| 122 | seo_titulos_informes | Jefa de SEO | Títulos <title> mejorables en la sección informes | semanal | ok · Títulos correctos en 19 páginas de informes |
| 123 | seo_titulos_raiz | Jefa de SEO | Títulos <title> mejorables en la sección (raíz) | semanal | ok · Títulos correctos en 3 páginas de (raíz) |
| 124 | sin_placeholder_data | Jefa de SEO | Sin texto de relleno en la seccion data | semanal | ok · Sin texto de relleno en data |
| 125 | sin_placeholder_en | Jefa de SEO | Sin texto de relleno en la seccion en | semanal | ok · Sin texto de relleno en en |
| 126 | sin_placeholder_es | Jefa de SEO | Sin texto de relleno en la seccion es | semanal | ok · Sin texto de relleno en es |
| 127 | sin_placeholder_guias | Jefa de SEO | Sin texto de relleno en la seccion guias | semanal | ok · Sin texto de relleno en guias |
| 128 | sin_placeholder_informes | Jefa de SEO | Sin texto de relleno en la seccion informes | semanal | aviso · 1 paginas con texto de relleno o pendiente en informes |
| 129 | sin_placeholder_raiz | Jefa de SEO | Sin texto de relleno en la seccion (raíz) | semanal | aviso · 1 paginas con texto de relleno o pendiente en (raíz) |
| 130 | sitemap_cobertura | Jefa de SEO | Páginas públicas que faltan en el sitemap | semanal | aviso · 832 páginas públicas no están en el sitemap |
| 131 | sitemap_huerfanos | Jefa de SEO | URLs del sitemap que ya no tienen página | semanal | ok · El sitemap no tiene URLs huérfanas |
| 132 | texto_pobre_data | Analista de Conversión | Páginas con poco contenido en la sección data | semanal | ok · Contenido suficiente en data |
| 133 | texto_pobre_en | Analista de Conversión | Páginas con poco contenido en la sección en | semanal | ok · Contenido suficiente en en |
| 134 | texto_pobre_es | Analista de Conversión | Páginas con poco contenido en la sección es | semanal | ok · Contenido suficiente en es |
| 135 | texto_pobre_guias | Analista de Conversión | Páginas con poco contenido en la sección guias | semanal | ok · Contenido suficiente en guias |
| 136 | texto_pobre_informes | Analista de Conversión | Páginas con poco contenido en la sección informes | semanal | ok · Contenido suficiente en informes |
| 137 | texto_pobre_raiz | Analista de Conversión | Páginas con poco contenido en la sección (raíz) | semanal | ok · Contenido suficiente en (raíz) |
| 138 | titulos_duplicados | Jefa de SEO | Títulos repetidos en varias páginas | semanal | ok · Cada página tiene un título único |
| 139 | titulos_unicos_data | Jefa de SEO | Titulos unicos dentro de la seccion data | semanal | ok · Titulos unicos en data |
| 140 | titulos_unicos_en | Jefa de SEO | Titulos unicos dentro de la seccion en | semanal | ok · Titulos unicos en en |
| 141 | titulos_unicos_es | Jefa de SEO | Titulos unicos dentro de la seccion es | semanal | ok · Titulos unicos en es |
| 142 | titulos_unicos_guias | Jefa de SEO | Titulos unicos dentro de la seccion guias | semanal | ok · Titulos unicos en guias |
| 143 | titulos_unicos_informes | Jefa de SEO | Titulos unicos dentro de la seccion informes | semanal | ok · Titulos unicos en informes |
| 144 | titulos_unicos_raiz | Jefa de SEO | Titulos unicos dentro de la seccion (raíz) | semanal | ok · Titulos unicos en (raíz) |
| 145 | twitter_card_data | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion data | semanal | aviso · 2 paginas sin twitter:card en data |
| 146 | twitter_card_en | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion en | semanal | ok · twitter:card en todas las paginas de en |
| 147 | twitter_card_es | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion es | semanal | ok · twitter:card en todas las paginas de es |
| 148 | twitter_card_guias | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion guias | semanal | ok · twitter:card en todas las paginas de guias |
| 149 | twitter_card_informes | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion informes | semanal | ok · twitter:card en todas las paginas de informes |
| 150 | twitter_card_raiz | Jefa de SEO | Tarjeta de Twitter/X declarada en la seccion (raíz) | semanal | aviso · 2 paginas sin twitter:card en (raíz) |
| 151 | viewport | Ingeniería Web | Meta viewport para móvil en todas las páginas | mensual | aviso · 2 páginas sin meta viewport |
