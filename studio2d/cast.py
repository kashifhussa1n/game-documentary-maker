"""Characters. All original drawings: control points only."""
import math
import skia
from ink2d import *

ASH, ASH_D, PAINT = '#e6dfd6', '#b8aeb2', '#a3161c'


class SKN:
    c, d = ASH, ASH_D


TAN, TAN_D = '#d79a70', '#a96c4c'
HAIR, HAIR_L = '#2b1a19', '#5b3a30'
GOLD, GOLD_D, LEATHER, LEATHER_D, STEEL = '#d19a3e', '#8a5a22', '#5d3824', '#3b2217', '#8f8d9c'
CLOAK, CLOAK_D = '#8e1b22', '#5a1018'
FACE_PAINT, FACE_SCAR, FACE_SPECKLE, IRIS, FACE_EXTRA, EYE_H = True, True, True, None, None, 1.   # per-character switches (pilot defaults)
SOCKET = 1.   # eye-socket shading strength (kids use less)
BROW = 'heavy'   # 'thin' = fine arched brows, no forehead creases (goddesses)
BEARD = 'full'   # also 'kratos' (pilot face + goatee), 'short', 'none'; 'full' (Norse-era, the pilot) or 'goatee' (Greek era: chin beard, sharp jaw)


def both(c, L, draw, outer=9., lw=4.2):
    """fat silhouette first, then the drawing on top of it"""
    x = Ctx(c, L, outer, lw)
    x.mode = 'outer'; draw(x); x.mode = 'full'; draw(x)


def warrior_head(x, t, turn=.25, nod=0., angry=.6, lid=.85, look=(.2, 0.), o=0., wide=1., teeth=1., wind=.3, hot=0., sad=0., frown=0.):
    """centre of skull = (0,0), about 300 px tall"""
    c, L = x.c, x.L
    def fx(a, d=38):                                    # 2.5D head turn: nearer features slide further
        return a * (1 - .10 * abs(turn)) - abs(a) * a * .00045 * turn * (1 if a * turn > 0 else -1) * .6 + turn * d
    def fp(pts, d=38, e=14):
        return [(fx(p[0], d), p[1] + nod * e) + tuple(p[2:]) for p in pts]
    # --- ears
    for s in (-1, 1):
        if s * turn < .55:
            ex = s * 146 * (1 - .06 * abs(turn)) - turn * 18
            shape(x, [(ex - s * 8, -18), (ex + s * 22, -26), (ex + s * 30, 4), (ex + s * 14, 38), (ex - s * 8, 34)], SKN.c, sh=7, lw=4)
            ink(x, [(ex + s * 4, -8), (ex + s * 18, -8), (ex + s * 16, 16)], 4)
    # --- skull
    gt = BEARD == 'goatee'
    sk = [(-146, 6), (-143, -70), (-104, -146), (-30, -176), (46, -174), (112, -138), (146, -66), (148, 8), (134, 84), (96, 138), (0, 158), (-96, 138), (-134, 84)]
    if gt:   # sharp, angular jaw: corners at the jaw angle, a long square chin
        sk = sk[:8] + [(150, 66), (140, 122, 1), (92, 170), (40, 206, 1), (-40, 206, 1), (-92, 170), (-140, 122, 1), (-150, 66)]
    def paint_(cc, p):
        # war paint: jagged band over one eye, with a hard darker edge
        j = lambda k: 5 * math.sin(k * 2.7) + 3 * math.sin(k * 5.1)
        if FACE_EXTRA: FACE_EXTRA(x, fp, L)
        lft = [(48 + j(i) - 10 * math.sin(i * .5), -190 + i * 26) for i in range(13)]
        rgt = [(112 + j(i + 4) - 10 * math.sin(i * .5), -190 + i * 26) for i in range(13)]
        if FACE_PAINT: tone(x, fp(lft + rgt[::-1], 44), L.base(PAINT), 1.); tone(x, fp([(a + 44, b) for a, b in lft] + rgt[::-1], 44), L.shade(PAINT), .55)
        for i in range(5 if FACE_PAINT else 0):                              # dry-brush nicks
            yy = -150 + i * 47
            tone(x, fp([(60 + (i * 17) % 30, yy), (66 + (i * 17) % 30, yy + 4), (60 + (i * 17) % 30, yy + 30), (57 + (i * 17) % 30, yy + 12)], 44), L.base(SKN.c), .75)
        # face modelling: brow shelf, cheek hollows, temple
        S = L.shade(SKN.c)
        tone(x, fp([(-122, -34), (-60, -44), (-8, -8), (-2, 14), (-34, 18), (-70, 34), (-112, 14)], 40), S, .62 * SOCKET)
        tone(x, fp([(122, -34), (60, -44), (8, -8), (2, 14), (34, 18), (70, 34), (112, 14)], 40), S, .5 * SOCKET)
        if not gt and BROW != 'thin':
            tone(x, fp([(-150, 20), (-116, 34), (-96, 70), (-120, 100), (-152, 90)], 24), S, .6)
            tone(x, fp([(150, 20), (118, 34), (100, 70), (122, 100), (152, 90)], 24), S, .6)
        if gt:   # jaw and cheekbone planes
            tone(x, fp([(-150, 40), (-118, 52), (-100, 104), (-70, 160), (-92, 170), (-140, 122)], 30), S, .5)   # jaw plane under the cheekbone
            tone(x, fp([(150, 40), (118, 52), (100, 104), (70, 160), (92, 170), (140, 122)], 30), S, .35)
            ink(x, fp([(-112, 40), (-96, 66), (-90, 96)], 30), 3.4, a=.45); ink(x, fp([(112, 40), (96, 66), (90, 96)], 30), 3.4, a=.45)   # cheekbones
        cc.drawRect(skia.Rect(-220, -200, 220, 180), linear(0, -180, 0, 120, [('#fff4de', .22), ('#000000', 0.)]))
        for i in range(26 if FACE_SPECKLE else 0):      # ash speckle
            a, b = (_hh(i) - .5) * 250, -165 + _hh(i + 60) * 200
            cc.drawCircle(fx(a, 30), b, 1.2 + 1.6 * _hh(i + 9), P(L.shade(SKN.d), .5))
    shape(x, sk, SKN.c, inner=paint_, sh=20, rim=9, lw=5)
    # --- wrinkles and scar
    fr = angry
    for i, (yy, ww) in enumerate(((-112, 62), (-92, 78)) if BROW != 'thin' else ()):
        ink(x, fp([(-ww, yy + 5 * fr), (-20, yy + 12 * fr), (0, yy + 16 * fr), (20, yy + 12 * fr), (ww, yy + 5 * fr)], 40), 4.2, a=.35 + .4 * fr)
    if x.mode == 'full' and FACE_SCAR:
        sc = fp([(-82, -110), (-74, -60), (-62, 0), (-58, 44)], 42)
        ink(x, sc, 12, c=L.shade('#c98f8c'), a=.9); ink(x, [(a + 2, b) for a, b in sc], 3.4, c=L.shade('#7a3438'))
        for k in (-88, -52, 18):
            ink(x, fp([(-90 + (k + 88) * .16, k + 4), (-66 + (k + 88) * .16, k - 4)], 42), 3, c=L.shade('#7a3438'))
    # --- beard (behind mouth)
    jaw = o * 26
    bf = sway(0, 60, 9, t, 1.25, .012, 1.4, 170, seed=2, wind=wind * .7)
    def bz(xx, yy): return bf(*( (fx(xx, 30), yy + nod * 10 + jaw * clamp((yy - 60) / 60))))
    bp = [(-147, 8, 1), (-140, 44), (-154, 78, 1), (-132, 96), (-138, 142, 1), (-108, 146), (-108, 190, 1), (-76, 178), (-66, 232, 1), (-40, 204), (-18, 262, 1), (2, 214), (30, 256, 1), (44, 204), (76, 230, 1), (80, 176), (112, 186, 1), (110, 144), (140, 138, 1), (134, 94), (154, 74, 1), (142, 42), (147, 8, 1),
          (126, 30), (104, 58), (66, 50), (30, 42), (0, 48), (-30, 42), (-66, 50), (-104, 58), (-126, 30)]
    def beard_in(cc, p):
        for i in range(15):
            a = -126 + i * 18; ln = 130 - abs(a) * .55
            q = [(a, 62 + 8 * math.sin(i * 2)), (a * .97 + 5 * math.sin(i), 62 + ln * .5), (a * .9, 66 + ln)]
            ink(x, q, 8 if i % 2 else 5, f=bz, c=L.base(HAIR_L) if i % 2 else L.ink, a=.75 if i % 2 else .8)
    if BEARD == 'kratos':   # Kratos's goatee: drooping moustache joined to a pointed chin beard, framing the mouth
        gp = [(-10, 108), (0, 106), (10, 108), (16, 132), (30, 154), (30, 174), (16, 192), (0, 210, 1), (-16, 192), (-30, 174), (-30, 154), (-16, 132)]   # young Kratos: chin beard only, no moustache
        def g_in(cc, p):
            for i in range(5):
                a = -20 + i * 10
                ink(x, [(a * .3, 116), (a, 180), (a * .3, 222)], 4.4 if i % 2 else 3.2, f=bz, c=L.base(HAIR_L) if i % 2 else L.ink, a=.75)
            tone(x, [(6, 130), (30, 166), (22, 208), (2, 228)], L.shade(HAIR), .6, f=bz)
        shape(x, gp, HAIR, f=bz, sh=12, rim=6, lw=4.4, inner=g_in)
    elif BEARD == 'short':   # close-cropped full beard
        bs_ = [(p[0], 60 + (p[1] - 60) * .42 if p[1] > 60 else p[1]) + tuple(p[2:]) for p in bp]
        shape(x, bs_, HAIR, f=bz, sh=12, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(-120 + i * 24, 70), (-118 + i * 24, 110)], 4, f=bz, c=L.base(HAIR_L), a=.6) for i in range(11)])
    elif BEARD == 'none':
        pass
    elif gt:
        gp = [(-40, 126), (-20, 118), (0, 124), (20, 118), (40, 126), (48, 168, 1), (36, 214), (12, 262), (0, 288, 1), (-12, 262), (-36, 214), (-48, 168, 1)]
        def g_in(cc, p):
            for i in range(7):
                a = -36 + i * 12
                ink(x, [(a, 134), (a * .9, 190), (a * .45, 250)], 6 if i % 2 else 4, f=bz, c=L.base(HAIR_L) if i % 2 else L.ink, a=.75)
        shape(x, gp, HAIR, f=bz, sh=12, rim=6, lw=4.4, inner=g_in)
    else:
        shape(x, bp, HAIR, f=bz, sh=16, rim=7, lw=4.6, inner=beard_in)
    # --- mouth
    mw = 62 * wide
    if x.mode == 'full':
        if o > .04:
            m = [(-mw, 92 - 6 * o + 34 * frown, 1), (-mw * .5, 80 - 10 * o + 2 * frown), (0, 84 - 8 * o - 6 * frown), (mw * .5, 80 - 10 * o + 2 * frown), (mw, 92 - 6 * o + 34 * frown, 1), (mw * .78, 96 + 40 * o + 8 * frown), (0, 102 + 52 * o - 22 * frown), (-mw * .78, 96 + 40 * o + 8 * frown)]
            mp = fp(m, 46)
            def mi(cc, p):
                tone(x, fp([(-mw * .55, 118 + 40 * o), (0, 96 + 34 * o), (mw * .55, 118 + 40 * o), (0, 160 + 40 * o)], 46), L.base('#b3424a'))
                if teeth:
                    up = fp([(-mw, 70), (mw, 70), (mw * .86, 92 + 6 * o), (0, 96 + 5 * o), (-mw * .86, 92 + 6 * o)], 46)
                    tone(x, up, L.base('#f3e9d4'))
                    for k in (-.5, -.25, 0, .25, .5):
                        ink(x, fp([(mw * k, 78), (mw * k, 98 + 5 * o)], 46), 3, t0=.8, t1=.8, c=L.shade('#8a6a5a'))
                    if o > .5:
                        tone(x, fp([(-mw * .6, 96 + 47 * o), (0, 92 + 47 * o), (mw * .6, 96 + 47 * o), (mw * .5, 130 + 47 * o), (-mw * .5, 130 + 47 * o)], 46), L.base('#e2d4bc'))
            shape(x, mp, '#3a0c14', inner=mi, sh=0, lw=4.6, outer=False)
        else:
            if gt:   # hard frown: corners pulled down, a shadow under the lower lip
                ink(x, fp([(-mw * .7, 102 + 8 * angry), (-mw * .35, 92), (0, 92), (mw * .35, 92), (mw * .7, 102 + 8 * angry)], 46), 7)
                ink(x, fp([(-mw * .3, 112), (0, 108), (mw * .3, 112)], 46), 4, a=.3)
            else:
                ink(x, fp([(-mw * .8, 98 + 8 * angry), (-mw * .3, 90), (0, 92), (mw * .3, 90), (mw * .8, 98 + 8 * angry)], 46), 7)
    # --- moustache
    mf = sway(0, 50, 4, t, 1.5, .02, 1.3, 110, seed=5, wind=wind)
    for s in ((-1, 1) if BEARD in ('full', 'short') else ()):
        ms = [(0, 44), (s * 28, 34), (s * 70, 46), (s * 104, 78), (s * 122, 122, 1), (s * 96, 106), (s * 88, 128, 1), (s * 70, 100), (s * 40, 84), (s * 12, 80), (0, 74)]
        if BEARD != 'full': ms = [(0, 44), (s * 26, 36), (s * 56, 44), (s * 74, 64), (s * 80, 96, 1), (s * 64, 86), (s * 44, 78), (s * 14, 76), (0, 72)]
        def mzi(cc, p, s=s):
            for k in range(4):
                ink(x, [(s * (16 + k * 16), 46 + k * 4), (s * (44 + k * 15), 60 + k * 8), (s * (70 + k * 12), 92 + k * 8)], 5, f=lambda a, b: mf(fx(a, 50), b - o * 6 + nod * 14), c=L.base(HAIR_L), a=.8)
        shape(x, ms, HAIR, f=lambda a, b: mf(fx(a, 50), b - o * 6 + nod * 14), sh=8, rim=4, lw=4, inner=mzi)
    if x.mode == 'outer':
        return
    # --- nose: just a wedge of shadow and a pen line
    tone(x, fp([(2 - 14 * turn, -14), (20, 10), (24, 34), (2, 42), (-22, 36), (-8, 22)], 58), L.shade(SKN.c), .75)
    ink(x, fp([(-4 - 16 * turn, -20), (4 + 16 * turn, 12), (22 + 10 * turn, 32), (6, 42), (-16, 38)], 58), 5.4)
    # --- eyes
    for s in (-1, 1):
        ex, ey = s * 64, (3 if gt else 0)
        ek = .86 if gt else 1.          # Greek-era Kratos: small, narrow, deep-set eyes under a heavy brow
        lidh = (27 if gt else 34) * lid * EYE_H
        up, lo = ey - lidh * (.75 if s * turn > 0 else .8) + (2 * angry if gt else 0), ey + lidh * .55
        e = [(ex - s * 42 * ek, ey + 2 + 7 * angry, 1), (ex - s * 14 * ek, up + 10 * angry), (ex + s * 20 * ek, up), (ex + s * 46 * ek, ey - 6 * (1 - sad), 1), (ex + s * 24 * ek, lo), (ex - s * 12 * ek, lo + 2)]
        e = fp(e, 46)
        ix, iy = fx(ex + look[0] * 15 + 1, 47), ey + look[1] * 10 + nod * 14
        def ei(cc, p, ix=ix, iy=iy):
            r_ = .8 if gt else 1.
            cc.drawCircle(ix, iy, 22 * r_, P(L.ink)); cc.drawCircle(ix, iy, 18.5 * r_, P(mixc((IRIS or ('#b8661a',))[0], '#ff8a1f', hot)))
            cc.drawCircle(ix, iy + 4 * r_, 14 * r_, P(mixc((IRIS or (0, '#e79a2e'))[1], '#ffd257', hot)))
            cc.drawCircle(ix, iy, 8.5 * r_, P('#140a0c')); cc.drawCircle(ix - 7 * r_, iy - 7 * r_, 5.6 * r_, P('#ffffff')); cc.drawCircle(ix + 6 * r_, iy + 7 * r_, 2.2 * r_, P('#ffffff', .7))
            tone(x, [(fx(ex - 60, 46), up - 22), (fx(ex + 60, 46), up - 22), (fx(ex + 60, 46), up + 7), (fx(ex - 60, 46), up + 7)], L.shade(SKN.c), .7)
        shape(x, e, '#f6ecd9', inner=ei, sh=0, lw=3.4)
        ink(x, [e[0], e[1], e[2], e[3]], 9, t0=.25, t1=.2)
        ink(x, fp([(ex - s * 26, lo + 12), (ex + s * 2, lo + 18), (ex + s * 30, lo + 8)], 44), 4, a=.6)
        if hot > .05:
            glow(c, ix, iy, 62, '#ff7a1a', .55 * hot)
    # --- brows: heavy hairy wedges (BROW 'thin': a fine arched brow for women)
    for s in ((-1, 1) if BROW == 'thin' else ()):
        a, b = angry, sad
        ink(x, fp([(s * 22, -44 + 10 * a - 22 * b), (s * 62, -66 - 4 * a - 6 * b), (s * 108, -54 - 10 * a + 14 * b)], 52), 8, c=L.base(HAIR), t0=.2, t1=.6)
    for s in ((-1, 1) if BROW != 'thin' else ()):
        a, b = (angry + .12, sad) if gt else (angry, sad)     # Greek era: the scowl never fully leaves
        bdy = 5 if gt else 0
        br = [(s * 8, -16 + 16 * a - 34 * b, 1), (s * 24, -34 + 14 * a - 26 * b), (s * 74, -52 - 2 * a - 2 * b), (s * 128, -44 - 16 * a + 22 * b, 1), (s * 112, -62 - 14 * a + 18 * b, 1), (s * 98, -66 - 12 * a + 10 * b), (s * 88, -80 - 8 * a + 4 * b, 1), (s * 66, -70 - 4 * a), (s * 48, -78 + 2 * a - 10 * b, 1), (s * 30, -58 + 8 * a - 24 * b), (s * 6, -46 + 14 * a - 36 * b, 1)]
        if bdy: br = [(p[0], p[1] + bdy) + tuple(p[2:]) for p in br]
        shape(x, fp(br, 52), HAIR, sh=6, rim=3, lw=3.6)
    for s in ((-1, 1) if BROW != 'thin' else ()):
        ink(x, fp([(s * 8, -62), (s * 5, -44 + 6 * angry), (s * 9, -26 + 8 * angry)], 54), 5 * angry + 1, a=.9)
    if gt:
        for s in (-1, 1): ink(x, fp([(s * 22, -10), (s * 30, 8), (s * 26, 24)], 54), 3., a=.3)        # creases beside the nose bridge
        ink(x, fp([(-34, 56), (0, 50), (34, 56)], 50), 3, a=.35)


def _hh(n):
    from ink2d import _h
    return _h(n * 31 + 7)


def fist(x, px, py, ang=0., s=1., skin=None, f=None):
    c = x.c; skin = skin or SKN.c
    c.save(); c.translate(px, py); c.rotate(math.degrees(ang)); c.scale(s, s)
    shape(x, [(-34, -28), (0, -38), (34, -30), (44, 0), (36, 30), (4, 38), (-32, 30), (-40, 0)], skin, sh=9, rim=4, lw=4.2)
    for i in range(3):
        ink(x, [(8, -20 + i * 19), (26, -22 + i * 19), (40, -18 + i * 18)], 4.4)
    ink(x, [(-14, 8), (2, 2), (10, 14), (2, 26)], 4.6)
    c.restore()


def blade(x, px, py, ang, s=1., hot=0., chain_to=None, t=0.):
    """curved war blade; local +x is the cutting direction"""
    c, L = x.c, x.L
    c.save(); c.translate(px, py); c.rotate(math.degrees(ang)); c.scale(s, s)
    shape(x, [(40, -30), (70, -40), (150, -62), (250, -74), (350, -60), (452, 2, 1), (372, -2), (330, 14, 1), (306, 2), (262, 30, 1), (236, 12), (160, 34), (92, 26), (44, 22)], STEEL, sh=0, rim=6, lw=5, rimd=(.2, 1), inner=lambda cc, p: (
        tone(x, [(60, 6), (160, 14), (236, 2), (300, -6), (372, -10), (452, 2), (330, 40), (200, 60), (60, 50)], L.shade(STEEL), .85),
        tone(x, [(70, -36), (160, -56), (250, -66), (340, -54), (400, -26), (340, -44), (250, -56), (150, -48)], mixc(L.base(STEEL), '#fff0d0', .6)),
        tone(x, [(90, -16), (170, -28), (260, -34), (340, -24), (400, -6), (330, -12), (250, -18), (160, -10)], mixc('#6a2a1a', '#ffb347', hot), .95) ))
    if x.mode == 'full' and hot > .03:
        for gx in (120, 220, 320): glow(c, gx, -20, 120, '#ff6a1a', .3 * hot)
    shape(x, [(22, -64, 1), (46, -44), (56, 0), (46, 40), (22, 60, 1), (30, 20), (30, -24)], GOLD, sh=8, rim=4, lw=4.6)
    shape(x, [(-64, -13), (30, -14), (30, 14), (-64, 13)], LEATHER_D, sh=8, lw=4.2)
    for k in range(5):
        ink(x, [(-52 + k * 17, -13), (-44 + k * 17, 13)], 4.4, t0=.6, t1=.6)
    shape(x, [(-62, -16), (-82, -18), (-92, 0), (-82, 18), (-62, 16)], GOLD, sh=6, rim=3, lw=4.2)
    c.restore()


def chain_links(x, pts, r=11):
    q = spl(pts, False, 10); acc = 0.; last = q[0]; k = 0
    for a in q[1:]:
        acc += math.hypot(a[0] - last[0], a[1] - last[1])
        if acc > r * 1.55:
            acc = 0; th = math.atan2(a[1] - last[1], a[0] - last[0]); k += 1
            x.c.save(); x.c.translate(*a); x.c.rotate(math.degrees(th)); x.c.scale(1, .62 if k % 2 else .28)
            if x.mode == 'outer':
                x.c.drawCircle(0, 0, r, stroke(x.L.ink, r * 1.2))
            else:
                x.c.drawCircle(0, 0, r, stroke(x.L.ink, r * .85)); x.c.drawCircle(0, 0, r, stroke(x.L.base(STEEL), r * .42))
            x.c.restore()
        last = a


def warrior(x, t, hl=(-235, 250), hr=(235, 250), head=dict(), hx=0., hy=0., tilt=0., lean=0., wind=.4, al=None, ar=None, bl=None, br=None, hot=0., bs=1., cloak=CLOAK, stripe=True, wraps=LEATHER, achains=True, straps=True, pauldron=True, skirt=None, fur='#7a5638', collar='#6d4a33', belt=True, extra=None, head_fn=None):
    """waist-up hero, chest centre = (0,0). hl/hr = hand targets; bl/br = blade angles (None = empty hand)"""
    c, L = x.c, x.L
    br_ = breathe(40, t, .016, .38)
    ln = lambda a, b: (a + lean * (360 - b) * .25, b)
    F = chain(br_, ln)
    # ---- cloak, behind
    cf = chain(sway(0, -80, 30, t, 1.0, .0052, 1.25, 260, seed=1, wind=wind), ln)
    ck = [(-150, -86), (-40, -104), (90, -104), (170, -80), (250, 20), (330, 130), (430, 190), (520, 300, 1), (446, 300), (470, 372, 1), (388, 340), (380, 430, 1), (300, 390), (262, 470, 1), (190, 420), (90, 470), (-60, 470), (-150, 400), (-196, 220), (-204, 60)]
    def ckin(cc, p):
        for a in (((120, -60), (220, 90), (330, 230), (440, 300)), ((90, -40), (180, 130), (260, 260), (372, 380)), ((60, 0), (120, 200), (190, 330), (262, 440)), ((-120, -20), (-150, 160), (-120, 400))):
            ink(x, a, 12, f=cf)
            tone(x, [(p_[0] + 6, p_[1]) for p_ in a] + [(p_[0] + 44, p_[1] + 12) for p_ in a[::-1]], L.shade(mixc(cloak, '#000000', .36)), .6, f=cf)
            tone(x, [(p_[0] - 34, p_[1]) for p_ in a] + [(p_[0] - 20, p_[1] + 4) for p_ in a[::-1]], L.lit(cloak), .28 * L.flick, f=cf)
    if cloak: shape(x, ck, cloak, f=cf, sh=26, rim=10, lw=5, inner=ckin)
    # ---- far arm
    shl, shr = F(-166, -22), F(166, -22)
    def elbow(S, Hd, s):
        a, b = ik(S, Hd, 150, 150, 1), ik(S, Hd, 150, 150, -1)
        return max((a, b), key=lambda e: e[1]) if Hd[1] < S[1] - 10 else max((a, b), key=lambda e: s * e[0])
    el, er = elbow(shl, hl, -1), elbow(shr, hr, 1)
    def arm(S, E, Hd, s):
        up = limb_pts([S, ((S[0] + E[0]) / 2 + s * 8, (S[1] + E[1]) / 2 - 4), E], [112, 106, 80])
        def mus(cc, p):
            ink(x, [(S[0] + s * 30, S[1] + 30), (lerp(S[0], E[0], .45) + s * 6, lerp(S[1], E[1], .45)), (lerp(S[0], E[0], .75) - s * 6, lerp(S[1], E[1], .75))], 4.4, a=.8)
        shape(x, up, SKN.c, raw=True, sh=15, rim=8, lw=4.6, inner=mus)
        fa = limb_pts([E, ((E[0] + Hd[0]) / 2 + s * 6, (E[1] + Hd[1]) / 2), Hd], [84, 88, 62])
        shape(x, fa, SKN.c, raw=True, sh=13, rim=7, lw=4.6)
        dx, dy = Hd[0] - E[0], Hd[1] - E[1]
        g = lambda u, w: (E[0] + dx * u, E[1] + dy * u)
        wrap = limb_pts([g(.3, 0), g(.62, 0), g(.9, 0)], [96, 92, 74])
        def wi(cc, p):
            for k in range(6):
                u = .34 + k * .1; a = g(u, 0); l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l
                ink(x, [(a[0] + nx * 52, a[1] + ny * 52), (a[0] + dx * .03, a[1] + dy * .03), (a[0] - nx * 52 + dx * .07, a[1] - ny * 52 + dy * .07)], 5, t0=.7, t1=.7)
        if wraps: shape(x, wrap, wraps, raw=True, sh=11, rim=6, lw=4.4, inner=wi)
        l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l
        for k in ((.4, .58, .76) if achains else ()):
            a = g(k, 0)
            chain_links(x, [(a[0] + nx * 50, a[1] + ny * 50), (a[0] + dx * .05, a[1] + dy * .05), (a[0] - nx * 50 + dx * .09, a[1] - ny * 50 + dy * .09)], 9)
        return math.atan2(dy, dx)
    if br is not None: blade(x, hr[0], hr[1], br, bs, hot)
    ang = arm(shr, er, hr, 1)
    fist(x, hr[0], hr[1], ar if ar is not None else ang, 1.06)
    # ---- torso
    tp = [(-150, -66), (-64, -98), (64, -98), (150, -66), (186, 0), (176, 84), (140, 190), (124, 300), (128, 420), (-128, 420), (-124, 300), (-140, 190), (-176, 84), (-186, 0)]
    def tin(cc, p):
        S = L.shade(SKN.c)
        j = lambda k: 6 * math.sin(k * 2.3) + 3 * math.sin(k * 4.7)
        a = [(54 + j(i), -110 + i * 46) for i in range(12)]; b = [(108 + j(i + 3) + (14 if 1 < i < 4 else 0), -110 + i * 46) for i in range(12)]
        if stripe: tone(x, a + b[::-1], L.base(PAINT), f=F); tone(x, [(p_[0] + 36, p_[1]) for p_ in a] + b[::-1], L.shade(PAINT), .6, f=F)
        for s in (-1, 1):
            tone(x, [(s * 8, 40), (s * 60, 70), (s * 130, 52), (s * 172, 10), (s * 160, 76), (s * 100, 96), (s * 40, 92)], S, .75, f=F)
            ink(x, [(s * 4, 28), (s * 24, 62), (s * 84, 76), (s * 136, 54), (s * 160, 16)], 7, f=F)
            for k in range(3):
                yy = 118 + k * 50
                tone(x, [(s * 6, yy + 34), (s * 52, yy + 28), (s * 62, yy + 8), (s * 58, yy + 40), (s * 20, yy + 46)], S, .6, f=F)
                ink(x, [(s * 6, yy + 40), (s * 36, yy + 40), (s * 58, yy + 26), (s * 60, yy + 6)], 4.8, f=F)
            for k in range(3):
                ink(x, [(s * (126 - k * 6), 110 + k * 26), (s * (98 - k * 4), 122 + k * 28), (s * (84 - k * 4), 128 + k * 28)], 5, f=F, a=.85)
        ink(x, [(0, -30), (3, 40), (0, 140), (2, 280)], 5.5, f=F)
        for s in (-1, 1):
            ink(x, [(s * 14, -72), (s * 60, -66), (s * 116, -70)], 5, f=F)
        cc.drawRect(skia.Rect(-260, -110, 260, 430), linear(0, 60, 0, 430, [('#000000', 0.), (L.shadec, .55)]))
        tone(x, [(-120, -100), (120, -100), (112, -60), (60, -20), (0, -6), (-60, -20), (-112, -60)], L.shade(SKN.c), .9, f=F)   # head's cast shadow
        if extra: extra(x, 'skin', F)
    shape(x, tp, SKN.c, f=F, sh=22, rim=10, lw=5, inner=tin)
    # ---- straps, belt, fur, skirt
    sp = [(-158, -72), (-112, -92), (20, 120), (126, 268), (132, 330), (92, 308), (-20, 152)]
    def spi(cc, p):
        ink(x, [(-138, -78), (0, 140), (122, 306)], 3.4, f=F, c=L.base('#9a6a44'), t0=.6, t1=.6)
        ink(x, [(-118, -86), (18, 128), (128, 284)], 3.4, f=F, c=L.base('#9a6a44'), t0=.6, t1=.6)
    if straps: shape(x, sp, LEATHER, f=F, sh=9, rim=5, lw=4.6, inner=spi)
    md = F(6, 136)
    if straps: c.save(); c.translate(*md); c.rotate(52)
    if straps:
        shape(x, [(34 * math.cos(a), 34 * math.sin(a)) for a in [math.tau * k / 10 for k in range(10)]], GOLD, sh=9, rim=4, lw=4.6)
        if x.mode == 'full':
            c.drawCircle(0, 0, 20, stroke(L.ink, 3)); c.drawCircle(0, 0, 8, P(L.base(PAINT))); c.drawCircle(0, 0, 8, stroke(L.ink, 3))
        c.restore()
    sf = chain(sway(0, 340, 12, t, 1.3, .01, 1.3, 120, seed=4, wind=wind * .6), ln)
    for k, (a, cc_) in enumerate(zip((-130, -80, -28, 30, 84), skirt or (LEATHER, '#7d2418', LEATHER_D, '#7d2418', LEATHER))):
        shape(x, [(a, 318), (a + 58, 318), (a + 62, 470), (a + 30, 520, 1), (a - 4, 470)], cc_, f=sf, sh=12, rim=5, lw=4.6, inner=lambda cc, p, a=a: ink(x, [(a + 30, 370), (a + 31, 430), (a + 30, 500)], 4, f=sf, a=.7))
    fur_c = fur; fur = [(-142, 300)]
    for k in range(13):
        fur += [(-136 + k * 22, 342 + (k % 3) * 8, 1), (-126 + k * 22, 322)]
    fur += [(142, 300), (90, 288), (0, 294), (-90, 288)]
    if fur_c: shape(x, fur, fur_c, f=sf, sh=10, rim=5, lw=4.4, inner=lambda cc, p: [ink(x, [(-130 + k * 21, 298), (-126 + k * 21, 326)], 5, f=sf) for k in range(13)])
    if belt: shape(x, [(-138, 268), (0, 262), (138, 268), (140, 306), (0, 302), (-140, 306)], GOLD_D, f=F, sh=9, rim=5, lw=4.6)
    bx, by = F(0, 286)
    if extra: extra(x, 'chest', F)
    if belt: shape(x, [(bx - 40, by - 30), (bx, by - 40), (bx + 40, by - 30), (bx + 34, by + 18), (bx, by + 42), (bx - 34, by + 18)], GOLD, sh=9, rim=5, lw=4.6, inner=lambda cc, p: (ink(x, [(bx - 24, by - 16), (bx - 12, by - 6), (bx - 3, by - 3)], 8), ink(x, [(bx + 24, by - 16), (bx + 12, by - 6), (bx + 3, by - 3)], 8), ink(x, [(bx - 12, by + 20), (bx, by + 12), (bx + 12, by + 20)], 5), ink(x, [(bx, by - 34), (bx, by + 4)], 5)))
    # ---- near arm + armour
    if bl is not None: blade(x, hl[0], hl[1], bl, bs, hot)
    ang = arm(shl, el, hl, -1)
    fist(x, hl[0], hl[1], al if al is not None else ang, 1.12)
    pa = math.radians(clamp(((math.degrees(math.atan2(el[1] - shl[1], el[0] - shl[0])) - 90 + 180) % 360 - 180) * .8, -20, 62) + 90)
    for k, (w, yy) in enumerate(((78, 66), (92, 30), (104, -8)) if pauldron else ()):
        sx, sy = shl[0] + math.cos(pa) * yy * .9, shl[1] + math.sin(pa) * yy * .9
        c.save(); c.translate(sx, sy); c.rotate(clamp(((math.degrees(math.atan2(el[1] - shl[1], el[0] - shl[0])) - 90 + 180) % 360 - 180) * .8, -20, 62))
        shape(x, [(-w, 18), (-w * .92, -34), (-w * .4, -62), (w * .3, -62), (w * .86, -38), (w * .9, 8), (w * .4, 26), (-w * .4, 30)], GOLD, sh=13, rim=7, lw=5, inner=lambda cc, p, w=w: (ink(x, [(-w * .9, 6), (-w * .3, 16), (w * .4, 12), (w * .85, -4)], 4.6), [cc.drawCircle(-w * .6 + q * w * .42, 2 + 4 * math.sin(q), 5, P(L.shade(GOLD_D))) for q in range(4)]))
        c.restore()
    sx, sy = shl
    for a, ln_ in (((-128, 62), (-96, 74), (-64, 56)) if pauldron else ()):
        r = math.radians(a); ca, sa = math.cos(r), math.sin(r)
        ox, oy = sx + ca * 58 - 6, sy + sa * 58 + 2
        shape(x, [(ox - sa * 17, oy + ca * 17), (ox + ca * ln_, oy + sa * ln_, 1), (ox + sa * 17, oy - ca * 17)], STEEL, sh=7, rim=4, lw=4.2, n=3)
    # ---- fur collar + head
    fc = []
    for k in range(15):
        fc += [(-152 + k * 22, -84 - 18 * math.sin(math.pi * k / 14) + 34, 1), (-141 + k * 22, -100 - 18 * math.sin(math.pi * k / 14) + 34)]
    fc += [(170, -100), (90, -146), (-90, -146), (-166, -100)]
    if collar: shape(x, fc, collar, f=F, sh=12, rim=6, lw=4.6)
    if extra: extra(x, 'top', F)
    c.save(); hp = F(0, -110); c.translate(hp[0] + hx, hp[1] - 124 + hy); c.rotate(tilt)
    (head_fn or (lambda x: warrior_head(x, t, wind=wind, **head)))(x)
    c.restore()


# =============================================================================== soldier
def soldier(x, t, turn=-.6, lid=1., o=0., fear=1., look=(-.4, 0.), nod=0., tilt=0., hx=0., hy=0., hand=(-150, 120), wind=.4, point=0., skin='#d89b6c', hair='#4a2c1c'):
    """young guard, chest centre = (0,0)"""
    c, L = x.c, x.L
    F = chain(breathe(40, t * 1.9, .02, .5))
    cf = sway(0, -60, 22, t, 1.1, .006, 1.25, 260, seed=7, wind=wind)
    shape(x, [(-120, -70), (120, -70), (210, 60), (300, 210), (340, 330, 1), (270, 320), (250, 420, 1), (180, 390), (100, 440), (-120, 440), (-180, 200)], '#6a3a2a', f=cf, sh=22, rim=9, lw=5, inner=lambda cc, p: [ink(x, a, 10, f=cf) for a in (((90, -50), (160, 120), (250, 300)), ((50, -20), (90, 200), (150, 380)))])
    sh = F(118, -10)
    fa = limb_pts([sh, (190, 110), (150, 220)], [92, 80, 66]); shape(x, fa, skin, raw=True, sh=13, rim=7, lw=4.6); fist(x, 150, 224, 1.4, .86, skin)
    # cuirass
    tp = [(-112, -66), (-44, -90), (44, -90), (112, -66), (142, 10), (130, 120), (104, 230), (104, 330), (-104, 330), (-104, 230), (-130, 120), (-142, 10)]
    def tin(cc, p):
        tone(x, [(-160, 120), (0, 150), (160, 120), (160, 340), (-160, 340)], L.shade('#b9803a'), .4, f=F)
        for s in (-1, 1):
            ink(x, [(s * 4, 40), (s * 40, 74), (s * 92, 62), (s * 118, 24)], 6, f=F)
            ink(x, [(s * 10, 140), (s * 44, 152), (s * 70, 130)], 5, f=F)
        ink(x, [(0, -30), (0, 80), (0, 210)], 5, f=F)
        tone(x, [(-86, -50), (-50, -58), (-60, 30), (-92, 20)], mixc(L.base(GOLD), '#fff0c8', .7), .8, f=F)
        tone(x, [(-100, -90), (100, -90), (80, -40), (0, -20), (-80, -40)], L.shade('#b9803a'), .9, f=F)
    shape(x, tp, '#c48a3e', f=F, sh=22, rim=9, lw=5, inner=tin)
    sf = sway(0, 240, 9, t, 1.4, .01, 1.3, 120, seed=3, wind=wind * .6)
    for k in range(5):
        a = -108 + k * 44
        shape(x, [(a, 230), (a + 46, 230), (a + 48, 330), (a + 22, 360, 1), (a - 2, 330)], ['#8e1f1f', '#6d1616'][k % 2], f=sf, sh=10, rim=4, lw=4.4)
    shape(x, [(-110, 204), (110, 204), (112, 240), (-112, 240)], LEATHER, f=F, sh=8, rim=4, lw=4.4)
    # head
    c.save(); hp = F(0, -86); c.translate(hp[0] + hx, hp[1] - 104 + hy); c.rotate(tilt)
    def fx(a, d=34): return a * (1 - .1 * abs(turn)) + turn * d
    def fp(pts, d=34): return [(fx(p[0], d), p[1] + nod * 12) + tuple(p[2:]) for p in pts]
    # plume behind helmet
    pf = sway(0, -120, 20, t, 1.5, .01, 1.2, 150, seed=9, wind=wind)
    pl = [(-40 - turn * 30, -128), (-60 - turn * 60, -196), (0 - turn * 70, -232), (70, -226), (130, -176), (168, -110), (178, -30), (160, 60, 1), (146, 10), (138, 70, 1), (120, 0), (112, -70), (70, -130)]
    shape(x, pl, '#b3221f', f=pf, sh=14, rim=8, lw=4.8, inner=lambda cc, p: [ink(x, [(10 + k * 14, -150 + k * 10), (50 + k * 16, -190 + k * 22), (84 + k * 14, -150 + k * 34), (108 + k * 8, -60 + k * 26)], 6, f=pf) for k in range(5)])
    sk = [(-112, 0), (-108, -64), (-70, -118), (0, -134), (70, -118), (108, -64), (112, 0), (104, 70), (64, 118), (0, 130), (-64, 118), (-104, 70)]
    def sin_(cc, p):
        tone(x, fp([(-120, -60), (120, -60), (110, -30), (0, -18), (-110, -30)], 20), L.shade(skin), .8)
        tone(x, fp([(-90, 40), (-66, 32), (-44, 44), (-60, 60), (-84, 58)], 40), L.base('#e0705a'), .55)
        tone(x, fp([(90, 40), (66, 32), (44, 44), (60, 60), (84, 58)], 40), L.base('#e0705a'), .45)
        for k in range(8):
            cc.drawCircle(fx(-72 + (k % 4) * 10 + (60 if k > 3 else 0) + 20, 42), 34 + (k * 7) % 14, 2, P(L.shade('#8a4a2a'), .7))
    shape(x, sk, skin, inner=sin_, sh=16, rim=8, lw=5)
    if x.mode == 'full':
        for s in (-1, 1):
            ex, ey = s * 44, 4
            rx, ry = 32 + 5 * fear, (34 + 7 * fear) * lid
            e = [(fx(ex, 44) + rx * math.cos(a), ey + nod * 12 + ry * math.sin(a)) for a in [math.tau * k / 14 for k in range(14)]]
            px, py = fx(ex, 45) + look[0] * 14, ey + look[1] * 12 + nod * 12
            shape(x, e, '#fbf6ea', sh=0, lw=4.4, inner=lambda cc, p, px=px, py=py: (cc.drawCircle(px, py, 13 - 5 * fear, P(L.ink)), cc.drawCircle(px - 3, py - 3, 3.2, P('#ffffff'))))
            ink(x, fp([(ex - 22, 48), (ex, 54), (ex + 22, 48)], 42), 3.4, a=.55)
        ink(x, fp([(0, 30), (12 * (1 if turn > 0 else -1), 46), (-2, 52)], 56), 5)
        mw = 34 + 8 * fear
        if o > .05:
            m = fp([(-mw, 84), (-mw * .4, 74 - 4 * o), (0, 78), (mw * .4, 74 - 4 * o), (mw, 84), (mw * .7, 92 + 26 * o), (0, 94 + 34 * o), (-mw * .7, 92 + 26 * o)], 46)
            shape(x, m, '#3a0c14', sh=0, lw=4.6, inner=lambda cc, p: (tone(x, fp([(-mw, 66), (mw, 66), (mw * .8, 84), (-mw * .8, 84)], 46), L.base('#f6eddb')), tone(x, fp([(-20, 100 + 22 * o), (0, 92 + 22 * o), (20, 100 + 22 * o), (0, 130 + 22 * o)], 46), L.base('#c2525a'))))
        else:
            ink(x, fp([(-mw, 90), (-mw * .5, 82 + 3 * math.sin(t * 30)), (0, 88), (mw * .5, 82 - 3 * math.sin(t * 30)), (mw, 90)], 46), 6, t0=.5, t1=.5)
        for k in range(2):                              # sweat
            u = (t * .55 + k * .5) % 1
            xx, yy = fx((-86, 88)[k], 30), -20 + u * 90
            shape(x, [(xx, yy - 16, 1), (xx + 8, yy), (xx, yy + 9), (xx - 8, yy)], '#bfe6ff', sh=3, lw=3, outer=False)
    # helmet
    hm = [(-124, 2), (-122, -70), (-82, -134), (0, -156), (82, -134), (122, -70), (124, 2), (120, 78), (92, 118, 1), (78, 60), (82, -6), (64, -48), (14, -58), (0, -30, 1), (-14, -58), (-64, -48), (-82, -6), (-78, 60), (-92, 118, 1), (-120, 78)]
    hmf = lambda a, b: (fx(a, 16 if abs(a) > 100 else 30), b + nod * 8)
    def hin(cc, p):
        tone(x, [(-70, -120), (-30, -138), (-44, -84), (-84, -66)], mixc(L.base(GOLD), '#fff4d0', .75), .85, f=hmf)
        ink(x, [(-118, -44), (-70, -78), (0, -90), (70, -78), (118, -44)], 5, f=hmf)
        ink(x, [(0, -150), (0, -92)], 5, f=hmf)
        for s in (-1, 1):
            ink(x, [(s * 106, -30), (s * 100, 40), (s * 98, 96)], 4.4, f=hmf)
    shape(x, hm, '#c48a3e', f=hmf, sh=14, rim=8, lw=5, inner=hin)
    for s in (-1, 1):
        ink(x, fp([(s * 14, -50 - 14 * fear), (s * 44, -58 - 3 * fear), (s * 78, -44 + 6 * fear)], 46), 13, t0=.4, c=L.base(hair))
    c.restore()
    # near arm (gesturing)
    s0 = F(-112, -8); e0 = ik(s0, hand, 118, 124, -1)
    shape(x, limb_pts([s0, ((s0[0] + e0[0]) / 2 - 6, (s0[1] + e0[1]) / 2), e0], [92, 84, 70]), skin, raw=True, sh=13, rim=7, lw=4.6)
    shape(x, limb_pts([e0, ((e0[0] + hand[0]) / 2, (e0[1] + hand[1]) / 2), hand], [72, 72, 52]), skin, raw=True, sh=12, rim=6, lw=4.6)
    g = lambda u: (lerp(e0[0], hand[0], u), lerp(e0[1], hand[1], u))
    shape(x, limb_pts([g(.35), g(.6), g(.86)], [84, 78, 64]), GOLD_D, raw=True, sh=10, rim=5, lw=4.4)
    a = math.atan2(hand[1] - e0[1], hand[0] - e0[0])
    from cast2 import hand_
    if point: hand_(x, hand[0], hand[1], a, .62, (.0, 1., 1., 1.), 1., skin, flip=-1)
    else: fist(x, hand[0], hand[1], a, .86, skin)
    shape(x, [(s0[0] - 60, s0[1] + 34), (s0[0] - 62, s0[1] - 24), (s0[0] - 18, s0[1] - 56), (s0[0] + 40, s0[1] - 46), (s0[0] + 56, s0[1] + 4), (s0[0] + 10, s0[1] + 34)], '#c48a3e', sh=12, rim=6, lw=4.8, inner=lambda cc, p: ink(x, [(s0[0] - 60, s0[1] + 16), (s0[0], s0[1] + 18), (s0[0] + 54, s0[1] - 4)], 4.4))


# =============================================================================== hero from behind (wide shots)
def warrior_back(x, t, wind=.6, step=0., blades=True, hot=.6):
    """full figure seen from behind, feet at (0,0), about 420 tall"""
    c, L = x.c, x.L
    b = math.sin(t * 2.4) * 2
    for s in (-1, 1):
        shape(x, [(s * 14, -150), (s * 62, -150), (s * 66, -80), (s * 60, -10), (s * 24, -10), (s * 18, -80)], '#3a2a30', sh=12, rim=5, lw=4)
        shape(x, [(s * 14, -30), (s * 70, -34), (s * 74, 4), (s * 12, 6)], LEATHER_D, sh=7, rim=4, lw=4)
    sf = sway(0, -190, 13, t, 1.2, .012, 1.2, 110, seed=3, wind=wind)
    for k in range(5):
        a = -82 + k * 34
        shape(x, [(a, -186), (a + 36, -186), (a + 40, -100), (a + 20, -78, 1), (a - 4, -100)], [LEATHER, '#7d2418'][k % 2], f=sf, sh=8, rim=4, lw=4)
    for s in (-1, 1):
        hx_, hy_ = s * 128, -136 + b
        if blades: blade(x, hx_, hy_, math.radians(90 - s * 38), .46, hot)
        shape(x, limb_pts([(s * 92, -316 + b), (s * 126, -236 + b), (hx_, hy_)], [70, 60, 40]), SKN.c, raw=True, sh=12, rim=7, lw=4.2)
        shape(x, limb_pts([(s * 124, -220 + b), (s * 128, -160 + b)], [56, 48]), LEATHER, raw=True, sh=9, rim=4, lw=4)
        fist(x, hx_, hy_, 1.5, .6)
    shape(x, [(-96, -352 + b), (0, -366 + b), (96, -352 + b), (112, -310 + b), (84, -220), (80, -176), (-80, -176), (-84, -220), (-112, -310 + b)], SKN.c, sh=18, rim=8, lw=4.4, inner=lambda cc, p: (tone(x, [(-70, -360), (-40, -360), (-44, -180), (-70, -180)], L.base(PAINT)), ink(x, [(0, -350), (2, -270), (0, -190)], 6), ink(x, [(-70, -300), (-40, -270), (-20, -280)], 5), ink(x, [(70, -300), (40, -270), (20, -280)], 5)))
    cf = sway(0, -356, 22, t, 1.0, .007, 1.15, 180, seed=1, wind=wind)
    shape(x, [(-100, -356 + b), (0, -372 + b), (100, -356 + b), (124, -270), (176, -190), (236, -130), (270, -70, 1), (216, -80), (214, -30, 1), (160, -60), (130, -20, 1), (96, -60), (40, -110), (-40, -120), (-96, -170), (-118, -260)], CLOAK, f=cf, sh=20, rim=9, lw=4.6, inner=lambda cc, p: [(ink(x, a, 9, f=cf), tone(x, [(q[0] - 24, q[1]) for q in a] + [(q[0] - 12, q[1]) for q in a[::-1]], L.lit(CLOAK), .25, f=cf)) for a in (((70, -340), (110, -220), (200, -90)), ((30, -340), (60, -220), (130, -60)), ((-50, -340), (-40, -240), (30, -120)))])
    shape(x, [(-120, -318 + b), (-118, -366 + b), (-84, -386 + b), (-46, -368 + b), (-52, -324 + b)], GOLD, sh=9, rim=5, lw=4.2)
    for s in (-1, 1):
        shape(x, [(s * 66, -446 + b), (s * 90, -452 + b), (s * 94, -428 + b), (s * 80, -402 + b), (s * 64, -404 + b)], SKN.c, sh=5, rim=4, lw=4)
    shape(x, [(-74, -420 + b), (-70, -474 + b), (-36, -512 + b), (12, -516 + b), (54, -488 + b), (72, -440 + b), (66, -390 + b), (34, -362 + b), (-34, -362 + b), (-64, -388 + b)], SKN.c, sh=13, rim=7, lw=4.6, inner=lambda cc, p: (tone(x, [(-46, -530), (-16, -530), (-20, -420), (-30, -350), (-50, -350)], L.base(PAINT)), tone(x, [(10, -530), (80, -500), (90, -380), (30, -350), (50, -430)], L.shade(SKN.c), .7), tone(x, [(-80, -400), (-30, -388), (40, -388), (80, -400), (60, -350), (-60, -350)], L.shade(SKN.c), .6), ink(x, [(-34, -374), (0, -382), (34, -374)], 6), ink(x, [(-28, -390), (0, -397), (28, -390)], 5), ink(x, [(44, -480), (52, -450), (48, -426)], 5, a=.7), [cc.drawCircle(-10 + 17 * math.sin(i * 5.1), -430 - 60 * _hh(i), 1.8, P(L.shade(SKN.d), .7)) for i in range(9)]))
