# SEO de iyanrojo.com

Guía de trabajo y registro. La lee la tarea semanal de los lunes antes de tocar nada.

## Cómo está montado
- Los títulos, las descripciones y la imagen para compartir de cada página están en `SEO`, en `tools/build_es.py`. Los de los artículos de cine, en `tools/godard/<n>.json` (reglas en `tools/GODARD.md`).
- Los datos estructurados están en `BUSINESS` y `project_ld`, en `tools/build_es.py`. Solo datos reales. `VideoObject` solo si se conoce la fecha de subida del vídeo.
- Los textos alternativos de las fotos sueltas están en `tools/photo_alts.json` (archivo: [inglés, español]). Los demás textos `alt` y `aria-label`, en `tools/alt_es.json` (inglés: español). Una foto nueva necesita su línea.
- `python3 tools/build_es.py` genera `/es/`, el bloque SEO y `sitemap.xml` (con imágenes). `/es/` nunca se edita a mano.
- `python3 tools/photo_projects.py` rehace las páginas de fotografía a partir de una plantilla antigua y puede deshacer retoques: revisar siempre con `git diff`.
- Fotos por tamaño: `tools/responsive.py` (lo llama `build_es.py`) crea copias en `photos/r/` y escribe `srcset`, `sizes` y el hueco de cada foto. No toca los originales. Un bloque de imágenes con un ancho nuevo necesita su línea en `sizes()`.
- `js/photo-data.js` se genera solo: descripciones y copias para el pase de la portada y la tienda. Una foto nueva en `js/photos.js` necesita ejecutar `build_es.py`.
- Los datos de producto de Copias salen de `js/shop.js` (tamaños, precios, enlaces).
- `python3 tools/indexnow.py`, con los cambios ya publicados, avisa a Bing y otros buscadores. Google no usa IndexNow: lee el sitemap.

## Búsquedas objetivo
1. Su nombre: Iyán Rojo, Iyán Rojo Greciet.
2. Servicio y lugar: fotógrafo en Cantabria / Santander / Torrelavega, producción de vídeo en Cantabria, realizador audiovisual, documental para ONG.
3. Obra: fotografía analógica, copias fine art, Tierra de nadie, Calima, 2 amigos, TIERRA, El Free Tour de la Trata.
4. Cine: «Mamá, ¿quién es Godard?» y «<película> crítica».

## Límites
- `esteban/`, `archivo.html` y `stats.html` son privados: no enlazarlos, ni ponerlos en el sitemap ni en robots.txt, ni quitarles el `noindex`.
- No cambiar las direcciones de las páginas ni el diseño. No repetir palabras clave ni crear páginas de relleno por ciudad.
- No inventar clientes, premios, cifras, reseñas ni valoraciones.

## Registro (lo más reciente, arriba)

### 25 de diciembre de 2026 (segunda ronda)
- Velocidad. La portada bajaba sus 63 fotos de golpe: ahora la que se ve y las dos siguientes. Copias por tamaño en Fotografía, Films, Encargos y la tienda. En las series, la carga diferida no funcionaba porque las fotos no reservaban su hueco: corregido.
- Peso de las fotos al abrir, medido con Playwright (390 px, pantalla 3x; la portada varía porque el orden es al azar): portada 17,85 MB → 0,5-1,3; Street Photography 8,24 → 1,64; Copias 8,61 → 2,2; Retratos 3,18 → 1,23; Calima 4,57 → 3,09. A 1440 px: Calima 4,57 → 1,48; Tierra de nadie 3,51 → 1,76; Work 1,17 → 0,33.
- Enlaces: bloque «Más trabajos / Más películas» (ya existía en 4 fichas) en las 7 que no lo tenían, y Remesal enlazada desde Regards y Somos Voces.
- Copias: datos de producto con los dos tamaños y sus precios. Fotografía, Films y Work: lista de proyectos en datos estructurados.
- Fotos de la portada y de la tienda con descripción propia (antes solo la referencia).
- Descripciones ajustadas a 120-160 caracteres en Retratos, Nueva Vida, EUROsociAL+, Bienvenido al futuro y Contacto; título en inglés de FCCE.
- Comprobado: 672 imágenes con el mismo tamaño en pantalla que antes a 390, 820, 1440 y 1920 px.
- Search Console: ningún correo nuevo desde el 13 de diciembre. Los avisos de «noindex», redirección y página alternativa (26 de noviembre a 7 de diciembre) no dicen qué páginas son; los tres son normales con páginas privadas, http/www y dos idiomas. Sin acceso a Chrome.
- Buscador distinto de Google: iyanrojo.com no salió en 5 búsquedas (nombre, vídeo en Cantabria, copias, Free Tour, Godard). En vídeo en Cantabria mandan los directorios (bodas.net, Sortlist).

### 25 de diciembre de 2026
- Descripciones propias para 56 fotos que tenían un texto genérico o ninguno. Todos los `alt` y `aria-label` de las páginas en español, que estaban en inglés, traducidos.
- Datos estructurados y migas de pan en las 12 fichas de proyecto que no tenían.
- Sitemap con imágenes. `max-image-preview:large` en todas las páginas públicas.
- Títulos nuevos en Copias, Bienvenido al futuro y FCCE (en inglés). Descripción de Calima corregida (2022–2024, Gran Canaria y Tenerife).
- Perfiles oficiales en los datos de autor: Instagram, LinkedIn, YouTube y El Desvelo.
- La página 404 apuntaba a Contacto como dirección principal: corregido.
- IndexNow configurado.
- Fechas de los vídeos con hora y zona horaria, como pedía el aviso de Search Console del 5 de diciembre.
- Dato de Search Console (correo del 13 de diciembre): 10 clics desde Google en 28 días.

### Pendiente
- Fichas con muy poco texto propio: Golf Santa Marina, Remesal, TIERRA, EUROsociAL+, Retratos, Street Photography. Hacen falta datos de Iyán.
- Ver en Search Console qué páginas están excluidas y pedir la indexación de portada, Copias, Encargos y los artículos de cine.
- Validar el producto de Copias en la prueba de resultados enriquecidos de Google. Faltan política de devoluciones y países de envío (los tiene que dar Iyán).
- Artículos de cine con solo dos enlaces entrantes (La cocina, La bola negra, Adrover, Memento...): los textos son firmados, proponerlo antes.
