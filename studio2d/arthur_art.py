"""Arthur Morgan, hand-illustrated: custom bezier paths, bold outlines, cel shading (light from the upper left).

Local units: origin between the eyes on the eye line, +y down. The head is about 500 units from the hat crown to the chin, and the
figure goes down to the hips at y about 1150. `draw(c, X, Y, s, **pose)` draws it at canvas point X, Y with scale s.
Only code-drawn art, no images.
"""
import math, re, random
import skia
from ink2d import P, stroke, inv_fill

INK = '#1b120d'
C = dict(skin='#e19f71', skin_sh='#c3825a', skin_hi='#f0b88a', skin_dk='#9a5e3c',
         hair='#6a4428', hair_sh='#3e2414', hair_hi='#86593a',
         beard='#4a2a1c', beard_sh='#341b10', beard_hi='#62392a',
         brow='#3b2117', iris='#5f93cf', iris_dk='#2f5c94',
         hat='#2e211c', hat_sh='#1b1310', hat_hi='#45342c', band='#5d3722', band_sh='#3e2416', concho='#d9a462',
         shirt='#718ab3', shirt_sh='#566e98', shirt_hi='#8aa2c8',
         vest='#5f3423', vest_sh='#45241a', vest_hi='#74432e', stitch='#a87a50',
         kerch='#1b1918', kerch_sh='#0c0b0b', kerch_hi='#34312f',
         strap='#6e4428', strap_sh='#4e2e1a', buckle='#d9a462',
         belt='#3e2616', pants='#3a2b22', pants_sh='#241a14')


# ------------------------------------------------------------------ path helpers
_tok = re.compile(r'[MLCQZmlcqz]|-?\d*\.?\d+')


def svg(d):
    """absolute-only mini SVG path: M L C Q Z"""
    p = skia.Path(); t = _tok.findall(d); i = 0; cmd = None
    def nums(n):
        nonlocal i
        v = [float(t[i + k]) for k in range(n)]; i += n; return v
    while i < len(t):
        if t[i] in 'MLCQZ':
            cmd = t[i]; i += 1
            if cmd == 'Z': p.close(); continue
        if cmd == 'M': p.moveTo(*nums(2)); cmd = 'L'
        elif cmd == 'L': p.lineTo(*nums(2))
        elif cmd == 'C': p.cubicTo(*nums(6))
        elif cmd == 'Q': p.quadTo(*nums(4))
    return p


def sym(start, cubics):
    """closed symmetric shape: right half as cubics from `start` (on x=0) to an end on x=0, mirrored back for the left half"""
    p = skia.Path(); p.moveTo(*start); prev = [start]
    for c1, c2, q in cubics: p.cubicTo(*c1, *c2, *q); prev.append(q)
    for k in reversed(range(len(cubics))):
        c1, c2, _ = cubics[k]; q0 = prev[k]
        p.cubicTo(-c2[0], c2[1], -c1[0], c1[1], -q0[0], q0[1])
    p.close(); return p


def mirror(p):
    q = skia.Path(p); q.transform(skia.Matrix.Scale(-1, 1)); return q


def cubic_pts(p0, c1, c2, p1, n):
    out = []
    for k in range(n + 1):
        u = k / n; a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; cc = 3 * (1 - u) * u * u; d = u ** 3
        out.append((a * p0[0] + b * c1[0] + cc * c2[0] + d * p1[0], a * p0[1] + b * c1[1] + cc * c2[1] + d * p1[1]))
    return out


def jag(pts, amp, seed, curl=0., side=1):
    """turn a polyline into a ragged edge of pointed tufts on its outer side (side=+1: left of travel). Tips lean along
    the travel by `curl` (a fraction of the step), so the ends flick."""
    r = random.Random(seed); out = []
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1.; nx, ny = -dy / L * side, dx / L * side
        out.append((x0, y0))
        a = amp * r.uniform(.6, 1.15); m = .5 + curl
        out.append((x0 + dx * m + nx * a, y0 + dy * m + ny * a))
    out.append(pts[-1]); return out


def tufts(p, pts, amp, seed, side=1, curl=.3):
    """append curved, flame-like tufts along a polyline to path p (already at pts[0]): each tooth bulges out on `side`
    and its tip leans forward along the travel by `curl`, so the ends flick"""
    r = random.Random(seed)
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1.; nx, ny = -dy / L * side, dx / L * side
        a = amp * r.uniform(.75, 1.2)
        tip = (x0 + dx * (.55 + curl) + nx * a, y0 + dy * (.55 + curl) + ny * a)
        p.quadTo(x0 + dx * .15 + nx * a * .7, y0 + dy * .15 + ny * a * .7, *tip)          # bulge out to the tip
        p.quadTo(x0 + dx * .7 + nx * a * .15, y0 + dy * .7 + ny * a * .15, x1, y1)        # back in to the next notch
    return p


def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p


def union(*ps):
    u = ps[0]
    for q in ps[1:]: u = skia.Op(u, q, skia.PathOp.kUnion_PathOp)
    return u


def cel(c, path, base, sh, hi=None, d=(16, 12), dh=(-9, -8), lw=6., line=True, extra=None):
    """fill, then a hard-edged shadow crescent on the lower right and a highlight on the upper left, then a bold outline.
    `extra(c)` draws more shading inside the clip."""
    c.drawPath(path, P(base))
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
    inv_fill(c, path, P(sh), -d[0], -d[1])
    if hi: inv_fill(c, path, P(hi, .8), -dh[0], -dh[1])
    if extra: extra(c)
    c.restore()
    if line: c.drawPath(path, stroke(INK, lw))


def line(c, d, w=3., col=INK, a=1.):
    c.drawPath(svg(d) if isinstance(d, str) else d, stroke(col, w, a))


def fill(c, d, col, a=1.):
    c.drawPath(svg(d) if isinstance(d, str) else d, P(col, a))


# ------------------------------------------------------------------ parts
FACE = sym((0, -120), [((70, -122), (112, -108), (118, -64)),
                       ((124, -20), (126, 36), (124, 84)),
                       ((120, 126), (100, 166), (70, 192)),
                       ((44, 208), (20, 214), (0, 214))])


def neck(c):
    p = svg('M -92 120 C -94 180 -98 230 -108 280 L 108 280 C 98 230 94 180 92 120 Z')
    def ex(cc):
        fill(cc, 'M -90 150 C -40 196 40 196 90 150 L 90 250 C 40 236 -40 236 -90 250 Z', C['skin_sh'])      # under the jaw
        fill(cc, 'M 40 140 C 50 200 60 250 70 300 L 100 300 L 100 140 Z', C['skin_dk'], .5)
        line(cc, 'M -46 218 C -40 246 -28 270 -16 292', 3, C['skin_dk'], .7)                                    # neck muscles
        line(cc, 'M 46 218 C 40 246 28 270 16 292', 3, C['skin_dk'], .7)
    cel(c, p, C['skin'], C['skin_sh'], extra=ex)


def torso(c):
    """shirt body behind the vest: trapezius slope into broad shoulders, down to the hips"""
    p = sym((0, 262), [((70, 262), (150, 272), (226, 290)),
                       ((280, 304), (318, 330), (330, 380)),
                       ((300, 420), (262, 440), (250, 470)),
                       ((240, 640), (232, 820), (226, 1000)),
                       ((150, 1012), (70, 1016), (0, 1016))])
    cel(c, p, C['shirt'], C['shirt_sh'], C['shirt_hi'])
    return p


def vest(c):
    rt = svg('M 78 270 C 140 276 200 288 244 302 C 252 340 248 400 240 450 C 234 620 230 800 226 986 '
             'L 150 1040 L 4 1004 L 4 640 C 26 520 52 390 78 270 Z')
    for k, p in enumerate((rt, mirror(rt))):
        s = 1 if k == 0 else -1
        def ex(cc, s=s):
            # folds: a few soft creases pulling toward the buttons, darker under the chest
            for d in ('M 200 560 C 150 600 100 640 40 660', 'M 214 760 C 160 780 110 800 50 800', 'M 210 880 C 150 900 100 920 40 930'):
                q = svg(d)
                if s < 0: q = mirror(q)
                cc.drawPath(q, stroke(C['vest_sh'], 6, .8))
            fill(cc, mirror(svg('M 20 700 L 240 640 L 240 1040 L 20 1040 Z')) if s < 0 else svg('M 20 700 L 240 640 L 240 1040 L 20 1040 Z'), C['vest_sh'], .25)
        cel(c, p, C['vest'], C['vest_sh'], C['vest_hi'], d=(18 * s if s > 0 else 8, 12), extra=ex)
        # stitched edge, pockets with welts
        for d in ('M 72 290 C 50 400 28 520 14 640 L 14 996', 'M 232 470 C 228 640 224 820 220 976'):
            q = svg(d)
            if s < 0: q = mirror(q)
            c.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, 0).toColor(), Style=skia.Paint.kStroke_Style))
            pt = stroke(C['stitch'], 2.4, .7); pt.setPathEffect(skia.DashPathEffect.Make([10, 8], 0)); c.drawPath(q, pt)
        for d in ('M 110 820 L 196 806 L 198 830 L 112 844 Z', 'M 120 560 L 190 548 L 191 566 L 121 578 Z'):
            q = svg(d)
            if s < 0: q = mirror(q)
            cel(c, q, C['vest_sh'], C['vest_sh'], lw=3.5)
    for k in range(5):                      # buttons down the front
        y = 680 + k * 72
        c.drawCircle(0, y, 11, P(C['buckle'])); c.drawCircle(-3, y - 3, 4, P('#f0dca0')); c.drawCircle(0, y, 11, stroke(INK, 3))


def shirt_front(c):
    """the V of shirt between the lapels, with the placket and a fold"""
    p = svg('M -80 270 L 80 270 C 54 390 28 520 6 640 L -6 640 C -28 520 -54 390 -80 270 Z')
    def ex(cc):
        line(cc, 'M 0 300 L 0 640', 3, C['shirt_sh'])
        for y in (420, 520): cc.drawCircle(8, y, 6, P('#e8e4d8')); cc.drawCircle(8, y, 6, stroke(INK, 2))
    cel(c, p, C['shirt'], C['shirt_sh'], C['shirt_hi'], extra=ex, lw=0, line=False)


def collar(c):
    for s in (1, -1):
        p = svg('M 30 256 L 112 246 C 118 276 104 306 74 330 L 40 290 Z')
        if s < 0: p = mirror(p)
        cel(c, p, C['shirt'], C['shirt_sh'], C['shirt_hi'], lw=4.5)


def kerchief(c):
    band = svg('M -92 250 C -40 276 40 276 92 250 L 96 284 C 40 312 -40 312 -96 284 Z')
    cel(c, band, C['kerch'], C['kerch_sh'], C['kerch_hi'], lw=5)
    tails = svg('M -18 300 C -40 350 -60 400 -54 452 L -20 430 L 4 470 C 14 420 26 360 20 300 Z')
    cel(c, tails, C['kerch'], C['kerch_sh'], C['kerch_hi'], lw=5,
        extra=lambda cc: (line(cc, 'M -6 320 C -16 370 -30 410 -36 440', 3, C['kerch_hi'], .8), line(cc, 'M 8 330 C 8 380 4 420 2 456', 3, C['kerch_sh'])))
    knot = svg('M -34 290 C -36 262 36 262 34 290 C 36 320 -36 324 -34 290 Z')
    cel(c, knot, C['kerch'], C['kerch_sh'], C['kerch_hi'], lw=5, extra=lambda cc: line(cc, 'M -20 280 C -6 272 8 272 22 280', 3, C['kerch_hi'], .8))


def strap(c):
    """satchel strap from his left shoulder (screen right) down across to the right hip, with a buckle"""
    p = svg('M 150 284 L 206 300 L -170 1000 L -226 986 Z')
    def ex(cc):
        pt = stroke(C['stitch'], 2.4, .75); pt.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        cc.drawPath(svg('M 160 298 L -212 990'), pt); cc.drawPath(svg('M 196 308 L -178 998'), pt)
    cel(c, p, C['strap'], C['strap_sh'], d=(10, 8), extra=ex, lw=5)
    b = svg('M 2 620 L 54 640 L 30 700 L -22 680 Z')
    cel(c, b, C['buckle'], '#8a6a30', '#f2dc9c', d=(6, 6), lw=4)
    c.drawPath(svg('M 10 640 L 44 653 L 26 690 L -8 676 Z'), P(C['strap_sh']))


def belt(c):
    p = svg('M -228 990 C -100 1010 100 1010 228 990 L 232 1050 C 100 1072 -100 1072 -232 1050 Z')
    cel(c, p, C['belt'], '#22140a', '#5e3c22', lw=5)
    b = svg('M -40 1004 L 40 1004 L 40 1062 L -40 1062 Z')
    cel(c, b, C['buckle'], '#8a6a30', '#f2dc9c', d=(6, 6), lw=4.5)
    c.drawPath(svg('M -24 1018 L 24 1018 L 24 1048 L -24 1048 Z'), P(C['belt']))
    hips = svg('M -232 1050 C -100 1072 100 1072 232 1050 L 240 1160 L -240 1160 Z')
    cel(c, hips, C['pants'], C['pants_sh'], lw=5, extra=lambda cc: line(cc, 'M 0 1070 L 0 1160', 3, C['pants_sh']))


def arm(c, s, fist=1.):
    """a hanging arm: rounded deltoid, sleeve with folds, rolled cuff below the elbow, forearm, a loose fist"""
    def M(p): return p if s > 0 else mirror(p)
    sleeve = M(svg('M 230 298 C 300 290 356 324 370 396 C 384 470 384 560 376 640 C 372 690 378 720 384 744 L 284 760 C 280 720 270 690 262 640 C 254 560 246 480 244 440 C 240 390 232 340 230 298 Z'))
    def ex(cc):
        for d in ('M 300 520 C 320 540 340 548 366 548', 'M 290 640 C 314 652 340 656 372 652', 'M 270 440 C 290 470 300 500 300 520', 'M 320 700 C 334 716 352 722 376 720'):
            cc.drawPath(M(svg(d)), stroke(C['shirt_sh'], 5, .9))
        cc.drawPath(M(svg('M 330 330 C 346 370 352 420 354 470')), stroke(C['shirt_hi'], 6, .8))
    cel(c, sleeve, C['shirt'], C['shirt_sh'], C['shirt_hi'], d=(18 * s, 12), extra=ex)
    fore = M(svg('M 286 780 C 286 850 298 930 306 990 L 378 990 C 392 930 400 850 392 776 Z'))
    cel(c, fore, C['skin'], C['skin_sh'], C['skin_hi'], d=(14 * s, 8),
        extra=lambda cc: cc.drawPath(M(svg('M 330 820 C 336 880 340 930 344 980')), stroke(C['skin_dk'], 3, .5)))
    cuff = M(svg('M 280 744 C 310 734 350 730 386 736 L 392 790 C 356 800 316 802 284 796 Z'))
    cel(c, cuff, C['shirt'], C['shirt_sh'], C['shirt_hi'], d=(10 * s, 8), lw=5,
        extra=lambda cc: [cc.drawPath(M(svg(d)), stroke(C['shirt_sh'], 4)) for d in ('M 282 768 C 316 760 352 758 390 762', 'M 300 748 L 306 790', 'M 352 742 L 350 796')])
    hand = M(svg('M 300 978 C 290 1000 286 1030 292 1060 C 296 1086 306 1104 324 1110 C 340 1116 356 1112 368 1104 '
                 'C 384 1094 394 1074 394 1048 C 396 1020 392 996 382 978 Z'))
    def hx(cc):
        for k in range(4):   # curled fingers: knuckle bumps and the gaps between them
            y0 = 1040 + k * 16
            cc.drawPath(M(svg(f'M 300 {y0} C 320 {y0 - 4} 340 {y0 - 2} 360 {y0 + 4}')), stroke(C['skin_dk'], 3, .8))
        cc.drawPath(M(svg('M 362 1000 C 350 1020 342 1040 344 1062 C 356 1070 372 1066 380 1056')), stroke(INK, 3.4))   # thumb over the fingers
        cc.drawPath(M(svg('M 360 1004 C 372 1020 380 1036 378 1050')), stroke(C['skin_hi'], 4, .7))
    cel(c, hand, C['skin'], C['skin_sh'], C['skin_hi'], d=(12 * s, 10), extra=hx, lw=5.5)


def ears(c):
    for k in (1, -1):
        p = svg('M -116 10 C -132 0 -148 12 -146 34 C -144 54 -134 70 -118 68 Z')
        if k > 0: p = mirror(p)
        def ex(cc, k=k):
            q = svg('M -124 22 C -138 16 -144 34 -138 48 C -134 56 -128 58 -122 54')
            if k > 0: q = mirror(q)
            cc.drawPath(q, stroke(C['skin_dk'], 3.2))
        cel(c, p, C['skin_sh'], C['skin_dk'], d=(6 * k, 4), lw=5, extra=ex)


def face(c, lid=.5, look=(0., 0.), brow=1., mouth=0.):
    def ex(cc):
        fill(cc, 'M 96 -80 L 140 -80 L 140 120 L 100 60 C 92 30 90 0 96 -30 Z', C['skin_sh'])                  # right cheek in shade
        fill(cc, 'M -140 -80 L 140 -80 L 140 -70 C 60 -62 -60 -62 -140 -70 Z', C['skin_sh'], .7)               # thin shade under the brim
        fill(cc, 'M 6 -16 C 12 14 20 40 28 62 L 14 60 C 10 36 8 10 6 -16 Z', C['skin_sh'])                     # shade down the right of the nose
        line(cc, 'M -92 28 C -76 36 -56 38 -34 34', 2.6, C['skin_dk'], .7)                                         # under-eye lines
        line(cc, 'M 92 28 C 76 36 56 38 34 34', 2.6, C['skin_dk'], .7)
        line(cc, 'M -104 44 C -96 58 -86 66 -74 70', 2.6, C['skin_dk'], .55)                                       # cheekbone creases
        line(cc, 'M 104 44 C 96 58 86 66 74 70', 2.6, C['skin_dk'], .55)
        line(cc, 'M -10 -30 C -9 -22 -8 -14 -6 -6', 3, C['skin_dk'], .8)                                          # frown lines
        line(cc, 'M 10 -30 C 9 -22 8 -14 6 -6', 3, C['skin_dk'], .8)
        line(cc, 'M -22 -44 C -16 -40 -12 -36 -10 -30', 2.4, C['skin_dk'], .5)
        line(cc, 'M 22 -44 C 16 -40 12 -36 10 -30', 2.4, C['skin_dk'], .5)
    cel(c, FACE, C['skin'], C['skin_sh'], None, d=(8, 4), extra=ex)
    # nose: rounded tip and nostril wings drawn in one line, a light ridge
    fill(c, 'M -4 -10 C -6 20 -8 44 -10 58 C -4 44 -2 20 -4 -10 Z', C['skin_hi'], .9)
    line(c, 'M -22 58 C -36 62 -38 80 -26 86 C -20 90 -12 88 -8 84 C -2 90 4 90 10 86 C 16 90 26 90 30 84 C 40 76 36 62 22 58', 4)
    fill(c, 'M -20 78 C -16 74 -10 76 -10 82 C -14 84 -18 82 -20 78 Z', C['skin_dk'])
    fill(c, 'M 20 78 C 16 74 10 76 10 82 C 14 84 18 82 20 78 Z', C['skin_dk'])
    # eyes: almond, blue, heavy upper lid
    for k in (-1, 1):
        ex_ = 57 * k; op = 5 + 9 * lid
        eye = svg(f'M {ex_ - 28 * k} 4 C {ex_ - 12 * k} {-op} {ex_ + 12 * k} {-op} {ex_ + 28 * k} 0 C {ex_ + 12 * k} 9 {ex_ - 12 * k} 10 {ex_ - 28 * k} 4 Z')
        c.drawPath(eye, P('#f3ece4'))
        c.save(); c.clipPath(eye, skia.ClipOp.kIntersect, True)
        ix, iy = ex_ + look[0] * 9, look[1] * 4
        c.drawCircle(ix, iy, 10.5, P(C['iris'])); c.drawCircle(ix, iy, 10.5, stroke(C['iris_dk'], 2.4))
        c.drawCircle(ix, iy, 4.6, P('#140c08')); c.drawCircle(ix - 3.5, iy - 3.5, 2.6, P('#ffffff', .95))
        c.restore()
        line(c, f'M {ex_ - 30 * k} 5 C {ex_ - 12 * k} {-op - 1} {ex_ + 12 * k} {-op - 1} {ex_ + 30 * k} 0', 5)
        line(c, f'M {ex_ - 16 * k} 10 C {ex_ - 2 * k} 12 {ex_ + 12 * k} 11 {ex_ + 22 * k} 6', 2.2, C['skin_dk'], .8)
        # brow: thick, straight, angled down to the nose
        b = svg(f'M {108 * k} -30 C {80 * k} -36 {50 * k} -30 {22 * k} {-14 + 2 * brow} L {24 * k} {-4 + 2 * brow} '
                f'C {50 * k} -18 {80 * k} -22 {110 * k} -18 Z')
        c.drawPath(b, P(C['brow'])); c.drawPath(b, stroke(INK, 2.4))
    return mouth


def beard(c, mouth=0.):
    """short full beard, one flat shape: angular jagged edge on the cheeks and round the jaw, thick moustache,
    and two skin notches under the lip either side of the chin strip (as in the user's reference)"""
    cheek = [(-80, 98), (-96, 70), (-91, 65), (-108, 38), (-104, 34), (-116, 14)]
    outer = jag([(-124, 14), (-125, 60), (-122, 108), (-110, 148), (-88, 180), (-58, 204), (-28, 220), (0, 228)], 14, 7, curl=.1, side=1)
    left = [(0, 84), (-16, 82), (-40, 84), (-62, 90)] + cheek + [(-122, 6)] + outer
    right = [(-x, y) for x, y in reversed(left)][1:-1]
    U = poly(left + right)
    def ex(cc):
        fill(cc, 'M 30 70 L 200 70 L 200 260 L 0 260 C 20 200 30 140 30 70 Z', C['beard_sh'])                     # far side in shade
        fill(cc, 'M -60 96 C -46 88 -28 86 -12 88 L -14 96 C -30 96 -46 98 -60 104 Z', C['beard_hi'])              # moustache light
    cel(c, U, C['beard'], C['beard_sh'], None, d=(6, 6), extra=ex, lw=5.5)
    # mouth line, lower lip, and the skin notches under it
    fill(c, f'M -38 116 C -16 {122 + mouth * 14} 16 {122 + mouth * 14} 38 116 C 26 {130 + mouth * 16} -26 {130 + mouth * 16} -38 116 Z', '#c98660')
    if mouth > .02: fill(c, f'M -32 115 C -12 {116 + mouth * 16} 12 {116 + mouth * 16} 32 115 Z', '#2a1210')
    line(c, 'M -46 114 C -20 110 20 110 46 114', 4)
    for k in (1, -1):
        n = [(-44, 118), (-14, 122), (-14, 140), (-22, 146), (-26, 166), (-34, 148), (-42, 160), (-48, 132)]
        q = poly([(x * -k if k > 0 else x, y) for x, y in n])
        c.drawPath(q, P(C['skin'])); c.drawPath(q, stroke(C['beard_sh'], 2.2))


def hair_back(c):
    pass


def hair_side(c, k):
    """layered pointed locks fanning out from under the brim, the tips flicking outward, down to the jaw (k=-1 screen left)"""
    p = svg('M -100 -84 L -150 -92 Q -196 -88 -208 -44 Q -186 -50 -160 -36 Q -204 -20 -210 26 Q -186 16 -162 22 '
            'Q -202 44 -202 88 Q -182 70 -158 74 Q -190 100 -188 140 Q -170 120 -150 122 Q -170 150 -164 182 '
            'Q -150 164 -138 156 Q -136 176 -130 194 Q -124 170 -120 144 L -118 60 L -116 -20 L -112 -60 Z')
    if k > 0: p = mirror(p)
    def ex(cc):
        for d in ('M -128 -80 Q -146 -56 -160 -36', 'M -130 -50 Q -152 -4 -162 22', 'M -128 -10 Q -150 40 -158 74',
                  'M -126 30 Q -144 84 -150 122', 'M -124 76 Q -134 126 -138 156'):
            q = svg(d); cc.drawPath(mirror(q) if k > 0 else q, stroke(C['hair_sh'], 4))
        for d in ('M -150 -84 Q -180 -78 -196 -50', 'M -156 -26 Q -186 -10 -196 20', 'M -154 30 Q -182 50 -188 82'):
            q = svg(d); cc.drawPath(mirror(q) if k > 0 else q, stroke(C['hair_hi'], 4, .8))
        fill(cc, mirror(svg('M -140 80 L -100 80 L -100 200 L -150 200 Z')) if k > 0 else 'M -140 80 L -100 80 L -100 200 L -150 200 Z', C['hair_sh'], .6)
    cel(c, p, C['hair'], C['hair_sh'], None, d=(8 * k, 6), extra=ex, lw=5)


def hat(c):
    brim = svg('M -330 -160 Q -250 -148 -160 -150 L 160 -150 Q 250 -148 316 -158 Q 300 -112 220 -98 Q 120 -86 0 -86 '
               'Q -120 -86 -220 -98 Q -300 -112 -330 -160 Z')
    cel(c, brim, C['hat'], C['hat_sh'], None, d=(0, 8))
    crown = svg('M -158 -108 L -146 -214 Q -140 -254 -120 -260 Q -66 -266 -12 -256 Q 0 -268 12 -256 Q 66 -266 116 -262 '
                'Q 138 -256 144 -214 L 156 -108 Z')
    def ex(cc):
        fill(cc, 'M 60 -280 L 200 -280 L 200 -100 L 70 -100 C 74 -160 72 -220 60 -260 Z', C['hat_sh'])
        line(cc, 'M 0 -258 C 4 -220 2 -180 0 -150', 4, C['hat_sh'])
        fill(cc, 'M -132 -246 C -140 -210 -144 -160 -148 -120 L -134 -120 C -132 -160 -128 -210 -120 -248 Z', C['hat_hi'])
    cel(c, crown, C['hat'], C['hat_sh'], None, extra=ex)
    band = svg('M -157 -150 Q 0 -146 157 -150 L 156 -112 Q 0 -108 -156 -112 Z')
    cel(c, band, C['band'], C['band_sh'], None, d=(6, 5), lw=4.5)
    c.drawCircle(-94, -131, 14, P(C['concho'])); c.drawCircle(-94, -131, 14, stroke(INK, 3.5)); c.drawCircle(-97, -134, 4, P('#f2dca8'))
    under = svg('M -330 -160 Q -300 -112 -220 -98 Q -120 -86 0 -86 Q 120 -86 220 -98 Q 300 -112 316 -158 '
                'Q 304 -100 220 -84 Q 120 -70 0 -70 Q -120 -70 -220 -84 Q -306 -100 -330 -160 Z')
    cel(c, under, '#1e1512', '#120c0a', None, d=(0, 3), lw=5)


# ------------------------------------------------------------------ the whole figure
def draw(c, X, Y, s=1., lid=.35, look=(0., 0.), brow=1., mouth=0., body=True, breath=0.):
    c.save(); c.translate(X, Y); c.scale(s, s)
    if body:
        c.save(); c.translate(0, breath * 4)
        torso(c); shirt_front(c); vest(c); strap(c); belt(c)
        arm(c, 1); arm(c, -1)
        c.restore()
    hair_side(c, -1); hair_side(c, 1)
    neck(c)
    if body: collar(c); kerchief(c)
    ears(c)
    face(c, lid, look, brow, mouth)
    beard(c, mouth)
    hat(c)
    c.restore()
