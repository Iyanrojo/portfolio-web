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

def head(title):
    s = open("golf-santa-marina.html", encoding="utf-8").read()
    top, rest = s.split("<main", 1)
    foot = rest[rest.index("<footer>"):]
    top = top.replace('<body class="pp-page pi-page">', '<body class="gd-page">').replace('<a class="on" href="work.html">', '<a href="work.html">')
    top = top.replace('<li><a href="%s">Radio</a></li>' % INDEX, '<li><a class="on" href="%s">Radio</a></li>' % INDEX)
    return top, foot

FORMS = """<section class="gd-sec" id="comments"><h2>%s</h2><div id="gd-comments" data-slug="%s"><p>%s</p></div></section>
<section class="gd-sec" id="newsletter"><div id="gd-news"></div></section>"""

def forms(slug):
    if slug == 'general': return FORMS % (t('Suggestions', 'Buzón de sugerencias'), slug,
        t('Which film, director or series should we talk about? Write to me at <a class="u" href="mailto:hola@iyanrojo.com?subject=Sugerencia">hola@iyanrojo.com</a>.',
          '¿De qué película, serie o cineasta deberíamos hablar? Escríbeme a <a class="u" href="mailto:hola@iyanrojo.com?subject=Sugerencia">hola@iyanrojo.com</a>.'))
    return FORMS % (t("Your turn", "Te toca"), slug,
        t('Have you seen it? Do you disagree? Is there a film we should talk about? Write to me at <a class="u" href="mailto:hola@iyanrojo.com?subject=Mam%C3%A1%2C%20%C2%BFqui%C3%A9n%20es%20Godard%3F">hola@iyanrojo.com</a>.',
          '¿La has visto? ¿No estás de acuerdo? ¿Hay alguna película de la que deberíamos hablar? Escríbeme a <a class="u" href="mailto:hola@iyanrojo.com?subject=Mam%C3%A1%2C%20%C2%BFqui%C3%A9n%20es%20Godard%3F">hola@iyanrojo.com</a>.'))

def out(page, main):
    top, foot = head(page)
    foot = foot.replace("golf-santa-marina.html", page).replace("js/player.js", "js/godard.js")
    open(page, "w", encoding="utf-8").write(top + main + "\n" + foot)

def entry(e, eps):
    p = ['<main class="gd"><article class="wrap gd-wrap">',
         '<a class="back small" href="%s">← %s</a>' % (INDEX, NAME),
         '<header class="gd-head"><p class="gd-meta">%s</p><h1>%s</h1><p class="gd-lead">%s</p></header>' % (
             t("Programme %d · %s" % (e["n"], date(e)[0]), "Programa %d · %s" % (e["n"], date(e)[1])), t(*e["title"]), t(*e["lead"])),
         '<section class="gd-sec gd-listen"><h2>%s</h2><div class="gd-player" data-id="%s"><button type="button">%s</button></div><p class="gd-note">%s</p></section>' % (
             t("Listen to the programme", "Escuchar el programa"), e["ivoox"], t("▶ Load the player", "▶ Cargar el reproductor"),
             t('The section starts around minute %s. The recording is hosted by Onda Occidental on iVoox, which may use its own cookies. <a class="u" href="%s" target="_blank" rel="noopener">Open on iVoox ↗</a>' % (e["minute"], e["link"]),
               'La sección empieza hacia el minuto %s. La grabación está alojada por Onda Occidental en iVoox, que puede usar sus propias cookies. <a class="u" href="%s" target="_blank" rel="noopener">Abrir en iVoox ↗</a>' % (e["minute"], e["link"]))),
         '<section class="gd-sec"><h2>%s</h2>%s</section>' % (t("In the programme", "En el programa"), "".join("<p>%s</p>" % t(*x) for x in e["talk"])),
         '<section class="gd-sec gd-more"><h2>%s</h2>%s</section>' % (t("To find out more", "Para saber más"),
             "".join("<div><h3>%s</h3><p>%s</p></div>" % (t(*h), t(*b)) for h, b in e["more"]))]
    rows = "".join('<li><a href="%s" target="_blank" rel="noopener"><b>%s</b> · %s ↗</a><span>%s</span></li>' % (html.escape(u), a, b, t(*c)) for a, b, u, c in e["music"])
    if e.get("trailer"):
        a, b, u = e["trailer"]
        rows += '<li><a href="%s" target="_blank" rel="noopener"><b>%s</b> · %s ↗</a><span>%s</span></li>' % (u, t(*a), b, t("Video", "Vídeo"))
    p.append('<section class="gd-sec"><h2>%s</h2><ul class="gd-list">%s</ul></section>' % (t("Music and videos, on YouTube", "Música y vídeos, en YouTube"), rows))
    p.append('<section class="gd-sec"><h2>%s</h2><ul class="gd-list">%s</ul></section>' % (t("Films mentioned", "Películas citadas"),
        "".join("<li><b>%s</b><span>%s, %s</span></li>" % (t(*f[0]), f[1], f[2]) for f in e["films"])))
    p.append(forms(e["slug"]))
    i = eps.index(e); nav = []
    if i > 0: nav.append('<a href="%s.html"><span>%s</span><b>%s</b></a>' % (eps[i-1]["slug"], t("Next", "Siguiente"), t(*eps[i-1]["title"])))
    if i + 1 < len(eps): nav.append('<a href="%s.html"><span>%s</span><b>%s</b></a>' % (eps[i+1]["slug"], t("Previous", "Anterior"), t(*eps[i+1]["title"])))
    p.append('<nav class="gd-nav">%s</nav></article></main>' % "".join(nav))
    out(e["slug"] + ".html", "\n".join(p))

def index(eps):
    items = "".join('<li><a href="%s.html"><span class="gd-meta">%s</span><h2>%s</h2><p>%s</p></a></li>' % (
        e["slug"], t("%d · %s" % (e["n"], date(e)[0]), "%d · %s" % (e["n"], date(e)[1])), t(*e["title"]), t(*e["lead"])) for e in eps)
    out(INDEX, "\n".join(['<main class="gd"><div class="wrap gd-wrap">',
        '<header class="gd-head gd-front"><h1>%s</h1><p class="gd-lead">%s</p><p class="gd-note">%s</p></header>' % (NAME,
          t("Iyán Rojo’s weekly film section in the radio programme Muy Nuestro, with Samira Hidalgo, on Onda Occidental Cantabria.",
            "La sección semanal de cine de Iyán Rojo en el programa de radio Muy Nuestro, con Samira Hidalgo, en Onda Occidental Cantabria."),
          t("In July 2026, in front of an exhibition in Arles, a child asked: «Mum, who is Godard?». The section took its name from there. Each entry gathers the recording, what was said, some background and the music.",
            "En julio de 2026, delante de una exposición en Arlés, un niño preguntó: «Mamá, ¿quién es Godard?». De ahí salió el nombre de la sección. Cada entrada reúne la grabación, lo que se contó, algo más de contexto y la música.")),
        '<ul class="gd-index">%s</ul>' % items,
        '<p class="gd-note"><a class="u" href="%s" target="_blank" rel="noopener">%s</a></p>' % (FEED, t("All the programmes of Muy Nuestro on iVoox ↗", "Todos los programas de Muy Nuestro en iVoox ↗")),
        forms("general"), '</div></main>']))

def setup(SEO):
    """Writes the English pages and returns (dictionary, structured data by page)."""
    eps = load()
    SEO[INDEX] = ("Mamá, ¿quién es Godard? · Film on the radio · Iyán Rojo",
        "Mamá, ¿quién es Godard?, the film section by Iyán Rojo in Muy Nuestro (Onda Occidental): recordings, summaries, background and music for every programme.",
        "Mamá, ¿quién es Godard? · Cine en la radio · Iyán Rojo",
        "Mamá, ¿quién es Godard?, la sección de cine de Iyán Rojo en Muy Nuestro (Onda Occidental): grabación, resumen, contexto y música de cada programa.", "photos/godard.png")
    index(eps)
    for e in eps:
        SEO[e["slug"] + ".html"] = (e["title"][0] + " · Mamá, ¿quién es Godard?", e["seo"][0], e["title"][1] + " · Mamá, ¿quién es Godard?", e["seo"][1], "photos/godard.png")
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
    if page == INDEX: return [series]
    e = eps.get(page)
    if not e: return None
    u = url(page, lang)
    return [series, {"@type": "BlogPosting", "@id": u + "#post", "headline": e["title"][i], "description": e["seo"][i], "url": u, "mainEntityOfPage": u,
             "inLanguage": lang, "datePublished": e["date"], "author": me, "image": D + "/photos/godard.png",
             "about": [{"@type": "Movie", "name": f[0][i], "dateCreated": f[2], "director": {"@type": "Person", "name": f[1]}} for f in e["films"]],
             "isPartOf": {"@id": series["@id"]},
             "associatedMedia": {"@type": "RadioEpisode", "episodeNumber": e["n"], "name": "Muy Nuestro, programa %d" % e["n"], "url": e["link"], "datePublished": e["date"], "inLanguage": "es"}},
            {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Inicio" if i else "Home", "item": url("index.html", lang)},
             {"@type": "ListItem", "position": 2, "name": NAME, "item": url(INDEX, lang)},
             {"@type": "ListItem", "position": 3, "name": e["title"][i], "item": u}]}]
