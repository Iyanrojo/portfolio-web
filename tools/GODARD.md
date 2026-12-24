# «Mamá, ¿quién es Godard?», blog de cine

El programa de radio es la semilla y el artículo es la obra. Cada programa en el que Iyán hable de cine da lugar a un artículo de autor, al nivel de una revista de crítica (Caimán, Cahiers du cinéma). No es un resumen del programa.

Publicar uno: `python3 tools/godard_audio.py <número>` (transcribe), leer la transcripción completa de la sección, escribir `tools/godard/<número>.json` (copia la forma de `26.json`), dibujar la portada, `python3 tools/build_es.py`, `python3 tools/godard_cards.py <número>`, commit y push a main.

## El artículo (`body`)
- Firma: Iyán Rojo. Voz: primera persona del singular («yo»), en español y en inglés. Nunca «Iyán…» en tercera persona ni «nosotros».
- Extensión: hasta 900 palabras en español; el largo lo pide el texto. Forma: lista de bloques `["p", inglés, español]` y `["h", inglés, español]`. Dos párrafos de entrada y después tres o cuatro apartados con titular (de 2 a 6 palabras, concreto).
- Punto de partida: lo que Iyán dijo. Sus juicios mandan (si algo le parece fallido, el artículo lo dice y lo argumenta). A partir de ahí hay libertad crítica: tesis propia, análisis formal (plano, montaje, luz, sonido, interpretación), contexto y comparaciones con otras películas.
- Cada artículo sostiene una idea y la lleva hasta el final. Describe planos y escenas concretas. Incluye anécdotas de rodaje contrastadas. Admite reparos.
- NUNCA inventar vivencias, viajes, recuerdos ni opiniones biográficas de Iyán: solo lo que cuente en la transcripción. Si dijo que no ha visto una película, el artículo no puede afirmar que la vio.
- Estilo: frases claras, imágenes precisas, humor sobrio. Sin tópicos («obra maestra imprescindible», «no deja indiferente»), sin listas, sin muletillas, sin rayas largas. No destripar finales sin necesidad.
- Todo dato (nombres, títulos, años, premios, cifras, rodaje) se comprueba en la web. La transcripción automática falla con los nombres propios. Si en antena hubo un error, se da el dato correcto sin señalarlo. Si no se puede comprobar, no se pone.
- No publicar anécdotas de terceros identificables, datos personales, política de partidos ni acusaciones a personas reales. No reproducir letras, poemas ni párrafos ajenos.

## Reescribir hasta que suene a persona
La primera versión nunca se publica. Lo ha pedido Iyán: debe leerse como un cineasta que piensa en voz alta sobre cine. Mínimo tres pasadas, y las que hagan falta:
1. **Oído.** Volver a la transcripción y rescatar cómo habla él: sus dudas, sus despistes, su humor, sus palabras. Al menos tres detalles del texto tienen que salir de lo que dijo ese día (un nombre que no le vino, algo que leyó, una manía). Es lo que ningún otro crítico podría escribir.
2. **Oficio.** Mirar como quien rueda: dónde está la cámara, qué costó, qué habría pedido el productor, por qué no se corta. Una idea concreta vale más que tres adjetivos.
3. **Tijera.** Leerlo en voz alta y quitar: frases que resumen lo ya dicho, cierres con moraleja, preguntas retóricas de adorno, series de tres, «no es X, es Y», dos puntos con revelación, aforismos al final de cada párrafo, adjetivos de contraportada, conectores de redacción escolar. Los párrafos no deben medir todos lo mismo. Caben una frase corta, una duda sin resolver y una pega a la película.
Prueba final: si un párrafo pudiera firmarlo cualquiera, se reescribe o se borra. Mejor 550 palabras vivas que 800 correctas. No inventar vivencias para sonar humano. Tono de referencia: el artículo de «Perfect Days» de los bocetos de diciembre de 2026 («se me escaparon los nombres de los actores… Guardo las imágenes y pierdo los créditos»).

## Campos
- `audio`: [inicio, fin] en segundos de la sección de Iyán. Empieza cuando Samira lo presenta y acaba en la despedida, antes de la canción. Se afina con `python3 tools/godard_audio.py <número> cut <minuto:segundo>`, una vez para cada extremo. La web reproduce solo ese tramo de la grabación de la emisora en iVoox, sin copiarla.
- `title` (tesis o imagen, con el nombre de la película o del cineasta), `lead` (una o dos frases que den ganas de leer), `seo` (160 caracteres como máximo: título, año, cineasta y «Mamá, ¿quién es Godard?»). Textos en pares [inglés, español].
- `slug`: `godard-<tema>`; no cambiarlo nunca una vez publicado. `minute`: minuto en que empieza la sección. `ivoox`: número `rf_` del episodio. `modified`: fecha de la última revisión.
- `music`: enlace al vídeo oficial de YouTube, comprobado con oembed. `films`: películas tratadas.
- `trailers` [[título inglés, título español], id de YouTube, canal]: oficiales si existen y comprobados con oembed. Se colocan solos entre los apartados.
- Enlaces internos `<a class="u" href="godard-….html">` a otros artículos cuando venga a cuento: uno o dos por texto.

## Imágenes
- Portada: ilustración original a todo color `photos/gd-<número>.svg` (viewBox 0 -50 1600 700, escena reconocible por el tema, sin texto) con `bg`, `ink` (contraste suficiente) y `pos` (parte visible en móvil). Nunca imitar el cartel, un personaje ni un plano concreto.
- No usar fotogramas ni carteles: tienen derechos. Las imágenes reales las ponen los tráileres.
- NUNCA poner fotografías de Iyán: lo ha pedido expresamente.

## Estado
Pública desde el 23 de diciembre de 2026: en el menú («Radio»), en el sitemap y con datos estructurados. Comentarios y boletín: `js/godard.js`, variable `API` (dirección del Apps Script; el código está en los documentos del proyecto WEBSITE). Si en un programa par no sale Iyán, no se crea artículo.
