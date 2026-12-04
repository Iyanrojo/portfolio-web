#!/usr/bin/env python3
"""One-off: give every Films and Work case page the sober text block of the photo projects
(title, a few plain meta lines, one or two short paragraphs, links), keeping each page's images,
videos and their layout. Run once from the site folder, then tools/build_es.py."""
import os, re
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

Y = "https://www.youtube.com/watch?v="
PAGES = {
 "tierra.html": dict(title="TIERRA",
   meta=["2019", "Sahelices del Río, Castilla y León", "Documentary", "Direction &amp; edit: Iyán Rojo"],
   body=["Don Adolfo, the village schoolteacher, was murdered in Sahelices del Río during the Spanish Civil War. Testimonies and an investigation uncover a village with a great deal to tell."],
   links=[(Y + "FFCa6GAHRDk", "Watch on YouTube ↗")]),
 "somos-voces.html": dict(title="Somos Voces",
   meta=["Short documentary · Barcelona · 2020", "Direction: Rebeca Saavedra", "Director of photography: Iyán Rojo",
         "Winner, The Close:Up Edinburgh Docufest 2022", "Best Super Short Film, 8 &amp; HalFilm Awards"],
   body=["A sound collage, a concert of voices. A collective portrait of women who answered three questions: who am I? What moves me? What holds me back?",
         "We shot on film with a Krasnogorsk 16 mm camera and on a MiniDV camcorder, both provided by ESCAC as part of the One Year Filmmaking master’s programme."],
   links=[(Y + "JcV6-vz30_s", "Watch the film →", "player")]),
 "fcce.html": dict(title="Festival Confinado de Cinema Experimental",
   meta=["Film festival · Pescaíto Films · 2020", "Idea and direction of the festival: Iyán Rojo · Pescaíto Films",
         "Jury: Pucho, Mauro Herce, Carolina Astudillo", "Pescaíto de Oro: <em>Ara crema</em>, Núria Gascón"],
   body=["A festival of one-minute experimental films, made at home during the 2020 lockdown. I came up with it and ran it from start to finish.",
         "Around 300 films arrived. The finalists were published by Cultura Inquieta, and the prizes were run together with the streaming platform Filmin."],
   links=[("https://culturainquieta.com/cine/los-trabajos-ganadores-del-festival-de-cinema-experimental-confinado/", "The finalists on Cultura Inquieta ↗"),
          ("https://www.filmin.es/corto/ara-crema", "Watch on Filmin ↗")]),
 "regards.html": dict(title="Regards",
   meta=["Video portraits · Barcelona · 2020", "Idea, camera and edit: Iyán Rojo"],
   body=["In 2020 I approached people around me in Barcelona and offered them a platform to say what they felt. People from culture and from the street, the different realities of the city, each with a moment to give their view of the contemporary world."],
   links=[]),
 "birle-cup.html": dict(title="Birle Cup",
   meta=["2025", "Birle Cup · Postureo Cántabro", "Script, direction and edit: Iyán Rojo"],
   body=["Three short films for the solidarity side of the Birle Cup 2025, in which brands teamed up with associations from Cantabria to help them reach more people."],
   links=[]),
 "nueva-vida.html": dict(title="Asociación Nueva Vida",
   meta=["2023–present", "Asociación Nueva Vida, Santander", "Documentary filmmaker", "Campaigns, films and social media"],
   body=["More than three years documenting the work of an organisation that walks alongside people on the margins. My main role is that of a documentary filmmaker: recording the stories of the people it supports and the programmes that change their lives."],
   links=[]),
 "bienvenido-al-futuro.html": dict(title="Bienvenido al futuro",
   meta=["2026", "Calidad Rural, European territorial quality mark", "Filming &amp; edit: Iyán Rojo", "300K+ organic views"],
   body=["The latest technology has always been in the countryside. A short film that presents rural life like a product launch, to get people to look at it, visit it and choose it."],
   links=[(Y + "132hLmZ727E", "Watch on YouTube ↗"), ("https://www.instagram.com/p/DT2S0kaiL1K/", "Watch on Instagram ↗")]),
 "eurosocial.html": dict(title="EUROsociAL+",
   meta=["2022", "EUROsociAL+, European Union programme", "Direction: Iyán Rojo", "Art direction: Gino Pavona García",
         "Director of photography: Julián Azcutia", "Editing: Ângela Ramos"],
   body=["Two video campaigns on what the European Union’s cooperation with Central America has achieved, told as a calm conversation: two chairs, a table and time to listen."],
   links=[]),
 "free-tour.html": dict(title="El Free Tour de la Trata",
   meta=["September 2025", "NO.MAS.TRATA · Asociación Nueva Vida", "Concept, script, direction &amp; edit: Iyán Rojo",
         "Distribution: Postureo Cántabro", "4M+ views across platforms"],
   body=["A fake walking tour of Santander that, instead of monuments, points at the flats where women are sexually exploited. Two minutes of video that went viral within hours."],
   links=[("https://www.instagram.com/reels/DO1ZGDZiC9e/", "Watch the original video on Instagram ↗")],
   press=[("https://www.lavanguardia.com/vida/20250923/11088675/viral-free-tour-prostibulos-santander-resulta-campana-trata-mujeres.html", "La Vanguardia"),
          ("https://www.eldiario.es/cantabria/ultimas-noticias/falso-free-tour-trata-calles-santander-video-viral-denuncia-explotacion-sexual-ciudades_1_12622226.html", "elDiario.es"),
          ("https://www.eldiarioalerta.com/articulo/lo-viral/video-que-incomoda-que-ha-puesto-santander-boca-toda-espana/20250924151858571908.html", "El Diario Alerta"),
          ("https://www.elfaradio.com/2025/09/24/236583/", "El Faradio"),
          ("https://www.ifomo.es/articulo/santander/falso-freetour-prostitucion-arrasa-redes-multiplica-polemica-santander/20250923205201332127.html", "ifomo")]),
}

# Text sections that go (the images, videos and captions stay where they are).
DROP = ["dl.case-facts", "div.figures", "section.case-body", "section.fc-row", "section.fc-winner", "section.case-press",
        "section.bc-intro", "div.case-credits", "div.to-gallery", "p.case-watch", "div.link-row", "section.case-gallery > h2.case-h"]

for page, c in PAGES.items():
    soup = BeautifulSoup(open(page, encoding="utf-8").read(), "html.parser")
    main = soup.find("main")
    head = main.find("header")
    links = "".join('<a href="%s" target="_blank" rel="noopener"%s>%s</a>' % (l[0], ' class="player"' if len(l) > 2 else "", l[1]) for l in c["links"])
    press = ""
    if c.get("press"):
        press = '<p class="pi-press">Press: ' + ", ".join('<a href="%s" target="_blank" rel="noopener">%s</a>' % p for p in c["press"]) + "</p>"
    block = BeautifulSoup('<header class="pi"><h1 class="pi-title">%s</h1><ul class="pi-meta">%s</ul><div class="pi-body">%s</div>%s%s</header>' % (
        c["title"], "".join("<li>%s</li>" % m for m in c["meta"]), "".join("<p>%s</p>" % p for p in c["body"]),
        ('<p class="pi-links">' + links + "</p>") if links else "", press), "html.parser")
    head.replace_with(block)
    for sel in DROP:
        for el in main.select(sel): el.decompose()
    soup.body["class"] = [x for x in (soup.body.get("class") or [])] + ["pp-page", "pi-page"]
    out = str(soup)
    open(page, "w", encoding="utf-8").write(out)
    print(page, "ok")
