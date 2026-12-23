# Sección «Mamá, ¿quién es Godard?»

Cada programa es un archivo `tools/godard/<número>.json`. Publicar uno: `python3 tools/godard_audio.py <número>`, escribir el JSON (copia la forma de `46.json`), `python3 tools/build_es.py`, commit y push a main.

Reglas del contenido
- Textos en pares [inglés, español]. Español primero en calidad; frases cortas y sobrias. Se escribe SIEMPRE en primera persona del plural («hablamos de…», «nos gusta…», «recomendamos…»), en español y en inglés («we»). Nunca «Iyán…» en tercera persona. Entre comillas solo lo que dijo literalmente.
- `talk`: solo lo que se dice en el programa. `more`: datos ampliados y comprobados en la web (biografías, rodaje, obra original). Si en antena hubo un dato inexacto, se da el correcto en `more` sin señalarlo.
- La transcripción es automática: comprobar en la web todos los nombres propios, títulos y años.
- No publicar anécdotas de terceros, datos personales, comentarios políticos ni alusiones a delitos o polémicas de personas reales.
- Música: enlace al vídeo oficial de YouTube, comprobado con oembed. Si no se encuentra, enlace de búsqueda de YouTube. No reproducir letras.
- `slug`: `godard-<tema>`. `minute`: minuto en que empieza la sección. `ivoox`: número `rf_` del enlace del episodio.
- No usar fotogramas ni carteles: tienen derechos.
- Si en un programa par no sale Iyán, no se crea entrada.

Comentarios y boletín: `js/godard.js`, variable `API` (dirección del Apps Script; el código está en los documentos del proyecto WEBSITE).

Estado: pública (desde el 23 de diciembre de 2026)
- Está en el menú («Radio»), en el sitemap y abierta a buscadores. Cada entrada nueva entra sola en el índice, el sitemap y los datos estructurados al ejecutar build_es.py.
- SEO de cada entrada: `title` con el nombre de la película o del cineasta; `seo` de 160 caracteres como máximo, con título, año y «Mamá, ¿quién es Godard?»; enlaces internos (`class="u"`) a otras entradas cuando se mencione algo ya tratado.
- Diseño propio en `css/godard.css`. Campos visuales del JSON: `bg` (color de la portada), `ink` (color del texto encima), `pos` (parte de la portada que se ve en móvil), `trailers` [[título en inglés, título en español], id de YouTube, canal], siempre tráileres publicados por la distribuidora si existen, y `photo` [archivo, página del proyecto o ""]: una foto del propio Iyán que encaje con el tema.
- Portada: ilustración original a todo color `photos/gd-<número>.svg` (viewBox 0 -50 1600 700, escena reconocible por el tema, el título va debajo) y su versión `photos/gd-<número>.png` (1200×630, se hace con `python3 tools/godard_cards.py <número>`). Nunca imitar el cartel, un personaje ni un plano concreto de la película.
