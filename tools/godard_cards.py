"""Makes the 1200x630 share cards photos/gd-<n>.png and photos/godard.png. Usage: python3 tools/godard_cards.py [n ...] (all by default)."""
import glob, html, json, os, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
eps = {str(e["n"]): e for e in (json.load(open(f, encoding="utf-8")) for f in glob.glob(ROOT + "/tools/godard/[0-9]*.json"))}
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;800&family=Newsreader:opsz,wght@6..72,500&display=block">' + os.environ.get("GODARD_FONTS", "")
def art(n, w): return '<img src="file://%s/photos/gd-%s.svg" style="width:%dpx;height:630px;object-fit:cover;flex:none">' % (ROOT, n, w)
def card(e):
    return '<div style="display:flex;width:1200px;height:630px;background:%s;color:%s"><div style="flex:1;padding:48px;display:flex;flex-direction:column;justify-content:space-between"><p style="font:600 30px \'Inter Tight\'">Mamá, ¿quién es Godard?</p><h1 style="font:500 %dpx/1 Newsreader;letter-spacing:-.025em">%s</h1><p style="font:600 26px \'Inter Tight\'">Iyán Rojo</p></div>%s</div>' % (e["bg"], e["ink"], 74 if len(e["title"][1]) < 48 else 60, html.escape(e["title"][1]), art(e["n"], 504))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); g = b.new_page(viewport=dict(width=1200, height=630)); tmp = "/tmp/gd-card.html"
    def shot(body, out):
        open(tmp, "w", encoding="utf-8").write('<meta charset="utf-8">' + FONT + "<style>body,h1,p{margin:0}</style>" + body)
        g.goto("file://" + tmp); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250); g.screenshot(path=ROOT + "/photos/" + out)
    for n in sys.argv[1:] or eps: shot(card(eps[n]), "gd-%s.png" % n)
    if not sys.argv[1:]:
        shot('<div style="position:relative;width:1200px;height:630px;background:#efece1;color:#0b0b0b;overflow:hidden"><img src="file://%s/photos/gd-hero-1600.webp" style="position:absolute;right:0;top:0;height:707px"><h1 style="position:absolute;left:40px;bottom:34px;font:800 106px/1.05 \'Inter Tight\';letter-spacing:-.045em;text-transform:uppercase;white-space:nowrap">Mamá,<br>¿quién es<br>Godard?</h1><p style="position:absolute;left:44px;top:40px;font:600 34px \'Inter Tight\'">Iyán Rojo</p></div>' % ROOT, "godard.png")
    b.close()
