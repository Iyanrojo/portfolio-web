# SEO de iyanrojo.com

Guía de trabajo y registro. La lee la tarea semanal de los lunes antes de tocar nada.

## Cómo está montado
- Los títulos, las descripciones y la imagen para compartir de cada página están en `SEO`, en `tools/build_es.py`. Los de los artículos de cine, en `tools/godard/<n>.json` (reglas en `tools/GODARD.md`).
- Los datos estructurados están en `BUSINESS` y `project_ld`, en `tools/build_es.py`. Solo datos reales. `VideoObject` solo si se conoce la fecha de subida del vídeo.
- Los textos alternativos de las fotos sueltas están en `tools/photo_alts.json` (archivo: [inglés, español]). Los demás textos `alt` y `aria-label`, en `tools/alt_es.json` (inglés: español). Una foto nueva necesita su línea.
- `python3 tools/build_es.py` genera `/es/`, el bloque SEO y `sitemap.xml` (con imágenes). `/es/` nunca se edita a mano.
- `python3 tools/photo_projects.py` rehace las páginas de fotografía a partir de una plantilla antigua y puede deshacer retoques: revisar siempre con `git diff`.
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
- Peso de las fotos: unas 15 pasan de 600 KB. Servir versiones por tamaño (`srcset`) sin pérdida visible.
- Fichas con muy poco texto propio: Golf Santa Marina, Remesal, TIERRA, EUROsociAL+, Retratos, Street Photography. Hacen falta datos de Iyán.
- Enlaces entre fichas de Encargos y de Films: varias solo reciben dos.
- Datos de producto para la tienda de copias.
