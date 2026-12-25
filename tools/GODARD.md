# «Mamá, ¿quién es Godard?», blog de cine

El programa de radio es la semilla y el artículo es la obra. Cada programa en el que Iyán hable de cine da lugar a un artículo de autor, al nivel de una revista de crítica (Caimán, Cahiers du cinéma). No es un resumen del programa.

Publicar uno: `python3 tools/godard_audio.py <número>` (transcribe), leer la transcripción completa de la sección, escribir `tools/godard/<número>.json` (copia la forma de `26.json`), dibujar la portada, `python3 tools/build_es.py`, `python3 tools/godard_cards.py <número>`, commit y push a main.

## El artículo (`body`)
- Firma: Iyán Rojo. Voz: primera persona del singular («yo»), en español y en inglés. Nunca «Iyán…» en tercera persona ni «nosotros».
- Extensión: entre 450 y 650 palabras en español; el largo lo pide el texto. Forma: lista de bloques `["p", inglés, español]` y `["h", inglés, español]`. Dos párrafos de entrada y después tres o cuatro apartados con titular (de 2 a 6 palabras, concreto).
- Punto de partida: lo que Iyán dijo. Sus juicios mandan (si algo le parece fallido, el artículo lo dice y lo argumenta). A partir de ahí hay libertad crítica: tesis propia, análisis formal (plano, montaje, luz, sonido, interpretación), contexto y comparaciones con otras películas.
- Cada artículo sostiene una idea y la lleva hasta el final. Describe planos y escenas concretas. Incluye anécdotas de rodaje contrastadas. Admite reparos.
- NUNCA inventar vivencias, viajes, recuerdos ni opiniones biográficas de Iyán: solo lo que cuente en la transcripción. Si dijo que no ha visto una película, el artículo no puede afirmar que la vio.
- Estilo: frases claras, imágenes precisas, humor sobrio. Sin tópicos («obra maestra imprescindible», «no deja indiferente»), sin listas, sin muletillas, sin rayas largas. No destripar finales sin necesidad.
- Todo dato (nombres, títulos, años, premios, cifras, rodaje) se comprueba en la web. La transcripción automática falla con los nombres propios. Si en antena hubo un error, se da el dato correcto sin señalarlo. Si no se puede comprobar, no se pone.
- No publicar anécdotas de terceros identificables, datos personales, política de partidos ni acusaciones a personas reales. No reproducir letras, poemas ni párrafos ajenos.

## El artículo va de la película (24 de diciembre de 2026, manda sobre lo demás)
Iyán: «Quiero que los artículos sean sobre la peli, aunque de vez en cuando se referencie la conversación. El artículo es una entidad propia». Las crónicas del programa le parecieron falsas y frías.
- Se entra por la película: una imagen, un gesto, un plano. Nunca por el estudio, por Samira ni por cómo fue el programa. Quien no haya oído la radio debe poder leerlo entero sin que le falte nada.
- La conversación aparece como mucho una o dos veces, en una frase, y solo si aporta una idea. Las opiniones de Iyán sí mandan: son la tesis, contada como pensamiento propio y no como cita de sí mismo.
- Calor: escribir desde lo que la película hace sentir y por qué, con cariño por los personajes. Nada de listas de datos ni de chistes colocados.
- POESÍA. Iyán: «Más poesía, el programa es poético». Se escribe con imágenes y con silencios: una imagen concreta de la película que abre, se transforma y vuelve al final. Frases cortas junto a otras largas, párrafos de una línea cuando haga falta aire, verbos físicos, objetos (una lata de café, una escoba, una verja). La emoción sale de la cosa mirada, nunca de adjetivos ni de palabras como «alma», «magia», «mágico» o «inolvidable».
- La poesía no afloja los datos: las escenas descritas tienen que existir. Si no se puede confirmar un detalle, se quita. Tampoco se inventan recuerdos de Iyán.
- El final se queda en una imagen, sin explicarla. Largo habitual: unas 500 palabras.
- Referencias: `44.json` («La cocina»), `10.json` («Deseando amar»), `26.json` («Perfect Days»).

## Reescribir hasta que suene a persona
La primera versión nunca se publica. Lo ha pedido Iyán: debe leerse como un cineasta que piensa en voz alta sobre cine. Mínimo tres pasadas, y las que hagan falta:
1. **Oído.** Volver a la transcripción y rescatar cómo habla él: sus dudas, sus despistes, su humor, sus palabras. De ahí salen la tesis, el tono y lo que de verdad le importa de la película.
2. **Oficio.** Mirar como quien rueda: dónde está la cámara, qué costó, qué habría pedido el productor, por qué no se corta. Una idea concreta vale más que tres adjetivos.
3. **Tijera.** Leerlo en voz alta y quitar: frases que resumen lo ya dicho, cierres con moraleja, preguntas retóricas de adorno, series de tres, «no es X, es Y», dos puntos con revelación, aforismos al final de cada párrafo, adjetivos de contraportada, conectores de redacción escolar. Los párrafos no deben medir todos lo mismo. Caben una frase corta, una duda sin resolver y una pega a la película.
Prueba final: si un párrafo pudiera firmarlo cualquiera, se reescribe o se borra. Mejor 550 palabras vivas que 800 correctas. No inventar vivencias para sonar humano. Tono de referencia: `44.json`.

## Campos
- `audio`: [inicio, fin] en segundos de la sección de Iyán. Empieza cuando Samira lo presenta y acaba en la despedida, antes de la canción. Se afina con `python3 tools/godard_audio.py <número> cut <minuto:segundo>`, una vez para cada extremo. La web reproduce solo ese tramo de la grabación de la emisora en iVoox, sin copiarla.
- `title` (tesis o imagen, con el nombre de la película o del cineasta), `lead` (una o dos frases que den ganas de leer), `seo` (160 caracteres como máximo: título, año, cineasta y «Mamá, ¿quién es Godard?»). Textos en pares [inglés, español].
- `slug`: `godard-<tema>`; no cambiarlo nunca una vez publicado. `minute`: minuto en que empieza la sección. `ivoox`: número `rf_` del episodio. `modified`: fecha de la última revisión.
- `music`: enlace al vídeo oficial de YouTube, comprobado con oembed. `films`: películas tratadas.
- `trailers` [[título inglés, título español], id de YouTube, canal]: oficiales si existen y comprobados con oembed. Se colocan solos entre los apartados.
- Enlaces internos `<a class="u" href="godard-….html">` a otros artículos cuando venga a cuento: uno o dos por texto.

## Diseño: impreso a tres tintas
Lo eligió Iyán el 24 de diciembre de 2026 (opción C): hueso `#efece1`, rojo `#d8332a` y negro `#0b0b0b`, Inter Tight para la web y Newsreader para los titulares de los artículos. No añadir más colores ni tipografías. La portada es un mosaico que se recoloca solo al entrar un programa nuevo.
- `bg` e `ink`: panel de la pieza. Negro con `#efece1`, rojo con `#fff` o hueso con `#0b0b0b`; que no repita el color de los dos anteriores.
- `pull`: [inglés, español], una frase del propio artículo, copiada tal cual, para la banda roja. Corta y rara; nunca una moraleja.

## Imágenes
- Cabecera de la portada: imagen de Iyán (Godard con cámara, 24 de diciembre de 2026), preparada con `tools/godard_hero.py`; el título y la introducción son texto de la página, no van dentro de la imagen. No cambiarla sin que lo pida.
- Portada: un bloque nuevo al final de `tools/godard_art.py` que termine en `save(<número>, fondo, formas)`, con sus tramas y su caja de herramientas, y después `python3 tools/godard_art.py <número>`. Vertical, 400x500, tres tintas, un objeto o escena grande y reconocible del tema, tramas en contraste. Mirar el resultado y corregirlo. Sin texto. Nunca imitar el cartel, un personaje ni un plano concreto.
- No usar fotogramas ni carteles: tienen derechos. Las imágenes reales las ponen los tráileres.
- NUNCA poner fotografías de Iyán: lo ha pedido expresamente.
- `es/godard.xml` se genera solo: canal RSS con los artículos completos en español, para importarlos en Substack.

## Estado
Pública desde el 23 de diciembre de 2026: en el menú («Radio»), en el sitemap y con datos estructurados. Comentarios y boletín: `js/godard.js`, variable `API` (dirección del Apps Script; el código está en los documentos del proyecto WEBSITE). Si en un programa par no sale Iyán, no se crea artículo.

## SEO (25 de diciembre de 2026)
El titular visible puede ser poético; lo que lee Google, no. Cada artículo lleva en su JSON:
- `seo_title` [en, es]: «Película, de Director: crítica | Iyán Rojo». Título con el que la gente la busca en España, hasta 66 caracteres. Si el tema es un cineasta, su nombre va primero.
- `seo` [en, es]: descripción de 120 a 160 caracteres sobre el ARTÍCULO (no sobre el programa): «Crítica de Película (año), de Director: ...» con dos o tres cosas concretas que estén en el texto.
- `related` [n, n]: dos artículos afines (mismo oficio, tema o cineasta), que salen al final.
- `films`: primero la película principal. Las que se nombran en el texto salen en la línea «Sobre...» y como tema en los datos estructurados; las demás, solo como mención.
El titular visible sigue siendo el que se ve al compartir en redes. No poner estrellas ni notas inventadas, ni repetir palabras clave en el texto.
