# MOTORES — Predecir Negocios

Equipo **Equipo de Motores · Predecir Negocios**. Total: **24 motores reales** de la fábrica (tope 200). Corren juntos cada noche (`motores/ejecutar.py`, workflow `fabrica-motores.yml`). Trabajan solo dentro de este negocio; no tocan precios ni pagos y no publican nada solos.

| # | Motor | Rol | Qué vigila | Frecuencia | Último estado |
|---|---|---|---|---|---|
| 1 | cobertura_completa | Analista de Datos | Secciones de cobertura de datos pobladas | diaria | ok · coverage.json con todas las secciones pobladas |
| 2 | datos_frescos | Analista de Datos | Datos que llevan demasiado tiempo sin actualizarse | diaria | ok · Los datos con fecha están frescos (<=10 días) |
| 3 | datos_validos | Analista de Datos | Archivos de datos con JSON válido | diaria | ok · Todos los data/*.json son JSON válido |
| 4 | enlaces_externos_https | Ingeniería Web | Enlaces que usan http:// en vez de https:// | semanal | pendiente ·  |
| 5 | enlaces_rotos_data | Ingeniería Web | Enlaces internos rotos en la sección data | diaria | ok · Sin enlaces internos rotos en data |
| 6 | enlaces_rotos_en | Ingeniería Web | Enlaces internos rotos en la sección en | diaria | ok · Sin enlaces internos rotos en en |
| 7 | enlaces_rotos_es | Ingeniería Web | Enlaces internos rotos en la sección es | diaria | ok · Sin enlaces internos rotos en es |
| 8 | enlaces_rotos_guias | Ingeniería Web | Enlaces internos rotos en la sección guias | diaria | ok · Sin enlaces internos rotos en guias |
| 9 | enlaces_rotos_informes | Ingeniería Web | Enlaces internos rotos en la sección informes | diaria | ok · Sin enlaces internos rotos en informes |
| 10 | enlaces_rotos_raiz | Ingeniería Web | Enlaces internos rotos en la sección (raíz) | diaria | ok · Sin enlaces internos rotos en (raíz) |
| 11 | favicon | Ingeniería Web | Favicon declarado en todas las páginas | mensual | pendiente ·  |
| 12 | feed_valido | Analista de Datos | Feeds RSS/Atom con XML válido | semanal | ok · 1 feed(s) válidos con 9 entradas |
| 13 | img_alt_data | Ingeniería Web | Imágenes con texto alternativo en la sección data | semanal | aviso · 2 páginas con imágenes sin alt en data |
| 14 | img_alt_en | Ingeniería Web | Imágenes con texto alternativo en la sección en | semanal | aviso · 397 páginas con imágenes sin alt en en |
| 15 | img_alt_es | Ingeniería Web | Imágenes con texto alternativo en la sección es | semanal | ok · Todas las imágenes con alt en es |
| 16 | img_alt_guias | Ingeniería Web | Imágenes con texto alternativo en la sección guias | semanal | aviso · 397 páginas con imágenes sin alt en guias |
| 17 | img_alt_raiz | Ingeniería Web | Imágenes con texto alternativo en la sección (raíz) | semanal | aviso · 2 páginas con imágenes sin alt en (raíz) |
| 18 | lang_html | Cumplimiento y Transparencia | Atributo lang en <html> de todas las páginas | mensual | pendiente ·  |
| 19 | metas_duplicadas | Jefa de SEO | Meta descripciones repetidas en varias páginas | semanal | aviso · 5 meta descripciones repetidas |
| 20 | robots_sitemap | Cumplimiento y Transparencia | robots.txt presente y con el sitemap indicado | semanal | pendiente ·  |
| 21 | sitemap_cobertura | Jefa de SEO | Páginas públicas que faltan en el sitemap | semanal | pendiente ·  |
| 22 | sitemap_huerfanos | Jefa de SEO | URLs del sitemap que ya no tienen página | semanal | ok · El sitemap no tiene URLs huérfanas |
| 23 | titulos_duplicados | Jefa de SEO | Títulos repetidos en varias páginas | semanal | pendiente ·  |
| 24 | viewport | Ingeniería Web | Meta viewport para móvil en todas las páginas | mensual | aviso · 2 páginas sin meta viewport |
