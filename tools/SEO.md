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

### 1 de enero de 2027 (sección de cine)
- Sin programa nuevo (el canal no publica nada desde el 17 de diciembre; el más reciente sigue siendo el 46). Revisados los dos artículos que faltaban, Godard y Días del cielo, y una segunda lectura de Varda, Her y Perfect Days. Con esto, los 23 han pasado por una ronda: a partir de ahora, repasar por datos de Search Console o por actualidad, no por turno.
- Godard: el título preguntaba «¿quién fue?» y el artículo no es una biografía; responde sobre Al final de la escapada (cortes, rodaje, coste). Ahora «Al final de la escapada, de Godard: crítica y rodaje». «¿Quién es Godard?» sigue en el titular visible. En inglés, «review and jump cuts explained». La descripción conserva À vendredi, Robinson porque de ella depende su enlace en la lista de la portada (`subjects`).
- Días del cielo: título igual; la descripción dice ahora las cuatro cosas que responde el texto (de qué va, hora mágica, coste, langostas y fuego).
- Relacionados: Godard lleva ahora a Varda, que solo recibía un enlace así, y La cocina lleva a Soy Cuba. Ningún artículo baja de dos enlaces entrantes.
- Varda, Her y Perfect Days se quedan igual. Her no lleva «final explicado» en el título porque el texto dice expresamente que no lo cuenta.
- Buscador distinto de Google, 12 búsquedas (10 sobre estas películas): iyanrojo.com no salió. En Al final de la escapada salen SensaCine, Espinof y RogerEbert.com, y varias páginas sobre Nouvelle Vague, la película de Linklater sobre ese rodaje; en Días del cielo, Espinof y revistas universitarias; en Her y Perfect Days, los finales explicados casi todos en inglés.
- Tráileres y canciones de los 23 artículos, disponibles (oembed). Excepción: la canción de Her (Melon Diesel) enlaza a una búsqueda de YouTube, no a un vídeo; no se encontró el oficial.
- Peso propio de los cinco: 33-44 KB (Días del cielo, 109, por su ilustración), sin contar tipografías ni YouTube. Comprobadas seis páginas en dos idiomas a 390 y 1440 px, sin errores.
- Search Console: ningún correo nuevo desde el 13 de diciembre.
- Propuestas a la espera del visto bueno de Iyán, sin publicar:
  1. Perfect Days, último apartado, en lugar de «y creo que Yakusho tampoco lo tenía decidido»: «Yakusho contó a The Hollywood Reporter que no sabía cómo iba a salir lo de reír y llorar a la vez. Según él, Hirayama acaba de ver a su hermana y siente que le espera algo mejor, pero deja que lo decida el público. Wenders recuerda que el cámara, sentado a su lado, lloraba como un niño». Fuentes: uk.news.yahoo.com/perfect-days-star-koji-yakusho-220000760.html (THR) y newsletter.oscars.org/news/post/wim-wenders-koji-yakusho-perfect-days-interview.
  2. Godard, apartado del rodaje: «Richard Linklater ha hecho una película sobre este rodaje, Nouvelle Vague (2025), con Guillaume Marbeck como Godard y Zoey Deutch como Jean Seberg. Se estrenó en España el 9 de enero de 2026 y después llegó a Filmin». Fuentes: sensacine.com/noticias/cine/noticia-1000184183 y Espinof (1 de mayo de 2026). Comprobar que sigue en Filmin y no decir que Iyán la ha visto.
- Sin tocar el texto de los artículos.

### 30 de diciembre de 2026 (sección de cine)
- Sin programa nuevo (el más reciente sigue siendo el 46). Revisados cinco artículos que faltaban por trabajar: Sorrentino, Gaspar Noé, rodajes (Apocalypse Now y Fitzcarraldo), Soy Cuba y Deseando amar. Quedan sin revisar a fondo Godard y Días del cielo.
- Sorrentino: el título no decía qué responde el texto. Ahora «Fue la mano de Dios, de Sorrentino: la historia real», que es lo que cuentan las páginas que salen para esa película y lo que contesta el primer apartado.
- Rodajes: el título solo nombraba los documentales. Ahora lleva «El rodaje de Apocalypse Now y el barco de Fitzcarraldo», que son dos de sus preguntas. La descripción anterior prometía lo que costó Fitzcarraldo, y el artículo no lo dice: corregido.
- Gaspar Noé: título igual; la descripción dice ahora qué se responde (rodaje, coste, de qué va Vortex).
- Orden de `films` en los tres: la línea «Sobre…» solo enseña las tres primeras y se dejaba fuera películas con apartado propio (Un hombre de más, Vortex, Burden of Dreams). Cambia también en los datos estructurados y en la lista de la portada.
- Soy Cuba y Deseando amar se quedan igual: su título ya coincide con lo que se busca y el texto lo responde.
- Versión de `site.css` puesta al día en las páginas que lo usan: había cambiado el 29 con los envíos de Copias sin volver a ejecutar `build_es.py`.
- Buscador distinto de Google, 10 búsquedas: iyanrojo.com no salió. En «final explicado» de Fue la mano de Dios sale Auralcrave; en Climax, casi todo en inglés; en el rodaje de Apocalypse Now, el reportaje de la BBC repetido en muchos medios, eldiario.es y SensaCine.
- Tráileres y canciones de los cinco, disponibles (oembed). Comprobadas seis páginas en dos idiomas a 390 y 1440 px, sin errores.
- Search Console: ningún correo nuevo desde el 13 de diciembre.
- Aprobado por Iyán el mismo día («sí a todo») y publicado, en los dos idiomas: apartados nuevos «¿Es "Climax" una historia real?», «¿Es "La bola negra" una historia real?» y «¿Existen los "backrooms" de verdad?», y una frase en Fitzcarraldo sobre cómo subieron el barco. Descripciones (y título de La bola negra) ajustados a lo que ahora se responde. Con esto quedan cerradas también las dos propuestas del día 29.
- Fuentes: RogerEbert.com, Hotpress y Vice (Climax); DGA Quarterly (Fitzcarraldo); DOD Magazine, El Plural, Demócrata y Granada Digital (La bola negra); WTAQ, Wisconsin Frights y Know Your Meme (Backrooms). No se publicó que al grupo real de Climax le echaran LSD: solo lo dice Wikipedia.

### 29 de diciembre de 2026 (sección de cine)
- Sin programa nuevo (el más reciente sigue siendo el 46). Revisados cinco artículos que no se tocaron en la ronda del 27: La bola negra, Backrooms, Uno de los nuestros/Los Soprano, El gran Lebowski y Memento.
- Título y descripción nuevos, en los dos idiomas, en los cuatro primeros. Solo prometen lo que el texto ya responde: dónde se rodó La bola negra y qué dejó escrito Lorca; qué son los backrooms y si da miedo; los patos de Tony Soprano; quién inspiró al Nota. Memento se queda igual: su título ya dice lo que se busca.
- Versión de `site.css` actualizada en las páginas que lo usan (47 archivos): la hoja había cambiado sin volver a ejecutar `build_es.py` y quien ya la tenía guardada podía ver la anterior.
- Buscador distinto de Google, 11 búsquedas: iyanrojo.com no salió en las 10 sobre películas. En «dónde se rodó La bola negra» mandan guías de viajes; en Backrooms, JustWatch y SensaCine con el final explicado; sobre los patos de Los Soprano casi todo está en inglés.
- Tráileres y canciones de los cinco, disponibles (oembed). Peso en el móvil: 1,1 MB de YouTube con un tráiler y 2,3 MB con dos; lo propio, unos 15 KB. Sigue pendiente la decisión del reproductor al pulsar.
- Enlaces entrantes desde el texto: ninguno a La bola negra, Backrooms, Memento ni Lebowski (sí dos o tres desde «relacionados»).
- Search Console: ningún correo nuevo desde el 13 de diciembre.
- Propuestas a la espera del visto bueno de Iyán, sin publicar: «¿Es una historia real?» en La bola negra y «¿Existen los backrooms de verdad?» en Backrooms. No usar «The Black Ball» como título de la película en inglés: el BFI la llama La bola negra.
- Sin tocar el texto de los artículos.

### 29 de diciembre de 2026
- Primera foto de cada página: ahora se pide al momento y antes que las demás (en Encargos, Birle Cup y la tienda estaba marcada para cargarse la última). Las fotos de abajo que se bajaban siempre, solo al acercarse. Lo hace `order()` en `tools/responsive.py`, en todas las páginas. Medido a 390 px con red móvil lenta simulada (1,6 Mb/s, 150 ms), aparición de la imagen principal, mediana de 3: Encargos 3,14 s → 2,42; Films 2,85 → 2,68; TIERRA 1,54 → 1,29; Nueva Vida 1,56 → 1,42; EUROsociAL+ 1,55 → 1,42; Bienvenido al futuro, igual.
- Copias: la página daba un salto al cargar, porque la lista de fotos aparece después que el resto (medido en vivo con red lenta: 0,53 en el móvil y 0,29 en ordenador; Google da por bueno hasta 0,1). Ahora se le guarda el sitio: 0,02 y 0,01. En local sin frenar la red no se ve: medirlo siempre con red lenta.
- Copias: en español se bajaban los dos certificados (inglés y español, 285 KB); ahora solo el suyo (lo cambia `build_es.py`), y en el móvil solo al abrir una foto.
- Google Imágenes: autor, crédito y copyright de cada foto en los datos estructurados de Calima, Tierra de nadie, 2 amigos, Street Photography y Retratos (`photo_credits` en `build_es.py`). ARBÓREA (colectivo) y los carteles, fuera. La etiqueta «Con licencia» de Google pide además una página de condiciones de uso: propuesta a Iyán.
- TIERRA: enlace al artículo de cine que cuenta cómo se hizo, con la misma pregunta que ya lleva el artículo. No existía ningún enlace entre las dos páginas. El de vuelta (en la lista «Películas» del artículo) toca un artículo firmado: propuesto.
- Auditoría en vivo: 94 páginas con respuesta 200, sin enlaces rotos, repetidos ni textos alternativos vacíos (salvo los visores, que se rellenan al abrir). 24 títulos de 61 a 66 caracteres, casi todos de cine: aceptado, lo que se corta es el nombre. Privadas con `noindex`.
- Recomprimir los originales a calidad 85 solo ahorra un 8 % en total: no compensa.
- Comprobado: 21 páginas, dos idiomas, 390 y 1440 px: imágenes en el mismo sitio que antes (en TIERRA, una línea más en el móvil por el enlace) y sin errores.
- Search Console: ningún correo nuevo desde el 13 de diciembre. Sin Chrome.
- Buscador distinto de Google, 7 búsquedas (nombre, copias en Cantabria, vídeo para ONG, productora en Cantabria, Godard, Perfect Days, Free Tour): iyanrojo.com no salió. En Cantabria manda bodas.net, cuyas fichas dan precio, preguntas frecuentes, lugar y opiniones. En «Free Tour de la Trata», Maldita.es tiene una ficha de la campaña.

### 27 de diciembre de 2026 (sección de cine)
- Revisados los 23 artículos (título, descripción, preguntas, enlaces entrantes, tráileres). Cambios en 11: Tierra/Melancolía, Caro diario, Perlov, Pauline en la playa, Segunda temporada, Adrover, Perfect Days, Varda, Her, La cocina y Jim Carrey. Las descripciones eran anteriores a la reescritura del día 25 y hablaban en general («una luz que no miente»); ahora dicen qué preguntas responde cada artículo.
- Títulos nuevos en 7: «final explicado» en Melancolía y Perfect Days (el texto lo responde), «Querido diario (Caro diario)», que es como la llaman SensaCine y eCartelera, «Segunda temporada (Filmin)» y Man on the Moon por delante de Jim Carrey.
- Portada de la sección: la lista «Películas» enlazaba 23 títulos, uno por artículo. Ahora 37: también los que tienen pregunta o sitio propio en el título o la descripción (`subjects` en `godard_pages.py`), como Los Soprano, Apocalypse Now o Melancolía.
- Artículos relacionados repartidos: Memento, La bola negra, Adrover y Segunda temporada solo recibían un enlace desde otro artículo; ahora todos reciben dos o más.
- Man on the Moon es la película principal del programa 46 (antes, Como Dios) y Megalópolis entra en la ficha del 38.
- Comprobado: 94 páginas sin títulos ni descripciones repetidos ni enlaces internos rotos; tráileres disponibles; 5 páginas en dos idiomas a 390 y 1440 px sin errores.
- Buscador distinto de Google, 6 búsquedas: iyanrojo.com no salió, tampoco por el nombre de la sección. Search Console: ningún correo nuevo desde el 13 de diciembre.
- Sin tocar el texto de los artículos.
- Indexación solicitada en Search Console desde otro chat con el Chrome de Iyán, según nos dice él (27 de diciembre). Se propusieron al menos /es/, la portada de cine y La bola negra; falta confirmar la lista exacta y ver los datos de Rendimiento e Indexación.

### 26 de diciembre de 2026
- Portada: el nombre de la cabecera (y del pie en Radio) enlazaba a `index.html`, una segunda dirección de la portada, desde 92 páginas; la dirección buena (`/` y `/es/`) solo recibía el enlace de idioma. Ahora todas enlazan a `./`. No volver a escribir `href="index.html"`. Puede explicar parte del aviso «Página alternativa con etiqueta canónica», sin confirmar: el correo no dice qué páginas son.
- Golf Santa Marina: el vídeo bajaba 11,55 MB al abrir la página, también en el móvil. Copia de 1280 px (3,1 MB) hasta 860 px de ancho; en ordenador sigue el original, que se conserva.
- Datos estructurados: nombre del sitio (`WebSite`) en portada y contacto; nombre del autor en todas las fichas (antes solo un identificador que se definía en otra página); `VideoObject` de Remesal y Golf (alojados aquí, fecha de subida a la web: 23 de diciembre).
- Títulos más cortos en Contacto (68 y 67 → 61 y 58) y Bienvenido al futuro en inglés (65 → 57). Descripción de 2 amigos en español, por debajo de 160.
- Auditoría en vivo: 94 páginas del sitemap con respuesta 200, sin enlaces rotos ni títulos o descripciones repetidos; privadas con `noindex`. Mismo diseño que antes en 8 páginas, dos idiomas, 390 y 1440 px.
- Search Console: ningún correo nuevo desde el 13 de diciembre (10 clics en 28 días). Sin Chrome.
- Buscador distinto de Google, 9 búsquedas: iyanrojo.com no salió; solo su LinkedIn, en una. En fotografía en Cantabria mandan bodas.net y trustlocal. En «La bola negra», medios grandes; JustWatch usa preguntas concretas sobre el final como apartados.
- Propuesta de enlaces externos hecha este mes (Ayuntamiento de Santander, Campo Visible, Nueva Vida). La siguiente, a partir del 26 de enero.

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
- ARBÓREA en el móvil: pequeño salto al cargar (0,14 en local con red lenta; las otras 23 páginas medidas, por debajo de 0,05). Mirarlo en la próxima ronda.
- Fichas con muy poco texto propio: Golf Santa Marina, Remesal, TIERRA, EUROsociAL+, Retratos, Street Photography. Hacen falta datos de Iyán.
- Ver en Search Console qué páginas están excluidas y pedir la indexación de portada, Copias, Encargos y los artículos de cine.
- Validar el producto de Copias en la prueba de resultados enriquecidos de Google. Faltan política de devoluciones y países de envío (los tiene que dar Iyán).
- Encargos: no dice en texto visible qué servicios ofrece ni dónde (solo títulos de proyecto). Párrafo propuesto a Iyán el 29 de diciembre; no publicarlo sin su visto bueno.
- Artículos de cine con solo dos enlaces entrantes (La cocina, La bola negra, Adrover, Memento...): los textos son firmados, proponerlo antes.
- Tráileres de los artículos de cine: YouTube descarga unos 2,5 MB por artículo en el móvil. Se puede cargar el reproductor solo al pulsar, pero cambia un poco el aspecto: proponerlo antes.
