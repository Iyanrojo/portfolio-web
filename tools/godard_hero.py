"""Prepares the front-page picture from Iyán's original: lettering removed, paper matched to the page, cropped to the figure.
Usage: python3 tools/godard_hero.py <original.png>. Writes photos/gd-hero-1600.webp, photos/gd-hero-900.webp."""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); k = im.shape[0] / 1932; P = lambda *q: (np.array(q) * k).astype(np.int32)
paper = np.median(im[P(50)[0]:P(120)[0], P(50)[0]:P(900)[0]].reshape(-1, 3), 0)
cv2.fillPoly(im, [P([0, 1340], [700, 1340], [915, 1560], [915, 1932], [0, 1932])], [float(c) for c in paper])   # the lettering
bone = np.array([0xe1, 0xec, 0xef], np.float32); x = np.clip(im.astype(np.float32) * (bone / paper), 0, 255)
d = np.abs(x - bone).max(2); a = np.clip((d - 9) / 14, 0, 1)[..., None]                                         # clean paper becomes the exact page colour
x = (bone + (x - bone) * a).round().astype(np.uint8)[P(180)[0]:, P(370)[0]:]
for w in (1600, 900):
    cv2.imwrite("photos/gd-hero-%d.webp" % w, cv2.resize(x, (w, round(x.shape[0] * w / x.shape[1])), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 84])
print(x.shape)
