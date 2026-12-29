"""Mockups "En su sitio" de la tienda (photos/mock/s-NN.jpg y m-NN.jpg).
Pequeña: una mano. Mediana: dos manos. Fondo rojo para blanco y negro, gris para color.
Las escenas base (Gemini) están en tools/mock-bases con un rectángulo gris donde va la foto.
El papel se adapta al formato de cada foto: no se recorta nada y el margen blanco es igual en los cuatro lados.
Uso, desde la raíz del repo:  python3 tools/mockups.py [NN ...]
"""
import os, sys, cv2, numpy as np
from PIL import Image
COLOR = {'15'}              # color muy apagado que la detección tomaría por blanco y negro
NUM = Image.open('assets/numeracion.png').convert('RGBA')
# quad = esquinas de la foto en la base; up/low = franjas de filas elásticas (arriba/abajo de las manos)
# share = parte del cambio que asume la franja de arriba; side = columnas de pared lisa que se pueden estirar
B = {
 'small':    dict(quad=[(441,237),(790,237),(787,584),(445,584)], up=(300,520), low=None, share=1, side=(330,900), num=(16,7)),
 'medium-h': dict(quad=[(338,226),(894,226),(891,597),(341,597)], up=(245,335), low=(540,585), share=.65, side=(145,1090), num=(15,5)),
 'medium-v': dict(quad=[(422,135),(810,135),(807,700),(425,700)], up=(150,340), low=(610,685), share=.72, side=(180,1070), num=(15,5)),
}
def is_colour(n, im):
    a = np.asarray(im.resize((64,64))).astype(int)
    return n in COLOR or (a.max(2)-a.min(2)).mean() >= 9
def axis(knots, n):         # knots: [(destino, origen)...] -> origen para cada píxel de destino
    d, s = zip(*knots); return np.interp(np.arange(n), d, s).astype(np.float32)
def sheen(w, h):
    y, x = np.mgrid[0:h,0:w].astype(np.float32); u = x/w + y/h*.55
    s = .13*np.exp(-((u-.34)/.07)**2)+.07*np.exp(-((u-.50)/.025)**2)+.06*np.exp(-((u-1.18)/.10)**2)
    return (s*np.clip(1.15-y/h*.8,0,1))[...,None]
def make(n, size):
    ph = Image.open(f'photos/print/{n}.jpg').convert('RGB'); r = ph.width/ph.height
    kind = 'small' if size=='s' else ('medium-h' if r > 1.12 else 'medium-v')
    b = B[kind]; q = np.float32(b['quad'])
    base = cv2.imread(f"tools/mock-bases/{kind}-{'grey' if is_colour(n,ph) else 'red'}.jpg")
    H0, W0 = base.shape[:2]
    w0 = ((q[1][0]-q[0][0])+(q[2][0]-q[3][0]))/2; d = w0/r-(q[3][1]-q[0][1])
    u0, u1 = b['up']; du = d*b['share']; dl = d-du
    ky = [(0,0),(u0,u0),(u1+du,u1)]
    if b['low']: l0, l1 = b['low']; ky += [(l0+du,l0),(l1+du+dl,l1)]
    H = H0+d; ky += [(H,H0)]
    if kind=='small' and d < 0:          # copia apaisada: se recupera pared por arriba
        ex = -d*.5; ky = [(0,0),(150+ex,150)]+[(a+ex,s) for a,s in ky[1:]]; H += ex
    Hi = int(round(H)); W = int(round(Hi*1.5)); sl, sr = b['side']; e = (W-W0)/2
    kx = [(0,0),(sl+e,sl),(sr+e,sr),(W,W0)] if e > 0 else [(0,-e),(W,W0+e)]
    mx, my = axis(kx, W), axis(ky, Hi)
    im = cv2.remap(base, *np.meshgrid(mx, my), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    fx = lambda x: x+e; dy, sy = zip(*ky)
    Q = np.float32([(fx(x), np.interp(y, sy, dy)) for x, y in q])
    S = 2; im = cv2.resize(im, (1200*S, 800*S), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    Q *= np.float32([1200*S/W, 800*S/Hi])
    N = int(Q[1][0]-Q[0][0]); M = max(1, int(N/r))
    p = np.array(ph.resize((N,M), Image.LANCZOS))[...,::-1].astype(np.float32)
    p = p*.95+6; p += (255-p)*sheen(N,M)
    T = cv2.getPerspectiveTransform(np.float32([(0,0),(N,0),(N,M),(0,M)]), Q)
    w = cv2.warpPerspective(p, T, (1200*S,800*S), borderMode=cv2.BORDER_REPLICATE)
    a = cv2.warpPerspective(np.ones((M,N),np.float32), T, (1200*S,800*S))[...,None]
    out = Image.fromarray(np.clip(im*(1-a)+w*a,0,255).astype(np.uint8)[...,::-1].copy())
    k = 1200*S/W; h, gap = (int(v*k) for v in b['num'])
    num = NUM.resize((int(NUM.width*h/NUM.height), h), Image.LANCZOS)
    out.paste(num, (int(Q[2][0])-num.width, int(Q[2][1])+gap), num)
    out.resize((1200,800), Image.LANCZOS).save(f'photos/mock/{size}-{n}.jpg', quality=88, optimize=True, progressive=True)
if __name__ == '__main__':
    for n in sys.argv[1:] or sorted(f[:-4] for f in os.listdir('photos/print')):
        for size in 'sm': make(n, size)
