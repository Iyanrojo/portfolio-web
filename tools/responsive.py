#!/usr/bin/env python3
"""Smaller copies of the photographs, so each screen downloads only the size it shows.

build_es.py calls add_srcset() on every English page. Copies go in photos/r/ (whole frame, film borders included);
the original stays in "src" and is never touched. A copy is made once and again only if the original changes.
A new kind of image block needs its line in sizes(), or it gets the full-width default."""
import json, os, re
from bs4 import BeautifulSoup
from PIL import Image

OUT = "photos/r"
WIDTHS = (480, 800, 1100, 1600)
INDEX = "tools/responsive.json"      # original: [bytes, width, [copies' widths]]
FULL = "(max-width:1640px) 97vw, 1584px"
DONE = {}

def name(src, w):
    return "%s/%s-%d.jpg" % (OUT, re.sub(r"^photos/", "", src).replace(".jpg", "").replace("/", "_"), w)

def copies(src):
    """[(file, width)] smallest first, the original last. Empty if smaller copies are not worth it."""
    if not DONE and os.path.exists(INDEX):
        DONE.update(json.load(open(INDEX)))
    if not (src.endswith(".jpg") and os.path.exists(src)):
        return []
    size = os.path.getsize(src)
    rec = DONE.get(src)
    if not rec or rec[0] != size or any(not os.path.exists(name(src, w)) for w in rec[2]):
        im = Image.open(src); icc = im.info.get("icc_profile"); made = []
        os.makedirs(OUT, exist_ok=True)
        for w in WIDTHS:
            f = name(src, w)
            if w > im.width * .85: continue
            im.convert("RGB").resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(
                f, "JPEG", quality=85, optimize=True, progressive=True, icc_profile=icc)
            if os.path.getsize(f) > size * .8: os.remove(f)
            else: made.append(w)
        rec = DONE[src] = [size, im.width, made]
        json.dump(dict(sorted(DONE.items())), open(INDEX, "w"), indent=0)
    return [(name(src, w), w) for w in rec[2]] + [(src, rec[1])] if rec[2] else []

def srcset(src):
    return ", ".join("%s %dw" % c for c in copies(src))

def sizes(img, width):
    """Width at which the page shows this image (measured at 390, 820, 1440 and 1920 px)."""
    up = list(img.parents)
    has = lambda c: any(c in (p.get("class") or []) for p in up)
    if has("poster-pair"): return "(max-width:600px) 93vw, (max-width:860px) 48vw, 30vw"
    if has("pp-photos"):   # shown at its own size: never announce more than the original has
        return "(max-width:860px) min(97vw, %dpx), min(62vw, %dpx)" % (width, width)
    if has("sc-1"): return "(max-width:700px) 80vw, 41vw"
    if has("sc"): return "(max-width:700px) 80vw, 33vw"
    if has("wk"): return "(max-width:700px) 94vw, 48vw"
    if has("pieces"): return "(max-width:620px) 80vw, (max-width:1200px) 40vw, 470px"
    if has("ct-portrait"): return "300px"
    if has("bc-ch"): return "(max-width:900px) 97vw, 49vw"
    if has("vid-feature"): return "(max-width:1290px) 97vw, 1240px"
    if has("rg-wide") or has("rg-play-wide"): return "(max-width:620px) 94vw, 40vw"
    if has("rg-play"): return "(max-width:620px) 94vw, 23vw"
    if has("rg-video"): return "(max-width:700px) 94vw, 49vw"
    if has("rg-p") or has("rg-f"): return "(max-width:620px) 48vw, 24vw"
    if has("fc-s5") or has("fc-s8"): return "(max-width:900px) 97vw, 49vw"
    if has("fc-mosaic"): return "(max-width:900px) 48vw, 24vw"
    if has("sv-stills"): return "(max-width:700px) 94vw, 49vw"
    if has("two-col"):
        box = up[0]; row = box.find_parent(class_="still-grid").find_all(class_="ph", recursive=False)
        wide = "1/-1" in (box.get("style") or "") or (has("wide-grid") and len(row) % 2 and box is row[-1])
        return FULL if wide else "(max-width:760px) 94vw, 49vw"
    return FULL

def order(body):
    """The first photograph of the page is the one people see first: load it at once and before the rest (unless a video
    comes before it). From the third on, only when it comes near. Comments and scripts are left alone."""
    seen = {"img": 0, "video": False}
    def rep(m):
        tag = m.group(0)
        if tag.startswith("<video"): seen["video"] = True
        if not re.match(r'<img\b[^>]*\ssrc="(?:photos/|assets/portrait)', tag): return tag
        seen["img"] += 1
        if seen["img"] == 1 and not seen["video"]:
            tag = re.sub(r'\s(?:loading|fetchpriority)="[^"]*"', "", tag).replace("<img ", '<img fetchpriority="high" ', 1)
        elif seen["img"] > 2 and " loading=" not in tag:
            tag = tag.replace("<img ", '<img loading="lazy" ', 1)
        return tag
    return re.sub(r"<!--.*?-->|<script.*?</script>|<video\b[^>]*>|<img\b[^>]*>", rep, body, flags=re.S)

def add_srcset(s):
    """Write srcset and sizes in every <img src="photos/…"> of the page. Safe to repeat."""
    imgs = iter([i for i in BeautifulSoup(s, "html.parser").find_all("img")])
    def rep(m):
        tag = m.group(0); img = next(imgs)
        src = img.get("src") or ""
        if not src.startswith(("photos/", "assets/portrait")) or not img.find_parent("main"): return tag
        if img.get("srcset") and OUT + "/" not in img["srcset"]: return tag     # set by hand
        tag = re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", tag)
        if img.parent.name == "figure" and "pp-photos" in (img.parent.parent.get("class") or []) and img.get("width"):   # keeps its room while it loads
            tag = re.sub(r'\sstyle="--w[^"]*"', "", tag)
            tag = tag.replace(" src=", ' style="--w:%s;--r:%.4f" src=' % (img["width"], int(img["width"]) / int(img["height"])), 1)
        c = srcset(src)
        if not c: return tag
        return re.sub(r'(\ssrc="[^"]*")', lambda k: '%s srcset="%s" sizes="%s"' % (k.group(1), c, sizes(img, copies(src)[-1][1])), tag, count=1)
    head, main, rest = s.partition("<main")
    n = len(BeautifulSoup(head, "html.parser").find_all("img"))
    for _ in range(n): next(imgs)
    body, end, tail = rest.partition("</main>")
    parts = re.split(r"(<!--.*?-->|<script.*?</script>)", body, flags=re.S)       # examples inside comments are not images
    body = "".join(p if i % 2 else re.sub(r"<img\b[^>]*>", rep, p) for i, p in enumerate(parts))
    return head + main + order(body) + end + tail

def data(src):
    """[width of each copy…, width and height of the original], for js/photo-data.js."""
    w, h = Image.open(src).size
    return [c[1] for c in copies(src)[:-1]] + [w, h]
