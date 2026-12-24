"""Covers for the articles, as prints in three inks: bone, red and black, 400x500, photos/gd-<n>.svg.
This file holds the toolbox (patterns, hills, mountains) and one drawing per programme. To add a cover write a new
block ending in save(<n>, background, shapes) and run: python3 tools/godard_art.py <n>. Without a number it draws them all."""
import math, os, random, re, sys
B, R, K = '#efece1', '#d8332a', '#0b0b0b'
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'photos')
ONLY = [int(x) for x in sys.argv[1:]]
DEFS = f'''<pattern id="dot" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="{B}"/><circle cx="3" cy="3" r="1.9" fill="{K}"/><circle cx="9" cy="9" r="1.9" fill="{K}"/></pattern>
<pattern id="dotk" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="{K}"/><circle cx="3" cy="3" r="1.9" fill="{B}"/><circle cx="9" cy="9" r="1.9" fill="{B}"/></pattern>
<pattern id="diag" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="9" height="9" fill="{B}"/><rect width="9" height="4.4" fill="{K}"/></pattern>
<pattern id="diag2" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-52)"><rect width="8" height="8" fill="{K}"/><rect width="8" height="2.6" fill="{B}"/></pattern>
<pattern id="hor" width="10" height="9" patternUnits="userSpaceOnUse"><rect width="10" height="9" fill="{B}"/><rect width="10" height="4" fill="{K}"/></pattern>
<pattern id="ver" width="16" height="10" patternUnits="userSpaceOnUse"><rect width="16" height="10" fill="{R}"/><rect width="5" height="10" fill="{K}"/></pattern>
<pattern id="zig" width="28" height="22" patternUnits="userSpaceOnUse"><rect width="28" height="22" fill="{R}"/><path d="M0 4L14 15L28 4M0 26L14 37L28 26M0 -18L14 -7L28 -18" fill="none" stroke="{K}" stroke-width="8"/></pattern>
<pattern id="zigb" width="22" height="16" patternUnits="userSpaceOnUse"><rect width="22" height="16" fill="{B}"/><path d="M0 3L11 11L22 3M0 19L11 27L22 19" fill="none" stroke="{K}" stroke-width="4.6"/></pattern>
<pattern id="ring" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="{K}"/><circle cx="9" cy="9" r="5" fill="none" stroke="{B}" stroke-width="2.2"/></pattern>
<pattern id="chk" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="{B}"/><rect width="14" height="14" fill="{R}"/><rect x="14" y="14" width="14" height="14" fill="{R}"/></pattern>'''
n = [0]
def clip(shape, inner):
    n[0] += 1; i = 'c%d' % n[0]
    return f'<clipPath id="{i}">{shape}</clipPath><g clip-path="url(#{i})">{inner}</g>'
def p(d, f, **k): return f'<path d="{d}" fill="{f}"' + ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + '/>'
def c(x, y, r, f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def r(x, y, w, h, f, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" rx="{rx}"/>'
def U(k): return f'url(#{k})'
def contour(top, bottom=520, step=11, w=5, bg=K, ink=B, n_=30):
    """hill whose own outline repeats downwards. top: list of (x, y)"""
    def sm(pts, dy):
        d = f'M{pts[0][0]} {pts[0][1]+dy:.1f}'
        for a, b in zip(pts, pts[1:]):
            m = (a[0]+b[0])/2; d += f'C{m} {a[1]+dy:.1f} {m} {b[1]+dy:.1f} {b[0]} {b[1]+dy:.1f}'
        return d
    base = sm(top, 0) + f'L{top[-1][0]} {bottom}L{top[0][0]} {bottom}Z'
    ls = ''.join(f'<path d="{sm([(x, y+i*(step)*(1+.05*math.sin(x/60))) for x, y in top], 0)}" fill="none" stroke="{ink}" stroke-width="{w}"/>' for i in range(1, n_))
    return clip(f'<path d="{base}"/>', p(base, bg) + ls)
def peak(pts, step=12, w=5, bg=K, ink=B):
    """angular mountain with chevron lines parallel to its ridge"""
    d = 'M' + 'L'.join(f'{x} {y}' for x, y in pts); base = d + f'L{pts[-1][0]} 520L{pts[0][0]} 520Z'
    ls = ''.join(f'<path d="M' + 'L'.join(f'{x} {y+i*step}' for x, y in pts) + f'" fill="none" stroke="{ink}" stroke-width="{w}"/>' for i in range(1, 40))
    return clip(f'<path d="{base}"/>', p(base, bg) + ls)
def save(num, bg, body):
    if ONLY and num not in ONLY: return
    used = [k for k in re.findall(r'<pattern id="(\w+)"', DEFS) if 'url(#%s)' % k in body]
    defs = ''.join(l for l in DEFS.split('\n') if re.match(r'<pattern id="(\w+)"', l)[1] in used)
    open(os.path.join(OUT, 'gd-%d.svg' % num), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500" width="400" height="500" preserveAspectRatio="xMidYMid slice"><defs>{defs}</defs>{r(0,0,400,500,bg)}{body}</svg>')
def el(x, y, a, b, f, **k): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"' + ''.join(f' {i.replace("_", "-")}="{v}"' for i, v in k.items()) + '/>'
def ln(d, col, w, **k): return p(d, 'none', stroke=col, stroke_width=w, stroke_linecap='round', stroke_linejoin='round', **k)
def at(x, y, inner, s=1, a=0): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{inner}</g>'
def leaf(x, y, L, W, a, f, vein=B):
    return f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0C{L*.25} {-W} {L*.75} {-W} {L} 0C{L*.75} {W} {L*.25} {W} 0 0Z" fill="{f}"/><path d="M0 0H{L}" stroke="{vein}" stroke-width="2.5"/></g>'

# 1 komorebi: light through leaves
random.seed(4); fs = ['diag', 'dotk', 'zigb', 'ring', 'diag2', 'hor']
g = c(228, 170, 118, R) + ''.join(f'<path d="M228 170L{228+520*math.cos(t/18*math.pi):.0f} {170+520*math.sin(t/18*math.pi):.0f}" stroke="{R}" stroke-width="3" stroke-dasharray="1 15" stroke-linecap="round"/>' for t in range(0, 36))
g += p('M-10 40C90 78 200 34 410 96', 'none', stroke=K, stroke_width=11) + p('M120 58C150 110 150 150 210 196M260 62C290 110 330 130 400 160', 'none', stroke=K, stroke_width=6)
for i, (x, y, a) in enumerate([(20, 52, 62), (62, 58, 110), (96, 62, 78), (150, 104, 128), (150, 120, 40), (178, 170, 108), (208, 194, 58), (208, 194, 12), (232, 58, 96), (286, 104, 118), (300, 112, 66), (340, 138, 100), (372, 150, 70), (330, 78, -30), (180, 50, -40), (60, 58, -34)]):
    g += leaf(x, y, 104, 33, a, U(fs[i % 6]), K if i % 6 in (0, 2, 5) else B)
g += contour([(0, 408), (120, 384), (260, 424), (400, 392)]) + p('M0 470C120 448 260 492 400 458V500H0Z', R)
save(26, B, g)

# 2 the moon and the microphone
g = r(0, 0, 400, 500, U('ver')) + p('M70 0H330L400 500H0Z', K) + c(200, 176, 122, B) + clip('<circle cx="200" cy="176" r="122"/>', c(270, 226, 118, U('dot')) + c(150, 130, 24, U('hor')) + c(222, 98, 15, U('hor')))
g += r(194, 220, 12, 214, B) + r(194, 220, 12, 78, K) + r(168, 118, 64, 108, K, 32) + ''.join(r(168, 136+i*14, 64, 4, B) for i in range(4)) + r(160, 214, 80, 12, K, 6)
g += '<ellipse cx="200" cy="438" rx="92" ry="17" fill="%s"/>' % R + r(0, 456, 400, 44, U('zigb'))
save(46, K, g)

# 3 white palms
def palm(x, y, s, h, fills, tr=B):
    o = f'<path d="M{x} {y}C{x+8} {y+h*.4} {x-10} {y+h*.7} {x-4} {y+h}" stroke="{tr}" stroke-width="{7*s:.1f}" fill="none"/>'
    for i, a in enumerate([-168, -128, -86, -44, -8, 28, 152]):
        o += f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0 0C34 -34 92 -30 128 18C86 8 40 10 0 0Z" fill="{fills[i % len(fills)]}"/></g>'
    return o
g = c(290, 120, 66, R) + ''.join(f'<path d="M0 {258+i*13}' + ''.join(f'q25 {-9 if j%2 else 9} 50 0' for j in range(8)) + f'" stroke="{B}" stroke-width="{2+i*.35:.1f}" fill="none"/>' for i in range(8))
g += peak([(0, 392), (60, 350), (150, 402), (250, 356), (400, 412)], bg=R, ink=K) + palm(150, 168, 1.12, 280, [B, U('hor'), U('diag'), B, U('dot'), U('hor'), U('dot')]) + palm(318, 262, .62, 170, [B, U('diag')]) + palm(52, 300, .46, 130, [B, U('hor')])
g += contour([(0, 440), (140, 424), (270, 452), (400, 432)], bg=K, ink=B, step=13, w=4)
save(36, K, g)

# 4 a steamboat going over a hill
g = r(0, 0, 400, 500, U('zig')) + c(110, 116, 74, B) + peak([(-20, 330), (120, 214), (240, 300), (420, 170)], bg=B, ink=K, step=13, w=6)
g += '<g transform="translate(196 262) rotate(-31)">' + p('M-96 0H110L88 40H-72Z', K) + r(-62, -34, 128, 34, B) + ''.join(r(-52+i*24, -26, 13, 15, K) for i in range(5)) + r(-40, -58, 84, 24, K) + r(-10, -112, 22, 54, R) + r(-10, -100, 22, 9, K) + r(-62, -34, 128, 5, K) + '</g>'
g += p('M146 160C112 142 146 108 106 88C70 70 96 30 58 14', 'none', stroke=K, stroke_width=15, stroke_linecap='round')
g += peak([(-10, 420), (90, 356), (210, 440), (330, 372), (410, 410)], bg=K, ink=R, step=14, w=5) + p('M0 500C70 448 160 480 230 452C300 430 360 452 400 436V500Z', B) + clip('<path d="M0 500C70 448 160 480 230 452C300 430 360 452 400 436V500Z"/>', r(0, 420, 400, 80, U('hor')))
save(38, R, g)

# 5 kitchen: orders and fire
g = r(0, 0, 400, 26, K)
for i, (x, h, f) in enumerate([(18, 128, B), (92, 176, 'dot'), (166, 112, B), (240, 196, B), (314, 140, 'hor')]):
    g += f'<g transform="rotate({[-3,2,-1,3,-2][i]} {x+30} 20)">' + r(x, 20, 64, h, U(f) if f != B else B) + f'<rect x="{x}" y="20" width="64" height="{h}" fill="none" stroke="{K}" stroke-width="4"/>' + (''.join(r(x+11, 44+j*18, [40, 28, 36, 22, 40, 30, 18][j % 7], 6, K) for j in range(int((h-40)/18))) if f == B else '') + '</g>'
g += p('M60 500C20 430 70 400 62 346C108 372 108 414 122 430C116 372 156 338 168 286C214 330 206 392 226 420C236 384 262 372 262 332C314 372 300 410 320 430C326 404 346 396 344 366C390 410 372 470 350 500Z', R)
g += clip('<path d="M96 500C80 456 112 440 108 410C140 428 140 456 158 462C156 424 180 404 182 370C216 400 206 440 226 462C244 446 250 430 252 408C292 440 290 476 276 500Z"/>', r(0, 340, 400, 160, U('zigb')))
g += p('M52 288H292C288 330 262 346 236 346H108C82 346 56 330 52 288Z', K) + r(286, 292, 104, 17, K, 8) + r(52, 278, 240, 12, U('diag'))
save(44, B, g)

# 6 the staircase and the lamp
g = r(0, 0, 400, 500, U('ver')) + p('M212 118L20 500H400V500Z', B) + clip('<path d="M212 118L20 500H420Z"/>', r(0, 100, 420, 400, U('dot')))
g += r(207, 0, 9, 80, K) + p('M168 118C168 84 190 74 212 74C234 74 256 84 256 118Z', K) + c(212, 122, 17, B)
st = 'M400 236' + ''.join(f'H{400-(i+1)*44}V{236+(i+1)*32}' for i in range(9)) + 'V500H400Z'
g += p(st, K) + clip(f'<path d="{st}"/>', ''.join(f'<path d="M{400-i*44} {236+i*32+16}V520" stroke="{B}" stroke-width="3"/>' + r(400-(i+1)*44, 236+i*32+5, 40, 5, R) for i in range(9)))
g += '<g transform="translate(114 428) scale(.84) translate(-130 -446)">' + p('M128 330C120 330 114 338 116 350L104 446H156L144 350C146 338 138 330 128 330Z', R) + c(130, 314, 14, K) + p('M116 350L104 446H156L144 350Z', U('ring')) + '</g>'
save(10, R, g)

# 7 a voice over the city
g = clip(f'<rect width="400" height="500"/>', ''.join(c(200, 250, 300-i*24, [K, B][i % 2]) for i in range(8)) + c(200, 250, 104, R))
g = r(0, 0, 400, 500, B) + g
random.seed(9); x = 0; fl = ['dotk', 'diag2', 'ring', 'hor', 'zigb', 'dotk', 'diag', 'ring']
for i, (w, h) in enumerate([(52, 170), (44, 236), (60, 140), (48, 204), (56, 118), (46, 250), (50, 164), (50, 210)]):
    g += r(x, 500-h, w, h, U(fl[i])) + f'<rect x="{x}" y="{500-h}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="5"/>'; x += w
save(42, B, g)

# 8 the front-row table
g = p('M200 60L-20 420H420Z', B) + clip('<path d="M200 60L-20 420H420Z"/>', r(0, 60, 400, 380, U('dot'))) + r(196, 0, 8, 40, B) + p('M150 78C152 44 180 34 200 34C220 34 248 44 250 78Z', R)
g += '<ellipse cx="200" cy="350" rx="176" ry="38" fill="%s"/>' % B + p('M24 350C24 372 100 390 200 390S376 372 376 350L396 500H4Z', U('chk')) + '<ellipse cx="200" cy="350" rx="176" ry="38" fill="none" stroke="%s" stroke-width="5"/>' % K
g += p('M180 178H220V218C220 236 236 236 236 262V350H164V262C164 236 180 236 180 218Z', K) + r(164, 276, 72, 44, B) + r(174, 288, 52, 6, R) + r(174, 300, 34, 6, K) + r(178, 168, 44, 18, R)
for x in (96, 306): g += p(f'M{x-28} 252H{x+28}C{x+28} 296 {x+12} 306 {x} 306S{x-28} 296 {x-28} 252Z', B, stroke=K, stroke_width=5) + p(f'M{x-26} 268H{x+26}C{x+24} 296 {x+10} 303 {x} 303S{x-24} 296 {x-26} 268Z', R) + r(x-3, 304, 6, 48, K) + f'<ellipse cx="{x}" cy="354" rx="22" ry="5" fill="{K}"/>'
save(40, K, g)

# 2 a child and his mother at the cinema
g = p('M200 40L-60 420H460Z', B) + clip('<path d="M200 40L-60 420H460Z"/>', r(-60, 0, 520, 430, U('dot'))) + r(70, 78, 260, 188, B) + f'<rect x="70" y="78" width="260" height="188" fill="none" stroke="{K}" stroke-width="8"/>'
g += ln('M168 138C168 104 232 104 232 142C232 170 200 168 200 196', R, 20) + c(200, 232, 13, R)
def seat(x, y, f): return p(f'M{x} {y+90}V{y+22}C{x} {y} {x+12} {y} {x+22} {y}H{x+58}C{x+68} {y} {x+80} {y} {x+80} {y+22}V{y+90}Z', f, stroke=K, stroke_width=4)
g += ''.join(seat(x, 316, U('ring')) for x in (-44, 44, 132, 220, 308, 396))
g += c(172, 306, 26, K) + p('M136 372C136 330 208 330 208 372Z', K) + c(258, 330, 19, R) + p('M232 384C232 344 284 344 284 384Z', R)
g += ''.join(seat(x, 372, U('zig')) for x in (-88, 0, 88, 176, 264, 352)) + ''.join(seat(x, 436, K) for x in (-44, 44, 132, 220, 308, 396)) + ''.join(ln(f'M{x+12} 452H{x+68}', B, 3) for x in (-44, 44, 132, 220, 308, 396))
save(2, K, g)

# 4 a ball over the bay
g = c(112, 122, 70, R) + peak([(-20, 330), (120, 214), (166, 190), (200, 204), (236, 188), (290, 220), (420, 330)], step=12, w=4.5)
g += ln('M200 184C188 160 214 150 202 126C190 100 220 92 212 62', K, 7)
g += r(0, 322, 400, 178, B) + ''.join(f'<path d="M-20 {340+i*17}' + ''.join(f'q25 {-10 if (j+i)%2 else 10} 50 0' for j in range(9)) + f'" stroke="{K}" stroke-width="{4+i*.5}" fill="none"/>' for i in range(10))
pen = lambda x, y, s, a: p('M' + 'L'.join(f'{x+s*math.cos(math.radians(a+i*72)):.1f} {y+s*math.sin(math.radians(a+i*72)):.1f}' for i in range(5)) + 'Z', K)
ball = c(0, 0, 78, B) + clip(c(0, 0, 78, B), pen(0, 0, 27, -90) + ''.join(pen(70*math.cos(math.radians(-90+i*72)), 70*math.sin(math.radians(-90+i*72)), 27, 90+i*72) for i in range(5)) + ''.join(ln(f'M{27*math.cos(math.radians(-90+i*72)):.1f} {27*math.sin(math.radians(-90+i*72)):.1f}L{46*math.cos(math.radians(-90+i*72)):.1f} {46*math.sin(math.radians(-90+i*72)):.1f}', K, 5) for i in range(5))) + f'<circle r="78" fill="none" stroke="{K}" stroke-width="6"/>'
g += at(278, 330, ball, 1.05, 12)
save(4, B, g)

# 6 a photograph that goes back into itself
g = r(0, 0, 400, 500, U('diag2')); fr = [R, B, K, B, R, B, K, B]
for i in range(8):
    s = .82 ** i; w, h = 330*s, 400*s
    g += at(200, 250, r(-w/2, -h/2, w, h, fr[i]) + (f'<rect x="{-w/2:.1f}" y="{-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="{K}" stroke-width="3"/>' if fr[i] != K else ''), 1, -7+i*7)
g += at(200, 250, c(0, -14, 15, K) + p('M-26 40C-26 2 26 2 26 40Z', K), 1, 46)
save(6, K, g)

# 8 the last pin
g = p('M150 120H250L400 500H0Z', B) + clip('<path d="M150 120H250L400 500H0Z"/>', ''.join(p(f'M{150+i*12.5} 120L{i*50} 500H{i*50+25}L{156+i*12.5} 120Z', U('dot')) for i in range(8)))
g += r(0, 0, 400, 120, U('zig')) + r(0, 112, 400, 14, K) + p('M150 126L0 500H-40V126ZM250 126L400 500H440V126Z', K) + ln('M118 126L-60 500M282 126L460 500', R, 9)
pin = p('M-13 -92C-13 -112 13 -112 13 -92C13 -72 8 -66 10 -52C14 -34 24 -22 24 4C24 24 17 36 14 40H-14C-17 36 -24 24 -24 4C-24 -22 -14 -34 -10 -52C-8 -66 -13 -72 -13 -92Z', B, stroke=K, stroke_width=5) + r(-11, -72, 22, 6, R) + r(-10, -60, 20, 6, R)
g += at(170, 166, pin, .62, 0) + at(230, 166, pin, .62, 0) + at(200, 188, pin, .78, 0) + at(262, 214, pin, .8, 64) + at(130, 236, pin, .8, -38)
g += c(206, 372, 78, K) + clip(c(206, 372, 78, K), ''.join(f'<circle cx="236" cy="336" r="{r_}" fill="none" stroke="{R}" stroke-width="5"/>' for r_ in range(34, 170, 15))) + c(218, 330, 8, B) + c(244, 338, 8, B) + c(226, 354, 8, B)
save(8, K, g)

# 12 a film on a house of earth, and the eclipse
g = c(306, 88, 62, R) + ''.join(ln(f'M{306+70*math.cos(t):.1f} {88+70*math.sin(t):.1f}L{306+(92 if i%2 else 82)*math.cos(t):.1f} {88+(92 if i%2 else 82)*math.sin(t):.1f}', R, 5) for i in range(24) for t in [i*math.pi/12]) + c(306, 88, 50, K)
g += peak([(-10, 300), (70, 236), (150, 286), (420, 250)], step=11, w=4, bg=B, ink=K)
g += r(40, 206, 250, 176, B) + clip('<rect x="40" y="206" width="250" height="176"/>', r(40, 206, 250, 176, U('zigb'))) + p('M20 212L165 128L310 212Z', R) + clip('<path d="M20 212L165 128L310 212Z"/>', ''.join(ln(f'M0 {132+i*13}H330', K, 4) for i in range(8)))
g += r(74, 226, 182, 118, B) + f'<rect x="74" y="226" width="182" height="118" fill="none" stroke="{K}" stroke-width="6"/>' + c(165, 272, 22, K) + p('M122 341C122 296 208 296 208 341Z', K) + r(0, 382, 400, 118, K)
def chair(x, y, s): return at(x, y, r(-20, -46, 40, 34, B, 6) + r(-24, -8, 48, 9, B, 4) + ln('M-18 2L-22 30M18 2L22 30', B, 5) + ''.join(ln(f'M{i} -42V-16', K, 3) for i in (-10, 0, 10)), s)
g += ''.join(chair(x, 424, .8) for x in (40, 104, 168, 232, 296, 360)) + ''.join(chair(x, 474, 1.05).replace(B, R) for x in (10, 88, 166, 244, 322, 400))
save(12, K, g)

# 14 a scooter through an empty city
g = c(300, 104, 62, B) + ''.join(r(x, 330-h, w, h, U(f)) + f'<rect x="{x}" y="{330-h}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="5"/>' + ''.join(r(x+w*.22+j*w*.36, 330-h+20+q*34, w*.2, 17, K) for j in (0, 1) for q in range(int((h-40)/34))) for x, w, h, f in ((-10, 84, 190, 'dot'), (74, 62, 132, 'hor'), (260, 74, 150, 'diag'), (334, 80, 210, 'dot')))
g += r(136, 246, 124, 84, U('ring')) + f'<rect x="136" y="246" width="124" height="84" fill="none" stroke="{K}" stroke-width="5"/>'
g += r(0, 328, 400, 172, K) + ''.join(ln(f'M{x} 470H{x+52}', B, 7) for x in range(-20, 420, 92))
g += c(128, 424, 34, B) + c(128, 424, 18, K) + c(278, 424, 34, B) + c(278, 424, 18, K) + p('M96 392C96 352 150 350 176 352L190 396H232L250 316H274L290 392C262 388 246 402 240 420H168C166 396 130 384 96 392Z', R) + ln('M262 318L238 300', B, 8) + r(120, 336, 66, 15, B, 7)
g += p('M140 336C134 280 150 250 180 250C206 250 214 270 208 290L250 304L246 318L196 312L194 338L214 380H190L164 344Z', B) + c(186, 222, 27, B) + p('M190 218H214V234H196Z', K) + clip('<path d="M140 336C134 280 150 250 180 250C206 250 214 270 208 290L196 312L194 338Z"/>', r(130, 244, 90, 100, U('hor')))
save(14, R, g)

# 16 the window
g = r(0, 0, 400, 500, U('ver')) + r(60, 44, 280, 316, B)
g += clip('<rect x="60" y="44" width="280" height="316"/>', c(258, 116, 38, R) + r(60, 210, 76, 160, U('ring')) + r(136, 160, 66, 210, U('hor')) + r(202, 236, 58, 130, U('dotk')) + r(260, 188, 90, 180, U('diag')) + ''.join(ln(f'M{x} {y}V370', K, 5) for x, y in ((136, 160), (202, 160), (260, 188))) + ln('M60 210H136V160H202V236H260V188H350', K, 5))
g += f'<rect x="60" y="44" width="280" height="316" fill="none" stroke="{K}" stroke-width="16"/>' + r(194, 44, 12, 316, K) + r(60, 150, 280, 10, K) + r(40, 356, 320, 20, B) + r(40, 372, 320, 8, K) + r(0, 440, 400, 60, U('zigb'))
g += ln('M200 356L136 500M200 356L264 500M200 356V500', K, 11) + r(140, 276, 112, 76, K, 8) + r(248, 292, 48, 42, K) + c(166, 256, 26, K) + c(216, 250, 32, K) + c(166, 256, 9, R) + c(216, 250, 11, R) + r(152, 300, 60, 8, B) + r(152, 316, 38, 8, R)
save(16, R, g)

# 18 a beach
g = c(294, 98, 58, R) + ''.join(ln(f'M0 {172+i*13}' + ''.join(f'q25 {-8 if (j+i)%2 else 8} 50 0' for j in range(8)), K, 2.5+i*.5) for i in range(9))
g += contour([(-10, 312), (130, 286), (270, 318), (420, 290)], bg=B, ink=K, step=30, w=0) + p('M-10 312C60 312 60 286 130 286C200 286 200 318 270 318C345 318 345 290 420 290V500H-10Z', U('dot')) + p('M-10 312C60 312 60 286 130 286C200 286 200 318 270 318C345 318 345 290 420 290', 'none', stroke=K, stroke_width=7)
g += ln('M166 218L206 452', K, 10) + at(160, 206, clip('<path d="M-138 34C-130 -76 130 -76 138 34C112 14 84 14 69 34C46 14 23 14 0 34C-23 14 -46 14 -69 34C-84 14 -112 14 -138 34Z"/>', r(-140, -80, 280, 120, B) + p('M0 -52L-138 34H-69ZM0 -52L0 34H69ZM0 -52L-69 34H0Z', R) + p('M0 -52L-69 34H0Z', B) + p('M0 -52L69 34H138Z', U('diag'))) + p('M-138 34C-130 -76 130 -76 138 34C112 14 84 14 69 34C46 14 23 14 0 34C-23 14 -46 14 -69 34C-84 14 -112 14 -138 34Z', 'none', stroke=K, stroke_width=6), 1, -9)
g += p('M222 398L388 374L400 440L214 470Z', R, stroke=K, stroke_width=5) + clip('<path d="M222 398L388 374L400 440L214 470Z"/>', ''.join(ln(f'M{230+i*28} 360L{224+i*30} 480', K, 9) for i in range(7))) + p('M40 440L122 416L148 454L58 480Z', B, stroke=K, stroke_width=5) + ln('M94 428L103 467M60 448L84 441M112 433L132 440', K, 4)
save(18, B, g)

# 20 the scroll bursts
g = r(0, 0, 400, 500, U('zig'))
def phone(x, y, s, a, scr): return at(x, y, r(-62, -112, 124, 224, K, 20) + clip('<rect x="-52" y="-98" width="104" height="196" rx="8"/>', scr) , s, a)
face = lambda f: r(-60, -100, 120, 200, U(f)) + c(0, -12, 32, B) + p('M-52 100C-52 34 52 34 52 100Z', B) + c(-11, -16, 5, K) + c(11, -16, 5, K)
g += phone(70, 104, .9, -18, face('dotk')) + phone(338, 116, .86, 15, face('ring')) + phone(60, 402, .9, 14, face('hor')) + phone(344, 396, .92, -13, face('diag2'))
bur = r(-60, -100, 120, 200, B) + p('M-40 -12C-40 -56 40 -56 40 -12Z', R, stroke=K, stroke_width=4) + ''.join(el(x, y, 4, 2.5, B) for x, y in ((-18, -30), (2, -38), (20, -26), (-2, -24))) + p('M-44 -6Q-33 8 -22 -6T0 -6T22 -6T44 -6V4H-44Z', U('zigb'), stroke=K, stroke_width=3) + r(-42, 6, 84, 15, K, 6) + r(-44, 22, 88, 7, R) + p('M-40 31H40C40 50 32 54 24 54H-24C-32 54 -40 50 -40 31Z', B, stroke=K, stroke_width=4)
g += phone(200, 252, 1.55, 3, bur)
save(20, R, g)

# 22 the hour after sunset
g = c(210, 268, 130, B) + clip(c(210, 268, 130, B), ''.join(r(60, 172+i*22, 300, 5+i*2.4, R) for i in range(5)))
g += ln('M0 74H150M232 74H400M40 108H262M320 108H400', B, 4) + p('M232 268V196L256 166L280 196V268Z', K) + r(280, 214, 46, 54, K) + p('M276 216L304 190L332 216Z', K) + r(250, 206, 12, 18, R) + r(300, 230, 10, 14, R) + ln('M212 268V178M202 184H222', K, 4)
g += r(0, 266, 400, 234, K)
random.seed(3)
for row in range(7):
    for i in range(-1, 20-row):
        x = i*(20+row*3.4)+(row%2)*10; y = 300+row*32; s = .5+row*.13; a = -10+random.random()*16
        g += at(x, y+44, ln('M0 30V-34', B, 3.4) + ''.join(p(f'M0 {-36-j*13}C{d*14} {-40-j*13} {d*15} {-54-j*13} {d*5} {-60-j*13}C{d*1} {-52-j*13} 0 {-46-j*13} 0 {-36-j*13}Z', B if (i+row) % 5 else R) for j in range(3) for d in (-1, 1)), round(s, 2), round(a, 1))
save(22, R, g)

# 24 the coat without a designer
g = r(0, 0, 400, 500, U('dotk')) + p('M200 0L20 500H380Z', R)
g += ln('M200 404V476', K, 12) + el(200, 480, 74, 11, K) + ln('M200 88V120', K, 16) + el(200, 88, 21, 9, K)
coat = 'M172 116C150 122 126 128 114 146L74 300L112 312L134 226L122 420H278L266 226L288 312L326 300L286 146C274 128 250 122 228 116L200 150Z'
g += p(coat, B) + clip(f'<path d="{coat}"/>', r(60, 100, 142, 330, U('ver').replace('ver', 'hor')) + r(200, 100, 140, 330, U('chk')) + p('M74 300L114 146L140 150L112 312Z', U('ring')) + p('M326 300L286 146L262 150L288 312Z', U('zigb'))) + p(coat, 'none', stroke=K, stroke_width=6)
g += p('M172 116L200 204L228 116L240 126L206 236V420H194V236L160 126Z', K) + ''.join(c(214, y, 5, B) for y in (262, 304, 346, 388)) + ln('M206 236L194 236', K, 4)
save(24, K, g)

# 28 what is left in the field
g = p('M0 206H400V500H0Z', K) + ''.join(p(f'M200 206L{-420+i*104} 500H{-420+i*104+46}Z', B) for i in range(13)) + c(92, 104, 52, R) + ''.join(ln(f'M{x} 206V{206-h}', K, 5) + el(x, 200-h, 9, 20, U('zigb'), stroke=K, stroke_width=3) for x, h in ((250, 46), (278, 66), (306, 50), (334, 72), (362, 44)))
pot = lambda x, y, s, a, f: at(x, y, p('M-44 4C-46 -28 -14 -34 10 -30C40 -26 50 -6 42 14C32 36 -40 38 -44 4Z', f, stroke=K, stroke_width=5) + ''.join(el(u, v, 4, 2.4, K) for u, v in ((-18, -8), (8, -14), (20, 8), (-10, 14))), s, a)
g += pot(70, 330, .85, -10, B) + pot(330, 316, .75, 20, R) + pot(334, 444, 1.15, -14, B) + pot(56, 452, 1.1, 16, R)
g += p('M122 300C104 372 104 450 132 484H268C296 450 296 372 278 300C250 316 150 316 122 300Z', R, stroke=K, stroke_width=6) + clip('<path d="M122 300C104 372 104 450 132 484H268C296 450 296 372 278 300C250 316 150 316 122 300Z"/>', r(100, 372, 200, 46, U('dot'))) + pot(166, 292, .8, 8, B) + pot(236, 290, .82, -12, B) + pot(200, 262, .85, 4, U('dot'))
g += ln('M200 0C206 50 184 84 196 128', K, 5) + at(196, 158, c(0, 0, 36, K) + f'<circle r="25" fill="none" stroke="{B}" stroke-width="3"/>' + r(-12, -4, 24, 8, B, 4), 1, 12)
save(28, B, g)

# 30 the black ball and the snow
random.seed(11)
g = peak([(-20, 250), (90, 118), (170, 204), (262, 92), (420, 262)], bg=B, ink=K, step=15, w=5) + p('M90 118L52 164L78 156L96 172L118 158L130 162ZM262 92L216 154L246 142L266 162L290 144L314 156Z', B)
g += contour([(-10, 316), (120, 284), (260, 320), (420, 286)], bg=B, ink=K, step=400, w=0)
def egg(x, y, q, f): return c(x, y, q, f) + f'<circle cx="{x}" cy="{y}" r="{q}" fill="none" stroke="{K}" stroke-width="5"/>'
for y, off, q in ((356, 0, 38), (414, 38, 40), (476, 0, 44)): g += ''.join(egg(x*78+off, y, q, U(['dot', 'hor', 'diag'][(x+y) % 3])) for x in range(-1, 7))
g += c(200, 398, 74, K) + ln('M156 372C164 352 178 342 196 340', B, 7) + ''.join(c(random.randrange(4, 396), random.randrange(6, 330), random.choice([3, 4, 5.5, 7]), B) for _ in range(70))
save(30, R, g)

# 32 the corridor
g = p('M0 0H400L250 176H150Z', B) + clip('<path d="M0 0H400L250 176H150Z"/>', ''.join(p(f'M{200-w*(200-y)/200*1.0:.0f} {y}H{200+w*(200-y)/200*1.0:.0f}L{200+w*(200-y-h)/200:.0f} {y+h}H{200-w*(200-y-h)/200:.0f}Z', R) for w, y, h in ((70, 8, 34), (70, 66, 24), (70, 108, 16), (70, 138, 10), (70, 156, 7))))
g += p('M0 500H400L250 306H150Z', R) + clip('<path d="M0 500H400L250 306H150Z"/>', ''.join(ln(f'M-40 {500-i*i*1.9-i*8:.0f}' + ''.join(f'l{44-i*2.6:.1f} {(-1)**j*(20-i*1.5):.1f}' for j in range(16)), K, max(2, 11-i)) for i in range(9)))
g += p('M0 0L150 176V306L0 500Z', B) + clip('<path d="M0 0L150 176V306L0 500Z"/>', r(0, 0, 150, 500, U('dot'))) + p('M400 0L250 176V306L400 500Z', B) + clip('<path d="M400 0L250 176V306L400 500Z"/>', r(250, 0, 150, 500, U('hor')))
g += p('M26 122L74 158V398L26 460Z', K) + p('M100 190L126 208V334L100 368Z', K) + p('M374 122L326 158V398L374 460Z', K) + p('M300 190L274 208V334L300 368Z', K) + r(150, 176, 100, 130, K) + r(176, 204, 48, 102, B) + r(182, 210, 36, 96, K) + p('M190 306C190 262 194 252 200 252S210 262 210 306Z', R) + c(200, 243, 8, R) + ''.join(c(x, y, q, R) for x, y, q in ((66, 288, 4), (334, 288, 4)))
save(32, K, g)

# 34 the dance floor
g = ''.join(p(f'M200 128L{200+620*math.cos(a):.0f} {128+620*math.sin(a):.0f}L{200+620*math.cos(a+.11):.0f} {128+620*math.sin(a+.11):.0f}Z', K) for i in range(28) for a in [i*2*math.pi/28])
g += p('M-60 500L90 330H310L460 500Z', B) + clip('<path d="M-60 500L90 330H310L460 500Z"/>', ''.join(p(f'M{200+(j-5)*22+.0} {330}L{200+(j-5)*52} 500H{200+(j-4)*52}L{200+(j-4)*22} 330Z', K) for j in range(0, 10, 2)) + ''.join(r(0, y, 400, h, R) for y, h in ((346, 12), (374, 18), (414, 26), (466, 34)))) + ln('M90 330H310', K, 5)
g += r(196, 0, 8, 54, K) + c(200, 128, 80, B) + clip(c(200, 128, 80, B), ''.join(r(110+((i+j) % 2)*20+j*40, 48+i*20, 20, 20, U(['dotk', 'hor', 'dotk', 'diag'][(i+j) % 4])) for i in range(8) for j in range(5)) + ''.join(f'<ellipse cx="200" cy="128" rx="{q}" ry="80" fill="none" stroke="{K}" stroke-width="3"/>' for q in (24, 52)) + ''.join(ln(f'M110 {y}H290', K, 3) for y in range(68, 200, 20))) + f'<circle cx="200" cy="128" r="80" fill="none" stroke="{K}" stroke-width="7"/>'
def dancer(x, y, s, col, d):
    return at(x, y, c(d*6, -112, 15, col) + ln(f'M0 -88L{-d*6} -40', col, 26) + ln(f'M{d*4} -86L{d*34} -112L{d*30} -150M{-d*4} -86L{-d*36} -70L{-d*58} -98M{-d*8} -34L{d*22} -4L{d*12} 40M{-d*10} -34L{-d*30} 4L{-d*56} 24', col, 13), s)
g += dancer(108, 404, 1, B, 1) + dancer(300, 412, 1.02, B, -1) + dancer(204, 440, 1.18, K, 1)
save(34, R, g)
