# Sección «Mamá, ¿quién es Godard?»

Cada programa es un archivo `tools/godard/<número>.json`. Publicar uno: `python3 tools/godard_audio.py <número>`, escribir el JSON (copia la forma de `46.json`), `python3 tools/build_es.py`, commit y push a main.

Reglas del contenido
- Textos en pares [inglés, español]. Español primero en calidad; frases cortas y sobrias. Se escribe en tercera persona («Iyán…»); entre comillas solo lo que dijo literalmente.
- `talk`: solo lo que se dice en el programa. `more`: datos ampliados y comprobados en la web (biografías, rodaje, obra original). Si en antena hubo un dato inexacto, se da el correcto en `more` sin señalarlo.
- La transcripción es automática: comprobar en la web todos los nombres propios, títulos y años.
- No publicar anécdotas de terceros, datos personales, comentarios políticos ni alusiones a delitos o polémicas de personas reales.
- Música: enlace al vídeo oficial de YouTube, comprobado con oembed. Si no se encuentra, enlace de búsqueda de YouTube. No reproducir letras.
- `slug`: `godard-<tema>`. `minute`: minuto en que empieza la sección. `ivoox`: número `rf_` del enlace del episodio.
- No usar fotogramas ni carteles: tienen derechos.
- Si en un programa par no sale Iyán, no se crea entrada.

Comentarios y boletín: `js/godard.js`, variable `API` (dirección del Apps Script; el código está en los documentos del proyecto WEBSITE).

Estado: prueba oculta (dic. 2026)
- Es una web aparte, sin enlace en el menú, con noindex y fuera del sitemap. NO enlazarla ni quitar el noindex hasta que Iyán lo pida.
- Diseño propio en `css/godard.css`. Campos visuales del JSON: `bg` (color de la portada), `ink` (color del texto encima), `pos` (parte de la portada que se ve en móvil) y `trailers` [[título en inglés, título en español], id de YouTube, canal], siempre tráileres publicados por la distribuidora si existen.
- Portada: dibujo original y abstracto `photos/gd-<número>.svg` (viewBox 0 -50 1600 700; el título va debajo, no encima) y su versión `photos/gd-<número>.png` (1200×630). Nunca imitar el cartel ni un personaje. Si hay una imagen con permiso, ponerla en `cover`.
