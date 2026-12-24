#!/usr/bin/env python3
"""Reads the public podcast feed of Muy Nuestro and transcribes Iyán's section.
  python3 tools/godard_audio.py            lists even-numbered (Thursday) programmes without an entry
  python3 tools/godard_audio.py 40 [min]   downloads programme 40 and transcribes it from that minute (default 38)
  python3 tools/godard_audio.py 40 cut 46:50  second by second around that moment, to set "audio" [start, end]
Audio and transcripts go to /tmp/godard, never to the repository. Needs: pip install faster-whisper, ffmpeg."""
import glob, html, os, re, subprocess, sys, urllib.request
import xml.etree.ElementTree as ET
UA = {"User-Agent": "Claude-User (user-requested podcast client)"}
FEED = "https://feeds.ivoox.com/feed_fg_f13206554_filtro_1.xml"
eps = {}
for i in ET.fromstring(urllib.request.urlopen(urllib.request.Request(FEED, headers=UA), timeout=60).read()).iter("item"):
    t = i.findtext("title"); m = re.search(r"\d+", t)
    eps[int(m.group())] = (t, i.findtext("link"), i.find("enclosure").get("url"), re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", html.unescape(i.findtext("description") or ""))))
if len(sys.argv) < 2:
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "godard")
    done = {int(re.search(r"(\d+)\.json", f).group(1)) for f in glob.glob(here + "/[0-9]*.json")}
    for n in sorted(eps, reverse=True):
        if n not in done and (n % 2 == 0 or re.search("godard", eps[n][3], re.I)): print(n, *eps[n][:2], sep=" | ")
    sys.exit()
cut = len(sys.argv) > 3 and sys.argv[2] == "cut"
if cut: q = sys.argv[3].split(":"); sys.argv[2] = "0"; at = int(q[0]) * 60 + int(q[1])
n = int(sys.argv[1]); start = int(sys.argv[2]) * 60 if len(sys.argv) > 2 else 2280
os.makedirs("/tmp/godard", exist_ok=True); mp3 = "/tmp/godard/%d.mp3" % n
if not os.path.exists(mp3): open(mp3, "wb").write(urllib.request.urlopen(urllib.request.Request(eps[n][2], headers=UA), timeout=300).read())
import numpy as np
from faster_whisper import WhisperModel, BatchedInferencePipeline
if cut:
    at = max(0, at - 40); raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-t", "90", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    for s in WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(raw, np.int16).astype(np.float32) / 32768, language="es", beam_size=1, condition_on_previous_text=False, word_timestamps=True, vad_filter=True)[0]:
        print("%.1f-%.1f %s" % (s.words[0].start + at, s.words[-1].end + at, s.text.strip()))
    sys.exit()
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
m = BatchedInferencePipeline(WhisperModel("small", device="cpu", compute_type="int8"))
segs, _ = m.transcribe(np.frombuffer(raw, np.int16).astype(np.float32) / 32768, language="es", batch_size=8, beam_size=1,
    initial_prompt="Muy Nuestro, con Samira Hidalgo. Iyán Rojo en su sección de cine: Mamá, ¿quién es Godard?")
with open("/tmp/godard/%d.txt" % n, "w") as f:
    for s in segs: a = int(s.start + start); f.write("[%d:%02d] %s\n" % (a // 60, a % 60, s.text.strip()))
print(*eps[n], "/tmp/godard/%d.txt" % n, sep="\n")
