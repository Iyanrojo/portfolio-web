"""Makes the 1200x630 share cards photos/gd-<n>.png from the published pages. Usage: python3 tools/godard_cards.py [n ...] (all by default)."""
import glob, json, subprocess, sys, time
from playwright.sync_api import sync_playwright
eps = {str(e["n"]): e for e in (json.load(open(f, encoding="utf-8")) for f in glob.glob("tools/godard/[0-9]*.json"))}
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8769"], stdout=-3, stderr=-3); time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); g = b.new_page(viewport=dict(width=1200, height=630))
        for n in sys.argv[1:] or eps:
            g.goto("http://localhost:8769/es/%s.html" % eps[n]["slug"], wait_until="domcontentloaded"); g.wait_for_timeout(500)
            g.add_style_tag(content=".cover img{aspect-ratio:auto!important;height:400px}.cover-t .lead,.home{display:none}.cover-t h1{font-size:50px!important}")
            g.screenshot(path="photos/gd-%s.png" % n)
        b.close()
finally:
    srv.terminate()
