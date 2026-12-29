#!/usr/bin/env python3
"""Generate the Spanish pages in /es/ from the English pages.

Run from the site folder:  python3 tools/build_es.py
- Translations come from js/i18n.js (English HTML -> Spanish HTML).
- Titles and descriptions for search engines come from SEO below.
- Also rewrites the SEO block (canonical, hreflang, Open Graph) of the English pages
  and regenerates sitemap.xml.
Edit the English pages, then run this script again: never edit /es/ by hand.
"""
import datetime, html, json, os, re, subprocess, sys
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import godard_pages, responsive

D = "https://iyanrojo.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# page: (EN title, EN description, ES title, ES description, share image)
HIDDEN = {"cookies.html"}  # built in both languages but kept out of the sitemap (and noindex in the page)

SEO = {
 "index.html": ("Iyán Rojo · Photographer and filmmaker in Cantabria, Spain",
   "Iyán Rojo Greciet, analogue photographer and filmmaker based in Cantabria, Spain: video production and filming, documentaries, campaigns and film photography.",
   "Iyán Rojo · Fotógrafo y producción de vídeo en Cantabria",
   "Iyán Rojo Greciet, fotógrafo analógico y realizador audiovisual en Cantabria: producción y grabación de vídeo, documentales, campañas y fotografía analógica.",
   "photos/02.jpg"),
 "gallery.html": ("Analogue photography · Iyán Rojo, photographer in Cantabria",
   "Analogue photography by Iyán Rojo, photographer based in Cantabria: 35 mm and medium-format film, black-and-white and colour. Prints available.",
   "Fotografía analógica · Iyán Rojo, fotógrafo en Cantabria",
   "Fotografía analógica de Iyán Rojo, fotógrafo en Cantabria: 35 mm y medio formato, en blanco y negro y en color. Copias de autor disponibles.",
   "photos/28.jpg"),
 "calima.html": ("CALIMA · Analogue photography series · Iyán Rojo",
   "CALIMA: a 35 mm colour film series by Iyán Rojo shot in Gran Canaria and Tenerife (2022–2024), when Saharan dust turns the tourist coast orange.",
   "CALIMA · Serie de fotografía analógica · Iyán Rojo",
   "CALIMA: serie en película de color de 35 mm de Iyán Rojo, en Gran Canaria y Tenerife (2022–2024), cuando el polvo del Sáhara tiñe de naranja la costa turística.",
   "photos/22.jpg"),
 "prints.html": ("Fine art photography prints, signed and numbered · Iyán Rojo",
   "Fine art prints of analogue photographs by Iyán Rojo on Hahnemühle cotton paper: signed, numbered, limited editions of 15. Shipped from Cantabria, Spain.",
   "Comprar fotografía de autor: copias fine art · Iyán Rojo",
   "Copias fine art de las fotografías analógicas de Iyán Rojo en papel de algodón Hahnemühle: firmadas, numeradas y en edición limitada de 15 ejemplares.",
   "photos/02.jpg"),
 "dos-amigos.html": ("2 amigos · Analogue photography series · Iyán Rojo",
   "2 amigos: a medium-format film series by Iyán Rojo about Pedro and Tino ‘el Tigre’. Exhibited at the Centro Nacional de Fotografía, Torrelavega (Cantabria).",
   "2 amigos · Serie de fotografía analógica · Iyán Rojo",
   "2 amigos: serie en película de medio formato de Iyán Rojo sobre Pedro y Tino ‘el Tigre’. Expuesta en el Centro Nacional de Fotografía, en Torrelavega.",
   "photos/2a-cover.jpg"),
 "tierra-de-nadie.html": ("Tierra de nadie · Photo-poetry book · Iyán Rojo",
   "Tierra de nadie: a photo-poetry book by Iyán Rojo inspired by Tierra de Campos, with black-and-white 6×6 medium-format film photographs.",
   "Tierra de nadie · Fotopoemario · Iyán Rojo",
   "Tierra de nadie: fotopoemario de Iyán Rojo inspirado en Tierra de Campos, con fotografías analógicas en blanco y negro en medio formato 6×6.",
   "photos/tdn-cover.jpg"),
 "street-photography.html": ("Street Photography · Analogue film · Iyán Rojo",
   "Street photography on analogue film by Iyán Rojo: streets, places and people, in 35 mm and medium format, black-and-white and colour.",
   "Street Photography · Fotografía analógica · Iyán Rojo",
   "Fotografía de calle en película analógica de Iyán Rojo: calles, lugares y gente, en 35 mm y medio formato, en blanco y negro y en color.",
   "photos/04.jpg"),
 "portraits.html": ("Portraits · Analogue film · Iyán Rojo",
   "Portraits on analogue film by Iyán Rojo, photographer based in Cantabria, Spain: 35 mm and medium format, in black-and-white and in colour.",
   "Retratos · Fotografía analógica · Iyán Rojo",
   "Retratos en película analógica de Iyán Rojo, fotógrafo en Cantabria: 35 mm y medio formato, en blanco y negro y en color.",
   "photos/47.jpg"),
 "arborea.html": ("ARBÓREA · Collective photography project · Iyán Rojo",
   "ARBÓREA: a visual cartography of the singular trees of Santander, a collective photography workshop by Campo Visible in which Iyán Rojo took part.",
   "ARBÓREA · Proyecto fotográfico colectivo · Iyán Rojo",
   "ARBÓREA: cartografía visual de los árboles singulares de Santander, taller de fotografía colectiva de Campo Visible en el que participa Iyán Rojo.",
   "photos/50.jpg"),
 "films.html": ("Films and documentaries · Iyán Rojo, filmmaker",
   "Documentaries, video portraits and short films by Iyán Rojo, filmmaker in Cantabria: TIERRA, Somos Voces, Regards, AGUA and the FCCE festival.",
   "Documentales y películas · Iyán Rojo, realizador audiovisual",
   "Documentales, videorretratos y cortos de Iyán Rojo, realizador en Cantabria: TIERRA, Somos Voces, Regards, AGUA y el festival FCCE.",
   "photos/art-03.jpg"),
 "tierra.html": ("TIERRA · Documentary (2019) · Iyán Rojo",
   "TIERRA: a documentary about don Adolfo, the schoolteacher murdered in Sahelices del Río during the Spanish Civil War. Directed and edited by Iyán Rojo.",
   "TIERRA · Documental (2019) · Iyán Rojo",
   "TIERRA: documental sobre don Adolfo, el maestro asesinado en Sahelices del Río durante la Guerra Civil. Dirección y montaje de Iyán Rojo.",
   "photos/tierra-05.jpg"),
 "work.html": ("Video production and campaigns in Cantabria · Iyán Rojo",
   "Video production and campaigns in Cantabria for NGOs, institutions and brands: Nueva Vida, Birle Cup, Calidad Rural, EUROsociAL+. See the projects.",
   "Producción de vídeo y campañas en Cantabria · Iyán Rojo",
   "Producción de vídeo y campañas en Cantabria para ONG, instituciones y marcas: Nueva Vida, Birle Cup, Calidad Rural, EUROsociAL+. Mira los proyectos.",
   "photos/film-09.jpg"),
 "nueva-vida.html": ("Asociación Nueva Vida · Documentary and campaigns · Iyán Rojo",
   "Documentary filmmaker for Asociación Nueva Vida for over three years: people’s stories, programmes and campaigns such as El Free Tour de la Trata.",
   "Asociación Nueva Vida · Documental y campañas · Iyán Rojo",
   "Más de tres años como realizador documental de la Asociación Nueva Vida: historias de personas, programas y campañas como El Free Tour de la Trata.",
   "photos/film-09.jpg"),
 "birle-cup.html": ("Birle Cup 2025 · Solidarity videos in Cantabria · Iyán Rojo",
   "Three solidarity films for the Birle Cup 2025 (Postureo Cántabro) for ASCASAM, ASPROAN and Apapachando. Script, direction and editing. Watch them.",
   "Birle Cup 2025 · Vídeos solidarios en Cantabria · Iyán Rojo",
   "Tres piezas solidarias para la Birle Cup 2025 (Postureo Cántabro): ASCASAM, ASPROAN y Apapachando. Guion, realización y montaje. Míralas aquí.",
   "photos/bc-card.jpg"),
 "fcce.html": ("Festival Confinado de Cinema Experimental, 2020 · Iyán Rojo",
   "A festival of one-minute experimental films made in the 2020 lockdown: ~300 entries, a jury with Pucho and Mauro Herce, prizes with Filmin.",
   "Festival Confinado de Cinema Experimental 2020 · Iyán Rojo",
   "Festival de cortos experimentales de un minuto hechos en el confinamiento de 2020: unos 300 cortos, jurado con Pucho y Mauro Herce, premios con Filmin.",
   "photos/fcce-cartel.jpg"),
 "somos-voces.html": ("Somos Voces · Short documentary on 16 mm, 2020 · Iyán Rojo",
   "Somos Voces: a collective portrait of women in a concert of voices, shot on 16 mm and MiniDV. Winner at Close:Up Edinburgh Docufest 2022. Watch it.",
   "Somos Voces · Corto documental en 16 mm, 2020 · Iyán Rojo",
   "Somos Voces: retrato colectivo de mujeres en un concierto de voces, rodado en 16 mm y MiniDV. Ganador en Close:Up Edinburgh Docufest 2022. Míralo.",
   "photos/sv-01.jpg"),
 "regards.html": ("Regards · Video portraits, Barcelona 2020 · Iyán Rojo",
   "Regards (Barcelona, 2020): video portraits and 35 mm photographs of people from culture and from the street, each given a platform to say what they feel.",
   "Regards · Videorretratos, Barcelona 2020 · Iyán Rojo",
   "Regards (Barcelona, 2020): videorretratos y fotografías en 35 mm de personas de la cultura y de la calle, con una plataforma para expresar lo que sienten.",
   "photos/reg-card.jpg"),
 "free-tour.html": ("El Free Tour de la Trata · Campaign · Iyán Rojo",
   "El Free Tour de la Trata: an awareness campaign on human trafficking in Santander framed as a city walking tour. More than 4 million views.",
   "El Free Tour de la Trata · Campaña · Iyán Rojo",
   "El Free Tour de la Trata: campaña de sensibilización sobre la trata en Santander en forma de visita guiada. Más de 4 millones de visualizaciones.",
   "photos/film-09.jpg"),
 "bienvenido-al-futuro.html": ("Bienvenido al futuro · Film for Calidad Rural · Iyán Rojo",
   "Bienvenido al futuro: a short film for Calidad Rural that presents rural life like a product launch. Filmed in Cantabria. More than 300,000 organic views.",
   "Bienvenido al futuro · Vídeo para Calidad Rural · Iyán Rojo",
   "Vídeo para Calidad Rural que presenta la vida rural como el lanzamiento de un producto. Rodado en Cantabria. Más de 300.000 visualizaciones orgánicas.",
   "photos/film-08.jpg"),
 "remesal.html": ("Remesal · Documentary on the fencer Ana Remesal · Iyán Rojo",
   "Remesal: a black-and-white documentary piece by Iyán Rojo on the fencer Ana Remesal, from the piste to the moments when she is alone. Watch it.",
   "Remesal · Documental sobre la esgrimista Ana Remesal · Iyán Rojo",
   "Remesal: pieza documental en blanco y negro de Iyán Rojo sobre la esgrimista Ana Remesal, de la pista a los momentos en que está sola. Mírala.",
   "photos/rem-cover.jpg"),
 "golf-santa-marina.html": ("Golf Santa Marina · 25th anniversary film · Iyán Rojo",
   "Promotional film for the 25th anniversary of Golf Santa Marina, with Onda Occidental, directed and edited by Iyán Rojo in Cantabria. Watch the film.",
   "Golf Santa Marina · Vídeo del 25 aniversario · Iyán Rojo",
   "Vídeo de promoción del 25 aniversario de Golf Santa Marina, con Onda Occidental, en Cantabria. Realización y montaje de Iyán Rojo. Mira el vídeo.",
   "photos/gsm-cover.jpg"),
 "eurosocial.html": ("EUROsociAL+ · Video campaigns · Iyán Rojo",
   "Two video campaigns directed by Iyán Rojo for EUROsociAL+, the EU programme for social cohesion in Latin America, on cooperation with Central America.",
   "EUROsociAL+ · Campañas en vídeo · Iyán Rojo",
   "Dos campañas en vídeo dirigidas por Iyán Rojo para EUROsociAL+, programa europeo de cohesión social en América Latina: la cooperación con Centroamérica.",
   "photos/film-03.jpg"),
 "cookies.html": ("Cookies · Iyán Rojo", "How this website uses analytics cookies.", "Cookies · Iyán Rojo", "Cómo usa esta web las cookies de análisis.", "photos/28.jpg"),
 "contact.html": ("Contact · Photographer and filmmaker in Cantabria · Iyán Rojo",
   "Contact Iyán Rojo, photographer and filmmaker in Cantabria (Santander, Torrelavega): video production and filming, analogue photography, campaigns and prints.",
   "Contacto · Fotógrafo y realizador en Cantabria · Iyán Rojo",
   "Contacta con Iyán Rojo, fotógrafo y realizador en Cantabria (Santander, Torrelavega): grabación de vídeo, fotografía analógica, campañas y copias de autor.",
   "assets/portrait.jpg"),
}

BUSINESS = {
 "@context": "https://schema.org",
 "@graph": [
  {"@type": "WebSite", "@id": D + "/#website", "name": "Iyán Rojo", "alternateName": ["Iyán Rojo Greciet", "iyanrojo.com"],
   "url": D + "/", "inLanguage": ["es", "en"], "publisher": {"@id": D + "/#person"}},
  {"@type": "Person", "@id": D + "/#person", "name": "Iyán Rojo Greciet", "alternateName": ["Iyán Rojo", "Iyan Rojo", "Iyan Rojo Greciet"],
   "url": D + "/", "image": D + "/assets/portrait.jpg",
   "jobTitle": ["Fotógrafo", "Realizador audiovisual", "Photographer", "Filmmaker"],
   "knowsAbout": ["Fotografía analógica", "Producción de vídeo", "Grabación de vídeo", "Documental", "Analogue photography", "Video production"],
   "address": {"@type": "PostalAddress", "addressLocality": "Torrelavega", "addressRegion": "Cantabria", "addressCountry": "ES"},
   "sameAs": ["https://www.instagram.com/iyanrojo_/", "https://www.linkedin.com/in/iyanrojo/", "https://www.youtube.com/@chicorojo_", "https://eldesvelo.es/autor/iyan-rojo-greciet"],
   "email": "hola@iyanrojo.com", "telephone": "+34649925806",
   "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universidad Carlos III de Madrid"},
                {"@type": "CollegeOrUniversity", "name": "ESCAC, Escola Superior de Cinema i Audiovisuals de Catalunya"},
                {"@type": "CollegeOrUniversity", "name": "Universidad de Cantabria"}],
   "knowsLanguage": ["es", "en", "fr", "pt"],
   "award": "Premio José Hierro de poesía, 2025",
   "subjectOf": [
     {"@type": "NewsArticle", "headline": "Iyán Rojo Greciet y Víctor Ruiz Polanco, ganadores del certamen literario ‘José Hierro’",
      "datePublished": "2025-06-28", "publisher": {"@type": "Organization", "name": "Ayuntamiento de Santander"},
      "url": "https://www.santander.es/content/iyan-rojo-greciet-victor-ruiz-polanco-ganadores-del-certamen-literario-jose-hierro"},
     {"@type": "NewsArticle", "headline": "Disturbios en Cataluña desde el objetivo de un fotógrafo asturiano",
      "datePublished": "2019-10-17", "publisher": {"@type": "Organization", "name": "El Comercio"},
      "url": "https://www.elcomercio.es/politica/disturbios-cataluna-desde-objetivo-fotografo-asturiano-20191017145317-ga.html"},
     {"@type": "NewsArticle", "headline": "El viral ‘free tour’ por los prostíbulos de Santander que resulta ser una campaña contra la trata de mujeres",
      "datePublished": "2025-09-23", "publisher": {"@type": "Organization", "name": "La Vanguardia"},
      "url": "https://www.lavanguardia.com/vida/20250923/11088675/viral-free-tour-prostibulos-santander-resulta-campana-trata-mujeres.html"}]},
  {"@type": "ProfessionalService", "@id": D + "/#service", "name": "Iyán Rojo · Fotografía y producción de vídeo",
   "url": D + "/", "image": D + "/photos/02.jpg", "founder": {"@id": D + "/#person"},
   "email": "hola@iyanrojo.com", "telephone": "+34649925806",
   "address": {"@type": "PostalAddress", "addressLocality": "Torrelavega", "addressRegion": "Cantabria", "addressCountry": "ES"},
   "areaServed": [{"@type": "AdministrativeArea", "name": "Cantabria"}, {"@type": "City", "name": "Santander"}, {"@type": "City", "name": "Torrelavega"}, {"@type": "Country", "name": "España"}],
   "serviceType": ["Producción de vídeo", "Grabación de vídeo", "Fotografía analógica", "Fotógrafo", "Documental", "Campañas audiovisuales"],
   "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servicios", "itemListElement": [
     {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Producción y grabación de vídeo",
      "description": "Campañas, documentales y piezas audiovisuales para marcas, ONG e instituciones, desde la idea y el guion hasta el rodaje y el montaje."}},
     {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Fotografía analógica",
      "description": "35 mm y medio formato, en blanco y negro y en color: retratos, series documentales y encargos."}},
     {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Copy y comunicación",
      "description": "Conceptos de campaña, guiones y redes sociales para causas sociales y entidades."}},
     {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Copias de autor",
      "description": "Copias fine art de mis fotografías, firmadas, numeradas y bajo pedido."}}]}}
 ]}


# Structured data for project pages (built per language). Only real facts; VideoObject only where the upload date is known.
ME = {"@type": "Person", "@id": D + "/#person", "name": "Iyán Rojo", "url": D + "/"}   # with name: Google reads each page on its own
def _yt(vid, name, desc, date):
    return {"@type": "VideoObject", "name": name, "description": desc,
            "thumbnailUrl": "https://i.ytimg.com/vi/%s/hqdefault.jpg" % vid, "uploadDate": date + "T12:00:00Z",  # Google wants time and time zone; only the day is known
            "embedUrl": "https://www.youtube.com/embed/%s" % vid, "url": "https://www.youtube.com/watch?v=%s" % vid}
def _mp4(file, name, desc, date, duration, thumb):
    """A film hosted here; date = the day it was put on the site."""
    return {"@type": "VideoObject", "name": name, "description": desc, "thumbnailUrl": D + "/photos/" + thumb,
            "uploadDate": date + "T12:00:00Z", "duration": duration, "contentUrl": D + "/photos/" + file}
def _crumbs(page, lang, parent, parent_es, name):
    pn = parent_es if lang == "es" else parent
    home = "Inicio" if lang == "es" else "Home"
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": home, "item": url("index.html", lang)},
        {"@type": "ListItem", "position": 2, "name": pn[0], "item": url(pn[1], lang)},
        {"@type": "ListItem", "position": 3, "name": name, "item": url(page, lang)}]}
GODARD = {}
OWN_PHOTOS = ("calima.html", "tierra-de-nadie.html", "dos-amigos.html", "street-photography.html", "portraits.html")   # only photographs by Iyán
def photo_credits(page, lang):
    """Author and copyright of each photograph, for Google Images. Posters are left out."""
    es_ = {**json.load(open("tools/alt_es.json", encoding="utf-8")), **dict(json.load(open("tools/photo_alts.json", encoding="utf-8")).values())}
    out = []
    for i in BeautifulSoup(open(page, encoding="utf-8").read(), "html.parser").select('main .pp-photos img[src^="photos/"]'):
        if "poster" in i["src"]: continue
        a = i.get("alt", "")
        out.append({"@type": "ImageObject", "contentUrl": D + "/" + i["src"], "caption": es_.get(a, a) if lang == "es" else a,
                    "creator": {"@id": ME["@id"], "@type": "Person", "name": ME["name"]}, "creditText": "Iyán Rojo", "copyrightNotice": "© Iyán Rojo Greciet"})
    return out
def project_ld(page, lang):
    g = godard_pages.ld(page, lang, GODARD, url, ME)
    if g: return g
    es = lang == "es"; L = "es" if es else "en"; u = url(page, lang)
    FILMS = (("Films", "films.html"), ("Films", "films.html"))
    if page == "somos-voces.html":
        d = ("Corto documental: retrato colectivo de mujeres que responden ¿quién soy?, ¿qué me mueve?, ¿qué me frena?" if es else
             "Short documentary: a collective portrait of women answering who am I, what moves me, what holds me back.")
        work = {"@type": "Movie", "@id": u + "#film", "name": "Somos Voces", "url": u, "inLanguage": "es", "description": d,
                "dateCreated": "2020", "image": D + "/photos/sv-01.jpg", "genre": "Documentary",
                "locationCreated": {"@type": "Place", "name": "Barcelona"},
                "director": {"@type": "Person", "name": "Rebeca Saavedra"},
                "creator": [{"@type": "Person", "name": "Paola Carrillo"}, {"@type": "Person", "name": "Rebeca Saavedra"}],
                "contributor": ME, "productionCompany": {"@type": "EducationalOrganization", "name": "ESCAC"},
                "award": ["The Close:Up Edinburgh Docufest 2022", "Best Super Short Film, 8 & HalFilm Awards"],
                "video": _yt("JcV6-vz30_s", "Somos Voces", d, "2022-05-19")}
        return [work, _crumbs(page, lang, *FILMS, "Somos Voces")]
    if page == "regards.html":
        d = ("Videorretratos y fotografías analógicas de personas de la cultura y de la calle de Barcelona, 2020." if es else
             "Video portraits and film photographs of people from culture and from the street in Barcelona, 2020.")
        vp = "Regards, videorretrato de " if es else "Regards, video portrait of "
        parts = [_yt("cUrrxTSb4hE", vp + "Wimi", d, "2026-12-03"), _yt("uuPpSrmrOdI", vp + "Ahmed", d, "2022-03-07"),
                 _yt("t8fbjzf-xaI", vp + "Rebeca Monasterio", d, "2026-12-03"),
                 {"@type": "VideoObject", "name": vp + "Sasha Asensio", "description": d, "thumbnailUrl": D + "/photos/reg-sasha-cover.jpg",
                  "uploadDate": "2026-12-03T12:00:00Z", "contentUrl": D + "/photos/reg-sasha.mp4"}]
        work = {"@type": "CreativeWork", "@id": u + "#work", "name": "Regards", "url": u, "inLanguage": L, "description": d,
                "dateCreated": "2020", "image": D + "/photos/reg-card.jpg", "creator": ME,
                "locationCreated": {"@type": "Place", "name": "Barcelona"}, "hasPart": parts}
        return [work, _crumbs(page, lang, *FILMS, "Regards")]
    if page == "fcce.html":
        d = ("Festival de cortos experimentales de un minuto hechos durante el confinamiento de 2020." if es else
             "A festival of one-minute experimental films made during the 2020 lockdown.")
        ev = {"@type": "Festival", "@id": u + "#festival", "name": "Festival Confinado de Cinema Experimental", "url": u,
              "description": d, "startDate": "2020-04-19", "endDate": "2020-04-30", "image": D + "/photos/fcce-cartel.jpg",
              "eventStatus": "https://schema.org/EventScheduled",
              "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
              "location": {"@type": "VirtualLocation", "url": u},
              "organizer": [ME, {"@type": "Organization", "name": "Pescaíto Films"}],
              "isAccessibleForFree": True}
        return [ev, _crumbs(page, lang, *FILMS, "FCCE")]
    if page == "arborea.html":
        d = ("Cartografía visual de los árboles singulares de Santander: taller de fotografía colectiva de Campo Visible." if es else
             "A visual cartography of the singular trees of Santander: a collective photography workshop by Campo Visible.")
        work = {"@type": "CreativeWork", "@id": u + "#work", "name": "ARBÓREA", "url": u, "inLanguage": L, "description": d,
                "dateCreated": "2026", "image": D + "/photos/50.jpg", "contributor": ME,
                "creator": [{"@type": "Person", "name": "Miriam Mora"}, {"@type": "Person", "name": "Pablo López"}],
                "publisher": {"@type": "Organization", "name": "Campo Visible", "url": "https://campovisible.com/arborea"},
                "funder": {"@type": "Organization", "name": "Fundación Santander Creativa"},
                "locationCreated": {"@type": "Place", "name": "Santander, Cantabria"}}
        return [work, _crumbs(page, lang, ("Photography", "gallery.html"), ("Fotografía", "gallery.html"), "ARBÓREA")]
    if page == "birle-cup.html":
        d = ("Tres vídeos solidarios para la Birle Cup 2025 (Postureo Cántabro)." if es else
             "Three solidarity videos for the Birle Cup 2025 (Postureo Cántabro).")
        parts = [_yt(v, "Birle Cup 2025 · " + n, d, "2026-12-03") for v, n in
                 (("ml5K6gk9b2M", "ASCASAM"), ("qNe521v4S5k", "ASPROAN"), ("Nf6KHpBPN8g", "Apapachando"))]
        work = {"@type": "CreativeWork", "@id": u + "#work", "name": "Birle Cup 2025", "url": u, "inLanguage": L, "description": d,
                "dateCreated": "2025", "image": D + "/photos/bc-card.jpg", "creator": ME,
                "sourceOrganization": {"@type": "Organization", "name": "Postureo Cántabro"},
                "about": [{"@type": "NGO", "name": "ASCASAM", "url": "https://www.ascasam.org/"},
                          {"@type": "NGO", "name": "ASPROAN", "url": "https://asproansantander.es/"},
                          {"@type": "NGO", "name": "Apapachando", "url": "https://asociacionapapachando.es/"}],
                "locationCreated": {"@type": "Place", "name": "Cantabria"}, "hasPart": parts}
        return [work, _crumbs(page, lang, ("Work", "work.html"), ("Encargos", "work.html"), "Birle Cup")]
    if page == "prints.html":   # sizes, prices and links are read from js/shop.js, so they always match the shop
        shop = open("js/shop.js", encoding="utf-8").read()
        rows = re.findall(r'en: "([^"]+)",\s*es: "([^"]+)", dims: "([^"]+)"(?:, dims_es: "([^"]+)")?, price: ([\d.]+), link: "([^"]+)"', shop)
        offers = [{"@type": "Offer", "name": "%s, %s" % ((s, ds or d) if es else (n, d)), "price": p, "priceCurrency": "EUR",
                   "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition", "url": u, "seller": ME}
                  for n, s, d, ds, p, link in rows if link]
        item = {"@type": "Product", "@id": u + "#print", "url": u, "description": SEO[page][3 if es else 1],
                "name": "Copia fine art firmada y numerada, edición de 15 · Iyán Rojo" if es else "Signed and numbered fine art print, edition of 15 · Iyán Rojo",
                "image": [D + "/photos/print/%s.jpg" % n for n in ("22", "05", "16", "02", "15")],
                "brand": {"@type": "Brand", "name": "Iyán Rojo"}, "category": "Fine art photography print",
                "material": "Hahnemühle Photo Rag", "offers": offers}
        crumbs = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio" if es else "Home", "item": url("index.html", lang)},
            {"@type": "ListItem", "position": 2, "name": "Fotografía" if es else "Photography", "item": url("gallery.html", lang)},
            {"@type": "ListItem", "position": 3, "name": "Copias" if es else "Prints", "item": u}]}
        return ([item] if offers else []) + [crumbs]
    if page in ("gallery.html", "films.html", "work.html"):   # index pages: the list of projects, in the order of the page
        links = [a["href"] for a in BeautifulSoup(open(page, encoding="utf-8").read(), "html.parser").select("main a[href]")]
        links = [l for l in dict.fromkeys(links) if l in SEO and l not in ("contact.html", "prints.html", page)]
        return [{"@type": "CollectionPage", "@id": u + "#page", "url": u, "name": SEO[page][2 if es else 0], "description": SEO[page][3 if es else 1], "inLanguage": L, "author": ME,
                 "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": url(l, lang)} for i, l in enumerate(links)]}}]
    # Remaining project pages: the work itself plus its place in the site
    PH = (("Photography", "gallery.html"), ("Fotografía", "gallery.html")); WK = (("Work", "work.html"), ("Encargos", "work.html"))
    simple = {
      "calima.html": ("CreativeWork", "Calima", PH, {"dateCreated": "2022/2024", "locationCreated": [{"@type": "Place", "name": "Gran Canaria"}, {"@type": "Place", "name": "Tenerife"}]}),
      "tierra-de-nadie.html": ("CreativeWork", "Tierra de nadie", PH, {"dateCreated": "2026", "locationCreated": {"@type": "Place", "name": "Tierra de Campos"}}),
      "dos-amigos.html": ("CreativeWork", "2 amigos", PH, {"dateCreated": "2026", "locationCreated": {"@type": "Place", "name": "Torrelavega, Cantabria"}}),
      "street-photography.html": ("ImageGallery", "Street Photography", PH, {}),
      "portraits.html": ("ImageGallery", "Retratos" if es else "Portraits", PH, {}),
      "tierra.html": ("Movie", "TIERRA", FILMS, {"dateCreated": "2019", "genre": "Documentary", "inLanguage": "es", "director": ME, "editor": ME,
                      "locationCreated": {"@type": "Place", "name": "Sahelices del Río"}, "sameAs": "https://www.youtube.com/watch?v=FFCa6GAHRDk"}),
      "remesal.html": ("Movie", "Remesal", FILMS, {"genre": "Documentary", "inLanguage": "es", "about": {"@type": "Person", "name": "Ana Remesal"},
                       "video": _mp4("rem-film.mp4", "Remesal", SEO[page][3 if es else 1], "2026-12-23", "PT3M31S", "rem-cover.jpg")}),
      "golf-santa-marina.html": ("CreativeWork", "Golf Santa Marina", WK, {"dateCreated": "2026", "about": {"@type": "Organization", "name": "Golf Santa Marina"},
                                "video": _mp4("gsm-film-2.mp4", "Golf Santa Marina, vídeo del 25 aniversario" if es else "Golf Santa Marina, 25th anniversary film", SEO[page][3 if es else 1], "2026-12-23", "PT1M4S", "gsm-film.jpg")}),
      "bienvenido-al-futuro.html": ("CreativeWork", "Bienvenido al futuro", WK, {"dateCreated": "2026", "sourceOrganization": {"@type": "Organization", "name": "Calidad Rural"}, "sameAs": "https://www.youtube.com/watch?v=132hLmZ727E"}),
      "eurosocial.html": ("CreativeWork", "EUROsociAL+", WK, {"dateCreated": "2022", "sourceOrganization": {"@type": "Organization", "name": "EUROsociAL+"}}),
      "nueva-vida.html": ("CreativeWork", "Asociación Nueva Vida", WK, {"about": {"@type": "NGO", "name": "Asociación Nueva Vida"}}),
      "free-tour.html": ("CreativeWork", "El Free Tour de la Trata", WK, {"dateCreated": "2025-09", "sourceOrganization": {"@type": "NGO", "name": "Asociación Nueva Vida"}}),
    }
    if page in simple:
        kind, name, parent, extra = simple[page]
        work = {"@type": kind, "@id": u + "#work", "name": name, "url": u, "inLanguage": L, "description": SEO[page][3 if es else 1],
                "image": D + "/" + SEO[page][4], "creator": ME}
        work.update({k: v for k, v in extra.items() if v})
        if page in OWN_PHOTOS: work["associatedMedia"] = photo_credits(page, lang)
        return [work, _crumbs(page, lang, *parent, name)]
    return None

ASSET_PREFIXES = ("css/", "js/", "photos/", "docs/", "cv/", "assets/")

def es_dict():
    js = subprocess.run(["node", "-e",
        "const fs=require('fs');const s=fs.readFileSync('js/i18n.js','utf8');"
        "const i=s.indexOf('var ES');const j=s.indexOf('\\n};',i);"
        "eval(s.slice(i,j+3).replace('var ES','global.ES'));process.stdout.write(JSON.stringify(ES));"],
        capture_output=True, text=True, check=True).stdout
    return json.loads(js)

def norm(h):
    return re.sub(r"<br\s*/?>", "<br>", h.strip())

def url(page, lang):
    p = "" if page == "index.html" else page
    return D + ("/es/" if lang == "es" else "/") + p

def seo_block(page, lang):
    t_en, d_en, t_es, d_es, img = SEO[page]
    t, d = (t_es, d_es) if lang == "es" else (t_en, d_en)
    out = ['<!-- SEO -->',
      '<link rel="canonical" href="%s">' % url(page, lang),
      '<link rel="alternate" hreflang="en" href="%s">' % url(page, "en"),
      '<link rel="alternate" hreflang="es" href="%s">' % url(page, "es"),
      '<link rel="alternate" hreflang="x-default" href="%s">' % url(page, "en"),
      '<link rel="icon" href="/favicon.ico" sizes="48x48">',
      '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
      '<link rel="icon" href="/assets/favicon-96.png" type="image/png" sizes="96x96">',
      '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">',
      '<meta property="og:type" content="%s">' % ("article" if page in GODARD else "website"),
      '<meta property="og:site_name" content="Iyán Rojo">',
      '<meta property="og:locale" content="%s">' % ("es_ES" if lang == "es" else "en_GB"),
      '<meta property="og:title" content="%s">' % html.escape(GODARD[page]["title"][1 if lang == "es" else 0] if page in GODARD else t),
      '<meta property="og:description" content="%s">' % html.escape(d),
      '<meta property="og:url" content="%s">' % url(page, lang),
      '<meta property="og:image" content="%s/%s">' % (D, img),
      '<meta name="twitter:card" content="summary_large_image">']
    if page not in GODARD and page != godard_pages.INDEX and page not in HIDDEN:  # the radio pages carry their own
        out.append('<meta name="robots" content="index, follow, max-image-preview:large">')
    if page in GODARD:
        e = GODARD[page]
        out += ['<meta property="article:published_time" content="%s">' % e["date"], '<meta property="article:modified_time" content="%s">' % e.get("modified", e["date"]),
                '<meta property="article:author" content="%s">' % D, '<meta name="author" content="Iyán Rojo">']
    if page in GODARD or page == godard_pages.INDEX:
        out.append('<link rel="alternate" type="application/rss+xml" title="Mamá, ¿quién es Godard?" href="%s/es/godard.xml">' % D)
    if page in ("index.html", "contact.html"):
        out.append('<script type="application/ld+json">%s</script>' % json.dumps(BUSINESS, ensure_ascii=False))
    ld = project_ld(page, lang)
    if ld:
        out.append('<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False))
    out.append('<!-- /SEO -->')
    return t, d, "\n".join(out)

def set_head(s, page, lang):
    t, d, block = seo_block(page, lang)
    s = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % html.escape(t, quote=False), s, count=1, flags=re.S)
    s = re.sub(r'<meta (?:name="description" content="[^"]*"|content="[^"]*" name="description")\s*/?>', lambda m: '<meta name="description" content="%s">' % html.escape(d), s, count=1)
    s = re.sub(r"<!-- SEO -->.*?<!-- /SEO -->", lambda m: block, s, count=1, flags=re.S)
    return s

def bust(s):
    """Add ?v=<content hash> to css/js links so browsers fetch new versions after each publish."""
    import hashlib
    def rep(m):
        p = m.group(1)
        try: h = hashlib.md5(open(p, "rb").read()).hexdigest()[:8]
        except OSError: return m.group(0)
        return '%s?v=%s"' % (p, h)
    return re.sub(r'((?:css|js)/[\w.-]+\.(?:css|js))(?:\?v=\w+)?"', rep, s)

def photo_data():
    """js/photo-data.js: descriptions (English, Spanish) and smaller copies of the photographs that the slideshow and the shop load."""
    names = re.findall(r'"f": "([\w-]+\.jpg)"', open("js/photos.js", encoding="utf-8").read())
    alts = json.load(open("tools/photo_alts.json", encoding="utf-8"))
    es_ = json.load(open("tools/alt_es.json", encoding="utf-8"))
    for page in SEO:                                  # the rest are described on their project page
        for i in BeautifulSoup(open(page, encoding="utf-8").read(), "html.parser").select('main img[src^="photos/"]'):
            f, a = i["src"][7:], i.get("alt", "")
            if f in names and f not in alts and a in es_: alts[f] = [a, es_[a]]
    data = {f: {"alt": alts.get(f), "r": responsive.data("photos/" + f), "p": responsive.data("photos/print/" + f)} for f in names}
    open("js/photo-data.js", "w", encoding="utf-8").write("""/* Written by tools/build_es.py: do not edit. "r": copies in photos/r/ (widths, then width and height of the original); "p": the same for photos/print/. */
window.PHOTO_DATA=%s;
/* srcset of a photograph; print=true for the shop version */
window.photoSet=function(f,print){var d=PHOTO_DATA[f]; if(!d) return ''; d=print?d.p:d.r; var R=window.ROOT||'',n=f.replace('.jpg','');
  return d.slice(0,-2).map(function(w){return R+'photos/r/'+(print?'print_':'')+n+'-'+w+'.jpg '+w+'w';}).concat(R+(print?'photos/print/':'photos/')+f+' '+d[d.length-2]+'w').join(', ');};
window.photoAlt=function(f){var d=PHOTO_DATA[f]; return d&&d.alt?d.alt[document.documentElement.lang==='es'?1:0]:'';};
""" % json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print("No description:", [f for f in names if not data[f]["alt"]])

def build():
    ES = {}
    radio, eps = godard_pages.setup(SEO)   # writes the English pages of the radio section
    GODARD.update(eps)
    for k, v in list(es_dict().items()) + list(radio.items()):
        ES[norm(k)] = v
        ES[norm(BeautifulSoup(k, "html.parser").decode())] = v  # same markup as BeautifulSoup writes it
    attr_es = json.load(open("tools/alt_es.json", encoding="utf-8"))   # alt and aria-label texts, English: Spanish
    attr_es.update({en: es_ for en, es_ in json.load(open("tools/photo_alts.json", encoding="utf-8")).values()})
    os.makedirs("es", exist_ok=True)
    today = datetime.date.today().isoformat()
    photo_data()
    for page in SEO:
        src = open(page, encoding="utf-8").read()
        if page not in GODARD and page != godard_pages.INDEX: src = responsive.add_srcset(src)
        src = bust(set_head(src, page, "en"))
        open(page, "w", encoding="utf-8").write(src)

        soup = BeautifulSoup(src, "html.parser")
        soup.html["lang"] = "es"
        done = set()
        for el in soup.body.find_all(True):
            if el.name in ("script", "style") or any(id(p) in done for p in el.parents):
                continue
            inner = norm(el.decode_contents())
            if inner in ES:
                el.clear()
                el.append(BeautifulSoup(ES[inner], "html.parser"))
                done.add(id(el))
        # language link points back to English
        a = soup.find(id="lang")
        if a:
            a["href"] = "../" + ("" if page == "index.html" else page)
            a["hreflang"] = "en"; a["lang"] = "en"; a["title"] = "View in English"
            a.clear(); a.append(BeautifulSoup("<b>ES</b> / EN", "html.parser"))
        # asset paths one level up
        for tag in soup.find_all(True):
            for attr in ("src", "href", "data-cover", "poster"):
                v = tag.get(attr)
                if isinstance(v, str) and v.startswith(ASSET_PREFIXES):
                    v = v.replace("assets/cert-en.png", "assets/cert-es.png")   # the certificate in Spanish
                    tag[attr] = "../" + v
            if tag.get("srcset"):
                tag["srcset"] = re.sub(r"(^|, )(?=%s)" % "|".join(map(re.escape, ASSET_PREFIXES)), r"\1../", tag["srcset"])
            for attr in ("alt", "aria-label"):
                v = tag.get(attr)
                if v in attr_es:
                    tag[attr] = attr_es[v]
                elif v and ES.get(norm(v), v) != v and "<" not in ES[norm(v)]:
                    tag[attr] = html.unescape(ES[norm(v)])
        root = soup.new_tag("script"); root.string = "window.ROOT='../';"
        soup.head.append(root)
        out = set_head(str(soup), page, "es")   # Spanish title, description, canonical and Open Graph
        open(os.path.join("es", page), "w", encoding="utf-8").write(out)

    for extra in ("404.html",):
        if os.path.exists(extra):
            x = open(extra, encoding="utf-8").read(); open(extra, "w", encoding="utf-8").write(bust(x))

    # sitemap with language alternates; lastmod only moves when the page itself has changed since the last commit
    old = dict(re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", open("sitemap.xml").read())) if os.path.exists("sitemap.xml") else {}
    def lastmod(page, lang):
        f = ("es/" if lang == "es" else "") + page; strip = lambda x: re.sub(r"\?v=\w+", "", x)
        was = subprocess.run(["git", "show", "HEAD:" + f], capture_output=True, text=True).stdout
        return old.get(url(page, lang), today) if strip(was) == strip(open(f, encoding="utf-8").read()) else today
    def images(page, lang):
        f = ("es/" if lang == "es" else "") + page
        src = [i.get("src", "") for i in BeautifulSoup(open(f, encoding="utf-8").read(), "html.parser").select("main img")]
        src = dict.fromkeys(re.sub(r"^\.\./", "", x) for x in src)
        return "".join("<image:image><image:loc>%s/%s</image:loc></image:image>" % (D, x) for x in src if x.startswith("photos/"))
    rows = []
    for page in SEO:
        if page in HIDDEN: continue
        for lang in ("en", "es"):
            rows.append('  <url><loc>%s</loc><lastmod>%s</lastmod>'
                        '<xhtml:link rel="alternate" hreflang="en" href="%s"/>'
                        '<xhtml:link rel="alternate" hreflang="es" href="%s"/>%s</url>'
                        % (url(page, lang), lastmod(page, lang), url(page, "en"), url(page, "es"), images(page, lang)))
    open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "\n".join(rows) + "\n</urlset>\n")
    print("Built", len(SEO), "Spanish pages in es/")

if __name__ == "__main__":
    build()
