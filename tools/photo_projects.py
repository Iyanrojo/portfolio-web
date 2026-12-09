#!/usr/bin/env python3
"""Build the photography project pages (photos on the left, text on the right) and the
Photography index (projects scattered, title only on hover).

Run from the site folder:  python3 tools/photo_projects.py   then   python3 tools/build_es.py
Edit the PROJECTS list below (texts in English; Spanish goes in js/i18n.js).
Street Photography and Portraits take every photo in js/photos.js marked "p": "street" / "portraits".
"""
import html, json, os, re
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

def ph(f, alt=""):
    w, h = Image.open("photos/" + f).size
    return (f, alt, w, h)

def from_list(tag):
    s = open("js/photos.js").read()
    out = []
    for m in re.finditer(r'\{"f": "([^"]+)"([^}]*)\}', s):
        f, rest = m.group(1), m.group(2)
        if '"p": "%s"' % tag not in rest: continue
        place = re.search(r'"le": "([^"]+)"', rest); year = re.search(r'"y": (\d+)', rest)
        alt = "Analogue photograph by Iyán Rojo, ref. IR-" + f[:-4]
        if place: alt += ", " + place.group(1) + (", " + year.group(1) if year else "")
        out.append(ph(f, alt))
    return out

PRINTS = 'A selection of these photographs is available as signed, numbered fine art prints. <a href="prints.html">Fine art prints →</a>'

PROJECTS = [
 dict(page="calima.html", title="Calima", cover="22.jpg",
  meta=["2022–2023", "Gran Canaria and Tenerife", "35 mm colour film"],
  body=["very small particles of dust, ash, clay and sand in suspension.",
        "between 2022 and 2023 I spent six months making a television project in the Canary Islands.",
        "in my free time I went out with a 35 mm compact camera to portray the most touristic part of the islands: Maspalomas, in Gran Canaria. Adeje, in Tenerife.",
        "the calima, a natural phenomenon that covers the islands with sand from the Sahara, would appear for several days, tinting the landscape an unbreathable orange.",
        "tourists and workers finally seemed to understand each other on the battlefield, thanks to this toxic heat that seeps through the fabric of your clothes and stings your eyes.",
        "even at night, when temperatures settle, drought and sweat are the leitmotif for anyone who dares to live on the volcano.",
        "the calima is trying to say something.",
        "when the cloud of dust appears on the horizon, swallowing the yachts and blinding the hashish sellers on the Adeje promenade, remember: this is the moment,",
        "get on your jet ski and leave the archipelago.",
        "the calima will disappear after a few days.",
        "by then, everything will have changed."],
  photos=[ph("22.jpg", "Shattered glass at the foot of a street sign"), ph("25.jpg", "A body lying on the rocks of a breakwater"),
          ph("42.jpg", "Bathers in the shallow sea"), ph("49.jpg", "Sunbathers under a tree on the beach"), ph("41.jpg"),
          ph("71.jpg"), ph("20.jpg"), ph("26.jpg"), ph("64.jpg"), ph("79.jpg")],
  links=[], prints=True),
 dict(page="tierra-de-nadie.html", title="Tierra de nadie", cover="tdn-05.jpg",
  meta=["2026", "Tierra de Campos", "Medium format 6×6 · Black-and-white film"],
  body=["A photo-poetry book inspired by Tierra de Campos. Poetry and photography combine for a journey into the past, back to the summers in the village.",
        "The setting is Tierra de Campos: plains of wheat and barley under very blue skies. The poems follow the protagonist’s life, from childhood, with its first falls and discoveries, through adolescence, with love and violence, to adulthood, a time to look back. A time of memory.",
        "Tierra de Campos is emptying out. Every year there are fewer neighbours in the villages, fewer children on the threshing floors and more houses shut, waiting for a summer to open them. The project sets out to make the rural world known through poetry and documentary photography, speaking equally to those who came back, those who left, those who stayed and those who were never there.",
        "A poetry book illustrated with photography, from a complete series of 25 analogue photographs in medium format. A selection of the poems received the José Hierro Prize in 2025. The book will be presented together with a photographic exhibition."],
  verse='La abuela se muere,<br>los niños ya son adolescentes<br>y las eras de mi pueblo volverán a arder este año.',
  photos=[ph("tdn-05.jpg", "A hand touching the surface of the water"),
          ph("tdn-07.jpg", "A stone cross among tall grass under clouds"), ph("tdn-08.jpg", "A cracked, peeling wall"),
          ph("tdn-cover.jpg", "A sunflower against the light"), ph("63.jpg", "Stacked firewood logs"),
          ph("38.jpg", "A hay bale in a field with poplars behind"), ph("tdn-03.jpg", "A bird alone on a wire against the sky"),
          ph("23.jpg", "A road curving under a sky full of clouds"), ph("tdn-09.jpg", "A young boxer in front of a wall of straw bales"),
          ph("tdn-02.jpg", "A girl on a bicycle on a dirt road between fields"),
          ph("tdn-10.jpg", "A young woman lying back on a fallen stop sign in a field"),
          ph("tdn-11.jpg", "Names and dates scratched into a whitewashed wall"),
          ph("tdn-01.jpg"), ph("tdn-04.jpg"), ph("tdn-06.jpg")],
  links=[("docs/tierra-de-nadie-dossier.pdf", "Presentation dossier (PDF) ↓")], prints=True),
 dict(page="arborea.html", title="ARBÓREA", cover="50.jpg",
  meta=["2026", "Santander", "Medium format · Black-and-white film", "Collective project by Campo Visible"],
  body=["Twenty-five singular trees, each one assigned to a participant, and one map made together.",
        "ARBÓREA is a collective photography workshop organised by Campo Visible, a documentary photography platform, with the support of the Fundación Santander Creativa. It was conceived by the photographers, teachers and cultural managers Miriam Mora and Pablo López.",
        "My tree: a white poplar in the parque de La Vaca.",
        "The 25 selected photographs are shown in a group exhibition at Candela Fotolab, Santander, from 4 December 2026, together with an audiovisual piece made from other images of the fieldwork."],
  photos=[ph("50.jpg", "A tattooed man, seen from behind, embracing the trunk of the white poplar"),
          ph("arb-copa.jpg", "The trunk and branches of a white poplar, seen from below"),
          ph("arb-corteza.jpg", "Close-up of white poplar bark, with a small heart carved into it"),
          ph("arb-parque.jpg", "The poplar in the park, framed through a blurred foreground, with buildings and hills behind"),
          ph("arb-grafiti.jpg", "Graffiti on concrete next to a painted white line, with a fallen leaf"),
          ph("arb-vaca.jpg", "The head of a cow figure seen from below against a white sky"),
          ph("arb-cartel.jpg", "Poster for the ARBÓREA group exhibition at Candela Fotolab")],
  links=[("https://www.campovisible.com/arborea", "The project on Campo Visible ↗")], prints=True),
 dict(page="dos-amigos.html", title="2 amigos", cover="2a-01.jpg",
  meta=["2026", "Torrelavega", "Medium format film"],
  body=["After travelling across the north of the peninsula, Pedro and Tino ‘el Tigre’ found shelter in the homeless hostel run by Asociación Nueva Vida in Torrelavega. A portrait of homelessness, and a tribute to friendship.",
        "Through the Association’s mediation, Pedro now lives in a flat in the Covadonga neighbourhood and has found a job at the Town Council. Tino ‘el Tigre’ is still sleeping rough while he gets organised to fulfil his dream: starting a limousine rental business.",
        "Exhibition: Centro Nacional de Fotografía ‘José Manuel Rotella’, Torrelavega. 7 August – 7 September 2026."],
  photos=[ph("2a-cover.jpg", "Tino ‘el Tigre’ in front of a concrete church"), ph("2a-01.jpg"), ph("2a-05.jpg", "Tino ‘el Tigre’"),
          ph("2a-08.jpg", "Tino ‘el Tigre’ in front of the place where he sleeps"), ph("2a-16.jpg"), ph("2a-18.jpg", "Tino and Pedro")],
  links=[("docs/2-amigos-dossier.pdf", "Presentation dossier (PDF) ↓")], prints=True,
  posters=[("2a-poster-1.jpg", "Exhibition poster, white version"), ("2a-poster-2.jpg", "Exhibition poster, black version")]),
 dict(page="street-photography.html", title="Street Photography", cover="04.jpg",
  meta=["2019–2024", "35 mm and medium format", "Black-and-white and colour film"],
  body=["Streets, places and people found along the way, on analogue film."],
  photos=from_list("street"), links=[], prints=True),
 dict(page="portraits.html", title="Portraits", cover="47.jpg",
  meta=["2019–2024", "35 mm and medium format", "Black-and-white and colour film"],
  body=["Portraits on analogue film."],
  photos=from_list("portraits"), links=[], prints=True),
]

def esc(s): return html.escape(s, quote=True)

# The cover always opens its project page.
for _p in PROJECTS:
    _c = [x for x in _p["photos"] if x[0] == _p["cover"]]
    if _c: _p["photos"] = _c + [x for x in _p["photos"] if x[0] != _p["cover"]]

def main_html(p):
    figs = "\n".join('      <figure><img src="photos/%s" alt="%s"%s width="%d" height="%d"></figure>' %
                     (f, esc(a), "" if i == 0 else ' loading="lazy"', w, h) + ("" if i else "") for i, (f, a, w, h) in enumerate(p["photos"]))
    figs = figs.replace('width=', 'fetchpriority="high" width=', 1)
    if p.get("posters"):
        figs += '\n      <section class="poster-pair" aria-label="Exhibition posters">' + "".join(
            '<img src="photos/%s" alt="%s" draggable="false" loading="lazy" width="%d" height="%d">' % ((f, esc(a)) + Image.open("photos/" + f).size)
            for f, a in p["posters"]) + '</section>' 
    body = "\n".join("        <p>%s</p>" % t for t in p["body"])
    verse = ('\n        <blockquote class="pp-verse">%s</blockquote>' % p["verse"]) if p.get("verse") else ""
    meta = "\n".join('        <li>%s</li>' % m for m in p["meta"])
    links = "".join('<a href="%s"%s>%s</a>' % (u, ' target="_blank" rel="noopener"' if u.startswith("http") or u.endswith(".pdf") else "", t) for u, t in p["links"])
    others = [q for q in PROJECTS if q["page"] != p["page"]]
    nav = "".join('<li><a href="%s">%s</a></li>' % (q["page"], q["title"]) for q in others)
    return f'''<main class="pp">
  <!-- PHOTO PROJECT, built by tools/photo_projects.py: edit it there, not here. -->
  <div class="pp-grid">
    <div class="pp-photos">
{figs}
    </div>
    <aside class="pp-text">
      <a class="back small" href="gallery.html">← Photography</a>
      <h1 class="pp-title">{p["title"]}</h1>
      <ul class="pp-meta small">
{meta}
      </ul>
      <div class="pp-body">
{body}{verse}
      </div>
      {('<p class="pp-links">' + links + '</p>') if links else ''}
      {('<p class="pp-print small">' + PRINTS + '</p>') if p.get("prints") else ''}
      <nav class="pp-nav small" aria-label="Photography projects"><ul>{nav}</ul></nav>
    </aside>
  </div>
</main>'''

shell = open("tierra-de-nadie.html").read() if not os.path.exists("tools/_pp_shell.html") else open("tools/_pp_shell.html").read()
if not os.path.exists("tools/_pp_shell.html"):
    shell = re.sub(r"<main.*?</main>", "<main></main>", shell, flags=re.S)
    shell = re.sub(r"<script>\ndocument\.querySelectorAll\('\.seq-item img'\).*?</script>\n", "", shell, flags=re.S)
    open("tools/_pp_shell.html", "w").write(shell)

for p in PROJECTS:
    s = shell.replace("<main></main>", main_html(p))
    s = re.sub(r"<body[^>]*>", '<body class="pp-page">', s, count=1)
    s = s.replace('href="es/tierra-de-nadie.html"', 'href="es/%s"' % p["page"])
    s = re.sub(r"<title>.*?</title>", "<title>%s · Iyán Rojo</title>" % esc(p["title"]), s, count=1)
    open(p["page"], "w").write(s)

# Photography index: the projects, scattered; the title only shows on hover.
cards = "\n".join('      <a class="sc sc-%d" href="%s"><span class="sc-im"><img src="photos/%s" alt="" width="%d" height="%d"%s></span><span class="sc-t">%s</span></a>' %
                  (i + 1, p["page"], p["cover"], *Image.open("photos/" + p["cover"]).size,
                   "" if i < 3 else ' loading="lazy"', p["title"]) for i, p in enumerate(PROJECTS))
g = shell
g = g.replace("<main></main>", '''<main class="sc-main">
  <h1 class="sr-only">Analogue photography by Iyán Rojo</h1>
  <!-- PHOTOGRAPHY: one image per project, scattered. Built by tools/photo_projects.py. -->
  <div class="scatter">
%s
  </div>
  <p class="sc-prints small"><a href="prints.html">Fine art prints →</a></p>
</main>''' % cards)
g = re.sub(r"<body[^>]*>", '<body class="pp-page sc-page">', g, count=1)
g = g.replace('href="es/tierra-de-nadie.html"', 'href="es/gallery.html"')
open("gallery.html", "w").write(g)
print("ok")

# Private archive sheet (noindex, not in the sitemap): every photo of the old gallery with its reference
# and the project it currently belongs to, so Iyán can reassign them one by one.
NAMES = {"calima": "Calima", "tierra-de-nadie": "Tierra de nadie", "arborea": "ARBÓREA", "dos-amigos": "2 amigos",
         "street": "Street Photography", "portraits": "Retratos"}
cells = []
for m in re.finditer(r'\{"f": "([^"]+)"([^}]*)\}', open("js/photos.js").read()):
    f, rest = m.group(1), m.group(2)
    pj = re.search(r'"p": "([^"]+)"', rest); pj = pj.group(1) if pj else ""
    place = re.search(r'"l": "([^"]+)"', rest); year = re.search(r'"y": (\d+)', rest)
    info = " · ".join(x for x in [place.group(1) if place else "", year.group(1) if year else ""] if x)
    cells.append('<figure><img src="photos/%s" loading="lazy" alt=""><figcaption><b>IR-%s</b> %s<br><span>%s</span></figcaption></figure>' % (f, f[:-4], esc(NAMES.get(pj, "—")), esc(info)))
cells.sort(key=lambda c: c.split("<b>IR-")[1][:3])
open("archivo.html", "w").write("""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Archivo · referencias</title>
<style>body{font:13px/1.4 -apple-system,Helvetica,Arial,sans-serif;margin:24px;color:#111;background:#fff}
h1{font-size:15px;margin:0 0 4px}p{color:#777;margin:0 0 20px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:22px 16px}
figure{margin:0}img{width:100%%;height:210px;object-fit:contain;background:#f3f3f1;display:block}
figcaption{margin-top:6px}b{font-size:14px;margin-right:6px}span{color:#888}</style></head>
<body><h1>Archivo de fotografías · %d fotos</h1><p>Referencia (IR-) y proyecto en el que está ahora. Página privada: no aparece en Google ni en el menú.</p>
<div class="g">%s</div></body></html>""" % (len(cells), "\n".join(cells)))
