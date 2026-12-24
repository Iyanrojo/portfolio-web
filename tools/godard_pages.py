"""«Mamá, ¿quién es Godard?»: builds the radio section from tools/godard/*.json (one file per programme).

build_es.py calls this module, so publishing a programme is: add its JSON, run python3 tools/build_es.py.
In the JSON every text is a pair [English, Spanish]. See tools/GODARD.md.
"""
import glob, html, json, os
D = "https://iyanrojo.com"
INDEX = "mama-quien-es-godard.html"
NAME = "Mamá, ¿quién es Godard?"
FEED = "https://www.ivoox.com/podcast-muy-nuestro-samira-hidalgo_sq_f13206554_1.html"
MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
MON = "January February March April May June July August September October November December".split()

def load():
    eps = [json.load(open(f, encoding="utf-8")) for f in glob.glob("tools/godard/[0-9]*.json")]
    return sorted(eps, key=lambda e: -e["n"])

def date(e):
    y, m, d = e["date"].split("-")
    return "%d %s %s" % (int(d), MON[int(m) - 1], y), "%d de %s de %s" % (int(d), MES[int(m) - 1], y)

ES = {}
def t(en, es):
    ES[en] = es
    return en

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="index, follow, max-image-preview:large">
<title>x</title>
<meta name="description" content="x">
<!-- SEO --><!-- /SEO -->
<link href="https://fonts.googleapis.com" rel="preconnect">
<link crossorigin href="https://fonts.gstatic.com" rel="preconnect">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..700&display=swap" rel="stylesheet">
<link href="css/godard.css" rel="stylesheet">
</head>
<body%s>
%s
<footer><a href="index.html">Iyán Rojo</a><a class="lang" id="lang" href="es/%s" hreflang="es" lang="es" title="Ver en español">ES / <b>EN</b></a></footer>
<script src="js/lang.js"></script>
<script src="js/godard.js"></script>
</body>
</html>
"""
MAIL = "mailto:hola@iyanrojo.com?subject=Mam%C3%A1%2C%20%C2%BFqui%C3%A9n%20es%20Godard%3F"

def out(page, main, e=None):
    style = ' style="--bg:%s;--on:%s"' % (e["bg"], e["ink"]) if e else ""
    open(page, "w", encoding="utf-8").write(SHELL % (style, main, page))

def when(e):
    return t("Programme %d, %s" % (e["n"], date(e)[0]), "Programa %d, %s" % (e["n"], date(e)[1]))

def cover(e, tag, link=False):
    """Full-width cover: original artwork photos/gd-<n>.svg (or the file in "cover") with the title on it."""
    inner = '<img src="%s" alt="%s"%s style="object-position:%s 50%%"><div class="cover-t"><p>%s</p><%s>%s</%s>%s</div>' % (
        e.get("cover", "photos/gd-%d.svg" % e["n"]), "" if link else t("Illustration for the programme: %s" % e["title"][0], "Ilustración del programa: %s" % e["title"][1]), ' loading="lazy"' if link else "", e.get("pos", "50%"), when(e), tag, t(*e["title"]), tag, "" if link else "<p class=\"lead\">%s</p>" % t(*e["lead"]))
    st = ' style="--bg:%s;--on:%s"' % (e["bg"], e["ink"])
    return '<a class="cover" href="%s.html"%s>%s</a>' % (e["slug"], st, inner) if link else '<header class="cover"%s>%s</header>' % (st, inner)

def forms(slug):
    if slug == "general":
        h = t("Suggestions", "Buzón de sugerencias")
        p = t('Which film, series or director should we talk about? Write to <a href="%s">hola@iyanrojo.com</a>.' % MAIL, '¿De qué película, serie o cineasta deberíamos hablar? Escribe a <a href="%s">hola@iyanrojo.com</a>.' % MAIL)
    else:
        h = t("What did you think?", "¿Qué te ha parecido?")
        p = t('If you have seen it, tell me: <a href="%s">hola@iyanrojo.com</a>.' % MAIL, 'Si la has visto, cuéntamelo: <a href="%s">hola@iyanrojo.com</a>.' % MAIL)
    return '<section class="talkback"><div id="gd-comments" data-slug="%s"><h2>%s</h2><p>%s</p></div><div id="gd-news"></div></section>' % (slug, h, p)

def player(e):
    """Only Iyán's section: the station's own recording on iVoox, played from audio[0] to audio[1] (seconds)."""
    a, b = e["audio"]; d = "%d:%02d" % divmod(int(b - a), 60)
    src = "https://www.ivoox.com/episodio-%d-muy-nuestro-samira-hidalgo_mf_%s_feed_1.mp3" % (e["n"], e["ivoox"])
    return '<section class="gd-audio" data-src="%s" data-a="%s" data-b="%s" aria-label="%s"><button type="button" aria-label="%s"></button><div><p><b>%s</b></p><input type="range" min="0" max="%d" value="0" step="1" aria-label="%s"><p class="t"><span>0:00</span><span>%s</span></p></div><p class="c">%s</p></section>' % (
        src, a, b, t("Radio section", "Sección de radio"), t("Play", "Reproducir"), t("Listen to my section on the radio", "Escucha mi sección en la radio"), int(b - a), t("Position", "Posición"), d,
        t('In Spanish. Recording by Onda Occidental, <a href="%s" target="_blank" rel="noopener">full programme on iVoox</a>.' % e["link"], 'Grabación de Onda Occidental. <a href="%s" target="_blank" rel="noopener">Programa completo en iVoox</a>.' % e["link"]))

def entry(e, eps):
    """An article: cover, byline, player, text with the trailers between its sections, and the film and music lists."""
    body = [["<h2>%s</h2>" if k == "h" else "<p>%s</p>", en, es] for k, en, es in e["body"]]
    html_ = [b[0] % t(b[1], b[2]) for b in body]
    last = 0; end = []   # each trailer goes after the first paragraph that names its film, never before the second one
    for n, i, b in e.get("trailers", []):
        v = '<figure class="vid"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0" title="%s" loading="lazy" allow="fullscreen; encrypted-media; picture-in-picture" allowfullscreen></iframe><figcaption>%s</figcaption></figure>' % (
            i, html.escape(n[1]), t("Trailer for %s (%s, YouTube)" % (html.escape(n[0], quote=False), b), "Tráiler de %s (%s, YouTube)" % (html.escape(n[1], quote=False), b)))
        k = next((j for j, x in enumerate(body) if j > last and x[0].startswith("<p") and "<em>%s</em>" % n[1] in x[2]), None)
        if k is None and last == 0 and not end: k = 1
        if k is None: end.append(v)
        else: html_[k] += v; last = k
    body = html_ + end
    mins = max(1, round(sum(len(b[2].split()) for b in e["body"]) / 200))
    songs = "".join('<li><a href="%s" target="_blank" rel="noopener"><b>%s</b> %s</a><span>%s</span></li>' % (html.escape(u), a, b, t(*c)) for a, b, u, c in e["music"])
    films = "".join("<li><b>%s</b><span>%s</span></li>" % (t(*f[0]), ", ".join(x for x in f[1:] if x)) for f in e["films"])
    i = eps.index(e); more = [eps[(i + k) % len(eps)] for k in (1, 2)]
    out(e["slug"] + ".html", "\n".join([
        '<a class="home" href="%s">%s</a>' % (INDEX, NAME), "<main><article>", cover(e, "h1"),
        '<p class="by"><span>%s</span><span>%s</span></p>' % (t("By Iyán Rojo", "Por Iyán Rojo"), t("%d-minute read" % mins, "%d minutos de lectura" % mins)),
        player(e), '<div class="text">%s</div></article>' % "\n".join(body),
        '<section class="lists"><div><h2>%s</h2><ul>%s</ul></div><div><h2>%s</h2><ul>%s</ul></div></section>' % (t("Films", "Películas"), films, t("Music, on YouTube", "Música, en YouTube"), songs),
        forms(e["slug"]), '<div class="next">%s</div>' % "".join(cover(m, "h2", True) for m in more), "</main>"]), e)

def index(eps):
    out(INDEX, "\n".join(['<main><header class="front"><h1>%s</h1><p>%s</p></header>' % (NAME,
        t("A film journal by Iyán Rojo. Every Thursday I talk about cinema with Samira Hidalgo in Muy Nuestro, on Onda Occidental Cantabria, and an article grows out of each programme.",
          "Un cuaderno de cine de Iyán Rojo. Cada jueves hablo de películas con Samira Hidalgo en Muy Nuestro, en Onda Occidental Cantabria, y de cada programa nace un artículo.")),
        "".join(cover(e, "h2", True) for e in eps), forms("general"), "</main>"]))

def setup(SEO):
    """Writes the English pages and returns (dictionary, structured data by page)."""
    eps = load()
    SEO[INDEX] = ("Mamá, ¿quién es Godard? · Film criticism · Iyán Rojo",
        "Film criticism by Iyán Rojo: articles on Wenders, Varda, Sorrentino, Scorsese or Nolan that grow out of his radio section on Onda Occidental, with the audio.",
        "Mamá, ¿quién es Godard? · Crítica de cine · Iyán Rojo",
        "Crítica de cine de Iyán Rojo: artículos sobre Wenders, Varda, Sorrentino, Scorsese o Nolan que nacen de su sección de radio en Onda Occidental. Con el audio.", "photos/godard.png")
    index(eps)
    for e in eps:
        SEO[e["slug"] + ".html"] = (e["title"][0] + " · Mamá, ¿quién es Godard?", e["seo"][0], e["title"][1] + " · Mamá, ¿quién es Godard?", e["seo"][1], "photos/gd-%d.png" % e["n"])
        entry(e, eps)
    json.dump([dict(n=e["n"], date=e["date"], title=e["title"][1], lead=e["lead"][1], url=D + "/es/" + e["slug"] + ".html") for e in eps],
              open("godard.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return ES, {e["slug"] + ".html": e for e in eps}

def ld(page, lang, eps, url, me):
    i = 1 if lang == "es" else 0
    series = {"@type": "RadioSeries", "@id": D + "/" + INDEX + "#series", "name": NAME, "alternateName": ["Mamá quién es Godard", "¿Mamá, quién es Godard?"],
              "url": url(INDEX, lang), "inLanguage": "es", "author": me, "image": D + "/photos/godard.png",
              "genre": "Cine", "isPartOf": {"@type": "RadioSeries", "name": "Muy Nuestro, con Samira Hidalgo", "url": FEED},
              "productionCompany": {"@type": "Organization", "name": "Onda Occidental Cantabria", "url": "https://www.ondaoccidental.es/"}}
    if page == INDEX:
        return [series, {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": e["title"][i], "url": url(e["slug"] + ".html", lang)}
                for k, e in enumerate(sorted(eps.values(), key=lambda e: -e["n"]))]}]
    e = eps.get(page)
    if not e: return None
    u = url(page, lang)
    return [series, {"@type": "BlogPosting", "@id": u + "#post", "headline": e["title"][i], "description": e["seo"][i], "url": u, "mainEntityOfPage": u,
             "inLanguage": lang, "datePublished": e["date"], "dateModified": e.get("modified", e["date"]), "author": me, "publisher": me, "articleSection": "Cine", "wordCount": sum(len(b[1 + i].split()) for b in e["body"]), "image": D + "/photos/gd-%d.png" % e["n"],
             "about": [{"@type": "Movie", "name": f[0][i], **({"dateCreated": f[2]} if f[2] else {}), "director": {"@type": "Person", "name": f[1]}} for f in e["films"]],
             "isPartOf": {"@id": series["@id"]},
             "associatedMedia": {"@type": "RadioEpisode", "episodeNumber": e["n"], "name": "Muy Nuestro, programa %d" % e["n"], "url": e["link"], "datePublished": e["date"], "inLanguage": "es"}},
            {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Inicio" if i else "Home", "item": url("index.html", lang)},
             {"@type": "ListItem", "position": 2, "name": NAME, "item": url(INDEX, lang)},
             {"@type": "ListItem", "position": 3, "name": e["title"][i], "item": u}]}]
