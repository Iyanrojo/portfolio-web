#!/usr/bin/env python3
"""Tell Bing and the other IndexNow engines which pages changed. (Google does not use IndexNow: it reads sitemap.xml.)

After publishing, once the changes are live:
  python3 tools/indexnow.py            pages whose <lastmod> in sitemap.xml is today
  python3 tools/indexnow.py --all      every page in the sitemap (only after a site-wide change)
The key file in the site root is public by design: it only proves the site is ours.
"""
import datetime, json, re, subprocess, sys
KEY = "956494bd9f927ae25950057fc88b077f"; D = "https://iyanrojo.com"
today = datetime.date.today().isoformat()
rows = re.findall(r"<loc>(https://iyanrojo\.com[^<]*)</loc><lastmod>(.*?)</lastmod>", open("sitemap.xml").read())
urls = [u for u, d in rows if "--all" in sys.argv or d == today]
if not urls: sys.exit("Nothing changed today")
body = json.dumps({"host": "iyanrojo.com", "key": KEY, "keyLocation": "%s/%s.txt" % (D, KEY), "urlList": urls})
r = subprocess.run(["curl", "-s", "-w", " HTTP %{http_code}", "-H", "Content-Type: application/json; charset=utf-8", "-d", body, "https://api.indexnow.org/indexnow"], capture_output=True, text=True)
print(len(urls), "URLs", r.stdout or r.stderr)
