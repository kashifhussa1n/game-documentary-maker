"""Western cast v2 for the RDR2 (Arthur Morgan) video. Original designs in the channel's ink-and-cel style, not game assets.
Every character has its own build, face, hair, facial hair, pose and prop.
Conventions as cast3: draw into a Ctx x (x.c, x.L, x.mode 'outer'/'full'); full figures stand with feet at (0,0)
(~670 tall at H=1); heads use a skull-centre frame (0,0), top of head -180, chin ~150.
CAST[name] = (label, role, draw(x, t, **over)).   (v1 kept in west_v1.py)"""
import math
from cast3 import *
from cast3 import robed
from ink2d import stroke

def _g(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))

# SIMPLE = True: paper-white skin and simple black features (dot eyes, bold brows, small mouth), detailed clothes and hair.
SIMPLE = False
PAPER = '#f6f3ec'
SIMPLE_HEAD = 1.2     # heads a bit bigger in the simple style
SFACES = {   # rounder versions of FACES for the simple style
    'square': (114, 110, 84, 66, 148), 'long': (106, 98, 98, 50, 162), 'round': (118, 112, 80, 72, 144),
    'gaunt': (106, 90, 94, 44, 156), 'oval': (110, 100, 88, 56, 150), 'heart': (110, 92, 84, 42, 146),
    'kid': (114, 108, 78, 66, 140), 'broad': (120, 114, 86, 70, 150), 'pointed': (108, 88, 94, 34, 158),
}


def _simple_face(x, eyes, kid, fem, lid, angry, sad, smile, smirk, o, teeth, look, es, mw, my, age, sick, cough, nose, brow, brow_in):
    """expressive minimal face: black oval eyes, thick brows, a small mouth line"""
    c, L = x.c, x.L
    INK = L.ink
    ry0 = {'narrow': 9, 'squint': 6, 'hooded': 11, 'sleepy': 8, 'wide': 17, 'round': 16, 'kid': 18, 'almond': 13}.get(eyes, 14)
    if kid: ry0 = max(ry0, 16)
    ry = (ry0 + 2) * lid * (1 - .25 * angry); rx = 11 if not kid else 13
    es2 = es - 2
    for s in (-1, 1):
        ex, ey = s * es2 + look[0] * 6, 6 + look[1] * 4
        if cough > .5 or ry < 5:      # shut eyes: a curved line
            ink(x, [(ex - 14, ey + 2), (ex, ey - 4 if cough > .5 else ey + 4), (ex + 14, ey + 2)], 6)
        else:
            c.drawOval(skia.Rect(ex - rx, ey - ry, ex + rx, ey + ry), P(INK))
            if sad > .4 or sick > .5: ink(x, [(ex - 12, ey + ry + 10), (ex + 12, ey + ry + 10)], 3, a=.35)   # tired lower lid
        # brows: thick black strokes that carry the expression
        bx = s * es2
        by = 6 - ry0 - 18 - 4 * brow
        inner = (bx - s * 22, by + 14 * angry - 10 * sad + brow_in)
        outer = (bx + s * 24, by - 8 * angry + 8 * sad)
        ink(x, [inner, ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - 3), outer], 6 + 4 * brow, t0=.9, t1=.5)
    if nose in ('big', 'hook', 'broad'):
        ink(x, [(4, 40), (12, 52), (2, 58)], 4, a=.6)
    my2 = my - 6
    if o > .05 or teeth > 0:
        oo = max(o, .3)
        pts = [(-mw * .7, my2 - 4 * smile), (0, my2 - 6), (mw * .7, my2 - 4 * smile - 8 * smirk), (mw * .4, my2 + 10 + 22 * oo), (0, my2 + 14 + 24 * oo), (-mw * .4, my2 + 10 + 22 * oo)]
        shape(x, pts, '#2a1416', sh=0, rim=0, lw=4, inner=lambda cc, p: tone(x, [(-mw, my2 - 10), (mw, my2 - 10), (mw, my2 + 2), (-mw, my2 + 2)], '#ffffff', .95) if teeth else None)
    else:
        cyv = 9 * smile - 9 * sad
        w_ = mw * .55
        ink(x, [(-w_, my2 - cyv * .6 + 2 * smirk), (0, my2 + cyv * .5), (w_, my2 - cyv * .6 - 12 * smirk)], 5)
    for k in range(int(2 * age)):
        ink(x, [(-30, -96 + k * 14), (30, -98 + k * 14)], 3, a=.35)


# ================================================================================== hats
def hat(x, kind, colr='#4a3426', band='#2a1c14', tilt=0.):
    L, c = x.L, x.c
    c.save(); c.rotate(math.degrees(tilt))
    if kind == 'gambler':     # low flat crown, wide flat brim
        crown = [(-100, -116), (-98, -212, 1), (-50, -226), (0, -216), (50, -226), (98, -212, 1), (100, -116)]
        brim = [(-228, -112, 1), (-150, -136), (0, -142), (150, -136), (228, -112, 1), (150, -104), (0, -100), (-150, -104)]
        bandp = [(-100, -150), (100, -150), (100, -128), (-100, -128)]
    elif kind in ('cowboy', 'straw'):
        crown = [(-94, -100), (-102, -206), (-74, -252), (-30, -246), (0, -254), (30, -246), (74, -252), (102, -206), (94, -100)]
        brim = [(-236, -160, 1), (-196, -122), (-110, -112), (0, -110), (110, -112), (196, -122), (236, -160, 1), (222, -106), (120, -90), (0, -88), (-120, -90), (-222, -106)]
        bandp = [(-98, -150), (98, -150), (96, -124), (-96, -124)]
    elif kind == 'tall':     # tall crown, flat brim (Micah)
        crown = [(-92, -100), (-96, -250), (-60, -288), (0, -280), (60, -288), (96, -250), (92, -100)]
        brim = [(-250, -118, 1), (-120, -130), (0, -132), (120, -130), (250, -118, 1), (230, -100), (0, -94), (-230, -100)]
        bandp = [(-96, -150), (96, -150), (94, -124), (-94, -124)]
    elif kind == 'bowler':
        crown = [(-98, -116), (-104, -186), (-72, -246), (0, -262), (72, -246), (104, -186), (98, -116)]
        brim = [(-150, -124, 1), (-80, -132), (0, -134), (80, -132), (150, -124, 1), (156, -104), (0, -108), (-156, -104)]
        bandp = [(-102, -150), (102, -150), (100, -126), (-100, -126)]
    elif kind == 'slouch':   # soft, dented, brim dipping at the front
        crown = [(-96, -104), (-100, -196), (-60, -236), (0, -228), (60, -240), (100, -200), (96, -104)]
        brim = [(-210, -128, 1), (-120, -132), (0, -126), (120, -132), (210, -128, 1), (180, -104), (0, -84), (-180, -104)]
        bandp = [(-98, -146), (98, -146), (96, -124), (-96, -124)]
    else:                    # 'cap': flat newsboy cap
        crown = [(-120, -104), (-118, -170), (-70, -212), (20, -218), (100, -198), (140, -150), (130, -108)]
        brim = [(-30, -122), (60, -130), (150, -124), (178, -104), (120, -94), (-24, -100)]
        bandp = None
    inner = (lambda cc, p: tone(x, bandp, L.base(band), .95)) if bandp else None
    if kind == 'straw':
        inner = lambda cc, p: [ink(x, [(-90, -140 - k * 24), (0, -146 - k * 24), (90, -140 - k * 24)], 3, a=.35) for k in range(5)]
    shape(x, crown, colr, sh=12, rim=7, lw=4.6, inner=inner)
    shape(x, brim, colr, sh=8, rim=6, lw=4.6)
    if kind in ('cowboy', 'tall', 'gambler') and x.mode == 'full':   # crease on the crown
        ink(x, [(0, -246 if kind != 'gambler' else -214), (4, -200), (0, -160)], 3.4, a=.45)
    c.restore()


# ================================================================================== faces
FACES = {   # cheek half-width, jaw half-width, jaw y, chin half-width, chin y
    'square': (110, 106, 98, 54, 158), 'long': (98, 88, 118, 38, 182), 'round': (114, 108, 86, 66, 152),
    'gaunt': (96, 78, 112, 32, 172), 'oval': (100, 90, 96, 40, 156), 'heart': (98, 76, 94, 26, 150),
    'kid': (98, 94, 80, 54, 140), 'broad': (118, 112, 100, 60, 160), 'pointed': (100, 74, 104, 18, 172),
}
EYES = {   # opening height, half-width, outer-corner lift
    'normal': (14, 26, 0), 'narrow': (8, 28, 1), 'wide': (19, 25, 0), 'hooded': (10, 26, -3), 'squint': (6, 25, 2),
    'round': (17, 22, 0), 'almond': (11, 28, 5), 'sleepy': (8, 26, -4), 'kid': (20, 24, 0),
}


def _hair_back(x, style, hc, fw, cy, f):
    if style in ('long', 'lank', 'loose'):
        ln = 230 if style != 'loose' else 270
        shape(x, [(-fw - 12, -60), (-fw - 30, 80), (-fw - 36, ln - 20), (-fw + 4, ln), (-fw + 30, 120), (0, 60), (fw - 30, 120), (fw - 4, ln), (fw + 36, ln - 20), (fw + 30, 80), (fw + 12, -60), (0, -192)],
              hc, f=f, sh=16, rim=7, lw=4.6,
              inner=lambda cc, p: [ink(x, [(s * (fw - 6 + k * 12), 30), (s * (fw + 2 + k * 12), 130), (s * (fw - 16 + k * 14), ln - 16)], 3.4, f=f, a=.5) for k in range(3) for s in (-1, 1)])
    elif style in ('slick', 'collar'):
        lo = 70 if style == 'collar' else 20
        shape(x, [(-fw - 2, -80), (-fw - 6, lo - 20), (-fw + 10, lo), (fw - 10, lo), (fw + 6, lo - 20), (fw + 2, -80), (0, -60)], hc, sh=10, rim=5, lw=4.2)
    elif style == 'braids':
        for s in (-1, 1):
            q = [(s * (fw + 4), -20), (s * (fw + 16), 100), (s * (fw + 12), 230), (s * (fw + 6), 330)]
            shape(x, limb_pts(q, [46, 42, 38, 26]), hc, raw=True, f=f, sh=8, rim=5, lw=4.2,
                  inner=lambda cc, p, s=s: [ink(x, [(s * (fw - 10), 40 + k * 46), (s * (fw + 14), 54 + k * 46), (s * (fw + 30), 40 + k * 46)], 3.4, f=f, a=.7) for k in range(7)])
    elif style == 'hood':
        shape(x, [(-fw - 52, 200), (-fw - 64, 10), (-fw - 34, -120), (-50, -200), (30, -214, 1), (90, -180), (fw + 50, -100), (fw + 66, 20), (fw + 52, 200), (0, 230)], hc, f=f, sh=20, rim=10, lw=5.4)
    elif style == 'updo':
        for s in (-1, 1):   # curls at the temples
            shape(x, limb_pts([(s * (fw + 2), -40), (s * (fw + 14), 20), (s * (fw + 4), 80)], [26, 22, 14]), hc, raw=True, f=f, sh=6, rim=4, lw=4)


def _hair_front(x, style, hc, fw, t, f):
    L = x.L
    strands = lambda pts_list, a=.5: [ink(x, q, 3.4, f=f, a=a) for q in pts_list]
    if style == 'short':
        shape(x, [(-fw - 6, -30), (-fw - 2, -112), (-70, -170), (0, -190), (70, -170), (fw + 2, -112), (fw + 6, -30), (fw - 12, -74), (60, -128), (10, -138, 1), (-30, -120), (-fw + 16, -92)], hc,
              sh=10, rim=6, lw=4.4, inner=lambda cc, p: strands([[(k * 34 - 70, -170), (k * 34 - 60, -136)] for k in range(5)]))
    elif style == 'messy':
        shape(x, [(-fw - 8, -20), (-fw - 4, -112), (-80, -170), (-30, -194), (20, -182), (62, -198), (100, -160), (fw + 6, -100), (fw + 8, -20), (fw - 10, -66), (80, -108), (54, -94, 1),
                  (30, -124), (0, -104, 1), (-30, -128), (-60, -100, 1), (-fw + 10, -88)], hc, sh=10, rim=6, lw=4.4, n=4)
    elif style in ('slick', 'collar'):
        shape(x, [(-fw - 6, -20), (-fw - 4, -112), (-80, -172), (-10, -198), (70, -186), (fw + 2, -124), (fw + 6, -20), (fw - 8, -80), (84, -134), (40, -152), (-20, -148), (-80, -124), (-fw + 8, -70)], hc,
              sh=10, rim=7, lw=4.4, inner=lambda cc, p: (strands([[(-80 + k * 36, -150 + k * 4), (-20 + k * 34, -176), (40 + k * 26, -168)] for k in range(4)], .45),
                                                         tone(x, [(-60, -170), (10, -190), (40, -184), (-20, -170)], L.lit(hc), .5)))
        for s in (-1, 1):   # sideburns
            shape(x, [(s * (fw + 1), -60), (s * (fw + 2), 6), (s * (fw - 10), 8), (s * (fw - 12), -50)], hc, sh=4, rim=3, lw=3.4)
    elif style in ('long', 'lank', 'loose', 'bun', 'updo'):
        shape(x, [(-fw - 8, -10), (-fw - 6, -100), (-70, -166), (0, -190), (70, -166), (fw + 6, -100), (fw + 8, -10), (fw - 6, -70), (50, -130), (4, -150, 1), (-50, -130), (-fw + 6, -70)], hc,
              sh=10, rim=6, lw=4.4, inner=lambda cc, p: strands([[(k * 30 - 70, -160), (k * 30 - 60, -126), (k * 26 - 50, -98)] for k in range(5)]))
        if style == 'lank':
            for s in (-1, 1): shape(x, limb_pts([(s * (fw - 4), -100), (s * (fw + 4), 20), (s * (fw - 2), 120)], [30, 26, 14]), hc, raw=True, f=f, sh=6, rim=4, lw=4)
        if style in ('bun', 'updo'):
            r = 1.35 if style == 'updo' else 1.
            shape(x, [(-60 * r, -196), (-34 * r, -186 - 66 * r), (30 * r, -186 - 76 * r), (76 * r, -186 - 46 * r), (80 * r, -190), (30, -176), (-40, -180)], hc, sh=10, rim=6, lw=4.4)
    elif style in ('receding', 'bald'):
        for s in (-1, 1):
            top = -126 if style == 'receding' else -60
            shape(x, [(s * (fw - 14), top), (s * (fw + 10), top + 50), (s * (fw + 14), 30), (s * (fw - 2), 44), (s * (fw - 8), -20)], hc, sh=6, rim=4, lw=4)
        if style == 'receding':
            strands([[(-40 + k * 26, -150), (-30 + k * 26, -178)] for k in range(4)], .45)
        if x.mode == 'full': tone(x, [(-50, -166), (10, -178), (40, -168), (-10, -156)], '#ffffff', .25)
    elif style == 'tuft':
        shape(x, [(-fw - 6, -40), (-fw, -110), (-80, -150), (-70, -186, 1), (-40, -164), (-20, -200, 1), (10, -172), (40, -204, 1), (60, -170), (96, -184, 1), (fw, -120), (fw + 6, -40),
                  (fw - 14, -84), (50, -116, 1), (20, -98), (-10, -118, 1), (-40, -100), (-74, -112, 1), (-fw + 12, -70)], hc, sh=10, rim=6, lw=4.4, n=4)
    elif style == 'kid':
        shape(x, [(-fw - 6, -40), (-fw, -110), (-60, -172), (0, -190), (60, -172), (fw, -110), (fw + 6, -40), (fw - 16, -82), (40, -112, 1), (20, -96), (-10, -114, 1), (-40, -96), (-70, -110, 1), (-fw + 12, -70)],
              hc, sh=10, rim=6, lw=4.4, n=4)
    elif style == 'braids':
        shape(x, [(-fw - 6, -10), (-fw - 2, -104), (-70, -166), (0, -188), (70, -166), (fw + 2, -104), (fw + 6, -10), (fw - 8, -70), (40, -134), (0, -146, 1), (-40, -134), (-fw + 8, -70)], hc,
              sh=10, rim=6, lw=4.4, inner=lambda cc, p: strands([[(0, -186), (0, -150)]], .6))


def _beard_pts(fw, jw, jy, cw, cy, my, mw, ext):
    outer = [(-fw - 2, -14), (-jw - 6, jy + 4), (-cw - 14, cy + ext * .7), (0, cy + ext), (cw + 14, cy + ext * .7), (jw + 6, jy + 4), (fw + 2, -14)]
    inner = [(fw - 22, 20), (mw + 26, my + 2), (mw * .6, my + 28), (0, my + 32), (-mw * .6, my + 28), (-mw - 26, my + 2), (-fw + 22, 20)]
    return outer + inner


def whead(x, t, skin='#e0b08a', hair='#3a2418', style='short', face='square', fw=None, eyes='normal', eye='#6a4a2a', es=42,
          brow=1., browc=None, brow_in=0., nose='straight', mw=30, smile=0., smirk=0., o=0., teeth=0., sad=0., angry=0., age=0.,
          kid=False, fem=False, look=(0., 0.), lid=1., ears=1., freckles=0., beard=None, beardc=None, stub=0., mous=None, mousc=None,
          scars=0., specs=False, coif=False, sick=0., cough=0., hat_=None, hatc='#4a3426', band='#2a1c14', hat_tilt=0., wind=.3, intense=0.):
    """one head: face shape + eyes + brows + nose + mouth + hair + facial hair + hat. All features are parameters,
    so every character gets a different face."""
    c, L = x.c, x.L
    if SIMPLE:
        skin = PAPER; ears = 0
    fw0, jw, jy, cw, cy = (SFACES if SIMPLE else FACES)[face]
    fw = fw or fw0
    f = sway(0, -100, 8, t, 1.1, .008, 1.3, 220, seed=11, wind=wind)
    my = 92 + (cy - 156) * .45
    hc = hair; bc = beardc or hair; brc = browc or mixc(hair, '#000000', .25)
    _hair_back(x, style, hc, fw, cy, f)
    if style not in ('hood', 'long', 'lank', 'loose') and ears:
        for s in (-1, 1):
            e = ears
            shape(x, [(s * (fw - 6), -34), (s * (fw + 20 * e), -46 * e), (s * (fw + 28 * e), -6), (s * (fw + 16 * e), 30), (s * (fw - 6), 24)], skin, sh=5, lw=4,
                  inner=lambda cc, p, s=s: ink(x, [(s * (fw + 6), -24), (s * (fw + 14), -4), (s * (fw + 6), 14)], 3, a=.5))
    sq = 1 if face in ('square', 'broad') else 0
    sk = [(-fw - 4, -10), (-fw, -96), (-fw * .72, -154), (0, -180), (fw * .72, -154), (fw, -96), (fw + 4, -10), (fw * .97, 46),
          (jw, jy, sq), (cw, cy - 8), (0, cy), (-cw, cy - 8), (-jw, jy, sq), (-fw * .97, 46)]
    D = L.shade(skin)
    def fin(cc, p):
        tone(x, [(fw * .25, -150), (fw + 10, -100), (fw + 10, 40), (jw, jy), (cw, cy), (fw * .4, 120), (fw * .62, 20), (fw * .5, -80)], D, .14 if SIMPLE else .32)   # shadow side
        tone(x, [(-fw, cy - 40), (fw, cy - 40), (cw, cy), (-cw, cy)], D, .07 if SIMPLE else .25)
        if (fem or kid) and not SIMPLE:
            for s in (-1, 1): cc.drawCircle(s * 62, 46, 24, P('#e07a6a', .2 if fem else .26))
        if face in ('gaunt', 'pointed') or sick > 0:
            for s in (-1, 1): tone(x, [(s * 56, 36), (s * (fw - 4), 10), (s * (fw - 10), 90), (s * 60, 112)], D, .3 + .2 * sick)
        if stub > 0:
            tone(x, _beard_pts(fw, jw, jy, cw, cy, my, mw, -8), L.base(mixc(bc, '#000000', .2)), (.2 if SIMPLE else .32) * stub)
            tone(x, [(-mw - 18, my - 30), (mw + 18, my - 30), (mw + 6, my - 12), (-mw - 6, my - 12)], L.base(mixc(bc, '#000000', .2)), .3 * stub)
        if freckles > 0 and not SIMPLE:
            for k in range(14):
                a_ = k * 2.4; r_ = 20 + 30 * ((k * 7) % 5) / 5
                for s in (-1, 1): cc.drawCircle(s * (60 + math.cos(a_) * r_ * .7), 34 + math.sin(a_) * r_ * .4, 3.2, P(L.base('#a8603a'), .55 * freckles))
        cc.drawRect(skia.Rect(-220, -220, 220, 180), linear(0, -200, 0, 40, [('#fff6e2', .18), ('#000000', 0.)]))
        for k in range(int(3 * age)):
            ink(x, [(-50, -104 + k * 15), (0, -110 + k * 15), (50, -104 + k * 15)], 3, a=.45)
        if age > .3:
            for s in (-1, 1): ink(x, [(s * (mw + 2), my - 52), (s * (mw + 16), my - 20), (s * (mw + 14), my + 6)], 3.4, a=.5 * age)
        if sick > 0:
            for s in (-1, 1): tone(x, [(s * 16, 8), (s * 42, 22), (s * 72, 6), (s * 66, 30), (s * 30, 34)], L.base('#4a2a3a'), .5 * sick)
        if scars > 0:   # wolf scars, his left cheek (viewer's right)
            for (a_, b_, d_) in (((70, -30), (92, 30), (98, 86)), ((48, 0), (64, 56), (72, 112)), ((92, -56), (112, -6), (116, 30))):
                ink(x, [a_, b_, d_], 6.5, c=L.base('#9a4236'), a=.9 * scars, t0=.25, t1=.1)
    shape(x, sk, skin, inner=fin, sh=16, rim=8, lw=5)
    _hair_front(x, style, hc, fw, t, f)
    if x.mode == 'outer':
        if hat_: hat(x, hat_, hatc, band, hat_tilt)
        return
    if SIMPLE:
        _simple_face(x, eyes, kid, fem, lid, angry, sad, smile, smirk, o, teeth, look, es, mw, my, age, sick, cough, nose, brow, brow_in)
    else:
        # ---- eyes + brows
        eh0, ew, lift = EYES['kid' if kid and eyes == 'normal' else eyes]
        for s in (-1, 1):
            ex, ey = s * es, -6
            eh = eh0 * lid * (1 - .3 * angry)
            inner_x, outer_x = ex - s * ew, ex + s * ew
            e = [(inner_x, ey + 2, 1), (ex - s * ew * .3, ey - eh), (ex + s * ew * .5, ey - eh * .85 - lift), (outer_x, ey - lift + 4 * sad, 1),
                 (ex + s * ew * .4, ey + eh * .5 + 2), (ex - s * ew * .3, ey + eh * .55 + 2)]
            ir = (15 if kid else 12) if eh0 > 9 else 11
            ix, iy = ex + look[0] * 9, ey + look[1] * 5 - (2 if eh < 9 else 0)
            def ei(cc, p, ix=ix, iy=iy, ir=ir):
                cc.drawCircle(ix, iy, ir, P(L.ink)); cc.drawCircle(ix, iy, ir - 2.4, P(L.base(eye)))
                cc.drawCircle(ix, iy, ir * .45, P('#120809')); cc.drawCircle(ix - ir * .32, iy - ir * .34, ir * .26, P('#ffffff'))
                cc.drawRect(skia.Rect(ix - 40, iy - 40, ix + 40, iy - ir * .3), P(L.shade('#f2ead8'), .35))   # lid shadow on the eyeball
            if cough > .5:
                ink(x, [(inner_x, ey + 2), (ex, ey - 4), (outer_x, ey + 4)], 6)
            else:
                shape(x, e, '#f2ead8', inner=ei, sh=0, lw=3)
                ink(x, e[:4], 7 if not fem else 6.5, t0=.25, t1=.35)
                if fem and not kid: ink(x, [(outer_x - s * 4, ey - eh * .8 - lift), (outer_x + s * 10, ey - eh * 1.2 - lift)], 3.4)
                if eyes in ('hooded', 'sleepy') or age > .5:
                    ink(x, [(inner_x + s * 4, ey - eh - 7), (ex, ey - eh - 11), (outer_x, ey - eh - 4 - lift)], 3.4, a=.6)
                if age > .4 or sick > .3:
                    ink(x, [(ex - s * 14, ey + eh * .6 + 10), (ex + s * 4, ey + eh * .6 + 13), (ex + s * 18, ey + eh * .6 + 8)], 3, a=.45)
                if age > .6:
                    for k in range(2): ink(x, [(outer_x + s * 6, ey - 6 + k * 10), (outer_x + s * 20, ey - 10 + k * 14)], 2.6, a=.45)
            bw = (6 + 9 * brow) if not fem else (4 + 3 * brow)
            by = ey - eh - 16
            bp = [(ex - s * 26, by + 12 * angry - 7 * sad + brow_in), (ex - s * 2, by - 10 + 2 * angry - 3 * sad), (ex + s * 30, by - 4 - 6 * angry + 10 * sad)]
            ink(x, bp, bw, c=L.base(brc), t0=.7, t1=.15)
        if intense > 0:
            for s in (-1, 1): tone(x, [(s * 14, -30), (s * (es + 30), -36), (s * (es + 34), -14), (s * 14, -14)], L.shade(skin), .35 * intense)
        # ---- nose
        if nose == 'straight':
            ink(x, [(6, -8), (10, 28), (14, 44), (4, 52), (-8, 48)], 4.6)
        elif nose == 'long':
            ink(x, [(6, -16), (9, 36), (13, 58), (2, 66), (-10, 60)], 4.6)
        elif nose == 'hook':
            ink(x, [(2, -12), (18, 10), (22, 36), (14, 54), (0, 58), (-10, 50)], 5)
        elif nose == 'big':
            ink(x, [(8, -10), (10, 20)], 4.4)
            shape(x, [(-28, 32), (-24, 54), (0, 64), (24, 54), (28, 32), (14, 16), (-14, 16)], skin, sh=8, rim=3, lw=4.4)
        elif nose == 'broad':
            ink(x, [(6, -6), (8, 26)], 4.2, a=.8)
            for s in (-1, 1): ink(x, [(s * 32, 36), (s * 26, 52), (s * 10, 50)], 4.6)
            ink(x, [(-12, 56), (0, 60), (12, 56)], 4.2)
        elif nose == 'button':
            ink(x, [(-8, 34), (2, 42), (12, 34)], 4.2)
        elif nose == 'thin':
            ink(x, [(4, -10), (8, 36), (10, 48), (0, 52)], 4)
        tone(x, [(8, -6), (18, 40), (22, 52), (10, 54)], L.shade(skin), .35)
        # ---- mouth
        if o > .05 or teeth > 0:
            oo = max(o, .25)
            mpts = [(-mw * .9, my - 6 * smile, 1), (0, my - 6 - 4 * smile), (mw * .9, my - 6 * smile - 8 * smirk, 1), (mw * .6, my + 10 + 26 * oo), (0, my + 14 + 30 * oo), (-mw * .6, my + 10 + 26 * oo)]
            def mi(cc, p):
                tone(x, [(-mw * .5, my + 14 + 20 * oo), (mw * .5, my + 14 + 20 * oo), (0, my + 34 + 30 * oo)], L.base('#c45a5a'))
                if teeth: tone(x, [(-mw, my - 12), (mw, my - 12), (mw, my + 4), (-mw, my + 4)], '#f4eee0', .95)
            shape(x, mpts, '#4a1418', sh=0, lw=4, inner=mi)
        else:
            cyv = 10 * smile - 10 * sad
            ink(x, [(-mw, my - cyv * .6 + 3 * smirk), (0, my + cyv * .5), (mw, my - cyv * .6 - 14 * smirk)], 5)
            ink(x, [(-mw * .4, my + 15), (0, my + 18), (mw * .4, my + 15)], 3, a=.4)
    # ---- facial hair
    if beard in ('short', 'full', 'goatee'):
        ext = {'short': 34, 'full': 70, 'goatee': 40}[beard]
        pts = _beard_pts(fw, jw, jy, cw, cy, my, mw, ext) if beard != 'goatee' else \
            [(-mw - 6, my + 10), (-mw - 2, cy + 20), (0, cy + ext), (mw + 2, cy + 20), (mw + 6, my + 10), (mw * .5, my + 26), (0, my + 30), (-mw * .5, my + 26)]
        shape(x, pts, bc, sh=8, rim=4, lw=4.2,
              inner=lambda cc, p: [ink(x, [(k * 24 - 84, cy - 30), (k * 24 - 80, cy + 4), (k * 18 - 60, cy + ext * .8)], 3, a=.4) for k in range(8)])
    if beard == 'mutton':
        for s in (-1, 1):
            shape(x, [(s * (fw + 2), -50), (s * (fw + 6), 40), (s * jw, jy + 6), (s * (mw + 18), my + 14), (s * (mw + 30), my - 20), (s * (fw - 28), 30), (s * (fw - 18), -50)], bc, sh=6, rim=4, lw=4)
    if mous:
        mc = mousc or bc
        for s in (-1, 1):
            if mous == 'pencil':
                pts = [(s * 2, my - 26), (s * 40, my - 26), (s * (mw + 30), my - 10, 1), (s * 40, my - 18), (s * 2, my - 18)]
            elif mous == 'walrus':
                pts = [(0, my - 38), (s * 50, my - 38), (s * (mw + 44), my - 10), (s * (mw + 44), my + 16, 1), (s * 50, my + 8), (s * 20, my + 6), (0, my + 4)]
            elif mous == 'full':
                pts = [(0, my - 36), (s * 50, my - 36), (s * (mw + 34), my - 12), (s * (mw + 40), my + 12, 1), (s * 60, my), (s * 24, my - 6), (0, my - 8)]
            else:  # 'droop' horseshoe
                pts = [(s * 2, my - 32), (s * 46, my - 30), (s * (mw + 18), my - 2), (s * (mw + 20), my + 44, 1), (s * (mw + 4), my + 8), (s * 30, my - 12), (s * 2, my - 16)]
            shape(x, pts, mc, sh=0, rim=2, lw=3.2, inner=lambda cc, p, s=s: [ink(x, [(s * (10 + k * 14), my - 30), (s * (16 + k * 16), my - 8)], 2.6, a=.35) for k in range(3)])
    if specs:
        for s in (-1, 1):
            c.drawCircle(s * es, -6, 30, P('#dff0ff', .16))
            c.drawCircle(s * es, -6, 30, stroke(L.ink, 4.6))
        ink(x, [(-es + 28, -12), (0, -18), (es - 28, -12)], 4.4, t0=.6, t1=.6)
        for s in (-1, 1): ink(x, [(s * (es + 30), -10), (s * (fw + 4), -20)], 4, t0=.6, t1=.6)
    if coif:
        shape(x, [(-fw - 4, -50), (-fw + 6, -134), (0, -170), (fw - 6, -134), (fw + 4, -50), (fw - 22, -84), (0, -104), (-fw + 22, -84)], '#f2eee6', sh=6, rim=4, lw=4)
        shape(x, [(-fw - 6, 30), (-jw + 10, jy + 50), (0, cy + 30), (jw - 10, jy + 50), (fw + 6, 30), (fw + 20, 110), (fw - 10, 206), (0, 232), (-fw + 10, 206), (-fw - 20, 110)], '#f2eee6', sh=8, rim=4, lw=4)
    if hat_:
        hat(x, hat_, hatc, band, hat_tilt)


# ================================================================================== props (hold callables: (x, hand, ang))
def p_book(col_='#6a2a24', w=90, h=120, ang=0.):
    def f(x, Hd, a):
        x.c.save(); x.c.translate(Hd[0], Hd[1] - 20); x.c.rotate(ang)
        shape(x, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], col_, sh=6, rim=4, lw=4.2,
              inner=lambda cc, p: (tone(x, [(-w / 2 + 8, -h / 2), (-w / 2 + 16, -h / 2), (-w / 2 + 16, h / 2), (-w / 2 + 8, h / 2)], x.L.lit(col_), .6),
                                   tone(x, [(-10, -20), (30, -20), (30, -12), (-10, -12)], x.L.base('#d8b060'), .8)))
        x.c.restore()
    return f


def p_stick(length, w, col_, end=None, ang0=None):
    """a straight prop from the hand: cane, ladle..."""
    def f(x, Hd, a):
        aa = a if ang0 is None else ang0
        tip = (Hd[0] + math.cos(aa) * length, Hd[1] + math.sin(aa) * length)
        back = (Hd[0] - math.cos(aa) * 30, Hd[1] - math.sin(aa) * 30)
        shape(x, limb_pts([back, _g(back, tip, .5), tip], [w, w, w * .9]), col_, raw=True, sh=5, rim=3, lw=4)
        if end: end(x, tip, aa)
    return f


def _ladle_end(x, tip, a):
    shape(x, [(tip[0] - 30, tip[1] - 6), (tip[0] + 30, tip[1] - 6), (tip[0] + 22, tip[1] + 22), (tip[0], tip[1] + 30), (tip[0] - 22, tip[1] + 22)], '#9a9a9e', sh=6, rim=4, lw=4)


def p_bottle(col_='#3a5a2a'):
    def f(x, Hd, a):
        X0, Y0 = Hd
        shape(x, [(X0 - 20, Y0 + 10), (X0 - 22, Y0 + 80), (X0 + 22, Y0 + 80), (X0 + 20, Y0 + 10), (X0 + 8, Y0 - 10), (X0 + 8, Y0 - 50), (X0 - 8, Y0 - 50), (X0 - 8, Y0 - 10)], col_, sh=6, rim=5, lw=4,
              inner=lambda cc, p: tone(x, [(X0 - 18, Y0 + 30), (X0 + 18, Y0 + 30), (X0 + 18, Y0 + 56), (X0 - 18, Y0 + 56)], x.L.base('#d8c8a0'), .9))
    return f


def p_revolver():
    def f(x, Hd, a):
        x.c.save(); x.c.translate(*Hd); x.c.rotate(math.degrees(a))
        shape(x, [(0, -14), (110, -14), (110, 0), (30, 4), (20, 30), (-6, 40, 1), (-14, 30), (-2, 8)], '#4a4a52', sh=5, rim=4, lw=4)
        x.c.restore()
    return f


def p_rifle(ang0=None):
    def f(x, Hd, a):
        x.c.save(); x.c.translate(*Hd); x.c.rotate(math.degrees(a if ang0 is None else ang0))
        shape(x, [(-120, -10), (-40, -16), (60, -12), (320, -8), (320, 4), (60, 6), (-20, 26), (-120, 30, 1)], '#5a3a24', sh=6, rim=4, lw=4)
        shape(x, [(40, -16), (330, -12), (330, -2), (40, -4)], '#4a4a52', sh=3, rim=3, lw=3.6)
        x.c.restore()
    return f


def p_bow():
    def f(x, Hd, a):
        X0, Y0 = Hd
        ink(x, [(X0 + 30, Y0 - 260), (X0 - 10, Y0 - 130), (X0 - 20, Y0), (X0 - 10, Y0 + 130), (X0 + 30, Y0 + 260)], 14, c=x.L.base('#6a4a2a'), t0=.4, t1=.4)
        ink(x, [(X0 + 30, Y0 - 258), (X0 + 34, Y0 + 258)], 2.4, a=.8, t0=1, t1=1)
    return f


def p_coffeepot():
    def f(x, Hd, a):
        X0, Y0 = Hd[0], Hd[1] + 20
        shape(x, [(X0 - 50, Y0 - 50), (X0 + 10, Y0 - 60), (X0 + 24, Y0 + 50), (X0 - 64, Y0 + 50)], '#7a8a9a', sh=8, rim=5, lw=4,
              inner=lambda cc, p: tone(x, [(X0 - 40, Y0 - 40), (X0 - 30, Y0 - 40), (X0 - 40, Y0 + 40), (X0 - 50, Y0 + 40)], x.L.lit('#7a8a9a'), .6))
        shape(x, [(X0 - 50, Y0 - 30), (X0 - 90, Y0 - 50), (X0 - 96, Y0 - 44), (X0 - 56, Y0 - 14)], '#7a8a9a', sh=4, rim=3, lw=3.6)
    return f


def p_toyhorse():
    def f(x, Hd, a):
        X0, Y0 = Hd[0] + 10, Hd[1] - 30
        shape(x, [(X0 - 40, Y0), (X0 + 20, Y0), (X0 + 30, Y0 - 34), (X0 + 50, Y0 - 30), (X0 + 40, Y0 + 4), (X0 + 30, Y0 + 40), (X0 + 18, Y0 + 40), (X0 + 14, Y0 + 14),
                  (X0 - 26, Y0 + 14), (X0 - 30, Y0 + 40), (X0 - 42, Y0 + 40), (X0 - 46, Y0 + 6)], '#b07a44', sh=5, rim=3, lw=3.6)
    return f


def p_bag():
    def f(x, Hd, a):
        X0, Y0 = Hd
        shape(x, [(X0 - 60, Y0 + 20), (X0 + 60, Y0 + 20), (X0 + 70, Y0 + 110), (X0 - 70, Y0 + 110)], '#2a2228', sh=8, rim=5, lw=4.2,
              inner=lambda cc, p: tone(x, [(X0 - 6, Y0 + 30), (X0 + 6, Y0 + 30), (X0 + 6, Y0 + 44), (X0 - 6, Y0 + 44)], x.L.base('#c8a050'), .9))
        ink(x, [(X0 - 30, Y0 + 22), (X0, Y0 - 6), (X0 + 30, Y0 + 22)], 6, t0=.8, t1=.8)
    return f


def p_hanky():
    def f(x, Hd, a):
        X0, Y0 = Hd
        shape(x, [(X0 - 26, Y0 - 30), (X0 + 30, Y0 - 24), (X0 + 36, Y0 + 26), (X0 + 10, Y0 + 40), (X0 - 30, Y0 + 20)], '#ece6d8', sh=4, rim=3, lw=3.4)
    return f


def p_cigar():
    def f(x, Hd, a):
        X0, Y0 = Hd
        shape(x, limb_pts([(X0 + 10, Y0 - 20), (X0 + 40, Y0 - 34), (X0 + 70, Y0 - 46)], [12, 12, 11]), '#6a4024', raw=True, sh=3, rim=2, lw=3)
        if x.mode == 'full': x.c.drawCircle(X0 + 70, Y0 - 46, 6, P('#ff8a3a', .9))
    return f


# ================================================================================== bodies
def cowpoke(x, t, shirt='#6a7a8a', pants='#4a4038', boots='#33201a', vest=None, coat=None, coat_len=.6, belt='#3a2418',
            gun=True, scarf=None, apron=None, skin='#e0b08a', head=dict(), hs=.64, sw=84, ww=None, H=1., leg=1., belly=0., hunch=0.,
            stance=1., hl=None, hr=None, hold_l=None, hold_r=None, nod=0., tilt=0., wind=.3, cuff=None, suspenders=None, arm=1., lean=0., over=''):
    """feet at (0,0). H scales the height, leg the leg length, sw the shoulders, ww the hips, belly bulges the middle,
    hunch drops the shoulders and the head. hl/hr: hand targets (None = at the sides). tilt/lean in radians."""
    c, L = x.c, x.L
    if SIMPLE: skin = PAPER; hs *= SIMPLE_HEAD
    ww = ww or sw * .78
    c.save(); c.rotate(math.degrees(lean))
    rf = breathe(-400 * H, t, .012, .4)
    hip = -300 * H * leg
    shy = hip - 150 * H + 18 * hunch
    ny = shy - 22 * H + 14 * hunch
    mid = (shy + hip) / 2
    bl = belly * 56
    hem = hip + (-hip - 30) * coat_len
    hl = hl or (-sw - 14, shy + 220 * H * arm)
    hr = hr or (sw + 14, shy + 220 * H * arm)
    fx = ww * .55 * stance + 8
    if coat:
        shape(x, [(-sw - 12, shy - 4), (sw + 12, shy - 4), (ww + bl + 30, hip), (ww + bl + 54, hem), (-ww - bl - 54, hem), (-ww - bl - 30, hip)],
              mixc(coat, '#000000', .25), f=rf, sh=10, rim=5, lw=4.6)
    for s in (-1, 1):
        kx = (ww * .5 + fx) * .5 + 10
        shape(x, [(s * 4, hip), (s * (ww + 4), hip), (s * (kx + 30), hip * .5), (s * (fx + 28), -56 * H), (s * (fx - 24), -56 * H), (s * (kx - 26), hip * .5)],
              pants, sh=14, rim=6, lw=4.6, inner=lambda cc, p, s=s, kx=kx: ink(x, [(s * ww * .5, hip + 30), (s * kx, hip * .5), (s * fx, -80 * H)], 3.2, a=.35))
        shape(x, [(s * (fx - 30), -84 * H), (s * (fx + 30), -84 * H), (s * (fx + 34), -24 * H), (s * (fx + 58), -12), (s * (fx + 56), 2), (s * (fx - 34), 2), (s * (fx - 32), -24 * H)], boots,
              sh=8, rim=5, lw=4.4, inner=lambda cc, p, s=s: tone(x, [(s * (fx - 30), -84 * H), (s * (fx + 30), -84 * H), (s * (fx + 30), -70 * H), (s * (fx - 30), -70 * H)], L.lit(boots), .5))
    shape(x, [(-34, ny + 26), (-30, ny - 50), (30, ny - 50), (34, ny + 26)], skin, f=rf, sh=8, lw=4.4)
    torso = [(-sw + 8, shy - 4), (-30, ny + 6), (30, ny + 6), (sw - 8, shy - 4), (sw + 10, shy + 70), (ww + bl + 8, mid + 20 + bl * .4), (ww + bl * .3, hip + 10),
             (-ww - bl * .3, hip + 10), (-ww - bl - 8, mid + 20 + bl * .4), (-sw - 10, shy + 70)]
    def sin_(cc, p):
        ink(x, [(0, ny + 10), (0, hip)], 3.4, f=rf, a=.5)
        for k in range(4): cc.drawCircle(*rf(8, ny + 40 + k * (hip - ny) / 4.6), 4.5, P(L.ink, .7))
        tone(x, [(sw * .3, shy), (sw + 20, shy + 40), (ww + bl + 20, hip), (ww * .3, hip)], L.shade(shirt), .35, f=rf)
        if belly: ink(x, [(-ww * .6, mid + 40), (0, mid + 64), (ww * .6, mid + 40)], 3.2, a=.4)
    shape(x, torso, shirt, f=rf, sh=16, rim=8, lw=5, inner=sin_)
    for s in (-1, 1):
        shape(x, [(s * 4, ny + 4), (s * 34, ny + 2), (s * 30, ny + 36, 1)], mixc(shirt, '#ffffff', .15), f=rf, sh=4, rim=2, lw=3.6)
    if suspenders:
        for s in (-1, 1): shape(x, [(s * (sw - 34), shy), (s * (sw - 18), shy), (s * (ww * .5 + 10), hip), (s * (ww * .5 - 6), hip)], suspenders, f=rf, sh=4, rim=2, lw=3.6)
    if apron:
        aw = ww * .72 + bl * .5
        shape(x, [(-ww * .6, mid - 30), (ww * .6, mid - 30), (aw, hip), (aw + 8, -140 * H), (-aw - 8, -140 * H), (-aw, hip)], apron, f=rf, sh=12, rim=6, lw=4.6,
              inner=lambda cc, p: [ink(x, [(-60 + k * 30, hip + 20), (-66 + k * 33, -140 * H)], 3, a=.3) for k in range(5)])
    if vest:
        for s in (-1, 1):
            shape(x, [(s * (sw - 6), shy), (s * 26, ny + 20), (s * 8, shy + 80), (s * 6, hip + 16, 1), (s * (ww + bl * .3 - 2), hip + 8), (s * (ww + bl + 6), mid + 20), (s * (sw + 8), shy + 70)],
                  vest, f=rf, sh=12, rim=6, lw=4.6, inner=lambda cc, p, s=s: ink(x, [(s * 30, mid), (s * 62, mid - 2)], 3.6, f=rf, a=.55))
        if x.mode == 'full':
            for k in range(4): c.drawCircle(*rf(-10, shy + 52 + k * (hip - shy - 60) / 4), 5, P(L.base('#d8b060')))
    bw_ = ww + bl * .35
    shape(x, [(-bw_ - 4, hip - 18), (bw_ + 4, hip - 18), (bw_ + 6, hip + 8), (-bw_ - 6, hip + 8)], belt, sh=4, rim=3, lw=4.2,
          inner=lambda cc, p: tone(x, [(-14, hip - 16), (14, hip - 16), (14, hip + 6), (-14, hip + 6)], L.base('#c8a050'), .95))
    if gun:
        shape(x, [(bw_ - 14, hip + 4), (bw_ + 20, hip + 4), (bw_ + 24, hip + 100 * H), (bw_ + 2, hip + 106 * H)], belt, sh=6, rim=4, lw=4.2)
        shape(x, [(bw_ - 8, hip - 30), (bw_ + 14, hip - 26), (bw_ + 18, hip + 6), (bw_ - 4, hip + 6)], '#5a4030', sh=4, rim=3, lw=3.8)
    if coat:
        for s in (-1, 1):
            shape(x, [(s * (sw + 12), shy - 4), (s * 36, ny + 8), (s * 30, shy + 68), (s * (ww * .5 + 10), hip), (s * (ww * .5 + 16), hem), (s * (ww + bl + 54), hem),
                      (s * (ww + bl + 30), hip), (s * (sw + 16), shy + 70)], coat, f=rf, sh=14, rim=7, lw=4.8,
                  inner=lambda cc, p, s=s: ink(x, [(s * 36, ny + 10), (s * 56, shy + 50), (s * 34, shy + 74)], 4, f=rf, a=.7))
    if scarf:
        shape(x, [(-36, ny + 8), (36, ny + 8), (26, ny + 30), (6, ny + 76, 1), (-6, ny + 76, 1), (-26, ny + 30)], scarf, f=rf, sh=6, rim=4, lw=4)
    sleeve = coat or shirt
    l1, l2 = 120 * H * arm, 116 * H * arm
    def arm_(S, Hd, s, hold):
        e = max((ik(S, Hd, l1, l2, 1), ik(S, Hd, l1, l2, -1)), key=lambda q: s * q[0] + .3 * q[1])
        shape(x, limb_pts([S, _g(S, e, .5), e, _g(e, Hd, .5), Hd], [58 * H, 53 * H, 48 * H, 44 * H, 40 * H]), sleeve, raw=True, f=rf, sh=12, rim=6, lw=4.8)
        ang = math.atan2(Hd[1] - e[1], Hd[0] - e[0])
        if cuff: tone(x, limb_pts([_g(e, Hd, .86), Hd], [42 * H, 40 * H]), L.base(cuff), .9, raw=True)
        if hold: hold(x, Hd, ang)
        fist(x, Hd[0], Hd[1], ang, .6 * H, skin)
    if 'l' not in over: arm_(rf(-sw, shy), hl, -1, hold_l)
    if 'r' not in over: arm_(rf(sw, shy), hr, 1, hold_r)
    hp = rf(0, ny - 4)
    c.save(); c.translate(hp[0], hp[1] - 150 * hs + nod * 8 + 20 * hunch); c.rotate(math.degrees(tilt)); c.scale(hs, hs)
    if callable(head): head(x)
    else: whead(x, t, **dict(dict(skin=skin, wind=wind), **head))
    c.restore()
    if 'l' in over: arm_(rf(-sw, shy), hl, -1, hold_l)   # arms drawn over the face (hand to mouth, drinking)
    if 'r' in over: arm_(rf(sw, shy), hr, 1, hold_r)
    c.restore()


def lady(x, t, dress='#5a6a8a', trim='#d8c8a0', skin='#ecc4a4', head=dict(), belt=None, apron=None, **k):
    """women in long dresses (robed body) with a whead"""
    if SIMPLE: skin = PAPER
    h = dict(dict(skin=skin, fem=True, style='bun', face='oval', nose='button', mw=24), **head)
    k.setdefault('hs', .64)
    if SIMPLE: k['hs'] *= SIMPLE_HEAD
    robed(x, t, robe=dress, trim=trim, skin=skin, belt=belt or mixc(dress, '#000000', .3), head=lambda xx: whead(xx, t, **h), **k)
    if apron:
        shape(x, [(-62, -316), (62, -316), (70, -200), (78, -70), (-78, -70), (-70, -200)], apron, sh=10, rim=5, lw=4.4,
              inner=lambda cc, p: [ink(x, [(-40 + k_ * 26, -290), (-46 + k_ * 30, -90)], 3, a=.25) for k_ in range(4)])


# ================================================================================== the cast
def _c(**base):
    def f(x, t, **over):
        a = dict(base); h = dict(a.pop('head', {})); h.update(over.pop('head', {})); a.update(over)
        return cowpoke(x, t, head=h, **a)
    return f


def _l(**base):
    def f(x, t, **over):
        a = dict(base); h = dict(a.pop('head', {})); h.update(over.pop('head', {})); a.update(over)
        return lady(x, t, head=h, **a)
    return f


ARTHUR_SKIN = '#d9a57c'
ARTHUR_HEAD = dict(hair='#5e4028', style='messy', face='square', eyes='narrow', eye='#7a8ea0', brow=1.2, angry=.25, intense=.6, nose='straight',
                   beard='short', mous='full', beardc='#6a482c', hat_='gambler', hatc='#3e2c20', band='#22160e', look=(.2, 0.), mw=30)
JOHN_HEAD = dict(hair='#241812', style='long', face='long', eyes='hooded', eye='#5a4a3a', brow=.9, sad=.15, nose='long', stub=1., scars=1.,
                 hat_='cowboy', hatc='#2e2620', band='#4a2a1a', look=(-.25, 0.), mw=26)

CAST = {
    # ---- the gang
    'arthur': ('ARTHUR MORGAN', 'you', _c(skin=ARTHUR_SKIN, shirt='#4e5e72', vest='#5a3e2a', pants='#4a4038', sw=100, ww=78, H=1.06, stance=1.4,
               hl=(-58, -324), hr=(58, -324), head=ARTHUR_HEAD)),
    'dutch': ('DUTCH VAN DER LINDE', 'the man with a plan', _c(skin='#dca882', shirt='#ece4d2', vest='#5a1c24', pants='#26222a', coat='#2a2630', coat_len=.42, cuff='#ece4d2',
              sw=86, ww=62, H=1.05, leg=1.06, hr=(36, -420), hold_r=p_cigar(), hl=(-96, -330), tilt=-.05,
              head=dict(hair='#151012', style='slick', face='long', eyes='hooded', eye='#3a2a1a', brow=1.1, brow_in=-4, nose='long', mous='pencil', smile=.6, mw=28,
                        look=(.4, -.1), age=.3))),
    'hosea': ('HOSEA MATTHEWS', 'the con man who found you', _c(skin='#e2b896', shirt='#d8ccb0', vest='#6a5a3a', coat='#6a4a32', coat_len=.4, pants='#4a3a2e', gun=False,
              sw=74, ww=56, H=1.02, leg=1.08, hunch=.5, hr=(110, -310), hold_r=p_stick(300, 18, '#4a3020', ang0=math.pi / 2 - .05), hl=(-40, -390), hold_l=p_book('#3a4a3a', 80, 104),
              head=dict(hair='#c0b8ac', style='receding', face='gaunt', eyes='hooded', eye='#5a6a6a', brow=.7, browc='#b8b0a4', nose='hook', beard='short', mous='full',
                        beardc='#c8c0b4', age=1., smile=.55, look=(-.3, 0.), mw=26, ears=1.2))),
    'john': ('JOHN MARSTON', 'the little brother', _c(skin='#dcae88', shirt='#3e4e62', pants='#5a4a3a', coat='#4a3a2c', coat_len=.5, scarf='#6a2a24', sw=82, ww=60,
             H=.99, hr=(100, -300), head=JOHN_HEAD)),
    'micah': ('MICAH BELL', 'the rat', _c(skin='#eec6a6', shirt='#c8b48a', vest='#3a3a44', coat='#8a7a5a', coat_len=.86, pants='#3a3430', sw=78, ww=60, H=.96, stance=1.3,
              hl=(-70, -300), hr=(80, -296), lean=.03,
              head=dict(hair='#d4b472', style='lank', face='pointed', eyes='squint', eye='#7a8a6a', brow=.6, angry=.2, nose='thin', mous='droop', mousc='#c8a060',
                        smirk=1., smile=.3, mw=30, hat_='tall', hatc='#26222a', band='#5a4a3a', hat_tilt=.06, look=(.35, .1)))),
    'sadie': ('SADIE ADLER', 'the widow from the snow', _c(skin='#f0c8a8', shirt='#7a3a30', vest='#7a5a3c', pants='#4e4436', sw=70, ww=56, H=.95,
              hr=(96, -330), hold_r=p_rifle(math.pi / 2 + .12), hl=(-84, -330),
              head=dict(fem=True, hair='#e2c27e', style='long', face='heart', eyes='almond', eye='#4a6a8a', brow=.9, angry=.55, nose='thin', mw=24,
                        hat_='cowboy', hatc='#6a4a30', band='#3a2418', hat_tilt=-.06))),
    'charles': ('CHARLES SMITH', 'the friend who buries you', _c(skin='#8a5a3c', shirt='#c8b48c', vest='#3e4a36', pants='#4a3a2c', sw=108, ww=80, H=1.12, leg=1.04,
                hl=(-140, -300), hold_l=p_bow(),
                head=dict(hair='#161010', style='short', face='broad', eyes='normal', eye='#3a2418', brow=1.3, nose='broad', mw=30, look=(-.15, 0.)))),
    # ---- camp
    'abigail': ('ABIGAIL ROBERTS', "Jack's mother", _l(dress='#4a5a7a', trim='#d8c8a8', skin='#e8bca0', sw=74, hl=(-60, -300), hr=(60, -300),
                head=dict(hair='#3a2418', style='bun', face='heart', eyes='almond', eye='#5a4a3a', angry=.35, smirk=.4, brow=1.))),
    'jack': ('JACK MARSTON', 'the boy you read to', _c(skin='#ecc0a0', shirt='#8a7a5a', pants='#4a5a6a', gun=False, H=.56, sw=56, hs=.74, suspenders='#5a3a24',
             hl=(-18, -196), hr=(18, -196), hold_r=p_book('#2a4a6a', 80, 100),
             head=dict(kid=True, hair='#4a3020', style='kid', face='kid', eyes='kid', eye='#5a4a3a', nose='button', smile=.4, mw=20, look=(0., .4)))),
    'lenny': ('LENNY SUMMERS', 'gone on a rooftop', _c(skin='#6a4430', shirt='#d8c8a8', vest='#4a5a4a', pants='#5a4a3a', sw=78, ww=58, H=.98, leg=1.06,
              hr=(70, -380), hold_r=p_bottle('#5a3a1a'),
              head=dict(hair='#1a1210', style='short', face='oval', eyes='wide', eye='#3a2418', nose='broad', smile=.9, teeth=1., o=.25, mw=30,
                        hat_='slouch', hatc='#8a8478', band='#3a3430', hat_tilt=.08))),
    'sean': ('SEAN MACGUIRE', 'the loudest boy in camp', _c(skin='#f0c4a4', shirt='#d8d0bc', vest='#3a5a3a', pants='#5a4a3a', sw=72, ww=56, H=.9, stance=1.3,
             hr=(130, -660), hl=(-70, -280),
             head=dict(hair='#c4582a', style='tuft', face='pointed', eyes='wide', eye='#4a7a5a', brow=.7, nose='button', freckles=1., stub=.4, smile=1., o=.55, teeth=1., mw=32,
                       hat_='cap', hatc='#4a4a40', hat_tilt=-.1))),
    'pearson': ('PEARSON', 'the cook (same stew)', _c(skin='#ecb8a0', shirt='#d8d0c0', apron='#c8bca4', pants='#3a3a48', gun=False, sw=104, ww=96, belly=.75, H=.92, leg=.9,
                hr=(130, -300), hold_r=p_stick(170, 14, '#8a8a90', _ladle_end, ang0=-math.pi / 2 - .2),
                head=dict(hair='#2a1c16', style='bald', face='round', fw=124, eyes='round', eye='#4a3a2a', nose='big', mous='walrus', smile=.4, mw=34, ears=1.2))),
    'uncle': ('UNCLE', 'his back hurts', _c(skin='#e0b49a', shirt='#9a3a30', pants='#5a5040', gun=False, sw=70, ww=56, H=.9, hunch=.9, tilt=.08, suspenders='#3a3028',
              hr=(70, -300), hold_r=p_bottle('#3a5a2a'), hl=(-50, -290),
              head=dict(hair='#a8a298', style='short', face='gaunt', eyes='sleepy', eye='#6a5a4a', brow=1., browc='#b8b2a8', nose='big', beard='mutton', stub=1.,
                        mous='droop', mousc='#b8b2a8', beardc='#b8b2a8', age=1., smile=.5, mw=26, hat_='slouch', hatc='#6a6050', band='#3a3428', hat_tilt=-.12))),
    'strauss': ('LEOPOLD STRAUSS', 'keeps the ledger', _c(skin='#e8c4a8', shirt='#e8e0d0', vest='#5a4a36', coat='#6a5640', coat_len=.25, pants='#4a3e32', gun=False, sw=64, ww=52,
                H=.9, cuff='#e8e0d0', hl=(-20, -330), hr=(20, -330), hold_r=p_book('#4a2a1a', 110, 140),
                head=dict(hair='#b0986e', style='slick', face='oval', fw=90, eyes='normal', eye='#5a5a4a', brow=.5, nose='hook', specs=True, age=.5, mw=18, sad=.1, ears=1.3))),
    # ---- Arthur's life before the gang
    'mother': ('YOUR MOTHER', 'the gentlest thing you remember', _l(dress='#6a5a48', trim='#c8b898', skin='#ecc4a4', hl=(-20, -330), hr=(20, -330),
               head=dict(hair='#6a4a2c', style='loose', face='oval', eyes='hooded', eye='#7a8ea0', smile=.7, sad=.1, look=(0., .2)))),
    'father': ('YOUR FATHER', 'a thief, not a kind one', _c(skin='#d8a882', shirt='#6a5a48', coat='#3a3028', coat_len=.5, pants='#3a3430', sw=94, ww=74, H=1.02, stance=1.3,
               hl=(-80, -300), hr=(86, -400), hold_r=p_bottle('#4a3a1a'),
               head=dict(hair='#3a2a1e', style='messy', face='broad', eyes='narrow', eye='#5a4a3a', brow=1.4, angry=.7, nose='hook', stub=1., smirk=.4, mw=32,
                         hat_='slouch', hatc='#2a2420', band='#1a1410', hat_tilt=.1))),
    'arthur14': ('ARTHUR, 14', 'angry, hungry, alone', _c(skin=ARTHUR_SKIN, shirt='#8a7a62', pants='#4a4038', gun=False, H=.8, sw=66, ww=52, hs=.7, scarf='#5a3a2a', stance=1.2,
                 hl=(-40, -262), hr=(90, -190),
                 head=dict(kid=True, hair='#6a4a2c', style='messy', face='square', fw=100, eyes='narrow', eye='#7a8ea0', brow=1., angry=.8, intense=.5, nose='straight', mw=22))),
    'john12': ('JOHN, 12', 'saved from the rope', _c(skin='#dcae88', shirt='#6a7a5a', pants='#4a4038', gun=False, H=.66, sw=58, hs=.74, suspenders='#4a3020',
               hl=(-62, -196), hr=(62, -196),
               head=dict(kid=True, hair='#241812', style='tuft', face='kid', eyes='kid', eye='#5a4a3a', nose='button', smile=.8, o=.4, teeth=1., mw=24))),
    'mary': ('MARY', 'the girl you gave a ring to', _l(dress='#8a7aa0', trim='#f0e6d0', skin='#f0ccb0', sw=70, hl=(-24, -340), hr=(24, -340),
             head=dict(hair='#a0582e', style='updo', face='heart', eyes='almond', eye='#5a7a6a', brow=.8, smile=.3, sad=.2, look=(.3, 0.)))),
    'eliza': ('ELIZA', 'a waitress, nineteen', _l(dress='#3e5a6a', trim='#3e5a6a', skin='#ecc0a0', apron='#ece6d8', sw=68, hr=(120, -320), hold_r=p_coffeepot(),
              head=dict(hair='#3a2418', style='loose', face='kid', eyes='wide', eye='#5a4a3a', smile=.8, mw=22, freckles=.4, look=(.2, 0.)))),
    'isaac': ('ISAAC', 'your son', _c(skin='#ecc4a4', shirt='#a8946a', pants='#5a4a3a', gun=False, H=.44, sw=46, hs=.8, suspenders='#5a3a24',
              hr=(40, -150), hold_r=p_toyhorse(),
              head=dict(kid=True, hair='#6a4a2c', style='kid', face='kid', eyes='kid', eye='#7a8ea0', nose='button', smile=.9, mw=18))),
    # ---- the people you owe, and the people at the end
    'thomas': ('THOMAS DOWNES', 'the farmer who coughs', _c(skin='#d4bea6', shirt='#a89a80', pants='#5a5a4a', gun=False, sw=66, ww=54, H=1., hunch=1., suspenders='#5a4a38',
               hr=(16, -446), hold_r=p_hanky(), over='r', hl=(-70, -290), tilt=.12,
               head=dict(hair='#8a7a5a', style='short', face='gaunt', eyes='sleepy', eye='#6a6a5a', nose='thin', stub=.8, sick=1., cough=1., sad=.6, o=.4, mw=22,
                         hat_='straw', hatc='#c8a868', band='#7a5a3a', hat_tilt=.1))),
    'edith': ('EDITH DOWNES', 'the widow', _l(dress='#3a3634', trim='#5a5450', skin='#e0bca0', sw=66, hl=(-20, -330), hr=(20, -330),
              head=dict(hair='#7a6e62', style='bun', face='gaunt', eyes='narrow', eye='#5a5a4a', brow=1., angry=.6, sad=.3, age=.5, nose='thin', mw=20))),
    'archie': ('ARCHIE DOWNES', 'her boy', _c(skin='#ecc4a4', shirt='#8a8270', pants='#4a4a3a', gun=False, H=.68, sw=58, hs=.72, suspenders='#4a3a2a',
               hl=(-24, -226), hr=(30, -226),
               head=dict(kid=True, hair='#8a6a4a', style='kid', face='kid', eyes='kid', eye='#5a6a6a', nose='button', sad=.6, mw=18, freckles=.6, hat_='cap', hatc='#5a5448'))),
    'milton': ('AGENT MILTON', 'Pinkerton', _c(skin='#e6c0a2', shirt='#e8e4dc', vest='#2a2a30', coat='#24242c', coat_len=.5, pants='#24242c', cuff='#e8e4dc',
               sw=80, ww=58, H=1.06, leg=1.06, hr=(70, -310), hold_r=p_revolver(), hl=(-70, -350),
               head=dict(hair='#b0986a', style='slick', face='long', fw=94, eyes='narrow', eye='#8a9aaa', brow=.6, angry=.3, nose='thin', mw=20, smirk=.3,
                         hat_='bowler', hatc='#1e1e24', band='#0e0e12', look=(-.3, 0.)))),
    'doctor': ('THE DOCTOR', '"a hell of a thing"', _c(skin='#e8c4a8', shirt='#ece6da', vest='#4a4a52', pants='#3a3a42', gun=False, sw=82, ww=78, belly=.6, H=.94,
               cuff='#ece6da', hr=(80, -310), hold_r=p_bag(),
               head=dict(hair='#d0c8c0', style='receding', face='round', eyes='hooded', eye='#5a6a7a', specs=True, nose='big', mous='full', mousc='#d8d0c8', age=.9, sad=.6, mw=26))),
    'rainsfall': ('RAINS FALL', 'chief, protecting his people', _c(skin='#a8704a', shirt='#c8a878', vest='#6a4a30', pants='#5a4a38', gun=False, sw=86, ww=66, H=1.06, leg=1.04,
                  hl=(-20, -330), hr=(20, -330),
                  head=dict(hair='#b0aaa2', style='braids', face='long', eyes='hooded', eye='#3a2418', brow=.8, browc='#a8a29a', nose='hook', age=1., sad=.3, mw=28))),
    'calderon': ('SISTER CALDERÓN', 'the nun at the station', _l(dress='#24222c', trim='#24222c', skin='#d8a880', sw=64, H=.94, hl=(-14, -370), hr=(14, -370),
                 head=dict(hair='#24222c', style='hood', face='round', fw=104, eyes='round', eye='#4a3a2a', smile=.5, sad=.2, coif=True, nose='button'))),
    # ---- variants
    'arthur_coat': ('ARTHUR', 'in the snow', _c(skin=ARTHUR_SKIN, shirt='#4e5e72', vest='#5a3e2a', coat='#6a5a4a', coat_len=.7, pants='#4a4038', sw=100, ww=78, H=1.06,
                    scarf='#5a2a24', hr=(110, -320), hold_r=p_rifle(math.pi / 2 + .12), head=dict(ARTHUR_HEAD, look=(-.3, 0.)))),
    'arthur_sick': ('ARTHUR, 1899', 'sick', _c(skin='#cbad98', shirt='#4e5e72', vest='#5a3e2a', pants='#4a4038', sw=94, ww=76, H=1.04, hunch=.7, tilt=.06,
                    hl=(-10, -500), hr=(110, -310), over='l',
                    head=dict(ARTHUR_HEAD, sick=1., lid=.7, sad=.6, angry=0., intense=0., look=(0., .3)))),
    'john_1907': ('JOHN, 1907', 'the rancher', _c(skin='#d8a884', shirt='#6a4a3a', pants='#4a5468', coat='#5a4632', coat_len=.35, sw=86, ww=64, H=1.,
                  hl=(-70, -300), hr=(70, -300), head=dict(JOHN_HEAD, style='short', smile=.4, sad=0., look=(0., 0.)))),
    'jack_1907': ('JACK, 1907', 'he gets to grow up', _c(skin='#ecc0a0', shirt='#c8b894', vest='#5a5a6a', pants='#4a4a5a', gun=False, H=.92, sw=66, hs=.62,
                  hl=(-74, -280), hr=(70, -300), hold_r=p_book('#5a3a2a', 64, 84),
                  head=dict(kid=False, hair='#4a3020', style='slick', face='oval', fw=96, eyes='normal', eye='#5a4a3a', nose='thin', look=(0., .5), mw=20))),
}
