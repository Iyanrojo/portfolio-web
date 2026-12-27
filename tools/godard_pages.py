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
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,400..800;1,400&family=Newsreader:ital,opsz,wght@0,6..72,400..500;1,6..72,400&display=swap" rel="stylesheet">
<link href="css/godard.css" rel="stylesheet">
</head>
<body%s>
%s
<footer><a href="./">Iyán Rojo</a><a class="lang" id="lang" href="es/%s" hreflang="es" lang="es" title="Ver en español">ES / <b>EN</b></a></footer>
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

def art(e, eager=False):
    return '<img src="photos/gd-%d.svg" alt="%s" width="400" height="500"%s>' % (e["n"], t("Illustration for the article on %s, by %s" % (e["films"][0][0][0], e["films"][0][1]), "Ilustración del artículo sobre %s, de %s" % (e["films"][0][0][1], e["films"][0][1])), "" if eager else ' loading="lazy"')

def tile(e, cls="", eager=False):
    """A printed tile: original artwork photos/gd-<n>.svg over a panel of ink (bg, ink) with the title."""
    return '<a class="tile %s" href="%s.html" style="--bg:%s;--on:%s">%s<h2>%s</h2></a>' % (cls, e["slug"], e["bg"], e["ink"], art(e, eager), t(*e["title"]))

def named(e):
    """The films the article is really about (named in its text), and the ones only mentioned on the radio."""
    text = " ".join(b[2] for b in e["body"]).lower()
    a = [f for f in e["films"] if f[0][1].lower() in text] or e["films"][:1]
    return a, [f for f in e["films"] if f not in a]

def subjects(e):
    """The main film, and the others with a question or a place of their own in the title, headings or description: links on the front page."""
    text = " ".join([e["title"][1], e["seo_title"][1], e["seo"][1]] + [b[2] for b in e["body"] if b[0] == "h"]).lower()
    return [f for k, f in enumerate(e["films"]) if k == 0 or (f[0][1].lower() in text and f in named(e)[0])]

def about(e):
    """Visible line under the byline: film, director and year."""
    fs = named(e)[0][:3]
    en = ", ".join("<em>%s</em>%s" % (f[0][0], f[2] and " (%s)" % f[2]) for f in fs); es = ", ".join("<em>%s</em>%s" % (f[0][1], f[2] and " (%s)" % f[2]) for f in fs)
    d = list(dict.fromkeys(f[1] for f in fs))
    if len(d) == 1 and d[0] != "Iyán Rojo": en += ", by " + " and ".join(d[0].rsplit(", ", 1)); es += ", de " + " y ".join(d[0].rsplit(", ", 1))
    return t("On " + en, "Sobre " + es)

def forms(slug):
    if slug == "general":
        h = t("Suggestions", "Buzón de sugerencias")
        p = t('Which film, series or director should we talk about? Write to <a href="%s">hola@iyanrojo.com</a>.' % MAIL, '¿De qué película, serie o cineasta deberíamos hablar? Escribe a <a href="%s">hola@iyanrojo.com</a>.' % MAIL)
    else:
        h = t("What did you think?", "¿Qué te ha parecido?")
        p = t('If you have seen it, tell me: <a href="%s">hola@iyanrojo.com</a>.' % MAIL, 'Si la has visto, cuéntamelo: <a href="%s">hola@iyanrojo.com</a>.' % MAIL)
    return '<section class="talkback"><div id="gd-comments" data-slug="%s"><h2>%s</h2><p>%s</p></div><div id="gd-news"></div></section>' % (slug, h, p)

def player(e, latest=False):
    """Only Iyán's section: the station's own recording on iVoox, played from audio[0] to audio[1] (seconds)."""
    a, b = e["audio"]; d = "%d:%02d" % divmod(int(b - a), 60)
    src = "https://www.ivoox.com/episodio-%d-muy-nuestro-samira-hidalgo_mf_%s_feed_1.mp3" % (e["n"], e["ivoox"])
    return '<section class="gd-audio" data-src="%s" data-a="%s" data-b="%s" aria-label="%s"><button type="button" aria-label="%s"></button><div><p><b>%s</b></p><input type="range" min="0" max="%d" value="0" step="1" aria-label="%s"><p class="t"><span>0:00</span><span>%s</span></p></div><p class="c">%s</p></section>' % (
        src, a, b, t("Radio section", "Sección de radio"), t("Play", "Reproducir"), t("Listen to the latest programme", "Escucha el último programa") if latest else t("Listen to my section on the radio", "Escucha mi sección en la radio"), int(b - a), t("Position", "Posición"), d,
        t('In Spanish. Recording by Onda Occidental, <a href="%s" target="_blank" rel="noopener">full programme on iVoox</a>.' % e["link"], 'Grabación de Onda Occidental. <a href="%s" target="_blank" rel="noopener">Programa completo en iVoox</a>.' % e["link"]))

def entry(e, eps):
    """An article: title and artwork, player, text with the trailers and a red band ("pull"), and the film and music lists."""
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
    hs = [j for j, x in enumerate(body) if x[0].startswith("<h2")]
    for q, j in enumerate(hs, 1): html_[j] = html_[j].replace("<h2>", '<h2 id="q%d">' % q, 1)      # targets of the list of questions
    asks = '<nav class="qs" aria-label="%s"><p>%s</p><ul>%s</ul></nav>' % (t("Questions in this article", "Preguntas de este artículo"), t("In this article", "En este artículo"),
        "".join('<li><a href="#q%d">%s</a></li>' % (q, t(body[j][1], body[j][2])) for q, j in enumerate(hs, 1)))
    if e.get("pull") and len(hs) > 2: html_[hs[2]] = '<blockquote class="band"><p>%s</p></blockquote>' % t(*e["pull"]) + html_[hs[2]]
    body = html_ + end
    mins = max(1, round(sum(len(b[2].split()) for b in e["body"]) / 200))
    songs = "".join('<li><a href="%s" target="_blank" rel="noopener"><b>%s</b> %s</a><span>%s</span></li>' % (html.escape(u), a, b, t(*c)) for a, b, u, c in e["music"])
    films = "".join("<li><b>%s</b><span>%s</span></li>" % (t(*f[0]), ", ".join(x for x in f[1:] if x)) for f in e["films"])
    i = eps.index(e); more = [x for n in e.get("related", []) for x in eps if x["n"] == n][:2] or [eps[(i + k) % len(eps)] for k in (1, 2)]
    out(e["slug"] + ".html", "\n".join([
        '<main><article><header class="head"><a class="home" href="%s">%s</a><div class="ti"><h1>%s</h1><p class="lead">%s</p><p class="by"><b>%s</b><span>%s</span><span>%s</span></p></div>' % (INDEX, NAME, t(*e["title"]), t(*e["lead"]),
            t("By Iyán Rojo", "Por Iyán Rojo"), about(e), t("%d-minute read" % mins, "%d minutos de lectura" % mins)),
        '<div class="art">%s<p class="side">%s</p></div></header>' % (art(e, True), when(e)),
        asks, player(e), '<div class="text">%s</div></article>' % "\n".join(body),
        '<section class="lists"><div><h2>%s</h2><ul>%s</ul></div><div><h2>%s</h2><ul>%s</ul></div></section>' % (t("Films", "Películas"), films, t("Music, on YouTube", "Música, en YouTube"), songs),
        forms(e["slug"]), '<div class="next">%s</div>' % "".join(tile(m) for m in more), "</main>"]), e)

def index(eps):
    """The front page: Iyán's picture with the title and introduction, then the mosaic (two large tiles and a narrow column with the player, rows of four and three)."""
    rest = eps[3:]; threes = next(k for k in range(4) if (len(rest) - 3 * k) % 4 == 0 and len(rest) >= 3 * k); fours = (len(rest) - 3 * threes) // 4
    rows = []                                                       # rows of three go between rows of four
    while fours or threes:
        if fours: rows.append(4); fours -= 1
        if threes: rows.append(3); threes -= 1
    shape = ["r1", "", "", "r2", "", "r3", "", "", "r4", "", "r1", ""]; tiles = []; k = 0
    for r in rows:
        for _ in range(r): tiles.append(tile(rest[k], ("w3 " if r == 4 else "w4 ") + shape[k % len(shape)])); k += 1
    films = " ".join('<a href="%s.html">%s</a>.' % (e["slug"], t(*f[0])) for e in eps for f in subjects(e))
    hero = '<header class="hero"><h1><span>Mamá,</span> <span>¿quién es</span> <span>Godard?</span></h1><img src="photos/gd-hero-1600.webp" srcset="photos/gd-hero-900.webp 900w, photos/gd-hero-1600.webp 1600w" sizes="(max-width:860px) 100vw, 52vw" width="1600" height="1796" fetchpriority="high" alt="%s"><div><p>%s</p><nav><a href="#films">%s</a><a href="work.html">%s</a><a href="contact.html">%s</a></nav></div></header>' % (
        t("Jean-Luc Godard looking through a film camera, with two red beams coming out of his glasses", "Jean-Luc Godard mira por una cámara de cine y de sus gafas salen dos haces de luz roja"),
        t("Every Thursday, <b>Iyán Rojo</b> talks about cinema on Samira Hidalgo’s programme <em>Muy Nuestro</em>, on Onda Occidental.",
          "Cada jueves, <b>Iyán Rojo</b> habla sobre cine en <em>Muy Nuestro</em>, el programa de Samira Hidalgo en Onda Occidental."),
        t("Films", "Películas"), t("My work", "Mis trabajos"), t("Contact", "Contacto"))
    out(INDEX, "\n".join(['<main>' + hero + '<div class="mosaic">',
        tile(eps[0], "w5 r3", True), tile(eps[1], "w4"), '<div class="w3 col">%s%s</div>' % (player(eps[0], True), tile(eps[2])),
        "\n".join(tiles), "</div></main>", '<section class="films" id="films"><h2>%s</h2><p>%s</p></section>' % (t("Films", "Películas"), films), forms("general")]))

def feed(eps):
    """es/godard.xml: the full articles in Spanish, for readers and for importing them into a newsletter."""
    from email.utils import format_datetime
    from datetime import datetime, timezone
    items = []
    for e in eps:
        u = "%s/es/%s.html" % (D, e["slug"]); y, m, d = map(int, e["date"].split("-"))
        body = '<p><img src="%s/photos/gd-%d.png" alt=""></p>' % (D, e["n"]) + "".join(("<h2>%s</h2>" if k == "h" else "<p>%s</p>") % es.replace('href="', 'href="%s/es/' % D) for k, en, es in e["body"]) + '<p><a href="%s">Escucha mi sección en la radio y ve los tráileres en iyanrojo.com</a></p>' % u
        items.append("<item><title>%s</title><link>%s</link><guid>%s</guid><pubDate>%s</pubDate><dc:creator>Iyán Rojo</dc:creator><description>%s</description><content:encoded><![CDATA[%s]]></content:encoded></item>" % (html.escape(e["title"][1]), u, u, format_datetime(datetime(y, m, d, 14, tzinfo=timezone.utc)), html.escape(e["lead"][1]), body))
    open("es/godard.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><title>%s</title><link>%s/es/%s</link><description>Un cuaderno de cine de Iyán Rojo.</description><language>es</language>\n%s\n</channel></rss>\n' % (NAME, D, INDEX, "\n".join(items)))

def setup(SEO):
    """Writes the English pages and returns (dictionary, structured data by page)."""
    eps = load(); feed(eps)
    SEO[INDEX] = ("Mamá, ¿quién es Godard? | Film criticism by Iyán Rojo",
        "Mamá, ¿quién es Godard? is Iyán Rojo’s film section on Muy Nuestro (Onda Occidental): essays on Wenders, Varda, Sorrentino, Scorsese and Nolan.",
        "Mamá, ¿quién es Godard? | Crítica de cine de Iyán Rojo",
        "Mamá, ¿quién es Godard? es la sección de cine de Iyán Rojo en Muy Nuestro (Onda Occidental): críticas de Wenders, Varda, Sorrentino, Scorsese o Nolan.", "photos/godard.png")
    index(eps)
    for e in eps:
        SEO[e["slug"] + ".html"] = (e["seo_title"][0], e["seo"][0], e["seo_title"][1], e["seo"][1], "photos/gd-%d.png" % e["n"])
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
    me = {"@type": "Person", **me, "name": "Iyán Rojo", "url": url("index.html", lang)}
    movie = lambda f: {"@type": "TVSeries" if "–" in f[2] or f[0][1] == "Segunda temporada" else "Movie", "name": f[0][i], **({"alternateName": f[0][1 - i]} if f[0][0] != f[0][1] else {}),
                       **({"dateCreated": f[2][:4]} if f[2] else {}), ("creator" if "–" in f[2] else "director"): [{"@type": "Person", "name": x} for x in f[1].split(", ")]}
    u = url(page, lang)
    return [series, {"@type": "BlogPosting", "@id": u + "#post", "headline": e["title"][i], "description": e["seo"][i], "url": u, "mainEntityOfPage": u,
             "inLanguage": lang, "datePublished": e["date"], "dateModified": e.get("modified", e["date"]), "author": me, "publisher": me, "articleSection": "Cine", "wordCount": sum(len(b[1 + i].split()) for b in e["body"]), "image": D + "/photos/gd-%d.png" % e["n"],
             "about": [movie(f) for f in named(e)[0]], **({"mentions": [movie(f) for f in named(e)[1]]} if named(e)[1] else {}), "alternativeHeadline": e["seo_title"][i].split(" | ")[0],
             "isPartOf": {"@id": series["@id"]},
             "associatedMedia": {"@type": "RadioEpisode", "episodeNumber": e["n"], "name": "Muy Nuestro, programa %d" % e["n"], "url": e["link"], "datePublished": e["date"], "inLanguage": "es"}},
            {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Inicio" if i else "Home", "item": url("index.html", lang)},
             {"@type": "ListItem", "position": 2, "name": NAME, "item": url(INDEX, lang)},
             {"@type": "ListItem", "position": 3, "name": e["title"][i], "item": u}]}]
