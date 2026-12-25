# «Mamá, ¿quién es Godard?», blog de cine

Cada programa en el que Iyán hable de cine da lugar a un artículo de autor, al nivel de una revista de crítica (Caimán, Cahiers du cinéma). Parte de lo hablado en antena, lo cita y lo une a una investigación propia.

Publicar uno: `python3 tools/godard_audio.py <número>` (transcribe), leer la transcripción completa de la sección, escribir `tools/godard/<número>.json` (copia la forma de `26.json`), dibujar la portada, `python3 tools/build_es.py`, `python3 tools/godard_cards.py <número>`, commit y push a main.

## El artículo (`body`)
- Firma: Iyán Rojo. Voz: primera persona del singular («yo»), en español y en inglés. Nunca «Iyán…» en tercera persona ni «nosotros».
- Forma: lista de bloques `["p", inglés, español]` y `["h", inglés, español]`. Dos o tres párrafos de entrada y después de tres a cinco apartados con una pregunta como titular.
- Punto de partida: lo que Iyán dijo. Sus juicios mandan (si algo le parece fallido, el artículo lo dice y lo argumenta). A partir de ahí hay libertad crítica: tesis propia, análisis formal (plano, montaje, luz, sonido, interpretación), contexto y comparaciones con otras películas.
- Cada artículo sostiene una idea y la lleva hasta el final. Describe planos y escenas concretas. Incluye anécdotas de rodaje contrastadas. Admite reparos.
- NUNCA inventar vivencias, viajes, recuerdos ni opiniones biográficas de Iyán: solo lo que cuente en la transcripción. Si dijo que no ha visto una película, el artículo no puede afirmar que la vio.
- Estilo: frases claras, imágenes precisas, humor sobrio. Sin tópicos («obra maestra imprescindible», «no deja indiferente»), sin listas, sin muletillas, sin rayas largas. No destripar finales sin necesidad.
- Todo dato (nombres, títulos, años, premios, cifras, rodaje) se comprueba en la web. La transcripción automática falla con los nombres propios. Si en antena hubo un error, se da el dato correcto sin señalarlo. Si no se puede comprobar, no se pone.
- No publicar anécdotas de terceros identificables, datos personales, política de partidos ni acusaciones a personas reales. No reproducir letras, poemas ni párrafos ajenos.

## La premisa (25 de diciembre de 2026, manda sobre todo lo demás)
Iyán: «Los textos suenan muy IA. Mantén el headline al inicio, luego haz referencia al programa: esta semana hablamos… No puede ser tan abstracto. Investiga sobre cada peli, coteja otros artículos, fusiona eso con lo hablado en el programa. Eres un articulista de Cahiers du cinéma que se inspira en lo hablado en mi programa y lo referencia». Y después: «Tiene que generar visitas para poner publicidad en el futuro».

Sustituye a las normas anteriores de «entrar por la película» y «más poesía».
1. **Titular** (`title`): se mantiene arriba y puede ser sugerente. Debajo, el `lead`: dos o tres frases informativas, de qué va el artículo y qué se va a encontrar el lector.
2. **Arranque**: «Esta semana hablamos de…», con el motivo real de ese programa (una fecha, un chiste, algo que le había pasado a Iyán) y la película con su año y su director antes del tercer párrafo.
3. **El programa va por dentro del texto**, no solo en la entrada: lo que Iyán dijo, sus anécdotas, sus bromas y las respuestas de Samira aparecen donde ayudan a hablar de la película («en antena dije…», «Samira lo resumió así»). Sus opiniones son la tesis.
4. **Documentación**: antes de escribir, buscar al menos cuatro críticas o artículos serios (Cahiers, Caimán, Sight and Sound, El País, The Guardian, New Yorker, RogerEbert.com, entrevistas, American Cinematographer…) y datos de rodaje. Citar a dos o más críticos por su nombre o su medio, con sus palabras resumidas, y decir en qué está de acuerdo Iyán y en qué no. Buscar también a quien no le gustó. Nada de citas inventadas ni atribuciones de memoria; citas literales, muy cortas o ninguna.
5. **Concreto, nunca abstracto**: escenas contadas de forma que las entienda quien no la ha visto (quién, dónde, qué hace la cámara, qué se oye), cifras, fechas, nombres, cómo se rodó. Un argumento explicado en un párrafo. Si una frase no se puede comprobar, ni discutir, ni imaginar, sobra.
6. **Los apartados son preguntas** (petición de Iyán, 25 de diciembre). De tres a cinco, escritas como las teclearía alguien en un buscador: «¿De qué va…?», «¿Qué es…?», «¿Qué significa…?», «¿Cómo fue el rodaje?», «¿Cómo se rodó el plano de…?», «¿Cuánto costó?», «¿Qué pasa al final?», «¿Es una historia real?». La web las reúne sola al principio del artículo, como índice pulsable. La primera o segunda frase del apartado ya contesta; luego viene la opinión. «¿Cuánto costó?» solo si hay cifras fiables (Box Office Mojo, The Numbers, ICAA, prensa del sector); si las fuentes no coinciden, se dice el margen. Nunca una pregunta cuya respuesta no esté en el texto.
7. **Extensión**: de 580 a 750 palabras en español. Uno o dos enlaces a otros artículos.
8. **Final**: una recomendación, una broma o una opinión. Nada de imagen poética.

Prohibido, porque suena a IA: párrafos de una línea con efecto, aforismos al cerrar párrafo, «no es X, es Y», series de tres, metáforas generales («como quien…», «un país entero cabe en…»), silencios, luces y huecos usados como símbolos, preguntas retóricas de adorno, adjetivos de contraportada, rayas largas. Tampoco inventar recuerdos, gestos o rutinas de Iyán para sonar cercano: si no está en la transcripción, no se escribe.
No escribir en el artículo que la sección está hecha sin inteligencia artificial.
Referencias: `6.json` («Memento»), `22.json` («Días del cielo»), `34.json` («Gaspar Noé»), `44.json` («La cocina»).

## Revisar antes de publicar
1. **Oído**: volver a la transcripción y rescatar palabras suyas (humor, dudas, despistes). 
2. **Datos**: cada nombre, año, cifra y atribución, comprobado. Lo dudoso se quita.
3. **Tijera**: leer en voz alta y borrar lo que podría ir en la crítica de cualquier otra película.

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
- `seo_title` [en, es]: «Película, de Director: crítica | Iyán Rojo», o con lo que más se busca de ella («Deseando amar: crítica y final explicado | Iyán Rojo») si el artículo lo responde. Título con el que la gente la busca en España, hasta 66 caracteres. Si el tema es un cineasta, su nombre va primero.
- `seo` [en, es]: descripción de 120 a 160 caracteres sobre el ARTÍCULO (no sobre el programa): «Crítica de Película (año), de Director: ...» con dos o tres cosas concretas que estén en el texto.
- `related` [n, n]: dos artículos afines (mismo oficio, tema o cineasta), que salen al final.
- `films`: primero la película principal. Las que se nombran en el texto salen en la línea «Sobre...» y como tema en los datos estructurados; las demás, solo como mención.
El titular visible sigue siendo el que se ve al compartir en redes. No poner estrellas ni notas inventadas, ni repetir palabras clave en el texto.
