"""Kratos v3, built from the game references.
era 'greek' (Part 1-3): shaved face, narrow chin goatee, no moustache, deep-set eyes, red band over the left eye,
body band + shoulder swirl, red skirt with gold key border, gold greaves, chained bracers.
era 'norse': older, full beard with grey, heavier brow (flashbacks only).
kratos_head: same frame as cast.warrior_head (skull centre 0,0).  kratos_body: full figure, feet at (0,0), ~880 tall."""
import math
import cast, cast2
from cast import *
from cast import _hh

ERA = 'greek'
BEARD_C, BEARD_L = '#1c1212', '#4a3430'


# face shapes (the eyes, brows, scar, band and expression are shared)
STYLE = 'square'          # 'v3n' approved round-ish, 'v' long V jaw, 'square' strong squared jaw
NECK = 0             # >0: thick neck drawn with the head, head raised this many px (busts)
SKULL = {
    'v3n': [(-120, -16), (-116, -96), (-88, -160), (-36, -194), (36, -194), (88, -160), (116, -96), (120, -16), (122, 22, 1), (110, 66), (92, 114, 1), (56, 150), (26, 166, 1), (-26, 166, 1), (-56, 150), (-92, 114, 1), (-110, 66), (-122, 22, 1)],
    'v': [(0, -206), (56, -200), (98, -170), (118, -116), (120, -50), (124, 0, 1), (118, 56), (108, 84, 1), (62, 142), (22, 186, 1), (0, 194), (-22, 186, 1), (-62, 142), (-108, 84, 1), (-118, 56), (-124, 0, 1), (-120, -50), (-118, -116), (-98, -170), (-56, -200)],
    'square': [(0, -204), (56, -198), (98, -168), (118, -112), (120, -46), (124, 4, 1), (118, 50), (112, 98, 1), (72, 146), (36, 172, 1), (-36, 172, 1), (-72, 146), (-112, 98, 1), (-118, 50), (-124, 4, 1), (-120, -46), (-118, -112), (-98, -168), (-56, -198)]}
CHEEK = {'v': [(122, 4), (78, 30), (62, 104), (104, 86)], 'square': [(122, 8), (80, 32), (66, 108), (110, 96)]}
SHAVE = {
    'v3n': [(-114, 60), (-86, 112), (-40, 142), (40, 142), (86, 112), (114, 60), (100, 140), (40, 176), (-40, 176), (-100, 140)],
    'v': [(-110, 80), (-60, 134), (-24, 172), (24, 172), (60, 134), (110, 80), (70, 150), (0, 200), (-70, 150)],
    'square': [(-114, 90), (-70, 140), (-36, 164), (36, 164), (70, 140), (114, 90), (90, 150), (36, 180), (-36, 180), (-90, 150)]}
GOAT = {
    'v3n': [(-26, 0), (-34, 26), (-30, 52), (-14, 76), (0, 92, 1), (14, 76), (30, 52), (34, 26), (26, 0), (0, 6)],
    'v': [(-14, 0), (-32, 14), (-42, 40), (-34, 70), (-18, 96), (-9, 106, 1), (-4, 96), (0, 116, 1), (4, 96), (9, 106, 1), (18, 96), (34, 70), (42, 40), (32, 14), (14, 0), (0, 6)],
    'square': [(-22, 0), (-36, 24), (-36, 54), (-22, 84), (-10, 98, 1), (-4, 90), (0, 106, 1), (4, 90), (10, 98, 1), (22, 84), (36, 54), (36, 24), (22, 0), (0, 6)]}


def _neck(x, S):
    """thick neck rising out of the fur collar (warrior bust, head raised by NECK px): drawn first, the skull overlaps it"""
    d = NECK
    def ni(cc, p):
        tone(x, [(-110, 80), (0, 196), (110, 80), (122, 118 + d * .6), (0, 150 + d), (-122, 118 + d * .6)], S, .5)
        for s in (-1, 1):
            ink(x, [(s * 100, 50), (s * 70, 100 + d * .5), (s * 30, 130 + d)], 3.6, a=.5)
            ink(x, [(s * 116, 90 + d * .4), (s * 150, 120 + d * .7)], 3, a=.35)
    shape(x, [(-102, 0), (-108, 70 + d * .3, 1), (-136, 112 + d * .6), (-190, 150 + d * .8, 1), (-90, 104 + d), (0, 100 + d), (90, 104 + d), (190, 150 + d * .8, 1), (136, 112 + d * .6), (108, 70 + d * .3, 1), (102, 0)],
          cast.SKN.c, sh=10, rim=6, lw=4.4, inner=ni)


def kratos_head(x, t, turn=.15, nod=0., angry=.7, lid=.85, look=(0., 0.), o=0., wide=1., teeth=1., wind=.3, hot=0., sad=0., frown=0., era=None, band=True, scar=True, goatee=True):
    c, L = x.c, x.L; SK = cast.SKN.c; era = era or ERA; old = era == 'norse'
    def fx(a, d=36): return a * (1 - .12 * abs(turn)) - abs(a) * a * .0005 * turn * (1 if a * turn > 0 else -1) * .6 + turn * d
    def fp(pts, d=36, e=14): return [(fx(p[0], d), p[1] + nod * e) + tuple(p[2:]) for p in pts]
    S = L.shade(SK)
    for s in (-1, 1):                                                       # ears
        if s * turn < .55:
            ex = s * 124 * (1 - .06 * abs(turn)) - turn * 16
            shape(x, [(ex - s * 6, -26), (ex + s * 18, -34), (ex + s * 24, -2), (ex + s * 12, 34), (ex - s * 6, 32)], SK, sh=6, lw=4)
            ink(x, [(ex + s * 4, -14), (ex + s * 14, -14), (ex + s * 12, 10)], 3.6)
    sk = SKULL[STYLE]; cel = STYLE != 'v3n'
    if NECK:
        _neck(x, S)

    def skin_in(cc, p):
        # cranium light, temple and cheek planes
        pass
        pass
        for s_ in (-1, 1):
            pass
            if not cel:
                ink(x, fp([(s_ * 112, 18), (s_ * 92, 50), (s_ * 78, 82)], 34), 3.4, a=.5)
                tone(x, fp([(s_ * 116, 20), (s_ * 80, 58), (s_ * 72, 96), (s_ * 98, 100), (s_ * 108, 62)], 32), S, .32)
            else:                                                       # flat cel planes: cheekbone shelf, hollow, jaw
                ck = CHEEK[STYLE]
                tone(x, fp([(s_ * a, b) + ((1,) if i != 1 else ()) for i, (a, b) in enumerate(ck)], 32), S, .34, n=3)
                ink(x, fp([(s_ * ck[0][0], ck[0][1]), (s_ * ck[1][0], ck[1][1])], 32), 3.2, a=.55)
            ink(x, fp([(s_ * 30, 74), (s_ * 44, 96), (s_ * 40, 118)], 46), 3, a=.35)
        tone(x, fp([(-110, -40), (-60, -52), (-14, -36), (-8, -14), (-50, -6), (-100, -10)], 40), S, .7)   # eye sockets
        tone(x, fp([(110, -40), (60, -52), (14, -36), (8, -14), (50, -6), (100, -10)], 40), S, .6)
        if not old:                                                         # shaved jaw: faint shadow
            tone(x, fp(SHAVE[STYLE], 30), L.shade(mixc(SK, '#3a3040', .4)), .2)
        cc.drawRect(skia.Rect(-220, -220, 220, 180), linear(0, -200, 0, 60, [('#fff6e2', .28), ('#000000', 0.)]))
        # the red band: crown -> over the left eye -> down the cheek to a point at the jaw
        bnd = [(4, -214), (88, -214), (96, -150), (102, -90), (110, -40), (114, 10), (112, 60), (104, 104), (94, 140), (82, 96), (66, 52), (44, 14), (30, -40), (20, -100), (10, -160)]
        if band: tone(x, fp(bnd, 40), L.base(cast.PAINT), 1.)
        if band: tone(x, fp([(60, -210), (92, -210), (98, -150), (104, -40), (108, 50), (96, 120), (86, 140), (90, 60), (82, -40), (70, -150)], 40), L.shade(cast.PAINT), .4)
        if band: ink(x, fp(bnd[7:] + [bnd[0]], 40), 2.6, c=L.shade(cast.PAINT), a=.8)
        for i in range(18):                                                 # skin texture
            a, b = (_hh(i) - .5) * 220, -170 + _hh(i + 60) * 200
            cc.drawCircle(fx(a, 30), b, 1 + 1.2 * _hh(i + 9), P(L.shade(cast.SKN.d), .4))
    shape(x, sk, SK, inner=skin_in, sh=18, rim=8, lw=5)
    # furrows: heavy brow knots between the eyes
    for yy, ww in ((-120, 54), (-100, 70)):
        ink(x, fp([(-ww, yy + 6 * angry), (-18, yy + 12 * angry), (0, yy + 15 * angry), (18, yy + 12 * angry), (ww, yy + 6 * angry)], 40), 3.6, a=.25 + .4 * angry + .2 * old)
    if old:
        for s in (-1, 1):
            ink(x, fp([(s * 70, 14), (s * 50, 24), (s * 28, 18)], 44), 3, a=.55)
            ink(x, fp([(s * 104, -10), (s * 116, 6)], 40), 3, a=.5); ink(x, fp([(s * 100, 6), (s * 114, 22)], 40), 3, a=.5)
    if x.mode == 'full' and scar:                                           # scar over the right eye
        sc = fp([(-64, -98), (-60, -54), (-56, 0), (-50, 46)], 42)
        ink(x, sc, 9, c=L.shade('#c98f8c'), a=.9); ink(x, [(a + 2, b) for a, b in sc], 2.8, c=L.shade('#7a3438'))
        for k in (-76, -36, 24): ink(x, fp([(-74 + (k + 80) * .12, k + 4), (-52 + (k + 80) * .12, k - 4)], 42), 2.6, c=L.shade('#7a3438'))
    jaw = o * 22
    bf = sway(0, 120, 5, t, 1.25, .01, 1.4, 170, seed=2, wind=wind * .5)
    def bz(xx, yy): return bf(fx(xx, 34), yy + nod * 12 + jaw * clamp((yy - 80) / 40))
    mw = 34 * wide; my = 102
    if old:                                                                 # full beard, grey through it
        bp = [(-126, -10, 1), (-138, 60), (-140, 130), (-124, 190), (-96, 236), (-54, 266), (0, 278), (54, 266), (96, 236), (124, 190), (140, 130), (138, 60), (126, -10, 1),
              (106, 30), (90, 70), (50, 74), (24, 66), (0, 70), (-24, 66), (-50, 74), (-90, 70), (-106, 30)]
        def bin_(cc, p):
            for i in range(26):
                a = -124 + (i % 13) * 20; y0 = 80 + 70 * (i // 13)
                ink(x, [(a, y0 + 10 * math.sin(i)), (a * 1.02 + 8 * math.sin(i * 3), y0 + 50), (a * .96 + 14 * math.sin(i * 2), y0 + 96)], 6 if i % 2 else 4, f=bz, c=L.base('#9a8a80') if i % 4 == 0 else (L.base('#7a5a46') if i % 2 else L.ink), a=.7)
        shape(x, bp, '#3a2820', f=bz, sh=16, rim=8, lw=4.6, inner=bin_)
    if x.mode == 'full':
        if o > .04:
            m = [(-mw, my - 2 + 22 * frown, 1), (-mw * .5, my - 10 - 6 * o), (0, my - 8 - 4 * o - 6 * frown), (mw * .5, my - 10 - 6 * o), (mw, my - 2 + 22 * frown, 1), (mw * .8, my + 6 + 30 * o), (0, my + 12 + 40 * o - 16 * frown), (-mw * .8, my + 6 + 30 * o)]
            def mi(cc, p):
                tone(x, fp([(-mw * .55, my + 22 + 30 * o), (0, my + 6 + 24 * o), (mw * .55, my + 22 + 30 * o), (0, my + 60 + 30 * o)], 46), L.base('#b3424a'))
                if teeth:
                    tone(x, fp([(-mw, my - 20), (mw, my - 20), (mw * .86, my - 2 + 4 * o), (0, my + 2 + 3 * o), (-mw * .86, my - 2 + 4 * o)], 46), L.base('#f3e9d4'))
                    for k in (-.5, -.17, .17, .5): ink(x, fp([(mw * k, my - 14), (mw * k, my + 2 + 3 * o)], 46), 2.4, t0=.8, t1=.8, c=L.shade('#8a6a5a'))
                    if o > .5: tone(x, fp([(-mw * .6, my + 6 + 36 * o), (0, my + 2 + 36 * o), (mw * .6, my + 6 + 36 * o), (mw * .5, my + 30 + 36 * o), (-mw * .5, my + 30 + 36 * o)], 46), L.base('#e2d4bc'))
            shape(x, fp(m, 46), '#3a0c14', inner=mi, sh=0, lw=4.2, outer=False)
        elif not old:
            ink(x, fp([(-mw, my + 2 + 8 * angry), (-mw * .4, my - 3), (0, my - 2), (mw * .4, my - 3), (mw, my + 2 + 8 * angry)], 46), 6)
            ink(x, fp([(-mw * .5, my + 12), (0, my + 15), (mw * .5, my + 12)], 46), 3, a=.45)
    if not old and goatee:                                                  # chin goatee, no moustache
        gy = my + 14 + 40 * o
        gp = [(a, gy + b) + tuple(r) for a, b, *r in GOAT[STYLE]]
        shape(x, gp, BEARD_C, f=bz, sh=8, rim=5, lw=4.2, inner=lambda cc, p: [ink(x, [(-16 + k * 8, gy + 12), (-14 + k * 7, gy + 46), (-6 + k * 3, gy + 76)], 4, f=bz, c=L.base(BEARD_L) if k % 2 else L.ink, a=.7) for k in range(5)])
    elif old:
        for s in (-1, 1):
            ms = [(0, 64), (s * 26, 54), (s * 56, 62), (s * 72, 90), (s * 70, 130, 1), (s * 54, 108), (s * 40, 86), (s * 16, 80), (0, 80)]
            shape(x, ms, BEARD_C, f=lambda a, b: bf(fx(a, 50), b - o * 5 + nod * 14), sh=6, rim=3, lw=4, inner=lambda cc, p, s=s: ink(x, [(s * 10, 66), (s * 44, 74), (s * 64, 110)], 4, c=L.base('#8a7a72'), a=.7))
    if x.mode == 'outer': return
    # nose: long and straight, broad base
    tone(x, fp([(6 - 12 * turn, -24), (18, 10), (30, 52), (8, 66), (-22, 60), (-10, 30)], 58), S, .8)
    ink(x, fp([(-2 - 14 * turn, -26), (6 + 14 * turn, 16), (26 + 10 * turn, 50), (10, 64), (-14, 62)], 58), 5.4)
    ink(x, fp([(-30, 50), (-22, 62)], 58), 4, a=.7); ink(x, fp([(30, 50), (22, 62)], 58), 4, a=.7)
    for s in (-1, 1):                                                       # deep-set eyes
        ex, ey = s * 52, -16
        lh = 16 * lid; up, lo = ey - lh * .8, ey + lh * .55
        e = fp([(ex - s * 30, ey + 4 + 5 * angry, 1), (ex - s * 10, up + 8 * angry), (ex + s * 14, up + 2), (ex + s * 34, ey - 3 * (1 - sad), 1), (ex + s * 16, lo), (ex - s * 8, lo + 2)], 46)
        ix, iy = fx(ex + look[0] * 10, 47), ey + look[1] * 5 + nod * 14
        def ei(cc, p, ix=ix, iy=iy, up=up, ex=ex):
            cc.drawCircle(ix, iy, 12, P(L.ink)); cc.drawCircle(ix, iy, 9.6, P(mixc('#b88a24', '#ff8a1f', hot)))
            cc.drawCircle(ix, iy + 2, 6, P(mixc('#e8c048', '#ffd257', hot)))
            cc.drawCircle(ix, iy, 4.4, P('#120809')); cc.drawCircle(ix - 3.6, iy - 3.6, 2.8, P('#ffffff'))
            tone(x, [(fx(ex - 44, 46), up - 16), (fx(ex + 44, 46), up - 16), (fx(ex + 44, 46), up + 7), (fx(ex - 44, 46), up + 7)], L.shade(SK), .8)
        shape(x, e, '#ece0c8', inner=ei, sh=0, lw=3)
        ink(x, [e[0], e[1], e[2], e[3]], 8, t0=.3, t1=.2)
        ink(x, fp([(ex - s * 22, lo + 10), (ex + s * 2, lo + 15), (ex + s * 24, lo + 7)], 44), 3.2, a=.55 + .2 * old)
        if hot > .05: glow(c, ix, iy, 50, '#ff7a1a', .6 * hot)
    for s in (-1, 1):                                                       # brows: one heavy ridge, knotted
        a, b = angry, sad
        br = [(s * 6, -34 + 14 * a - 26 * b, 1), (s * 30, -46 + 10 * a - 18 * b), (s * 70, -54 - 2 * a), (s * 108, -46 - 10 * a + 18 * b, 1), (s * 96, -64 - 8 * a + 14 * b, 1), (s * 64, -70 - 4 * a), (s * 30, -62 + 6 * a - 16 * b), (s * 6, -50 + 12 * a - 28 * b, 1)]
        shape(x, fp(br, 52), BEARD_C, sh=4, rim=3, lw=3.4)
        ink(x, fp([(s * 7, -76), (s * 4, -58 + 6 * a), (s * 8, -42 + 8 * a)], 54), 4.4 * a + 1, a=.9)


# ---------------------------------------------------------------------------------------------- full body
def _arm(x, sh, hand, side, t, bl=None, hot=0., swirl=False, bs=.66):
    L = x.L; SK = cast.SKN.c
    e = max((ik(sh, hand, 176, 164, 1), ik(sh, hand, 176, 164, -1)), key=lambda q: q[0] * side + .2 * q[1])
    mid = lambda a, b, u=.5: (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
    if bl is not None:
        blade(x, hand[0], hand[1], bl, bs, hot, t=t)
    def upin(cc, p):
        ink(x, [mid(sh, e, .25), mid(sh, e, .55), mid(sh, e, .8)], 4, a=.45)
        if swirl:
            cx, cy = mid(sh, e, .34); r = 32
            path_ = skia.Path(); path_.addArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), -60, 300); cc.drawPath(path_, stroke(L.base(cast.PAINT), 15)); cc.drawCircle(cx, cy, 9, P(L.base(cast.PAINT)))
    shape(x, limb_pts([sh, mid(sh, e, .45), e], [124, 112, 78]), SK, raw=True, sh=14, rim=7, lw=4.8, inner=upin)
    shape(x, limb_pts([e, mid(e, hand, .35), hand], [80, 92, 62]), SK, raw=True, sh=12, rim=6, lw=4.8)
    q = lambda u: mid(e, hand, u)
    shape(x, limb_pts([q(.42), q(.66), q(.92)], [100, 94, 74]), '#5d3824', raw=True, sh=9, rim=5, lw=4.4,
          inner=lambda cc, p: [chain_links(x, [(q(u)[0] - 34, q(u)[1] - 6), q(u + .02), (q(u + .04)[0] + 34, q(u + .04)[1] + 6)], 8) for u in (.48, .62, .76)])
    ang = math.atan2(hand[1] - e[1], hand[0] - e[0])
    fist(x, hand[0], hand[1], ang, .86, SK)
    return e


def kratos_body(x, t, hl=(-205, -360), hr=(205, -360), bl=None, br=None, fa=(-78, 0), fb=(78, 0), head=dict(), lean=0., wind=.5, hot=0., hy=0., chains=True, bs=.66):
    """front / three-quarter standing figure; hl = his right hand (screen left)"""
    c, L = x.c, x.L; SK = cast.SKN.c
    b = breathe(-560, t, .012, .4)
    F = lambda a, y: b(a + lean * (-y - 380) * .0016 * 100 / 100 * (1 if y < -380 else 0), y + hy * (1 if y < -380 else 0))
    for s, ft in ((-1, fa), (1, fb)):                                       # legs
        hip = (s * 50, -380); kn = max((ik(hip, ft, 200, 196, 1), ik(hip, ft, 200, 196, -1)), key=lambda q: q[0] * s)
        shape(x, limb_pts([hip, ((hip[0] + kn[0]) / 2, (hip[1] + kn[1]) / 2), kn], [124, 108, 76]), SK, raw=True, sh=13, rim=7, lw=4.6,
              inner=lambda cc, p, hip=hip, kn=kn: ink(x, [(lerp(hip[0], kn[0], .3) - s * 10, lerp(hip[1], kn[1], .3)), (lerp(hip[0], kn[0], .8) - s * 6, lerp(hip[1], kn[1], .8))], 4, a=.4))
        shape(x, limb_pts([kn, ((kn[0] + ft[0]) / 2 + s * 4, (kn[1] + ft[1]) / 2), (ft[0], ft[1] - 24)], [76, 70, 46]), SK, raw=True, sh=11, rim=6, lw=4.4)
        g = lambda u: (lerp(kn[0], ft[0], u), lerp(kn[1], ft[1] - 24, u))
        shape(x, limb_pts([g(.1), g(.5), g(.9)], [92, 84, 64]), '#c8902e', raw=True, sh=11, rim=7, lw=4.4,
              inner=lambda cc, p, g=g: [ink(x, [(g(u)[0] - 36, g(u)[1]), g(u), (g(u)[0] + 36, g(u)[1])], 4, a=.6) for u in (.25, .55, .8)])
        shape(x, [(ft[0] - 44 + s * 8, ft[1]), (ft[0] - 34, ft[1] - 30), (ft[0] + 30, ft[1] - 32), (ft[0] + 48 + s * 8, ft[1] - 6), (ft[0] + 46, ft[1] + 6), (ft[0] - 40, ft[1] + 6)], '#6a4228', sh=6, rim=4, lw=4)
    # skirt
    sf = sway(0, -390, 16, t, 1.1, .008, 1.2, 160, seed=5, wind=wind)
    def skin_(cc, p):
        for k in range(7):
            a = -112 + k * 37
            ink(x, [(a, -380), (a - 4, -300), (a - 8 - 6 * (k % 2), -232)], 6, f=sf, a=.6)
        tone(x, [(-150, -262), (150, -262), (150, -222), (-150, -222)], L.base('#d6a23c'), 1., f=sf)
        for k in range(12):
            a = -132 + k * 24
            ink(x, [(a, -256), (a, -236), (a + 14, -236), (a + 14, -248), (a + 7, -248)], 3.2, f=sf, c=L.base('#6a1616'), t0=1, t1=1)
    shape(x, [(-104, -398), (104, -398), (122, -330), (140, -250), (150, -214, 1), (110, -226), (86, -206, 1), (52, -222), (20, -204, 1), (-20, -222), (-56, -204, 1), (-90, -224), (-120, -206, 1), (-150, -216), (-138, -260), (-120, -330)], '#8e1b22', f=sf, sh=16, rim=8, lw=4.6, inner=skin_)
    pf = sway(0, -390, 22, t, 1.3, .01, 1.2, 140, seed=8, wind=wind)
    def pan(cc, p):
        tone(x, [(-36, -380), (-14, -380), (-14, -190), (-36, -190)], L.base('#d6a23c'), 1., f=pf)
        for k in range(8):
            y0 = -370 + k * 22
            ink(x, [(-32, y0), (-18, y0), (-18, y0 + 12), (-26, y0 + 12), (-26, y0 + 6)], 3, f=pf, c=L.base('#6a1616'), t0=1, t1=1)
    shape(x, [(-46, -392), (46, -392), (40, -250), (44, -176, 1), (0, -186), (-44, -176, 1), (-40, -250)], '#a3222a', f=pf, sh=10, rim=6, lw=4.4, inner=pan)
    shape(x, [(-108, -424), (108, -424), (112, -390), (-112, -390)], '#5d3824', f=F, sh=7, rim=4, lw=4.4,
          inner=lambda cc, p: (tone(x, [(-108, -414), (108, -414), (108, -406), (-108, -406)], L.base('#c8902e'), f=F), [cc.drawCircle(k * 54, -407, 6, P(L.base('#e0b24a'))) for k in (-2, -1, 1, 2)]))
    shape(x, [(-26, -428), (26, -428), (30, -402), (0, -384), (-30, -402)], '#d6a23c', f=F, sh=6, rim=5, lw=4)
    # torso
    tp = [(-54, -806), (-62, -748), (-120, -716), (-184, -672), (-206, -616), (-178, -556), (-152, -500), (-114, -450), (-100, -420), (100, -420), (114, -450), (152, -500), (178, -556), (206, -616), (184, -672), (120, -716), (62, -748), (54, -806)]
    def tin(cc, p):
        tone(x, [(-200, -560), (200, -560), (200, -400), (-200, -400)], L.shade(SK), .25, f=F)
        for s in (-1, 1):                                                   # pecs, abs, obliques
            ink(x, [(s * 6, -642), (s * 64, -654), (s * 132, -622)], 4, f=F, a=.5)
            ink(x, [(s * 4, -556), (s * 70, -544), (s * 150, -592)], 6.5, f=F, a=.85)
            tone(x, [(s * 4, -568), (s * 70, -556), (s * 150, -604), (s * 146, -574), (s * 70, -536), (s * 4, -548)], L.shade(SK), .55, f=F)
            for k in range(3):
                y0 = -524 + k * 34
                ink(x, [(s * 8, y0), (s * 32, y0 - 4 + k * 2), (s * 52, y0 + 2)], 4.2, f=F, a=.7)
            ink(x, [(s * 84, -520), (s * 76, -470), (s * 58, -432)], 4.4, f=F, a=.6)
            ink(x, [(s * 120, -560), (s * 112, -520)], 4, f=F, a=.5)
        ink(x, [(0, -556), (2, -500), (0, -440)], 4, f=F, a=.7)
        cc.drawCircle(*F(0, -458), 4, P(L.shade(SK), .9))
        band = [(10, -812), (46, -812), (58, -756), (86, -716), (48, -646), (-12, -584), (-74, -508), (-114, -452), (-128, -478), (-86, -548), (-22, -626), (16, -716), (16, -760)]   # tattoo: down the neck, across to the right hip
        tone(x, [F(*q) for q in band], L.base(cast.PAINT), 1., raw=True)
        pass
        for s in (-1, 1): ink(x, [F(s * 34, -796), F(s * 26, -760), F(s * 12, -722)], 4, a=.45); ink(x, [F(s * 24, -704), F(s * 80, -696), F(s * 150, -684)], 4, a=.5)
    shape(x, tp, SK, f=F, sh=18, rim=9, lw=5, inner=tin)
    pass

    pass

    hp = F(0, -842)
    c.save(); c.translate(hp[0], hp[1]); c.scale(.40, .40); c.rotate(head.get('tilt', 0.))
    kratos_head(x, t, wind=wind, **{k: v for k, v in head.items() if k != 'tilt'})
    c.restore()
    for s, hnd, bb in ((-1, hl, bl), (1, hr, br)):                          # arms in front
        sh = F(s * 168, -636)
        e = _arm(x, sh, hnd, s, t, bb, hot, swirl=(s == 1), bs=bs)
        if chains and bb is not None and x.mode == 'full':
            chain_links(x, [(hnd[0] + s * 10, hnd[1] + 30), (hnd[0] + s * 40, hnd[1] + 120), (e[0] + s * 30, e[1] + 60), (e[0] + s * 8, e[1] + 10)], 9)


def kratos_side(x, t, o=0., angry=.7, lid=.9, hot=0., wind=.4):
    """profile facing right, same frame as cast2.head_side"""
    c, L = x.c, x.L; SK = cast.SKN.c; old = ERA == 'norse'
    def skin_in(cc, p):
        tone(x, [(-10 + 6 * i + 3 * math.sin(i), -200 + i * 22) for i in range(10)] + [(60 + 7 * i - 3 * max(0, i - 6) ** 1.8, -200 + i * 22) for i in range(10)][::-1], L.base(cast.PAINT))
        tone(x, [(60, -40), (130, -36), (124, 10), (84, 20), (50, 0)], L.shade(SK), .65)
        if not old: tone(x, [(10, 80), (70, 112), (120, 120), (100, 140), (20, 116)], L.shade(mixc(SK, '#3a3040', .5)), .35)
    shape(x, [(-120, 30), (-132, -60), (-96, -146), (-12, -182), (70, -164), (116, -104), (124, -50), (150, -10), (136, 10), (150, 44), (140, 60), (138, 96), (114, 134, 1), (64, 142), (14, 120, 1), (-50, 98), (-102, 72)], SK, sh=18, rim=9, lw=5, inner=skin_in)
    shape(x, [(-34, -22), (-8, -34), (16, -14), (8, 24), (-16, 34), (-36, 10)], SK, sh=7, rim=3, lw=4.4); ink(x, [(-20, -10), (0, -16), (2, 10), (-14, 18)], 4.4)
    bf = sway(0, 100, 5, t, 1.3, .012, 1.4, 170, seed=2, wind=-wind)
    if old:
        shape(x, [(-8, 30, 1), (20, 70), (70, 80), (110, 66), (146, 70), (150, 90, 1), (140, 120), (136, 190), (100, 240, 1), (50, 220), (10, 170), (-20, 110)], BEARD_C, f=bf, sh=12, rim=6, lw=4.6)
    else:
        shape(x, [(112, 106), (138, 102), (142, 140), (136, 176), (130, 210, 1), (122, 186), (114, 212, 1), (108, 186), (100, 198, 1), (98, 150), (100, 122)], BEARD_C, f=bf, sh=8, rim=5, lw=4.2)
    if x.mode == 'full':
        if o > .06: shape(x, [(118, 84, 1), (138, 78), (146, 84, 1), (144, 94 + 24 * o), (124, 100 + 26 * o)], '#3a0c14', sh=0, lw=4, outer=False)
        else: ink(x, [(116, 90), (134, 88), (146, 86)], 5)
    if x.mode == 'outer': return
    ey = -12; lh = 15 * lid
    def eye(cc, p):
        cc.drawCircle(106, ey + 1, 10, P(L.ink)); cc.drawCircle(106, ey + 1, 8, P(mixc('#b88a24', '#ff8a1f', hot))); cc.drawCircle(107, ey + 1, 3.8, P('#120809')); cc.drawCircle(104, ey - 2, 2.4, P('#ffffff'))
    shape(x, [(80, ey + 5, 1), (98, ey - lh * .7), (120, ey - 2 - lh * .2, 1), (114, ey + lh * .5), (96, ey + lh * .55)], '#ece0c8', sh=0, lw=3, inner=eye)
    ink(x, [(74, ey + 7), (98, ey - lh * .8), (124, ey - 3 - lh * .2)], 7, t0=.3)
    if hot > .05: glow(c, 106, ey, 56, '#ff7a1a', .6 * hot)
    shape(x, [(140, -28 + 8 * angry, 1), (118, -40 + 6 * angry), (74, -48 - 4 * angry), (52, -40 - 8 * angry, 1), (66, -60 - 6 * angry), (92, -64, 1), (122, -54 + 4 * angry), (142, -42 + 8 * angry, 1)], BEARD_C, sh=5, rim=3, lw=3.6)
    ink(x, [(150, -10), (158, 30), (150, 50), (138, 52)], 5)


def use_v3(era='greek'):
    global ERA
    ERA = era
    cast.warrior_head = kratos_head; cast2.warrior_head = kratos_head; cast2.head_side = kratos_side
