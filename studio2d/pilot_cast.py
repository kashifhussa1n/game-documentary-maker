"""v3 cast: every character built on the pilot's own Kratos (cast.warrior / cast.warrior_head), so they all
match the pilot look. Waist-up, chest centre = (0,0), like the pilot."""
import math, contextlib, skia
import cast
from cast import *
from cast import _hh
from cast2 import ares, hand_
import people as PP
from ink2d import lock, smoke


@contextlib.contextmanager
def style(skin=None, hair=None, beard='full', paint=False, scar=False, speckle=True, iris=None, extra=None, eye_h=1.):
    """temporarily dress the pilot head (skin, hair, beard, face paint, eye colour, extra face marks)"""
    keep = (cast.SKN.c, cast.SKN.d, cast.HAIR, cast.HAIR_L, cast.BEARD, cast.FACE_PAINT, cast.FACE_SCAR, cast.FACE_SPECKLE, cast.IRIS, cast.FACE_EXTRA, cast.EYE_H)
    if skin: cast.SKN.c, cast.SKN.d = skin
    if hair: cast.HAIR, cast.HAIR_L = hair
    cast.BEARD, cast.FACE_PAINT, cast.FACE_SCAR, cast.FACE_SPECKLE, cast.IRIS, cast.FACE_EXTRA, cast.EYE_H = beard, paint, scar, speckle, iris, extra, eye_h
    try: yield
    finally:
        (cast.SKN.c, cast.SKN.d, cast.HAIR, cast.HAIR_L, cast.BEARD, cast.FACE_PAINT, cast.FACE_SCAR, cast.FACE_SPECKLE, cast.IRIS, cast.FACE_EXTRA, cast.EYE_H) = keep


FULL = lambda x: x.mode == 'full'
IRON = '#4a4448'


# ------------------------------------------------------------------ Kratos: the pilot, with his Greek-era goatee
def kratos3(x, t, head=dict(), **k):
    with style(beard='kratos', paint=True, scar=True, eye_h=.74):
        warrior(x, t, head=dict(dict(turn=.15, angry=.6, lid=.85, look=(.1, 0.)), **head), **k)


# ------------------------------------------------------------------ Deimos: the brother, a prisoner of Thanatos
def _deimos_mark(x, fp, L):
    """the red birthmark over his right eye, running up over the scalp"""
    tone(x, fp([(-150, -60), (-138, -130), (-96, -172), (-30, -184), (-18, -150), (-44, -120), (-30, -84), (-54, -40), (-40, 10), (-70, 40), (-104, 30), (-126, 60), (-150, 30)], 44), L.base('#b3201c'), .95)
    for a, b, r in ((-12, -120, 9), (-20, -70, 7), (-28, 30, 8), (-90, 70, 6)):
        x.c.drawCircle(a, b, r, P(L.base('#b3201c'), .9))


def deimos3(x, t, head=dict(), **k):
    def extra(x, where, F):
        if where == 'skin' and FULL(x):   # red marks down his right side + whip scars
            tone(x, [(-176, 0), (-130, -40), (-90, 0), (-110, 70), (-90, 150), (-140, 200), (-172, 120)], x.L.base('#b3201c'), .85, f=F)
            for k_ in range(4): ink(x, [(40 + k_ * 26, 120 + k_ * 30), (90 + k_ * 20, 150 + k_ * 34)], 4, c=x.L.shade('#c98f8c'), f=F)
        if where == 'chest':   # rope belt
            shape(x, [(-138, 272), (0, 266), (138, 272), (140, 300), (0, 296), (-140, 300)], '#8a7050', f=F, sh=6, rim=4, lw=4.4,
                  inner=lambda cc, p: [ink(x, [(-130 + i * 20, 296), (-120 + i * 20, 272)], 3.4, f=F, a=.6) for i in range(14)])
    with style(skin=('#c8946a', '#9a6a4a'), hair=('#1e1612', '#4a3428'), beard='short', iris=('#4a2a14', '#8a5a2a'), extra=_deimos_mark):
        warrior(x, t, head=dict(dict(turn=-.1, angry=.45, sad=.35, lid=.9, look=(-.1, 0.)), **head), cloak=None, stripe=False, wraps='#4a4448', achains=True,
                straps=False, pauldron=False, skirt=('#5a4a3c', '#6a5a4a', '#4a3c30', '#6a5a4a', '#5a4a3c'), fur=None, collar=None, belt=False, extra=extra, **k)


# ------------------------------------------------------------------ Zeus: white hair and beard, gold laurel, white himation, storm-blue cloak
def zeus3(x, t, head=dict(), bolt=0., **k):
    WH, WHL = '#e6e2da', '#ffffff'
    hf = sway(0, 0, 14, t, 1.0, .006, 1.3, 200, seed=31, wind=.4)
    def zhead(x):
        def back(cc, p):
            for i in range(9): ink(x, [(-170 + i * 42, -120), (-190 + i * 47, 100), (-210 + i * 52, 300)], 5, f=hf, c=x.L.shade(WH), a=.6)
        shape(x, [(-140, -150), (-176, -40), (-180, 100), (0, 140), (180, 100), (176, -40), (140, -150), (0, -210)], WH, f=hf, sh=18, rim=9, lw=5)
        for s in (-1, 1):
            for k in range(4):
                shape(x, lock((s * (110 + k * 18), -90 + k * 30), (s * (150 + k * 26), 190 + k * 34), 54 - k * 6, s * (14 + k * 6)), WH if k % 2 else '#d8d2c6',
                      f=sway(0, 0, 10, t, 1.2, .01, 1.3, 180, seed=40 + k + 4 * s, wind=.4), sh=8, rim=5, lw=4.2)
        warrior_head(x, t, **dict(dict(turn=0., angry=.35, lid=.9, look=(0., 0.), wind=.3), **head))
        def cap_i(cc, p):
            for i in range(10): ink(x, [(-130 + i * 29, -196 + 20 * abs(i - 4.5) / 4.5), (-136 + i * 30, -150), (-140 + i * 31, -100 - 10 * (i % 2))], 3.6, c=x.L.shade(WH), a=.7)
        cap = [(-152, -70), (-156, -140), (-110, -200), (0, -224), (110, -200), (156, -140), (152, -70), (130, -100), (100, -140), (50, -128), (0, -150), (-50, -128), (-100, -140), (-130, -100)]
        shape(x, cap, WH, sh=10, rim=6, lw=4.4, inner=cap_i)
        for s in (-1, 1):   # laurel
            for i in range(6):
                u = i / 5; lx, ly = s * (150 - 120 * u), -128 - 70 * math.sin(math.pi / 2 * u)
                x.c.save(); x.c.translate(lx, ly); x.c.rotate(s * (-60 + 50 * u))
                shape(x, [(-8, 0), (0, -32), (8, 0), (0, 8)], '#e0b040', sh=4, rim=3, lw=3, n=2); x.c.restore()
    def extra(x, where, F):
        if where == 'chest':   # white himation over the left shoulder, gold clasp
            def hi(cc, p):
                for q in (((-150, -60), (-40, 120), (90, 290)), ((-110, -80), (10, 80), (130, 240)), ((-170, 10), (-90, 160), (20, 300))):
                    ink(x, q, 5, f=F, a=.55); tone(x, [(a + 6, b) for a, b in q] + [(a + 30, b + 8) for a, b in q[::-1]], x.L.shade(WH), .5, f=F)
            shape(x, [(-176, -60), (-120, -96), (-60, -40), (60, 120), (150, 250), (150, 330), (40, 330), (-60, 220), (-150, 120), (-190, 20)], WH, f=F, sh=16, rim=8, lw=4.8, inner=hi)
            cx_, cy_ = F(-130, -50); gem_r = 22
            shape(x, [(cx_ + gem_r * math.cos(a), cy_ + gem_r * math.sin(a)) for a in [math.tau * i / 8 for i in range(8)]], '#e0b040', sh=6, rim=4, lw=4,
                  inner=lambda cc, p: cc.drawCircle(cx_, cy_, 9, P('#3a7ab8')))
    with style(skin=('#e2b48e', '#b4866a'), hair=(WH, WHL), beard='full', iris=('#2a6aa8', '#8ad0ff')):
        warrior(x, t, head=head, head_fn=zhead, cloak='#26386a', stripe=False, wraps='#d9a842', achains=False, straps=False, pauldron=False,
                skirt=(WH, '#c8c0b0', WH, '#c8c0b0', WH), fur=None, collar=None, belt=True, extra=extra, **k)


# ------------------------------------------------------------------ Ares: the pilot's god-face, peering out of the sky
def ares_sky(c, t, eyes=1., o=0.):
    """full 1920x1080 scene: Ares's burning face filling a red storm sky over a burning village"""
    from pilotkit import HALO, FLOOR
    from film import person
    c.drawRect(skia.Rect(0, 0, 1920, 1080), linear(0, 0, 0, 1080, [('#12040a', 1.), ('#4a0e12', 1.), ('#a8301a', 1.), ('#ff8a3a', 1.)], [0, .45, .8, 1.]))
    glow(c, 960, 420, 900, '#ff6a2a', .35)
    def cloud(cx, cy, w, h, col, seed, a=1.):
        for i in range(9):
            u = i / 8; r = h * (.55 + .45 * math.sin(math.pi * u)) * (.8 + .3 * noise(seed + i, 2))
            px = cx - w / 2 + w * u + 10 * math.sin(t * .4 + i + seed)
            c.drawCircle(px, cy - r * .3, r, P(col, a))
            c.drawCircle(px - r * .2, cy - r * .5, r * .6, P(mixc(col, '#ff9a50', .25), a * .5))
    for k in range(5): cloud(200 + k * 400, 200 + 30 * (k % 2), 700, 140, '#3a0c14', 40 + k, .8)
    L = Light('#e09070', '#4a2050', '#ffb04a', '#14060a', (0, 1), .95)
    c.save(); c.translate(960, 470 + 8 * math.sin(t * .8)); c.scale(1.45, 1.45)
    person(c, L, lambda x: ares(x, t, o=o, eyes=eyes, angry=.85), [HALO(960, 1300, 1400), FLOOR(.6, 700)], rimc='#ff9a3a', rimd=(0, -6), rima=.5, outer=10, lw=5)
    c.restore()
    Lc = Light('#8a3a3a', '#2a0c18', '#ffa050', '#0a0206', (0, -1), .9)
    def bank(y0, amp, col, seed, rr=90):
        def d(x):
            Y = lambda xx: y0 + 300 * math.exp(-((xx - 960) / 360) ** 2) + amp * _hh(seed + int(xx))   # dips under his chin
            q = [(-80, 1200)]; xx = -80; i = 0
            while xx < 2000:
                r = rr * (.7 + .6 * _hh(seed + i)); yb = Y(xx)
                q += [(xx, yb, 1), (xx + r * .1, yb - r * .22), (xx + r * .5, yb - r * .34), (xx + r * .9, yb - r * .22)]; xx += r; i += 1
            q += [(2000, Y(2000)), (2000, 1200)]
            def ci(cc, p): tone(x, [(-80, y0 + 60), (2000, y0 + 60), (2000, 1200), (-80, 1200)], x.L.shade(col), .6)
            shape(x, q, col, sh=0, rim=10, lw=4.4, n=3, inner=ci)
        both(c, Lc, d, 5, 4)
    bank(640, 40, '#7a3a2e', 3, 230); bank(740, 40, '#5a2424', 17, 280)
    smoke(c, 600, 900, t, 3, 10, 420, 70, ('#1a060c', '#3a1418', '#7a2a22'), 80, .6)
    smoke(c, 1400, 900, t, 7, 10, 420, 70, ('#1a060c', '#3a1418', '#7a2a22'), -60, .6)
    # burning village on the horizon
    Ld = Light('#c07060', '#3a1420', '#ffa050', '#0a0206', (0, -1), .9)
    x = Ctx(c, Ld, lw=3.6)
    HS = []; bx = -40; i = 0
    while bx < 1960:
        w_ = 90 + 90 * _hh(i + 11); h_ = 70 + 110 * _hh(i + 3); HS.append((bx, w_, h_, i)); bx += w_ + 10 + 40 * _hh(i + 21); i += 1
    def town(x):
        x.c.drawRect(skia.Rect(-20, 1010, 1960, 1090), P(x.L.base('#14050a')))
        for bx, w_, h_, i in HS:
            y0 = 1020 - 14 * _hh(i + 5)
            shape(x, [(bx, y0 + 80, 1), (bx, y0 - h_ * .65, 1), (bx + w_ * .5, y0 - h_, 1), (bx + w_, y0 - h_ * .65, 1), (bx + w_, y0 + 80, 1)], '#3a1418', sh=8, rim=8, lw=3.6, n=2,
                      inner=lambda cc, p, bx=bx, w_=w_, y0=y0, i=i: [cc.drawRect(skia.Rect(bx + w_ * (.25 + .35 * k) - 7, y0 - 30, bx + w_ * (.25 + .35 * k) + 7, y0 - 8), P('#ffb050', .85)) for k in range(2) if _hh(i * 3 + k) > .35])
    both(c, Ld, town, 5, 3.4)
    for bx, w_, h_, i in HS:
        if _hh(i + 7) > .55:
            cx_ = bx + w_ * .5; glow(c, cx_, 1020 - h_, 160, '#ff8a2a', .55); flame(c, cx_, 1020 - h_ * .8, w_ * .5, 140 + 60 * _hh(i), t, i, n=4)


# ------------------------------------------------------------------ Cronos: three-quarter front, crawling on his knuckles, the temple-mountain on his back
# ------------------------------------------------------------------ Cronos: his own face (tall bald dome, heavy brow, small deep eyes, broad nose, wrinkles, no beard)
CR, CR_D = '#a08670', '#76604c'


def cronos_head(x, t, eyes=1., o=0., fear=0.):
    """fear 0..1: helpless (brows lifted and knotted up in the middle, wide dim eyes looking up, worry lines, slack trembling mouth, sweat)"""
    """centre of face = (0,0); dome top -300, chin +212"""
    c, L = x.c, x.L; SK = CR; S = L.shade(SK)
    for s in (-1, 1):
        shape(x, [(s * 146, -56), (s * 180, -64), (s * 190, -12), (s * 174, 40), (s * 146, 34)], SK, sh=8, rim=4, lw=4.6,
              inner=lambda cc, p, s=s: ink(x, [(s * 156, -40), (s * 174, -34), (s * 170, 10)], 4, a=.7))
    sk = [(-150, -40), (-142, -170), (-104, -262), (0, -304), (104, -262), (142, -170), (150, -40), (174, 60), (162, 142), (112, 192), (40, 214), (-40, 214), (-112, 192), (-162, 142), (-174, 60)]
    def si(cc, p):
        if not FULL(x): return
        tone(x, [(30, -304), (104, -262), (142, -170), (150, -40), (174, 60), (162, 142), (112, 192), (40, 214), (80, 80), (110, -60), (80, -220)], S, .55)
        tone(x, [(-70, -270), (0, -296), (30, -250), (-40, -214)], L.lit(SK), .55)
        for k in range(7):   # deep forehead wrinkles
            y = -200 + k * 22; w = 104 - abs(k - 3) * 6
            u = 16 * fear
            ink(x, [(-w, y + 8 + u * .6), (-w * .5, y - 2 + 4 * math.sin(k) - u * .3), (0, y + 6 - u), (w * .5, y - 4 - u * .3), (w, y + 6 + u * .6)], 4.4 if k % 2 else 3.2, a=.6)
        tone(x, [(-140, -30), (140, -30), (120, 10), (0, 18), (-120, 10)], S, .5)          # shadow under the brow
        for s in (-1, 1):
            tone(x, [(s * 174, 60), (s * 128, 90), (s * 108, 176), (s * 150, 156)], S, .3)   # jowls
            ink(x, [(s * 110, 20), (s * 132, 62), (s * 124, 104)], 3.6, a=.6); ink(x, [(s * 138, 0), (s * 156, 46)], 3, a=.5)
            ink(x, [(s * 48, 64), (s * 76, 102), (s * 84, 146), (s * 70, 176)], 6.5, a=.85)  # nasolabial folds
            for k in range(3): ink(x, [(s * (96 + k * 12), 110 + k * 16), (s * (112 + k * 12), 130 + k * 16)], 3, a=.45)
        ink(x, [(-44, 184), (0, 194), (44, 184)], 4.4, a=.6)
        for q in (((-90, -270), (-70, -226), (-92, -180), (-80, -150)), ((70, -250), (94, -210), (80, -176))):   # glowing cracks
            ink(x, list(q), 7, c='#2a1a10', a=.85); ink(x, list(q), 2.8, c='#ffa040', a=.85 * eyes)
    shape(x, sk, SK, sh=22, rim=10, lw=5.4, inner=si)
    # heavy brow ridge, knotted in the middle
    br = [(-152, -60), (-100, -86), (-40, -52), (0, -24, 1), (40, -52), (100, -86), (152, -60), (130, -34), (60, -12), (12, 4), (-12, 4), (-60, -12), (-130, -34)]
    if fear:   # inner ends of the brow lift and knot upward, outer ends sag: worry, not rage
        lift = {(-40, -52): (-36, -52 - 44 * fear), (0, -24): (0, -24 - 70 * fear), (40, -52): (36, -52 - 44 * fear), (12, 4): (12, 4 - 64 * fear), (-12, 4): (-12, 4 - 64 * fear),
                (-60, -12): (-60, -12 - 34 * fear), (60, -12): (60, -12 - 34 * fear), (-152, -60): (-152, -60 + 26 * fear), (152, -60): (152, -60 + 26 * fear),
                (-130, -34): (-130, -34 + 22 * fear), (130, -34): (130, -34 + 22 * fear), (-100, -86): (-100, -86 + 6 * fear), (100, -86): (100, -86 + 6 * fear)}
        br = [lift.get(q[:2], q[:2]) + tuple(q[2:]) for q in br]
    shape(x, br, SK, sh=10, rim=6, lw=4.8, inner=lambda cc, p: (tone(x, [(-136, -46), (-70, -72), (-10, -46), (-50, -38)], L.lit(SK), .45),
                                                                ink(x, [(-24, -64), (0, -34), (24, -64)], 4.4, a=.7), ink(x, [(-6, -100), (0, -60), (6, -100)], 3.4, a=.6)) if FULL(x) else None)
    if FULL(x):   # small deep-set eyes
        for s in (-1, 1):
            ex = s * 58
            f_ = fear
            e = [(ex - s * 34, 8 + 4 * f_, 1), (ex - s * 8, -6 - 22 * f_), (ex + s * 32, -16 + 14 * f_, 1), (ex + s * 4, 4 + 14 * f_)]
            c.drawPath(path(spl(e)), P('#140806'))
            c.drawPath(path(spl([(lerp(ex, a[0], .66), lerp(-12, a[1], .66)) + tuple(a[2:]) for a in e])), P(mixc('#3a2010', '#ffc860', eyes)))
            glow(c, ex, -12, 80, '#ffa030', .45 * eyes)
            if f_ > .05:   # small pupils looking up, a wet glint
                py_ = -10 - 8 * f_ + 2 * math.sin(t * 7 + s)
                c.drawCircle(ex - s * 2, py_, 7, P('#140806', f_)); c.drawCircle(ex - s * 2 - 3, py_ - 3, 3, P('#ffffff', .9 * f_))
            ink(x, [(ex - s * 40, 10), (ex - s * 8, -12 - 24 * f_), (ex + s * 36, -20 + 14 * f_)], 6.5)
            ink(x, [(ex - s * 30, 10), (ex, 16), (ex + s * 28, 6)], 3.6, a=.6); ink(x, [(ex - s * 24, 26), (ex + s * 2, 30), (ex + s * 22, 22)], 3, a=.4)
    # broad flat nose
    shape(x, [(-14, -26), (14, -26), (26, 26), (52, 50), (40, 76), (0, 70), (-40, 76), (-52, 50), (-26, 26)], SK, sh=10, rim=5, lw=4.6,
          inner=lambda cc, p: (tone(x, [(10, -20), (26, 26), (52, 50), (40, 76), (10, 60)], S, .6), [cc.drawOval(skia.Rect(s * 30 - 12, 58, s * 30 + 12, 70), P(L.ink, .8)) for s in (-1, 1)]) if FULL(x) else None)
    # thick, downturned mouth
    if FULL(x):
        if fear > .05 and o < .3:   # slack, trembling mouth, corners pulled down
            o = .3 * fear + .04 * math.sin(t * 23)
            shape(x, [(-62, 134 + 10 * fear, 1), (-30, 118), (0, 116), (30, 118), (62, 134 + 10 * fear, 1), (40, 140 + 50 * o), (0, 146 + 60 * o), (-40, 140 + 50 * o)], '#2a0a08', sh=0, lw=5)
            for s in (-1, 1):   # sweat beads at the temples
                v = (t * .35 + (s + 1) * .3) % 1
                q = (s * 136, -120 + 160 * v)
                c.drawPath(path(spl([(q[0], q[1] - 18, 1), (q[0] + 9, q[1] + 4), (q[0], q[1] + 12), (q[0] - 9, q[1] + 4)])), P('#e8f0ff', .75 * fear * (1 - v)))
        elif o > .05:
            shape(x, [(-60, 120, 1), (0, 108), (60, 120, 1), (40, 136 + 50 * o), (0, 144 + 60 * o), (-40, 136 + 50 * o)], '#2a0a08', sh=0, lw=5,
                  inner=lambda cc, p: tone(x, [(-50, 118), (50, 118), (40, 132), (-40, 132)], L.base('#e0d0b0')))
        else:
            tone(x, [(-44, 136), (44, 136), (30, 154), (-30, 154)], L.shade(SK), .5)
            ink(x, [(-74, 146), (-40, 122), (0, 124), (40, 122), (74, 146)], 9)
            ink(x, [(-30, 160), (0, 164), (30, 160)], 3.6, a=.6)


def _crag(x, cx, by, w, h, lean, col='#5e5244'):
    """one jagged rock spire with facets"""
    pts = [(cx - w, by, 1), (cx - w * .7, by - h * .35), (cx - w * .5 + lean * .5, by - h * .7, 1), (cx + lean, by - h, 1), (cx + w * .3 + lean * .6, by - h * .62, 1), (cx + w * .6, by - h * .3), (cx + w, by, 1)]
    shape(x, pts, col, sh=14, rim=7, lw=5, n=3, inner=lambda cc, p: (tone(x, [(cx + lean, by - h), (cx + w * .3 + lean * .6, by - h * .62), (cx + w * .6, by - h * .3), (cx + w, by), (cx + w * .2, by)], x.L.shade(col), .6),
                                                                      ink(x, [(cx + lean, by - h * .95), (cx + w * .1, by - h * .5), (cx + w * .2, by - 10)], 4, a=.5)) if FULL(x) else None)


def cronos3(x, t, eyes=1., step=0., o=0., fear=0.):
    """three-quarter front, crawling on his knuckles, the jagged temple-mountain chained to his back. Ground y = 0"""
    c, L = x.c, x.L; ST, STD = CR, CR_D
    sw = 30 * math.sin(step * math.tau)
    # --- jagged crag with Pandora's temple on top, chained to his back
    c.save(); c.translate(340, -1060); c.scale(1.05, 1.05); c.translate(0, 860); PP.mountain_temple(x, t, -860, 1.); c.restore()
    for cx, h, w, ln in ((-420, 420, 110, -60), (-250, 560, 120, -30), (760, 520, 120, 60), (920, 380, 110, 80), (600, 640, 130, 30), (-60, 340, 120, -20), (200, 300, 120, 20)):
        _crag(x, cx, -940, w, h, ln, '#5e5244' if cx % 3 else '#6a5c4c')
    rb = [(-560, -960, 1)]
    for k in range(15): rb.append((-520 + k * 100, -860 + 30 * math.sin(k * 1.7) + (34 if k % 3 == 1 else 0), k % 2))
    rb += [(1000, -960, 1), (800, -1000), (500, -980, 1), (200, -1004), (-100, -984, 1), (-340, -1000)]
    shape(x, rb, '#6e6252', sh=20, rim=10, lw=6, n=3, inner=lambda cc, p: [ink(x, [(-480 + k * 110, -990), (-460 + k * 110, -900)], 4, a=.45) for k in range(14)] if FULL(x) else None)
    # --- huge back and hips receding to the right
    hump = [(-520, -860), (-200, -940), (300, -940), (700, -880), (960, -720), (1060, -480), (1010, -260), (860, -200), (480, -380), (0, -460), (-440, -480)]
    shape(x, hump, STD, sh=28, rim=12, lw=6, inner=lambda cc, p: (ink(x, [(520, -880), (780, -660), (880, -400)], 7, a=.5), ink(x, [(200, -900), (420, -700), (500, -500)], 5, a=.4),
                                                                  tone(x, [(480, -380), (860, -200), (1010, -260), (1060, -480), (780, -460)], L.shade(STD), .7)) if FULL(x) else None)
    shape(x, limb_pts([(920, -460), (1000, -230), (980, -40)], [320, 280, 230]), STD, raw=True, sh=16, rim=8, lw=6)
    shape(x, [(860, -90), (1080, -90), (1130, -20), (1100, 6), (860, 6)], STD, sh=8, rim=6, lw=5)
    for a_, b_ in (((-300, -960), (-340, -520)), ((220, -980), (200, -480)), ((640, -930), (720, -520))):
        chain_links(x, [a_, ((a_[0] + b_[0]) / 2 + 30, (a_[1] + b_[1]) / 2), b_], 24)
    def arm(S, E, Hd, col, ws, wf, fs):
        """one continuous silhouette: trapezius -> deltoid -> biceps -> elbow -> forearm -> wrist (no stacked ovals)"""
        s_in = 1 if S[0] < -60 else -1                      # direction toward the body centre
        top = (S[0] + s_in * 150, S[1] - 70)                # starts under the collar so the shoulder grows out of the body
        g = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
        wr = g(E, Hd, .86)
        spine = [top, S, g(S, E, .45), g(S, E, .86), g(E, Hd, .16), g(E, Hd, .42), wr]   # elbow rounded (no pinch)
        wd = [ws[0] * .8, ws[0] * 1.12, ws[1], wf[0] * 1.04, wf[0], wf[1] * 1.02, wf[2]]
        def mi(cc, p):
            if not FULL(x): return
            sh_ = L.shade(col)
            dx, dy = E[0] - S[0], E[1] - S[1]; l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l
            side = 1 if nx * s_in > 0 else -1                 # outer side of the arm
            o = lambda P_, k: (P_[0] + nx * side * k, P_[1] + ny * side * k)
            tone(x, [o(S, -ws[0] * .55), o(g(S, E, .5), -ws[1] * .5), o(E, -wf[0] * .5), o(g(E, Hd, .6), -wf[1] * .45), o(g(E, Hd, .6), -wf[1] * .1), o(E, -wf[0] * .15), o(g(S, E, .5), -ws[1] * .15), o(S, -ws[0] * .2)], sh_, .55)
            ink(x, [o(top, ws[0] * .1), o(g(S, E, .05), ws[0] * .35), o(g(S, E, .32), ws[1] * .42)], 7, a=.7)      # deltoid edge, flowing into the arm
            ink(x, [o(g(S, E, .3), -ws[1] * .1), o(g(S, E, .55), ws[1] * .05), o(g(S, E, .82), -ws[1] * .05)], 5.5, a=.55)   # biceps / triceps split
            ink(x, [o(E, -wf[0] * .32), E, o(E, wf[0] * .2)], 5, a=.6)                                               # elbow crease
            ink(x, [o(g(E, Hd, .12), wf[1] * .3), o(g(E, Hd, .4), wf[1] * .1), o(g(E, Hd, .75), wf[2] * .05)], 5, a=.5)  # forearm muscle
            for q in ((g(S, E, .18), g(S, E, .38), g(S, E, .5)), (g(E, Hd, .15), g(E, Hd, .3))):                     # glowing cracks
                ink(x, [o(q[0], ws[1] * .2)] + [o(r, ws[1] * (.1 + .08 * i)) for i, r in enumerate(q[1:])], 6, c='#2a1a10', a=.8)
                ink(x, [o(q[0], ws[1] * .2)] + [o(r, ws[1] * (.1 + .08 * i)) for i, r in enumerate(q[1:])], 2.6, c='#ffa040', a=.8 * eyes)
        shape(x, limb_pts(spine, wd, 10), col, raw=True, sh=22, rim=11, lw=6, inner=mi)
        fist(x, Hd[0], Hd[1] - 80, math.pi / 2, fs, col)
        wx, wy = lerp(E[0], Hd[0], .52), lerp(E[1], Hd[1], .52); hw = wf[1] * .5 + 18
        shape(x, [(wx - hw, wy - 40, 1), (wx + hw, wy - 40, 1), (wx + hw + 6, wy + 40, 1), (wx - hw - 6, wy + 40, 1)], IRON, sh=10, rim=6, lw=5.4, n=2,
              inner=lambda cc, p: ([cc.drawCircle(wx - hw * .75 + i * hw * .5, wy, 10, P(L.lit('#8a8a90'))) for i in range(4)], ink(x, [(wx - hw, wy - 14), (wx + hw, wy - 14)], 3, a=.5)) if FULL(x) else None)
        chain_links(x, [(wx + 40, wy + 34), (wx + 170, wy + 210), (wx + 320, -10), (wx + 480, 0)], 22)
    arm((340, -840), (600, -480), (470 + sw * .5, -10), mixc(ST, '#000000', .16), [400, 430, 320], [320, 340, 250], 3.0)
    # --- chest: traps up to the ears, slabs of pec, chains crossing with an iron ring
    def ci(cc, p):
        if not FULL(x): return
        for s, x0, x1 in ((-1, -60, -480), (1, -60, 380)):
            ink(x, [(x0, -780), (lerp(x0, x1, .5), -640), (x1, -700)], 8)
            tone(x, [(x0, -770), (lerp(x0, x1, .5), -650), (x1, -700), (lerp(x0, x1, .6), -600), (x0, -620)], L.shade(ST), .5)
        ink(x, [(-60, -900), (-62, -760), (-58, -560)], 6)
        for k in range(3): ink(x, [(-180 + k * 30, -540 + k * 20), (-60, -520 + k * 22), (60 - k * 30, -540 + k * 20)], 4, a=.5)
        for s in (-1, 1): ink(x, [(-60 + s * 200, -990), (-60 + s * 330, -930), (-60 + s * 420, -860)], 6, a=.6)
    shape(x, [(-640, -800), (-460, -980), (-260, -1040), (140, -1040), (380, -980), (540, -820), (490, -460), (0, -360), (-520, -460)], ST, sh=28, rim=12, lw=6, inner=ci)
    for s in (-1, 1):   # pec plates
        q = [(-60, -840), (-60 + s * 80, -880), (-60 + s * 300, -880), (-60 + s * 430, -780), (-60 + s * 400, -650), (-60 + s * 220, -600), (-60 + s * 30, -640)]
        shape(x, q, ST, sh=18, rim=9, lw=5.4, inner=lambda cc, p, s=s: (tone(x, [(-60 + s * 30, -660), (-60 + s * 220, -620), (-60 + s * 400, -670), (-60 + s * 300, -700), (-60 + s * 60, -700)], L.shade(ST), .6),
                                                                         ink(x, [(-60 + s * 120, -840), (-60 + s * 260, -820)], 3.6, a=.4)) if FULL(x) else None)
    for r in range(3):   # abs
        for s in (-1, 1):
            ax, ay = -60 + s * 62, -560 + r * 52
            shape(x, [(ax - 46, ay - 20), (ax + 46, ay - 22), (ax + 42, ay + 20), (ax - 42, ay + 22)], ST, sh=8, rim=5, lw=4.4, n=3)
    chain_links(x, [(-520, -960), (-60, -720), (400, -480)], 22); chain_links(x, [(400, -980), (-60, -720), (-500, -480)], 22)
    if FULL(x):
        c.drawCircle(-60, -720, 46, stroke(L.ink, 30)); c.drawCircle(-60, -720, 46, stroke(L.base('#5a5458'), 20)); c.drawCircle(-74, -734, 46, stroke(L.lit('#8a8a90'), 5, .7))
    # --- near arm (screen left), reaching forward
    arm((-460, -840), (-800, -480), (-580 - sw, -10), ST, [420, 450, 340], [330, 350, 260], 3.3)
    # --- iron collar then the head, sunk low between the shoulders
    shape(x, [(-380, -980), (240, -980), (270, -890), (-60, -850), (-410, -890)], IRON, sh=10, rim=6, lw=5.4,
          inner=lambda cc, p: [cc.drawCircle(-340 + i * 70, -930, 11, P(L.lit('#8a8a90'))) for i in range(9)] if FULL(x) else None)
    c.save(); c.translate(-70, -1180); c.scale(1.6, 1.6)
    cronos_head(x, t, eyes, o, fear)
    c.restore()


def cronos_bust(x, t, o=0., eyes=1., chains=True, fear=0.):
    """v3 Cronos (approved design) as head + shoulders in the OLD cast3.cronos frame, so Ch1 shots can swap him in:
    face centre (0,0), shoulders about +-460 wide from y 70 to 600. Same chest, pecs, abs, chains, collar as cronos3."""
    c, L = x.c, x.L; ST = CR
    c.save(); c.scale(.78, .78); c.translate(60, 1130)       # cronos3 body coords -> bust frame
    def ci(cc, p):
        if not FULL(x): return
        for s, x0, x1 in ((-1, -60, -480), (1, -60, 380)):
            ink(x, [(x0, -780), (lerp(x0, x1, .5), -640), (x1, -700)], 8)
            tone(x, [(x0, -770), (lerp(x0, x1, .5), -650), (x1, -700), (lerp(x0, x1, .6), -600), (x0, -620)], L.shade(ST), .5)
        ink(x, [(-60, -900), (-62, -760), (-58, -560)], 6)
        for s in (-1, 1): ink(x, [(-60 + s * 200, -990), (-60 + s * 330, -930), (-60 + s * 420, -860)], 6, a=.6)
        for s in (-1, 1): ink(x, [(-60 + s * 470, -900), (-60 + s * 520, -760), (-60 + s * 500, -600)], 6, a=.5)   # deltoid edge, same outline
    shape(x, [(-700, -640), (-660, -860), (-460, -990), (-260, -1040), (140, -1040), (380, -990), (580, -860), (620, -640), (560, -300), (0, -250), (-640, -300)], ST, sh=28, rim=12, lw=6, inner=ci)
    for s in (-1, 1):   # pec plates
        q = [(-60, -840), (-60 + s * 80, -880), (-60 + s * 300, -880), (-60 + s * 430, -780), (-60 + s * 400, -650), (-60 + s * 220, -600), (-60 + s * 30, -640)]
        shape(x, q, ST, sh=18, rim=9, lw=5.4, inner=lambda cc, p, s=s: (tone(x, [(-60 + s * 30, -660), (-60 + s * 220, -620), (-60 + s * 400, -670), (-60 + s * 300, -700), (-60 + s * 60, -700)], L.shade(ST), .6),
                                                                         ink(x, [(-60 + s * 120, -840), (-60 + s * 260, -820)], 3.6, a=.4)) if FULL(x) else None)
    for r in range(3):   # abs
        for s in (-1, 1):
            ax, ay = -60 + s * 62, -560 + r * 52
            shape(x, [(ax - 46, ay - 20), (ax + 46, ay - 22), (ax + 42, ay + 20), (ax - 42, ay + 22)], ST, sh=8, rim=5, lw=4.4, n=3)
    if chains:
        chain_links(x, [(-560, -960), (-60, -720), (440, -420)], 22); chain_links(x, [(440, -980), (-60, -720), (-560, -420)], 22)
        if FULL(x):
            c.drawCircle(-60, -720, 46, stroke(L.ink, 30)); c.drawCircle(-60, -720, 46, stroke(L.base('#5a5458'), 20)); c.drawCircle(-74, -734, 46, stroke(L.lit('#8a8a90'), 5, .7))
    shape(x, [(-380, -980), (240, -980), (270, -890), (-60, -850), (-410, -890)], IRON, sh=10, rim=6, lw=5.4,
          inner=lambda cc, p: [cc.drawCircle(-340 + i * 70, -930, 11, P(L.lit('#8a8a90'))) for i in range(9)] if FULL(x) else None)
    c.restore()
    c.save(); c.scale(1.05, 1.05); cronos_head(x, t, eyes, o, fear); c.restore()


# ================================================================== v3 Olympians + Rhea (10 Dec 2026): all on the pilot head (warrior_head) and pilot inking
from cast2 import ik
from pilotkit import flick
GOLD3 = '#d9a842'


def _hair_back(x, t, hair, seed=0, length=1.):
    hf = sway(0, 0, 12, t, 1.1, .008, 1.3, 220, seed=seed, wind=.35)
    L = length
    pts = [(-150, -150), (-188, -30), (-200, 140 * L), (-176, 300 * L), (-96, 340 * L), (0, 280 * L), (96, 340 * L), (176, 300 * L), (200, 140 * L), (188, -30), (150, -150), (0, -214)]
    shape(x, pts, hair, f=hf, sh=18, rim=9, lw=5, inner=lambda cc, p: [ink(x, [(-170 + i * 38, -60), (-186 + i * 42, 120 * L), (-176 + i * 40, 300 * L)], 4.4, f=hf, c=x.L.shade(hair), a=.6) for i in range(10)])


def _hair_cap(x, t, hair, hair_l, seed=0, bun=False, locks=True):
    if bun: shape(x, [(-80, -230), (-60, -300), (0, -322), (60, -300), (80, -230), (0, -210)], hair, sh=10, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(-50 + k * 25, -300), (-40 + k * 22, -240)], 3.4, a=.5) for k in range(5)])
    cap = [(-152, -36), (-160, -128), (-112, -200), (-8, -224), (0, -198, 1), (8, -224), (112, -200), (160, -128), (152, -36), (126, -92), (70, -150), (0, -172, 1), (-70, -150), (-126, -92)]
    shape(x, cap, hair, sh=10, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(s * 6, -196), (s * (30 + k * 26), -170 + k * 6), (s * (60 + k * 22), -120 + k * 12)], 3.4, c=x.L.lit(hair_l), a=.5) for s in (-1, 1) for k in range(4)])
    if locks:
        for s in (-1, 1):
            shape(x, lock((s * 146, -40), (s * 170, 230), 48, s * 10), hair, f=sway(0, 0, 10, t, 1.2, .01, 1.3, 180, seed=seed + 5 + s, wind=.4), sh=8, rim=5, lw=4.2)


def _lashes_lips(x, lid=.95, lip='#a84a4a'):
    if not FULL(x): return
    for s in (-1, 1):
        for k in range(3):
            a = s * (92 + k * 10); b = -14 - 10 * lid + k * 6
            ink(x, [(a, b), (a + s * 16, b - 12 + k * 4)], 4.4 - k, a=.9)
    tone(x, [(-30, 100), (0, 94), (30, 100), (0, 112)], x.L.base(lip), .8)


def _diadem(x, col=GOLD3, gem_='#3a7ab8'):
    shape(x, [(-130, -132), (-60, -170), (0, -186, 1), (60, -170), (130, -132), (124, -116), (60, -150), (0, -162), (-60, -150), (-124, -116)], col, sh=6, rim=4, lw=3.6,
          inner=lambda cc, p: cc.drawCircle(0, -172, 10, P(x.L.base(gem_))) if FULL(x) else None)


def _wreath(x, col='#c8a038', leaf='#8a9a3a'):
    for s in (-1, 1):
        for i in range(7):
            u = i / 6; lx, ly = s * (156 - 140 * u), -110 - 80 * math.sin(math.pi / 2 * u)
            x.c.save(); x.c.translate(lx, ly); x.c.rotate(s * (-60 + 50 * u))
            shape(x, [(-9, 0), (0, -36), (9, 0), (0, 9)], leaf if i % 2 else col, sh=4, rim=3, lw=3, n=2); x.c.restore()


def _veil(x, t, col):
    vf = sway(0, 0, 10, t, 1., .008, 1.2, 200, seed=8, wind=.3)
    shape(x, [(-140, -150), (-60, -232), (60, -232), (140, -150), (196, 60), (220, 320), (120, 300), (150, 60), (110, -120), (0, -168), (-110, -120), (-150, 60), (-120, 300), (-220, 320), (-196, 60)], col, f=vf, sh=16, rim=8, lw=4.8,
          inner=lambda cc, p: [ink(x, q, 4, f=vf, a=.5) for q in (((-160, -60), (-190, 120), (-200, 300)), ((160, -60), (190, 120), (200, 300)))])


def _arm(x, s0, hand, skin, robe, t, side, curl=(.55, .55, .55, .55)):
    e = max((ik(s0, hand, 130, 130, 1), ik(s0, hand, 130, 130, -1)), key=lambda q: q[1])
    g = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
    shape(x, limb_pts([e, g(e, hand, .5), hand], [56, 52, 42]), skin, raw=True, sh=9, rim=5, lw=4.6)
    sl = sway(s0[0], s0[1], 10, t, 1.3, .01, 1.2, 160, seed=9 + side, wind=.3); wr = g(e, hand, .4)
    shape(x, [(s0[0] - 60, s0[1] - 40), (s0[0] + 50, s0[1] - 30), (e[0] + 60, e[1] - 10), (wr[0] + 44, wr[1] - 8), (wr[0] + 30, wr[1] + 44), (wr[0] + 4, wr[1] + 70), (e[0] - 30, e[1] + 70), (e[0] - 70, e[1] + 10)],
          robe, f=sl, sh=14, rim=8, lw=5.4, inner=lambda cc, p: ink(x, [s0, e, (wr[0] + 10, wr[1] + 60)], 8, f=sl))
    hand_(x, hand[0], hand[1], math.atan2(hand[1] - e[1], hand[0] - e[0]), .62, curl, .0, skin, flip=side)


def goddess3(x, t, robe, trim=GOLD3, skin=('#e8c0a0', '#c09070'), hair=('#2a1a10', '#5a3a28'), iris=('#5a3a1a', '#a8783a'), head=dict(), hl=(-36, 200), hr=(44, 214),
             bun=False, crown=None, veil=None, length=1., hold=None, seed=0):
    """pilot-style goddess, waist-up, chest centre (0,0) like warrior(); head on top at (0,-234)"""
    c, L = x.c, x.L
    br_ = breathe(40, t, .014, .36)
    hy = -234 + 4 * math.sin(t * 2.2)
    c.save(); c.translate(0, hy)
    if veil: _veil(x, t, veil)
    if length: _hair_back(x, t, hair[0], seed, length)
    c.restore()
    rf = sway(0, -60, 16, t, 1., .006, 1.2, 260, seed=2 + seed, wind=.3)
    def rin(cc, p):
        for q in (((-60, -10), (-110, 180), (-170, 500)), ((10, 30), (0, 220), (-30, 520)), ((80, -10), (120, 200), (140, 500))):
            ink(x, q, 9, f=rf); tone(x, [(a + 8, b) for a, b in q] + [(a + 40, b + 10) for a, b in q[::-1]], L.shade(robe), .7, f=rf)
    shape(x, [(-140, -96), (0, -118), (140, -96), (196, 60), (240, 260), (284, 540), (-284, 540), (-240, 260), (-196, 60)], robe, f=rf, sh=26, rim=11, lw=5.6, inner=rin)
    shape(x, [(-74, -112), (74, -112), (40, -30), (0, 30, 1), (-40, -30)], skin[0], sh=10, rim=5, lw=4.6, inner=lambda cc, p: tone(x, [(-60, -112), (60, -112), (0, -60)], L.shade(skin[0]), .6))   # neckline
    for s in (-1, 1): ink(x, [(s * 80, -116), (s * 40, -26), (0, 34)], 7, c=L.base(trim))
    shape(x, [(-184, 150, 1), (184, 150, 1), (190, 196, 1), (-190, 196, 1)], trim, sh=8, rim=5, lw=4.4, n=2, inner=lambda cc, p: [ink(x, [(-180 + k * 40, 186), (-180 + k * 40, 164), (-160 + k * 40, 164), (-160 + k * 40, 176)], 3, c=L.shade(trim), a=.8) for k in range(9)])
    for s in (-1, 1): shape(x, [(s * 120 + 22 * math.cos(a), -92 + 22 * math.sin(a)) for a in [math.tau * k / 8 for k in range(8)]], trim, sh=5, rim=4, lw=3.6)
    _arm(x, (-150, -40), hl, skin[0], robe, t, -1); _arm(x, (150, -40), hr, skin[0], robe, t, 1)
    if hold: hold(x)
    c.save(); c.translate(0, hy)
    with style(skin=skin, hair=hair, beard='none', speckle=False, iris=iris, eye_h=.95):
        cast.BROW = 'thin'
        try: warrior_head(x, t, **dict(dict(turn=0., angry=0., lid=.95 * (1 - .9 * max(0., 1 - abs((t + seed) % 3.3 - .1) / .08)), look=(0., 0.), wind=.3, sad=.25), **head))
        finally: cast.BROW = 'heavy'
        _lashes_lips(x)
        _hair_cap(x, t, hair[0], hair[1], seed, bun, locks=False)
        if crown == 'diadem': _diadem(x)
        if crown == 'wreath': _wreath(x)
        if crown == 'helm': _bronze_helm(x, '#3a5a9a', '#c8a050')
    if veil:
        vf = sway(0, 0, 10, t, 1., .008, 1.2, 200, seed=8, wind=.3)
        shape(x, [(-150, -110), (-120, -200), (0, -236), (120, -200), (150, -110), (110, -150), (0, -176), (-110, -150)], veil, f=vf, sh=10, rim=6, lw=4.4)
    c.restore()


def rhea3(x, t, head=dict(), **k):
    goddess3(x, t, '#4a2a5a', skin=('#e2b896', '#b88a6a'), hair=('#22140e', '#4a3024'), head=dict(dict(sad=.6), **head), crown='diadem', length=1.15, seed=1, **k)


def hera3(x, t, head=dict(), **k):
    goddess3(x, t, '#7a2440', hair=('#4a1a12', '#8a3a24'), iris=('#3a2a5a', '#7a6ab8'), head=dict(dict(angry=.3, sad=0.), **head), crown='diadem', bun=True, length=.7, seed=2, **k)


def demeter3(x, t, head=dict(), **k):
    goddess3(x, t, '#56662a', hair=('#a8782a', '#e0b860'), iris=('#3a5a1a', '#8ab04a'), head=dict(dict(sad=.15), **head), crown='wreath', length=1.2, seed=3, **k)


def hestia3(x, t, head=dict(), **k):
    def flame_(x):
        if FULL(x):
            hx, hy = k.get('hr', (60, 60))
            glow(x.c, hx - 30, hy - 60, 160, '#ffa040', .55 * flick(t, 4))
            x.c.drawPath(path(spl([(hx - 50, hy - 20), (hx - 46, hy - 60), (hx - 30, hy - 110, 1), (hx - 14, hy - 60), (hx - 10, hy - 20)])), P('#ffb040', .95))
    goddess3(x, t, '#a84c1c', hair=('#2a1a10', '#5a3a24'), head=dict(dict(sad=.3), **head), veil='#d8c8a8', length=.8, seed=4, hold=flame_, **k)


def _god_head(x, t, hair, head, beard_long=1., crown=None, seed=0):
    hf = sway(0, 0, 14, t, 1.0, .006, 1.3, 200, seed=seed, wind=.4)
    shape(x, [(-140, -150), (-176, -40), (-184, 110), (0, 150), (184, 110), (176, -40), (140, -150), (0, -210)], hair[0], f=hf, sh=18, rim=9, lw=5,
          inner=lambda cc, p: [ink(x, [(-170 + i * 42, -120), (-190 + i * 47, 100)], 5, f=hf, c=x.L.shade(hair[0]), a=.6) for i in range(9)])
    warrior_head(x, t, **dict(dict(turn=0., angry=.45, lid=.9, look=(0., 0.), wind=.3), **head))
    cap = [(-152, -70), (-156, -140), (-110, -200), (0, -224), (110, -200), (156, -140), (152, -70), (130, -100), (100, -140), (50, -128), (0, -150), (-50, -128), (-100, -140), (-130, -100)]
    shape(x, cap, hair[0], sh=10, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(-130 + i * 29, -196 + 20 * abs(i - 4.5) / 4.5), (-136 + i * 30, -150), (-140 + i * 31, -100 - 10 * (i % 2))], 3.6, c=x.L.lit(hair[1]), a=.6) for i in range(10)])
    if crown == 'coral':
        for i, a in enumerate((-110, -55, 0, 55, 110)):
            shape(x, [(a - 12, -190 + abs(a) * .3), (a, -250 + abs(a) * .4, 1), (a + 12, -190 + abs(a) * .3)], '#3aa0a0', sh=4, rim=3, lw=3.4, n=2)
    if crown == 'spikes':
        for a in (-120, -60, 0, 60, 120):
            shape(x, [(a - 16, -186 + abs(a) * .3), (a, -270 + abs(a) * .45, 1), (a + 16, -186 + abs(a) * .3)], '#2a2a34', sh=4, rim=3, lw=3.4, n=2)


def poseidon3(x, t, head=dict(), trident=True, **k):
    def hf(x): _god_head(x, t, ('#2a6a78', '#6ab8c0'), head, crown='coral', seed=11)
    with style(skin=('#d8a882', '#aa7a5a'), hair=('#2a6a78', '#6ab8c0'), beard='full', iris=('#1a6a7a', '#6ae0e0')):
        warrior(x, t, head_fn=hf, cloak='#1e4a5a', stripe=False, wraps=GOLD3, achains=False, straps=False, pauldron=False,
                skirt=('#2a5a6a', '#3a7a8a', '#2a5a6a', '#3a7a8a', '#2a5a6a'), fur=None, collar=None, belt=True, **dict(dict(hr=(230, 120)), **k))
    if trident:
        hx, hy = dict(dict(hr=(230, 120)), **k)['hr']
        shape(x, [(hx - 8, 520), (hx - 8, -520), (hx + 8, -520), (hx + 8, 520)], '#c9a24a', sh=4, rim=3, lw=3.6, n=2)
        for a in (-60, 0, 60):
            shape(x, [(hx + a - 10, -500), (hx + a, -640 - 20 * (a == 0), 1), (hx + a + 10, -500)], '#d9b050', sh=4, rim=3, lw=3.4, n=2)
        ink(x, [(hx - 66, -500), (hx, -470), (hx + 66, -500)], 10, c=x.L.base('#c9a24a'))


def hades3(x, t, head=dict(), **k):
    def hf(x): _god_head(x, t, ('#141018', '#4a3a5a'), dict(dict(angry=.8), **head), crown='spikes', seed=12)
    with style(skin=('#9a98a8', '#6a687a'), hair=('#141018', '#4a3a5a'), beard='short', iris=('#5a2a8a', '#c89aff')):
        warrior(x, t, head_fn=hf, cloak='#2a1838', stripe=False, wraps='#3a3040', achains=False, straps=True, pauldron=True,
                skirt=('#24182e', '#3a2a48', '#24182e', '#3a2a48', '#24182e'), fur='#2a2030', collar='#1a1420', belt=True, **k)


SIBLINGS3 = (poseidon3, hades3, hera3, demeter3, hestia3)


# ================================================================== Chapter 2 cast (10 Dec 2026): Sparta, pilot style
# kids = the pilot body at 0.8 with the head kept at full size (bigger head, slimmer body), no beard, no paint,
# a red exomis tunic, short cropped hair (Kratos) or a shaved head with the birthmark (Deimos).
KID_S = .8
KIDS = dict(
    kratos=dict(skin=('#d6a27a', '#a8724e'), hair=('#2a1a14', '#5a3a2a'), iris=('#4a3a2a', '#9a7a4a'), tunic='#8e1b22', crop=True),
    deimos=dict(skin=('#c8946a', '#9a6a4a'), hair=('#1e1612', '#4a3428'), iris=('#4a2a14', '#8a5a2a'), tunic='#7a2a1e', crop=False),
    vassilis=dict(skin=('#e0b28c', '#b08260'), hair=('#b8864a', '#e0b870'), iris=('#3a5a3a', '#7aa06a'), tunic='#6a3a2a', crop=True),
    boy=dict(skin=('#d09a72', '#a06a4a'), hair=('#3a2418', '#6a4a30'), iris=('#4a3a2a', '#9a7a4a'), tunic='#8e1b22', crop=True),
    boy2=dict(skin=('#c08a62', '#906040'), hair=('#1a1210', '#4a3428'), iris=('#4a3a2a', '#9a7a4a'), tunic='#7a1a1e', crop=True),
    calliope=dict(skin=('#e2b48e', '#b4846a'), hair=('#2a1a12', '#6a4a30'), iris=('#4a3a22', '#a8804a'), tunic='#c8a868', crop=False, girl=True),   # ch04: Kratos's daughter
)


def _crop(x, hair, hair_l):
    """short cropped hair over the pilot skull, with a ragged fringe"""
    pts = [(-150, -30), (-152, -104), (-116, -164), (-40, -194), (40, -194), (112, -164), (152, -104), (150, -30), (132, -70), (118, -112),
           (90, -100), (70, -128), (40, -110), (12, -136), (-18, -112), (-48, -134), (-76, -108), (-104, -126), (-122, -96), (-134, -66)]
    shape(x, pts, hair, sh=10, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(-120 + k * 30, -170 + abs(k - 8) * 4), (-110 + k * 30, -124)], 3.2, c=x.L.lit(hair_l), a=.45) for k in range(9)])


def _tunic(x, F, col):
    L = x.L
    pts = [(-158, -72), (-104, -98), (-40, -54), (40, 10), (124, 16), (176, 64), (150, 190), (140, 300), (150, 330), (-150, 330), (-140, 190), (-180, 84), (-190, 0)]
    def tin(cc, p):
        for a in (((-120, -60), (-90, 120), (-110, 320)), ((-40, -20), (-10, 150), (-30, 320)), ((60, 40), (60, 180), (70, 320))):
            ink(x, a, 6, f=F, a=.8); tone(x, [(p_[0] + 6, p_[1]) for p_ in a] + [(p_[0] + 34, p_[1]) for p_ in a[::-1]], L.shade(col), .55, f=F)
        ink(x, [(-150, -70), (-100, -94), (-40, -50), (40, 14), (124, 20)], 8, f=F, c=L.base(mixc(col, '#e8c070', .5)), a=.8)   # hem of the neckline
    shape(x, pts, col, f=F, sh=20, rim=9, lw=5, inner=tin)
    shape(x, [(-150, 262), (0, 256), (150, 262), (152, 292), (0, 288), (-152, 292)], '#7a5a3a', f=F, sh=6, rim=4, lw=4.4,
          inner=lambda cc, p: [ink(x, [(-140 + i * 22, 290), (-130 + i * 22, 262)], 3.2, f=F, a=.55) for i in range(14)])


def _dress(x, F, col):
    """a girl's chiton: both shoulders covered, round neck, a red sash"""
    L = x.L
    pts = [(-176, -64), (-120, -100), (-60, -96), (0, -70, 1), (60, -96), (120, -100), (176, -64), (196, 60), (170, 190), (160, 330), (-160, 330), (-170, 190), (-196, 60)]
    def din(cc, p):
        for a in (((-110, -40), (-100, 140), (-120, 320)), ((0, -20), (6, 160), (-6, 320)), ((110, -40), (104, 150), (120, 320))):
            ink(x, a, 5, f=F, a=.7); tone(x, [(p_[0] + 6, p_[1]) for p_ in a] + [(p_[0] + 30, p_[1]) for p_ in a[::-1]], L.shade(col), .5, f=F)
        ink(x, [(-60, -92), (0, -64), (60, -92)], 7, f=F, c=L.base(mixc(col, '#8a2a20', .6)), a=.9)
    shape(x, pts, col, f=F, sh=20, rim=9, lw=5, inner=din)
    shape(x, [(-170, 180), (0, 170), (170, 180), (172, 214), (0, 206), (-172, 214)], '#9a2a24', f=F, sh=6, rim=4, lw=4.4)


def wsword(x, hx, hy, ang, s=1.):
    """wooden training sword held at (hx, hy)"""
    c = x.c; c.save(); c.translate(hx, hy); c.rotate(math.degrees(ang)); c.scale(s, s)
    shape(x, [(-50, -10), (40, -12), (44, 0), (40, 12), (-50, 10)], '#4a2e1a', sh=4, rim=3, lw=4)
    shape(x, [(30, -30), (54, -30), (54, 30), (30, 30)], '#6a4a2a', sh=4, rim=3, lw=4)
    shape(x, [(54, -16), (330, -13), (372, 0, 1), (330, 13), (54, 16)], '#a8804e', sh=8, rim=4, lw=4.4, inner=lambda cc, p: ink(x, [(70, 0), (330, 0)], 3, a=.4))
    c.restore()


def kid3(x, t, who='kratos', head=dict(), hl=(-200, 250), hr=(200, 250), held_l=None, held_r=None, seed=0, scar=False, paint=False, stripe=False, **k):
    """pilot-style Spartan boy, waist-up; chest centre (0,0) at kid scale. held_* = fn(x, hx, hy) drawn in that hand."""
    D = KIDS[who]; c = x.c; S = KID_S
    mark = who == 'deimos'
    def hf(x):
        c.save(); c.translate(0, -10); c.scale(.9 / S, .9 / S)
        if girl: _hair_back(x, t, D['hair'][0], seed + 7, .62)
        warrior_head(x, t, **dict(dict(turn=.1, angry=.15, lid=.95 * (1 - .9 * max(0., 1 - abs((t + seed * 1.3) % 3.7 - .1) / .08)), look=(0., 0.), wind=.3), **head))
        if D['crop']: _crop(x, *D['hair'])
        if girl: _lashes_lips(x, lip='#b85a50'); _hair_cap(x, t, D['hair'][0], D['hair'][1], seed + 7, False, locks=False)
        c.restore()
    def extra(x, where, F):
        if where == 'skin' and mark and FULL(x):
            tone(x, [(-176, 0), (-130, -40), (-90, 0), (-110, 70), (-90, 150), (-140, 200), (-172, 120)], x.L.base('#b3201c'), .85, f=F)
        if where == 'chest': (_dress if girl else _tunic)(x, F, D['tunic'])
    tu = D['tunic']; girl = D.get('girl', False)
    with style(skin=D['skin'], hair=D['hair'], beard='none', paint=paint, scar=scar, speckle=False, iris=D['iris'], extra=_deimos_mark if mark else None, eye_h=1.08):
        cast.BROW = 'thin'; cast.SOCKET = .3
        try:
            c.save(); c.scale(S, S)
            warrior(x, t, hl=hl, hr=hr, head_fn=hf, cloak=None, stripe=stripe, wraps='#8a6a4a' if girl else LEATHER, achains=False, straps=False, pauldron=False,
                    skirt=(tu, mixc(tu, '#000000', .25), tu, mixc(tu, '#000000', .25), tu), fur=None, collar=None, belt=False, extra=extra, **k)
            for held, (hx, hy) in ((held_r, hr), (held_l, hl)):
                if held: held[0](x, hx, hy, held[1]); fist(x, hx, hy, held[1], 1.06)
            c.restore()
        finally: cast.BROW = 'heavy'; cast.SOCKET = 1.


def kkratos(x, t, **k): kid3(x, t, 'kratos', **k)
def kdeimos(x, t, **k): kid3(x, t, 'deimos', **dict(dict(head=dict(sad=.15, angry=0.)), **k))


# ------------------------------------------------------------------ Callisto: the mother (mortal: no crown, a plain veil)
def callisto3(x, t, head=dict(), **k):
    goddess3(x, t, '#6a3226', trim='#b8904a', skin=('#e0b08c', '#b08060'), hair=('#2a1a12', '#5a3a28'), iris=('#4a3a2a', '#9a7a4a'),
             head=dict(dict(sad=.3), **head), veil='#a89a84', length=.9, seed=5, **k)


# ------------------------------------------------------------------ Spartan trainer (agoge): short beard, red cloak, a rod
def rod(x, hx, hy, ang, ln=420):
    c = x.c; c.save(); c.translate(hx, hy); c.rotate(math.degrees(ang))
    shape(x, [(-60, -9), (ln, -6), (ln + 8, 0, 1), (ln, 6), (-60, 9)], '#6a4024', sh=5, rim=3, lw=4, inner=lambda cc, p: [ink(x, [(40 + 90 * i, -6), (60 + 90 * i, 6)], 3, a=.5) for i in range(4)])
    c.restore()


def _long_hair(x, hair, hair_l):
    """long Spartan hair falling behind the head to the shoulders (drawn before the head)"""
    shape(x, [(-150, -150), (-196, -40), (-214, 90), (-196, 200), (-150, 236), (-110, 180), (110, 180), (150, 236), (196, 200), (214, 90), (196, -40), (150, -150)], hair, sh=12, rim=6, lw=4.4,
          inner=lambda cc, p: [ink(x, [(sg * (160 + 12 * k), -40 + 10 * k), (sg * (176 + 10 * k), 190 - 8 * k)], 3.2, c=x.L.lit(hair_l), a=.4) for k in range(3) for sg in (-1, 1)])


def _bronze_helm(x, crest='#b3221f', BR='#b8843a'):
    """Corinthian helm pushed up on the head (face open), red front-to-back crest"""
    shape(x, [(-26, -214), (-40, -300), (-20, -350), (20, -350), (40, -300), (26, -214)], crest, sh=10, rim=6, lw=4.4,
          inner=lambda cc, p: [ink(x, [(-24 + 8 * k, -330), (-20 + 8 * k, -224)], 3, a=.55) for k in range(6)])
    shape(x, [(-162, -52), (-168, -128), (-126, -196), (-44, -228), (44, -228), (126, -196), (168, -128), (162, -52), (176, -20), (140, -12), (130, -84), (60, -104), (0, -110), (-60, -104), (-130, -84), (-140, -12), (-176, -20)], BR, sh=16, rim=9, lw=4.8,
          inner=lambda cc, p: (ink(x, [(-150, -96), (-60, -118), (0, -122), (60, -118), (150, -96)], 4.4),
                               tone(x, [(-120, -170), (-60, -206), (-70, -150), (-124, -128)], mixc(x.L.base(BR), '#fff4d0', .6), .75)))


def _cuirass(x, F):
    """linen corselet (linothorax): pale linen, red trim, a band of bronze studs over the belly"""
    LN = '#d6caa8'; RD = '#9a1e20'; L = x.L
    pts = [(-176, -70), (-110, -96), (0, -86), (110, -96), (176, -70), (196, 40), (176, 180), (150, 250), (-150, 250), (-176, 180), (-196, 40)]
    def tin(cc, p):
        tone(x, [(-176, -70), (-110, -96), (0, -86), (110, -96), (176, -70), (182, -30), (110, -56), (0, -46), (-110, -56), (-182, -30)], L.base(RD), .95, f=F)
        for yy in (120, 160):
            for k in range(7): x.c.drawCircle(*F(-120 + k * 40, yy), 9, P(L.base('#c8964a'), .95))
        ink(x, [(-150, 100), (150, 100)], 4, f=F, a=.6); ink(x, [(-150, 182), (150, 182)], 4, f=F, a=.6)
        for xx in (-90, 0, 90): ink(x, [(xx, -40), (xx + 6, 90)], 3, f=F, a=.35)
        tone(x, [(-176, 190), (176, 190), (150, 250), (-150, 250)], L.base(RD), .9, f=F)
    shape(x, pts, LN, f=F, sh=22, rim=10, lw=5, inner=tin)


def trainer3(x, t, head=dict(), rod_a=None, **k):
    """Spartan drill trainer: long black hair, full beard, bronze helm pushed up, bronze cuirass, red cloak (no scar, no paint: not Kratos)"""
    hd = dict(dict(turn=-.1, angry=.9, lid=.8), **head)
    def hf(x):
        _long_hair(x, '#16100c', '#4a3a2c'); warrior_head(x, t, wind=.3, **hd); _bronze_helm(x)
    def extra(x, where, F):
        if where == 'chest': _cuirass(x, F)
    with style(skin=('#b47a50', '#8a5236'), hair=('#16100c', '#4a3a2c'), beard='full', paint=False, scar=False, iris=('#2a1a10', '#6a4a2a'), eye_h=.85):
        warrior(x, t, head=hd, head_fn=hf, cloak='#7a161c', stripe=False, wraps=LEATHER, achains=False, straps=False, pauldron=False,
                skirt=('#7a161c', '#5a1014', '#7a161c', '#5a1014', '#7a161c'), fur=None, collar=None, belt=True, extra=extra, **k)
        if rod_a is not None:
            hx, hy = k.get('hr', (235, 250)); rod(x, hx, hy, rod_a); fist(x, hx, hy, rod_a, 1.06)


# ------------------------------------------------------------------ the headmaster: grey full beard, dark cloak, gold pin
def headmaster3(x, t, head=dict(), **k):
    with style(skin=('#c8946e', '#9a6a4c'), hair=('#8a8480', '#c8c0b8'), beard='full', paint=False, scar=False, iris=('#3a3a3a', '#8a8a8a'), eye_h=.8):
        def robe(x, where, F):
            if where == 'chest': _tunic(x, F, '#4a1a20')
        warrior(x, t, head=dict(dict(turn=-.15, angry=.5, lid=.75), **head), cloak='#3a1418', stripe=False, wraps='#5a4a3a', achains=False, straps=False, pauldron=False,
                skirt=('#4a1a20', '#3a1014', '#4a1a20', '#3a1014', '#4a1a20'), fur=None, collar='#5a4a3a', belt=False, extra=robe, **k)


# ================================================================== Chapter 3-4 cast (10 Dec 2026)
# ------------------------------------------------------------------ Lysandra: Kratos's wife (mortal: dark hair in a fillet, sea-green chiton)
def _fillet(x, col='#c8a050'):
    ink(x, [(-150, -96), (-90, -150), (0, -168), (90, -150), (150, -96)], 9, c=x.L.base(col))


def lysandra3(x, t, head=dict(), **k):
    def hold(x):
        if k.get('_hold'): k['_hold'](x)
    goddess3(x, t, '#3e6a62', trim='#c8a050', skin=('#e6b896', '#b88866'), hair=('#2a160e', '#6a3e26'), iris=('#3a4a2a', '#8aa05a'),
             head=dict(dict(sad=.1), **head), length=1.25, seed=6, **{a: b for a, b in k.items() if a != '_hold'})
    c = x.c; c.save(); c.translate(0, -234 + 4 * math.sin(t * 2.2)); _fillet(x); c.restore()


# ------------------------------------------------------------------ Athena: white peplos, blue-crested bronze helm pushed up, a spear
def spear(x, hx, hy, ang=-1.5708, ln=900, back=260, col='#7a5432'):
    """spear held at (hx, hy); ang = direction of the point"""
    ca, sa = math.cos(ang), math.sin(ang)
    shape(x, [(hx - ca * back - sa * 8, hy - sa * back + ca * 8), (hx + ca * ln - sa * 7, hy + sa * ln + ca * 7), (hx + ca * ln + sa * 7, hy + sa * ln - ca * 7), (hx - ca * back + sa * 8, hy - sa * back - ca * 8)], col, sh=4, rim=3, lw=3.6, n=2)
    tx, ty = hx + ca * ln, hy + sa * ln
    shape(x, [(tx - sa * 22, ty + ca * 22), (tx + ca * 130, ty + sa * 130, 1), (tx + sa * 22, ty - ca * 22), (tx - ca * 10, ty - sa * 10)], '#c8c4cc', sh=6, rim=4, lw=3.6)


def athena3(x, t, head=dict(), spear_=True, **k):
    hr = k.get('hr', (44, 214))
    def hold(x):
        if spear_: spear(x, hr[0], hr[1], -1.5708, 760, 380, '#8a6a3a'); fist(x, hr[0], hr[1], -1.5708, 1.0)
    goddess3(x, t, '#d8d2c6', trim='#c8a050', skin=('#e8c4a4', '#bc9274'), hair=('#2a1c14', '#5a4030'), iris=('#4a5a6a', '#a8c0d8'),
             head=dict(dict(sad=0., angry=.15), **head), crown='helm', length=1.0, seed=9, hold=hold, **k)


# ------------------------------------------------------------------ Spartan hoplite: closed Corinthian helm, red crest, bronze cuirass, red cloak, lambda shield, spear
def _closed_helm(x, crest='#b3221f', BR='#b0803a', side=0.):
    L = x.L
    shape(x, [(-30, -230), (-50, -330), (-24, -386), (24, -386), (50, -330), (30, -230)], crest, sh=10, rim=6, lw=4.4,
          inner=lambda cc, p: [ink(x, [(-28 + 8 * k, -370), (-22 + 8 * k, -240)], 3, a=.5) for k in range(7)])
    dome = [(-176, -40), (-182, -140), (-130, -214), (-40, -244), (40, -244), (130, -214), (182, -140), (176, -40), (130, -62), (18, -66), (13, 52, 1), (-13, 52, 1), (-18, -66), (-130, -62)]
    shape(x, dome, BR, sh=18, rim=9, lw=5, inner=lambda cc, p: (ink(x, [(-170, -96), (-60, -112), (0, -116), (60, -112), (170, -96)], 4.4),
                                                                tone(x, [(-120, -180), (-60, -216), (-70, -150), (-126, -130)], mixc(L.base(BR), '#fff4d0', .6), .75)))
    for s in (-1, 1):
        shape(x, [(s * 170, -24), (s * 120, -6), (s * 44, 8), (s * 46, 60), (s * 42, 172), (s * 100, 188), (s * 150, 150), (s * 166, 60)], BR, sh=16, rim=8, lw=5,
              inner=lambda cc, p, s=s: ink(x, [(s * 150, 0), (s * 160, 100), (s * 130, 170)], 4, a=.5))


def aspis(x, X, Y, r=230, col='#9a1e22', ring='#c8a050', lam=True):
    shape(x, [(X + r * math.cos(a), Y + r * math.sin(a)) for a in [q * math.tau / 26 for q in range(26)]], ring, sh=r * .18, rim=r * .07, lw=5)
    shape(x, [(X + r * .84 * math.cos(a), Y + r * .84 * math.sin(a)) for a in [q * math.tau / 26 for q in range(26)]], col, sh=r * .25, rim=r * .06, lw=4,
          inner=lambda cc, p: ink(x, [(X - r * .4, Y + r * .42), (X, Y - r * .48), (X + r * .4, Y + r * .42)], r * .12, c=x.L.base('#e8c070')) if lam else None)


def hoplite3(x, t, head=dict(), shield=True, spear_a=None, crest='#b3221f', skin=('#c08a62', '#906040'), **k):
    hd = dict(dict(turn=0., angry=.7, lid=.8), **head)
    def hf(x): warrior_head(x, t, wind=.2, **hd); _closed_helm(x, crest)
    def extra(x, where, F):
        if where == 'chest': _cuirass(x, F)
    with style(skin=skin, hair=('#1a120c', '#4a3a2c'), beard='full', paint=False, scar=False, iris=('#2a1a10', '#6a4a2a'), eye_h=.85):
        warrior(x, t, head=hd, head_fn=hf, cloak='#7a161c', stripe=False, wraps=LEATHER, achains=False, straps=False, pauldron=False,
                skirt=('#7a161c', '#5a1014', '#7a161c', '#5a1014', '#7a161c'), fur=None, collar=None, belt=True, extra=extra, **k)
        if spear_a is not None:
            hx, hy = k.get('hr', (235, 250)); spear(x, hx, hy, spear_a, 700, 300); fist(x, hx, hy, spear_a, 1.06)
        if shield:
            hx, hy = k.get('hl', (-235, 250)); aspis(x, hx - 20, hy - 60, 260)


# ------------------------------------------------------------------ barbarians: wild hair, blue woad, furs; the king: horned helm, bone crown, huge fur
def _woad(x, fp, L):
    for a, b in (((-150, -40), (-40, -20)), ((40, -20), (150, -40))):
        tone(x, fp([(a[0], a[1] - 18), (b[0], b[1] - 18), (b[0], b[1] + 22), (a[0], a[1] + 26)], 0), L.base('#2a4a8a'), .85)
    tone(x, fp([(-12, -200), (12, -200), (10, -60), (-10, -60)], 0), L.base('#2a4a8a'), .8)


def _horned_helm(x):
    for s in (-1, 1):
        shape(x, [(s * 120, -150), (s * 200, -210), (s * 270, -330), (s * 250, -400, 1), (s * 230, -320), (s * 180, -240), (s * 130, -190)], '#d8ccb0', sh=12, rim=6, lw=4.4,
              inner=lambda cc, p, s=s: [ink(x, [(s * (170 + 20 * k), -200 - 40 * k), (s * (186 + 20 * k), -226 - 40 * k)], 3, a=.5) for k in range(4)])
    shape(x, [(-162, -60), (-170, -140), (-120, -208), (-40, -232), (40, -232), (120, -208), (170, -140), (162, -60), (120, -84), (0, -96), (-120, -84)], '#4a4448', sh=16, rim=8, lw=5,
          inner=lambda cc, p: ([x.c.drawCircle(-120 + k * 40, -82, 8, P(x.L.lit('#8a8a90'))) for k in range(7)], ink(x, [(0, -228), (0, -100)], 6)))
    for k in range(5):   # bone crown spikes
        a = -96 + k * 48; shape(x, [(a - 12, -214), (a, -280 - 18 * (k == 2), 1), (a + 12, -214)], '#e8dcc0', sh=4, rim=3, lw=3.4, n=2)


def barbarian3(x, t, head=dict(), king=False, weapon_a=None, skin=('#d0a888', '#a07a5c'), hair=('#5a2a16', '#9a5a30'), **k):
    hd = dict(dict(turn=0., angry=1., lid=.8), **head)
    def hf(x):
        _long_hair(x, *hair); warrior_head(x, t, wind=.5, **hd)
        if king: _horned_helm(x)
        else: _hair_cap(x, t, hair[0], hair[1], 13, False, locks=True)
    with style(skin=skin, hair=hair, beard='full', paint=False, scar=king, iris=('#c8a030', '#ffe070') if king else ('#3a3a2a', '#7a7a4a'), extra=_woad, eye_h=.85):
        warrior(x, t, head=hd, head_fn=hf, cloak='#3a2a1c' if king else None, stripe=False, wraps='#3a2a1e', achains=king, straps=True, pauldron=True,
                skirt=('#4a3420', '#5a4028', '#3a2a18', '#5a4028', '#4a3420'), fur='#6a4a30' if king else '#5a4632', collar='#3a2a1c', belt=True, **k)
        if weapon_a is not None:   # axe
            hx, hy = k.get('hr', (235, 250))
            spear(x, hx, hy, weapon_a, 380, 220, '#4a3020')
            ca, sa = math.cos(weapon_a), math.sin(weapon_a); ax, ay = hx + ca * 330, hy + sa * 330
            shape(x, [(ax - sa * 10, ay + ca * 10), (ax - sa * 150 - ca * 70, ay + ca * 150 - sa * 70), (ax - sa * 170 + ca * 40, ay + ca * 170 + sa * 40, 1), (ax - sa * 120 + ca * 90, ay + ca * 120 + sa * 90), (ax + ca * 40, ay + sa * 40)],
                  '#8a8690', sh=14, rim=6, lw=4.4)
            fist(x, hx, hy, weapon_a, 1.06)


# ================================================================== Chapter 5-6 cast (10 Dec 2026)
# ------------------------------------------------------------------ village people: plain wool tunics and himations, earth colours, no armour
VILLAGERS = dict(
    man=dict(skin=('#c8946c', '#9a6a4a'), hair=('#2a1c14', '#5a4430'), robe='#6a5a3e', cloak='#4a3a2a', beard='full', grey=False),
    elder=dict(skin=('#c09070', '#946850'), hair=('#9a948c', '#d0c8c0'), robe='#5a4a5a', cloak='#3a2e3a', beard='full', grey=True),
    woman=dict(skin=('#dcae88', '#ae8064'), hair=('#2a1810', '#5e3e28'), robe='#7a4a3a', veil='#8a7a5a'),
    girl=dict(skin=('#e0b08a', '#b08066'), hair=('#3a2216', '#6a4a30'), robe='#8a6a4a'),
)


def villager3(x, t, kind='man', head=dict(), robe=None, **k):
    """a villager of Athena's village (6.4-6.11): men/elders on the warrior body in a plain tunic, women on goddess3 with a veil"""
    v = VILLAGERS[kind]; col = robe or v['robe']
    if kind in ('woman', 'girl'):
        goddess3(x, t, col, trim='#8a6a3a', skin=v['skin'], hair=v['hair'], iris=('#3a2a1a', '#7a5a3a'), head=dict(dict(sad=.3), **head),
                 veil=v.get('veil'), length=.8 if kind == 'woman' else 1.1, seed=11 if kind == 'woman' else 12, **k)
        return
    hd = dict(dict(turn=0., angry=0., lid=.85, sad=.3), **head)
    def hf(x):
        if v['grey']: _long_hair(x, *v['hair'])
        warrior_head(x, t, wind=.3, **hd); _hair_cap(x, t, v['hair'][0], v['hair'][1], 17, False, locks=not v['grey'])
    def extra(x, where, F):
        if where == 'chest': _tunic(x, F, col)
    with style(skin=v['skin'], hair=v['hair'], beard=v['beard'], paint=False, scar=False, iris=('#2a1a10', '#6a4a2a'), eye_h=.8):
        warrior(x, t, head=hd, head_fn=hf, cloak=v['cloak'], stripe=False, wraps='#5a4a3a', achains=False, straps=False, pauldron=False,
                skirt=(col, mixc(col, '#000000', .25), col, mixc(col, '#000000', .25), col), fur=None, collar=None, belt=False, extra=extra, **k)


# ================================================================== Chapter 7-8 cast (10 Dec 2026)
# ------------------------------------------------------------------ the Furies: grey-violet skin, wild hair, glowing eyes, bat wings, talons
FURIES = dict(
    alecto=dict(skin=('#9a8aa8', '#6a5a7a'), hair=('#1a1020', '#4a3060'), robe='#2a1a3a', trim='#8a5ac8', wing='#24162e', eye='#d890ff', crown=True),
    megaera=dict(skin=('#a08a8a', '#705a5a'), hair=('#2a1014', '#6a2a2a'), robe='#3a1418', trim='#c84a4a', wing='#2e1416', eye='#ff6a4a', crown=False),
    tisiphone=dict(skin=('#8a9a92', '#5a6a64'), hair=('#101a18', '#2a4a44'), robe='#162a28', trim='#4ac8a8', wing='#14221e', eye='#8affd8', crown=False),
)


def wing(x, t, s, col, spread=1., flap=0., seed=0):
    """a bat wing from the shoulder (s = -1 left / 1 right); flap in radians (+ = up)"""
    c = x.c; c.save(); c.translate(s * 110, -80); c.rotate(math.degrees(-s * flap)); c.translate(-s * 110, 80)
    sp = spread; el = (s * 340 * sp, -430 * sp + 40); tip = (s * 690 * sp, -520 * sp + 60)
    fingers = ((s * 640 * sp, -60), (s * 450 * sp, 50), (s * 250 * sp, 110))
    pts = [(s * 90, -150), el, tip, fingers[0], (s * 540 * sp, -120), fingers[1], (s * 370 * sp, -40), fingers[2], (s * 190 * sp, 10), (s * 100, 40)]
    wf = sway(0, 0, 8, t, 1.6, .012, 1.4, 160, seed=31 + seed + s, wind=.5)
    def bones(cc, p):
        for q in ((el, tip), (el, fingers[0]), (el, fingers[1]), (el, fingers[2])): ink(x, [q[0], q[1]], 6, f=wf, c=x.L.shade(col), a=.9)
        for k_ in range(3): tone(x, [el, fingers[k_], fingers[k_ + 1] if k_ < 2 else (s * 100, 40)], x.L.lit(col), .18, f=wf)
    shape(x, pts, col, f=wf, sh=20, rim=8, lw=5, n=3, inner=bones)
    ink(x, [(s * 90, -150), el, tip], 11, f=wf, c=x.L.base(col))
    c.restore()


def talons(x, px, py, ang=0., s=1., curl=(0, 0, 0, 0), flip=1, col='#1a1418', ln=46):
    """dark claws on the fingertips of a cast2.hand_ drawn with the same arguments"""
    c = x.c; c.save(); c.translate(px, py); c.rotate(math.degrees(ang)); c.scale(s, s * flip)
    lens = (92, 104, 98, 78)
    for i in range(4):
        cu = clamp(curl[i]); y0 = -44 + i * 29; l = lens[i]
        if cu < .5:
            a = (-.20 + i * .135) * (1 - cu) + cu * .5; tx, ty = 44 + l * 1.02 * math.cos(a), y0 + l * .95 * math.sin(a)
        else:
            k_ = (cu - .5) / .5; a = 1.1 + .6 * k_; tx, ty = 44 + l * .37 - 10 * k_ + 6, y0 + 16
        shape(x, [(tx - 8 * math.sin(a) - 4, ty - 9), (tx + ln * math.cos(a + .35), ty + ln * math.sin(a + .35), 1), (tx + 8 * math.sin(a) - 4, ty + 9)], col, sh=0, rim=3, lw=2.6, n=2)
    c.restore()


def claw(x, px, py, ang=0., s=1., curl=(0, 0, 0, 0), skin='#9a8aa8', flip=1):
    hand_(x, px, py, ang, s, curl, .1, skin, flip=flip); talons(x, px, py, ang, s, curl, flip)


def _wild_hair(x, t, hair, hair_l, seed=0):
    """spiky locks standing out around the head (head space)"""
    hf = sway(0, 0, 14, t, 1.4, .012, 1.5, 200, seed=seed, wind=.6)
    for i in range(11):
        a = math.pi * (1.05 + .9 * i / 10); r0, r1 = 150, 250 + 50 * ((i * 7) % 3)
        p0 = (r0 * math.cos(a), r0 * math.sin(a) * 1.1 - 40); p1 = (r1 * math.cos(a + .12), r1 * math.sin(a + .12) * 1.15 - 40)
        shape(x, [(p0[0] - 30 * math.sin(a), p0[1] + 30 * math.cos(a)), p1 + (1,), (p0[0] + 30 * math.sin(a), p0[1] - 30 * math.cos(a))], hair if i % 2 else hair_l, f=hf, sh=6, rim=4, lw=4, n=3)


def _spike_crown(x, col='#2a1a30', gem_='#d890ff'):
    for a in (-120, -60, 0, 60, 120):
        shape(x, [(a - 16, -176 + abs(a) * .3), (a, -280 + abs(a) * .5 - 20 * (a == 0), 1), (a + 16, -176 + abs(a) * .3)], col, sh=4, rim=3, lw=3.4, n=2)
    shape(x, [(-140, -150), (0, -184), (140, -150), (136, -130), (0, -162), (-136, -130)], col, sh=4, rim=3, lw=3.4, n=2,
          inner=lambda cc, p: cc.drawCircle(0, -168, 11, P(x.L.base(gem_))) if FULL(x) else None)


def _eye_glow(x, col, a=1., turn=0.):
    if not FULL(x) or a <= 0: return
    for s in (-1, 1):
        ex = s * 72 + turn * 40
        x.c.drawCircle(ex, -12, 34, P(col, .35 * a, BlendMode=skia.BlendMode.kPlus)); x.c.drawCircle(ex, -12, 12, P('#ffffff', .6 * a, BlendMode=skia.BlendMode.kPlus))


def _fury_gear(x, t, who):
    """each sister her own headgear: Alecto a bronze mask-helm with a fringe, Megaera ram horns and a red arc, Tisiphone a crested helm"""
    if who == 'alecto':
        hf = sway(0, 0, 10, t, 1.3, .01, 1.3, 180, seed=81, wind=.5)
        for i in range(10):
            sx_ = -1 if i < 5 else 1; j = i % 5
            shape(x, lock((sx_ * (120 + 10 * j), -150 + 26 * j), (sx_ * (150 + 22 * j), 140 + 30 * (j % 3)), 28, sx_ * 8), '#6a4a1e' if i % 2 else '#8a6428', f=hf, sh=4, rim=3, lw=3, n=3)
        shape(x, [(-150, -60), (-150, -150), (-90, -214), (0, -236), (90, -214), (150, -150), (150, -60), (110, -120), (60, -160), (0, -174, 1), (-60, -160), (-110, -120)], '#9a7432', sh=10, rim=6, lw=4.4,
              inner=lambda cc, p: ink(x, [(0, -236), (0, -176)], 8, c=x.L.shade('#9a7432')))
        shape(x, [(-16, -236), (0, -300, 1), (16, -236)], '#9a7432', sh=4, rim=3, lw=3.4, n=2)
    elif who == 'megaera':
        for s in (-1, 1):
            shape(x, [(s * 110, -150), (s * 200, -170), (s * 250, -110), (s * 236, -40), (s * 190, -20, 1), (s * 214, -80), (s * 190, -126), (s * 140, -110)], '#3a2a26', sh=8, rim=5, lw=4.4,
                  inner=lambda cc, p, s=s: [ink(x, [(s * (150 + 20 * j), -160 + 10 * j), (s * (160 + 20 * j), -130 + 10 * j)], 3, a=.5) for j in range(4)])
        x.c.drawArc(skia.Rect(-210, -330, 210, -110), 200, 140, False, stroke(x.L.ink, 26)); x.c.drawArc(skia.Rect(-210, -330, 210, -110), 200, 140, False, stroke(x.L.base('#8a1a1a'), 16))
        _spike_crown(x, '#2a1a1a', '#ff6a4a')
    else:
        shape(x, [(-146, -40), (-150, -150), (-90, -214), (0, -232), (90, -214), (150, -150), (146, -40), (120, 40), (96, -60), (60, -150), (0, -170, 1), (-60, -150), (-96, -60), (-120, 40)], '#7a6a34', sh=10, rim=6, lw=4.4)
        for i in range(9):
            a = math.pi * (1.15 + .7 * i / 8)
            shape(x, [(150 * math.cos(a - .08), 150 * math.sin(a - .08) - 130), (290 * math.cos(a), 290 * math.sin(a) - 130, 1), (150 * math.cos(a + .08), 150 * math.sin(a + .08) - 130)], '#a89040', sh=4, rim=3, lw=3, n=2)


def fury3(x, t, who='alecto', head=dict(), wings=1., flap=None, eyes=1., hl=(-60, 210), hr=(60, 220), claws=True, **k):
    """a Fury (Alecto the queen, Megaera, Tisiphone): pilot-style goddess body, bat wings behind, talons, glowing eyes"""
    v = FURIES[who]; c = x.c
    fl = .12 * math.sin(t * 3.1 + len(who)) if flap is None else flap
    if wings > 0:
        for s in (-1, 1): wing(x, t, s, v['wing'], wings, fl, seed=len(who))
    hd = dict(dict(angry=.7, sad=0., lid=.8), **head)
    goddess3(x, t, v['robe'], trim=v['trim'], skin=v['skin'], hair=v['hair'], iris=('#1a0a20', v['eye']), head=hd, hl=hl, hr=hr, length=1.5, seed=20 + len(who), **k)
    hy = -234 + 4 * math.sin(t * 2.2)
    c.save(); c.translate(0, hy)
    _wild_hair(x, t, v['hair'][0], v['hair'][1], seed=40 + len(who))
    _fury_gear(x, t, who)
    _eye_glow(x, v['eye'], eyes, hd.get('turn', 0.))
    c.restore()
    if claws and FULL(x):
        for side, (hx, hy_) in ((-1, hl), (1, hr)):
            s0 = (side * 150, -40); e = max((ik(s0, (hx, hy_), 130, 130, 1), ik(s0, (hx, hy_), 130, 130, -1)), key=lambda q: q[1])
            talons(x, hx, hy_, math.atan2(hy_ - e[1], hx - e[0]), .62, (.55, .55, .55, .55), side, ln=30)


# ------------------------------------------------------------------ Orkos: son of Ares, the oath keeper. Grey-blue skin, pale eyes, a dark hood, iron
def _hood(x, t, col, up=1.):
    if up <= 0: return
    hf = sway(0, 0, 10, t, 1., .008, 1.2, 200, seed=55, wind=.3)
    for s in (-1, 1):
        shape(x, [(s * 120, -200), (s * 200, -120), (s * 214, 60), (s * 190, 220), (s * 150, 230), (s * 162, 40), (s * 150, -110), (s * 90, -176)], col, f=hf, sh=12, rim=6, lw=4.6)
    shape(x, [(-190, -120), (-140, -220), (0, -262), (140, -220), (190, -120), (130, -170), (0, -200), (-130, -170)], col, f=hf, sh=12, rim=6, lw=4.6,
          inner=lambda cc, p: ink(x, [(-120, -190), (0, -228), (120, -190)], 4, f=hf, a=.5))


# ------------------------------------------------------------------ own faces (pass 2, user 10 Dec 2026: no more look-alikes). Head space like warrior_head: skull centre (0,0)
FACE = dict(   # skull outline, eye centre x, eye y
    queen=dict(sk=[(-120, 0), (-121, -84), (-92, -152), (-30, -180), (30, -180), (92, -152), (121, -84), (120, 0), (110, 78), (82, 140), (36, 186), (0, 198, 1), (-36, 186), (-82, 140), (-110, 78)], ex=56, ey=-2),
    sun=dict(sk=[(-132, 0), (-130, -84), (-98, -152), (-30, -182), (30, -182), (98, -152), (130, -84), (132, 0), (130, 74), (112, 138), (60, 180), (0, 188), (-60, 180), (-112, 138), (-130, 74)], ex=62, ey=0),
    titan=dict(sk=[(-118, -10), (-110, -90), (-72, -150), (0, -170), (72, -150), (110, -90), (118, -10), (140, 64), (132, 140), (78, 184), (0, 196), (-78, 184), (-132, 140), (-140, 64)], ex=56, ey=6),
    gaunt=dict(sk=[(-110, 0), (-112, -90), (-80, -162), (-20, -188), (20, -188), (80, -162), (112, -90), (110, 0), (100, 88), (70, 160), (30, 204), (0, 210), (-30, 204), (-70, 160), (-100, 88)], ex=54, ey=0),
)


def face3(x, t, kind, skin, hair, iris=('#4a2a14', '#8a5a2a'), turn=0., nod=0., angry=0., lid=.9, look=(0., 0.), o=0., sad=0., glow_eyes=None, frown=0., **_):
    """a face of its own (not the pilot's head): kind = queen (Persephone), sun (Helios), titan (Atlas), gaunt (Orkos)"""
    c, L = x.c, x.L; Fd = FACE[kind]; sc = skin[0]; S = L.shade(sc)
    def fx(a, d=38): return a * (1 - .10 * abs(turn)) - abs(a) * a * .00045 * turn * (1 if a * turn > 0 else -1) * .6 + turn * d
    def fp(pts, d=38, e=14): return [(fx(p[0], d), p[1] + nod * e) + tuple(p[2:]) for p in pts]
    lid = lid * (1 - .9 * max(0., 1 - abs((t + len(kind) * .7) % 3.7 - .1) / .08))   # blink
    sk = Fd['sk']; hw = abs(sk[0][0])
    for s in (-1, 1):   # ears (the queen's are under her hair)
        if s * turn < .55 and kind != 'queen':
            ex = s * (hw + 2) * (1 - .06 * abs(turn)) - turn * 18; y0 = 10 if kind == 'titan' else -18
            shape(x, [(ex - s * 8, y0), (ex + s * 20, y0 - 8), (ex + s * 26, y0 + 22), (ex + s * 12, y0 + 52), (ex - s * 8, y0 + 48)], sc, sh=7, lw=4)
            ink(x, [(ex + s * 4, y0 + 8), (ex + s * 16, y0 + 8), (ex + s * 14, y0 + 30)], 4)
    def model(cc, p):
        for s in (-1, 1):   # eye sockets
            tone(x, fp([(s * 116, -30), (s * 56, -42), (s * 10, -8), (s * 4, 14), (s * 34, 18), (s * 70, 30), (s * 108, 12)], 40), S, (.55 if s < 0 else .42) * {'titan': 1.4, 'gaunt': 1.4, 'queen': .55}.get(kind, 1.))
        if kind == 'queen':   # high cheekbones, a soft plum shadow on the lids
            for s in (-1, 1):
                ink(x, fp([(s * 112, 40), (s * 92, 70), (s * 96, 96)], 30), 3, a=.3)
                tone(x, fp([(s * 20, -26), (s * 56, -40), (s * 96, -30), (s * 102, -12), (s * 56, -22), (s * 22, -10)], 46), L.base('#5a2a4a'), .55)
        if kind == 'sun':     # a hard young jaw, a cleft chin
            for s in (-1, 1): tone(x, fp([(s * 132, 40), (s * 112, 60), (s * 96, 120), (s * 60, 176), (s * 112, 138)], 30), S, .45)
        if kind == 'titan':   # mottled stone skin, deep creases
            for i in range(9):
                a, b = (_hh(i + 3) - .5) * 200, -150 + _hh(i + 40) * 300; r = 22 + 26 * _hh(i + 9)
                tone(x, fp([(a - r, b), (a, b - r * .8), (a + r, b), (a, b + r * .8)], 30), L.base('#b0706a' if i % 2 else '#4a3a4e'), .3)
            for s in (-1, 1): tone(x, fp([(s * 140, 40), (s * 116, 60), (s * 100, 130), (s * 70, 184), (s * 126, 140)], 30), S, .55)
        if kind == 'gaunt':   # hollow cheeks, rings under the eyes
            for s in (-1, 1):
                tone(x, fp([(s * 108, 30), (s * 76, 60), (s * 66, 130), (s * 84, 160), (s * 104, 100)], 30), S, .7)
                tone(x, fp([(s * 20, 22), (s * 56, 30), (s * 92, 20), (s * 86, 40), (s * 54, 48), (s * 24, 38)], 44), L.base('#3a3a5a'), .5)
        cc.drawRect(skia.Rect(-220, -200, 220, 180), linear(0, -180, 0, 120, [('#fff4de', .22), ('#000000', 0.)]))
    shape(x, sk, sc, inner=model, sh=20, rim=9, lw=5)
    if not FULL(x): return
    # --- brows
    a, b = angry, sad
    if kind == 'queen':
        for s in (-1, 1): ink(x, fp([(s * 20, -46 + 8 * a - 18 * b), (s * 60, -70 - 4 * a - 4 * b), (s * 104, -60 - 6 * a + 12 * b)], 52), 7, c=L.base(hair[0]), t0=.2, t1=.7)
    elif kind == 'sun':
        for s in (-1, 1): shape(x, fp([(s * 16, -38 + 12 * a), (s * 60, -56 - 2 * a), (s * 112, -50 - 8 * a), (s * 108, -40 - 8 * a), (s * 60, -44), (s * 18, -28 + 12 * a)], 52), hair[0], sh=4, rim=3, lw=3)
    elif kind == 'gaunt':
        for s in (-1, 1): ink(x, fp([(s * 18, -40 + 6 * a - 22 * b), (s * 60, -52 - 2 * a - 6 * b), (s * 100, -42 - 4 * a + 14 * b)], 52), 8, c=L.base(hair[0]), t0=.3, t1=.5)
    # --- nose
    if kind == 'titan':
        shape(x, fp([(-30, -8), (30, -8), (52, 36), (30, 58), (0, 50), (-30, 58), (-52, 36)], 58), sc, sh=8, rim=4, lw=4.4,
              inner=lambda cc, p: (tone(x, fp([(-52, 36), (-30, 58), (0, 50), (0, 30)], 58), S, .6), [cc.drawOval(skia.Rect(fx(s_ * 26 - 10, 58), 40 + nod * 14, fx(s_ * 26 + 10, 58), 52 + nod * 14), P('#140a0c', .8)) for s_ in (-1, 1)]))
    else:
        nl = {'queen': (-24, 44), 'sun': (-30, 36), 'gaunt': (-30, 46)}[kind]
        tone(x, fp([(4 - 12 * turn, nl[0] + 10), (18, nl[1] - 10), (20, nl[1]), (0, nl[1] + 6), (-14, nl[1] + 2)], 58), S, .3 if kind == 'queen' else .7)
        ink(x, fp([(-2 - 14 * turn, nl[0]), (6 + 12 * turn, nl[1] - 8), (14, nl[1]), (2, nl[1] + 6), (-12, nl[1] + 2)], 58), 4.6 if kind != 'queen' else 3.6)
    # --- eyes
    W_, H_, tilt, r = {'queen': (42, 24, 10, 14), 'sun': (42, 26, 0, 0), 'titan': (32, 16, -4, 10), 'gaunt': (40, 30, -6, 15)}[kind]
    for s in (-1, 1):
        ex, ey = s * Fd['ex'], Fd['ey']; h = H_ * lid
        up, lo = ey - h * .78, ey + h * .55
        e = fp([(ex - s * W_, ey + 2 + 6 * a, 1), (ex - s * W_ * .3, up + 8 * a), (ex + s * W_ * .45, up - tilt * .3), (ex + s * W_, ey - 4 - tilt - 4 * (1 - b), 1), (ex + s * W_ * .5, lo - tilt * .3), (ex - s * W_ * .3, lo + 2)], 46)
        ix, iy = fx(ex + look[0] * 12, 47), ey + look[1] * 8 + nod * 14
        def ei(cc, p, ix=ix, iy=iy, up=up):
            if r:
                cc.drawCircle(ix, iy, r + 3, P(L.ink)); cc.drawCircle(ix, iy, r, P(iris[0])); cc.drawCircle(ix, iy + 3, r * .7, P(iris[1]))
                cc.drawCircle(ix, iy, r * .45, P('#140a0c')); cc.drawCircle(ix - r * .4, iy - r * .4, r * .3, P('#ffffff'))
            else: cc.drawCircle(ix, iy, 40, P('#fff6d8'))
            tone(x, [(fx(ex - 60, 46), up - 22), (fx(ex + 60, 46), up - 22), (fx(ex + 60, 46), up + 6), (fx(ex - 60, 46), up + 6)], S, .6)
        shape(x, e, '#f6ecd9' if r else '#fff6d8', inner=ei, sh=0, lw=3.4)
        ink(x, [e[0], e[1], e[2], e[3]], 9 if kind != 'titan' else 7, t0=.25, t1=.15)
        if kind == 'queen':   # winged liner and lashes
            ink(x, fp([(ex + s * W_, ey - 4 - tilt - 4 * (1 - b)), (ex + s * (W_ + 24), ey - 20 - tilt)], 46), 6, t1=.8)
            for k_ in range(3): ink(x, fp([(ex + s * (8 + 12 * k_), up - 2 + 2 * k_), (ex + s * (18 + 14 * k_), up - 16 + 3 * k_)], 46), 3.4 - .6 * k_, a=.9)
        if kind == 'gaunt': ink(x, fp([(ex - s * 28, lo + 12), (ex + s * 2, lo + 20), (ex + s * 32, lo + 10)], 44), 3.4, a=.6)
        if kind == 'titan':   # sunk under the brow ridge
            tone(x, fp([(ex - 50, ey - 30), (ex + 50, ey - 30), (ex + 50, ey - 6), (ex - 50, ey - 6)], 46), S, .5)
        if glow_eyes:
            c.drawCircle(ix, iy, 38, P(glow_eyes, .5, BlendMode=skia.BlendMode.kPlus)); c.drawCircle(ix, iy, 16, P('#ffffff', .7, BlendMode=skia.BlendMode.kPlus))
    if kind == 'titan':   # the heavy brow ridge, the frown furrows
        shape(x, fp([(-128, -36), (-70, -62 - 6 * a), (-12, -40 + 6 * a), (0, -36 + 8 * a), (12, -40 + 6 * a), (70, -62 - 6 * a), (128, -36), (118, -16), (64, -34), (14, -18 + 6 * a), (-14, -18 + 6 * a), (-64, -34), (-118, -16)], 52), sc, sh=8, rim=5, lw=4.4)
        for yy in (-96, -76): ink(x, fp([(-60, yy), (0, yy + 8 * a), (60, yy)], 40), 4, a=.5)
        for s in (-1, 1): ink(x, fp([(s * 44, 34), (s * 66, 80), (s * 76, 120)], 50), 5, a=.6)   # nose-to-mouth creases
    # --- mouth
    my = {'queen': 112, 'sun': 106, 'titan': 128, 'gaunt': 124}[kind]; mw = {'queen': 36, 'sun': 46, 'titan': 62, 'gaunt': 36}[kind]
    if o > .05:
        shape(x, fp([(-mw, my - 2), (0, my - 6 - 4 * o), (mw, my - 2), (mw * .7, my + 20 + 44 * o), (0, my + 26 + 52 * o), (-mw * .7, my + 20 + 44 * o)], 46), '#3a0c14', sh=0, lw=4.4,
              inner=lambda cc, p: tone(x, fp([(-mw, my - 8), (mw, my - 8), (mw * .8, my + 8), (-mw * .8, my + 8)], 46), L.base('#ece2cc')))
        if kind == 'queen': ink(x, fp([(-mw, my - 2), (0, my - 8), (mw, my - 2)], 46), 7, c=L.base('#8a1a2a'))
    elif kind == 'queen':   # full dark-red lips
        shape(x, fp([(-mw, my), (-14, my - 10), (0, my - 6), (14, my - 10), (mw, my), (0, my + 4)], 46), '#8a1a2a', sh=4, rim=3, lw=3)
        shape(x, fp([(-mw + 4, my + 2), (mw - 4, my + 2), (22, my + 18), (0, my + 22), (-22, my + 18)], 46), '#a42a36', sh=6, rim=4, lw=3,
              inner=lambda cc, p: tone(x, fp([(-12, my + 8), (12, my + 8), (6, my + 13), (-6, my + 13)], 46), L.lit('#e07a80'), .6))
    else:
        dn = {'sun': 4, 'titan': 14, 'gaunt': 8}[kind] + 8 * a
        ink(x, fp([(-mw, my + dn), (-mw * .4, my - 2), (0, my), (mw * .4, my - 2), (mw, my + dn)], 46), 6 if kind != 'titan' else 8)
        tone(x, fp([(-mw * .5, my + 12), (mw * .5, my + 12), (0, my + 24)], 46), S, .5)
    if kind == 'sun': ink(x, fp([(0, 160), (0, 178)], 46), 3.4, a=.5)


def _eye_glow2(x, kind, col, a=1., turn=0.):
    if not FULL(x) or a <= 0: return
    Fd = FACE[kind]
    for s in (-1, 1):
        ex = s * Fd['ex'] + turn * 40
        x.c.drawCircle(ex, Fd['ey'], 34, P(col, .35 * a, BlendMode=skia.BlendMode.kPlus)); x.c.drawCircle(ex, Fd['ey'], 12, P('#ffffff', .6 * a, BlendMode=skia.BlendMode.kPlus))


def _bare_arm(x, s0, hand, skin, side, bands=None, w=(64, 54, 42), l=(150, 150), hs=.62, curl=(.5, .5, .5, .5)):
    e = max((ik(s0, hand, l[0], l[1], 1), ik(s0, hand, l[0], l[1], -1)), key=lambda q: q[1])
    d = math.hypot(hand[0] - s0[0], hand[1] - s0[1]); m = l[0] + l[1] - 2
    if d > m: hand = (s0[0] + (hand[0] - s0[0]) * m / d, s0[1] + (hand[1] - s0[1]) * m / d)
    g = lambda p, q, u: (lerp(p[0], q[0], u), lerp(p[1], q[1], u))
    shape(x, limb_pts([s0, e, hand], list(w)), skin, raw=True, sh=9, rim=5, lw=4.6)
    for (p, q, u0, u1, wd, col) in (bands or ()):
        A_, B_ = (s0, e) if p == 'up' else (e, hand)
        shape(x, limb_pts([g(A_, B_, u0), g(A_, B_, u1)], [wd, wd]), col, raw=True, sh=6, rim=4, lw=3.6,
              inner=lambda cc, pp, A_=A_, B_=B_, u0=u0, u1=u1: ink(x, [g(A_, B_, (u0 + u1) / 2)], 3) if False else None)
    hand_(x, hand[0], hand[1], math.atan2(hand[1] - e[1], hand[0] - e[0]), hs, curl, .1, skin, flip=side)
    return e, hand


# ------------------------------------------------------------------ Orkos: son of Ares, the oath keeper. Gaunt young face, long dark hair, a dark hood, a monk's robe over iron
def orkos3(x, t, head=dict(), hood=1., **k):
    hd = dict(dict(turn=0., angry=.15, sad=.6, lid=.8), **head)
    def hf(x):
        _long_hair(x, '#16141c', '#3a3a4a'); face3(x, t, 'gaunt', ('#a2a8b8', '#6a7088'), ('#16141c', '#3a3a4a'), iris=('#4a6a8a', '#d8ecff'), **hd)
        _hair_cap(x, t, '#16141c', '#3a3a4a', 23, False, locks=True); _hood(x, t, '#16161e', hood); _eye_glow2(x, 'gaunt', '#c8e0ff', .3, hd.get('turn', 0.))
    def extra(x, where, F):
        if where == 'chest':   # a long dark robe crossed over the chest, a silver clasp, a rope belt
            shape(x, [(-150, -100), (-40, -110), (0, 40, 1), (40, -110), (150, -100), (190, 80), (200, 560), (-200, 560), (-190, 80)], '#1e1e28', f=F, sh=20, rim=8, lw=5,
                  inner=lambda cc, p: ([ink(x, q, 7, f=F, a=.7) for q in (((-100, -60), (-130, 200), (-120, 540)), ((90, -50), (120, 220), (110, 540)), ((0, 60), (-10, 300), (10, 540)))],
                                       tone(x, [(60, -100), (190, 80), (200, 560), (110, 560)], x.L.shade('#1e1e28'), .5, f=F)))
            shape(x, [(-40, -110), (0, 40, 1), (40, -110), (20, -110), (0, -20), (-20, -110)], '#3a3a4c', f=F, sh=4, rim=3, lw=3.4)
            x.c.drawCircle(*F(0, 40), 16, P(x.L.base('#c8ccd8'))); ink(x, [(-196, 300), (0, 316), (196, 300)], 9, f=F, c=x.L.base('#5a5040'))
    with style(skin=('#a2a8b8', '#6a7088'), hair=('#16141c', '#3a3a4a'), beard='none', paint=False, scar=False, iris=('#4a6a8a', '#d8ecff'), eye_h=.85):
        warrior(x, t, head=hd, head_fn=hf, cloak='#22222e', stripe=False, wraps='#3a3a44', achains=True, straps=False, pauldron=False,
                skirt=None, fur=None, collar=None, belt=False, extra=extra, **k)


# ------------------------------------------------------------------ Persephone: queen of the dead. Long face, almond eyes, dark curls, gold laurel, ivory gown, crimson cloak, pomegranate
def _curls_back(x, t, hair, hair_l, seed=0, length=1.):
    hf = sway(0, 0, 14, t, 1., .007, 1.3, 220, seed=seed, wind=.35)
    pts = []
    for i in range(48):
        a = math.tau * i / 48; ry = 230 if math.sin(a) < 0 else 520 * length
        rr = 1 + .07 * abs(math.sin(a * 9))
        pts.append((236 * math.cos(a) * rr, 30 + ry * math.sin(a) * rr))
    def cin(cc, p):
        for i in range(22):
            a, b = (_hh(i + seed) - .5) * 400, -150 + _hh(i + 31) * (650 * length)
            ink(x, [(a - 20, b), (a, b - 20), (a + 18, b - 4), (a + 6, b + 18), (a - 14, b + 30)], 4, f=hf, c=x.L.lit(hair_l) if i % 2 else x.L.shade(hair), a=.6)
    shape(x, pts, hair, f=hf, sh=24, rim=9, lw=5, inner=cin)


def _curls_front(x, t, hair, hair_l, seed=0):
    hf = sway(0, 0, 10, t, 1.2, .01, 1.3, 180, seed=seed + 3, wind=.35)
    cap = [(-132, -30), (-142, -128), (-96, -194), (-12, -210), (0, -192, 1), (12, -210), (96, -194), (142, -128), (132, -30), (112, -96), (62, -150), (0, -170, 1), (-62, -150), (-112, -96)]
    shape(x, cap, hair, sh=10, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(s * 10, -196), (s * (40 + k_ * 26), -170 + k_ * 6), (s * (70 + k_ * 20), -110 + k_ * 14)], 3.4, c=x.L.lit(hair_l), a=.5) for s in (-1, 1) for k_ in range(3)])
    for s in (-1, 1):
        for j, (r0, r1, w_) in enumerate((((s * 142, -80), (s * 190, 230), 44), ((s * 160, -20), (s * 214, 300), 40), ((s * 124, -140), (s * 168, 40), 34))):
            shape(x, lock(r0, r1, w_, s * 26), hair if j else hair_l, f=hf, sh=8, rim=5, lw=4.2,
                  inner=lambda cc, p, r0=r0, r1=r1: [ink(x, [(lerp(r0[0], r1[0], u) - 12, lerp(r0[1], r1[1], u)), (lerp(r0[0], r1[0], u) + 10, lerp(r0[1], r1[1], u) + 14)], 3.4, f=hf, a=.5) for u in (.25, .5, .75)])


def pomegranate(x, X, Y, s=1.):
    c = x.c; c.save(); c.translate(X, Y); c.scale(s, s)
    shape(x, [(-46, 0), (-40, -34), (0, -52), (40, -34), (46, 0), (30, 40), (0, 50), (-30, 40)], '#8a1220', sh=12, rim=7, lw=4.4,
          inner=lambda cc, p: tone(x, [(-30, -30), (-10, -44), (-20, -10)], x.L.lit('#ff6a6a'), .5))
    for a in (-14, 0, 14): shape(x, [(a - 6, -48), (a, -68, 1), (a + 6, -48)], '#6a0e18', sh=2, rim=2, lw=3, n=2)
    c.restore()


def persephone3(x, t, head=dict(), eyes=0., hl=(-160, 260), hr=(160, 260), fruit=False, **k):
    c, L = x.c, x.L
    SK, HR, RED, IV, GD = ('#e8c6aa', '#b48a6e'), ('#2a160e', '#6a3a22'), '#7a1420', '#e8dcc8', '#d0a040'
    hd = dict(dict(angry=.3, sad=.05, lid=.72), **head)
    hy = -234 + 4 * math.sin(t * 2.2)
    cf = sway(0, -60, 22, t, .9, .006, 1.25, 260, seed=71, wind=.4)
    shape(x, [(-170, -100), (-290, 80), (-370, 340), (-420, 560), (420, 560), (370, 340), (290, 80), (170, -100), (0, -80)], RED, f=cf, sh=26, rim=10, lw=5.4,   # crimson cloak
          inner=lambda cc, p: [ink(x, q, 9, f=cf, a=.7) for q in (((-200, -20), (-290, 250), (-340, 540)), ((200, -20), (290, 250), (340, 540)), ((-120, 200), (-160, 540)), ((130, 200), (170, 540)))])
    c.save(); c.translate(0, hy); _curls_back(x, t, HR[0], HR[1], 61, 1.); c.restore()
    shape(x, [(-50, -170), (50, -170), (60, -110), (150, -92), (196, -30), (176, 70), (-176, 70), (-196, -30), (-150, -92), (-60, -110)], SK[0], sh=14, rim=7, lw=5,   # neck, bare shoulders
          inner=lambda cc, p: (ink(x, [(-110, -70), (-40, -60)], 3.4, a=.5), ink(x, [(110, -70), (40, -60)], 3.4, a=.5), tone(x, [(-50, -170), (-10, -110), (-50, -100)], L.shade(SK[0]), .6)))
    gf = sway(0, 0, 12, t, 1., .006, 1.2, 260, seed=72, wind=.3)
    def gin(cc, p):
        for q in (((-90, 0), (-140, 240), (-190, 540)), ((-20, 120), (-30, 330), (-40, 540)), ((60, 120), (90, 330), (110, 540)), ((130, 40), (170, 260), (210, 540))): ink(x, q, 6, f=gf, a=.55)
        tone(x, [(80, -60), (180, 60), (240, 540), (140, 540)], L.shade(IV), .5, f=gf)
    shape(x, [(-56, -112), (-22, -30), (0, 50, 1), (22, -30), (56, -112), (120, -60), (176, 40), (206, 200), (250, 560), (-250, 560), (-206, 200), (-176, 40), (-120, -60)], IV, f=gf, sh=22, rim=10, lw=5.4, inner=gin)
    shape(x, [(-180, 132), (0, 120), (180, 132), (184, 168), (0, 158), (-184, 168)], GD, sh=6, rim=4, lw=4, inner=lambda cc, p: [shape(x, [(a - 10, 145), (a, 126, 1), (a + 10, 145), (a, 160)], '#a87a28', sh=0, lw=2.4, n=2) for a in range(-160, 170, 40)])
    for j in range(5): shape(x, [(-8, 170 + 40 * j), (0, 150 + 40 * j, 1), (8, 170 + 40 * j), (0, 190 + 40 * j, 1)], GD, f=gf, sh=3, rim=2, lw=2.6, n=2)   # gold leaves down the front
    shape(x, [(118, -98), (172, -82), (150, 40), (60, 200), (-40, 320), (-110, 300), (-20, 180), (60, 40)], RED, f=gf, sh=14, rim=6, lw=4.6,   # crimson sash draped over the shoulder
          inner=lambda cc, p: [ink(x, q, 4, f=gf, a=.5) for q in (((140, -60), (100, 60), (20, 220)), ((120, 0), (40, 160), (-60, 290)))])
    _bare_arm(x, (-160, -40), hl, SK[0], -1, (('up', 0, .22, .36, 86, GD), ('lo', 0, .72, .86, 64, GD)), w=(78, 64, 50))
    _, hpos = _bare_arm(x, (160, -40), hr, SK[0], 1, (('up', 0, .22, .36, 86, GD), ('lo', 0, .72, .86, 64, GD)), w=(78, 64, 50), curl=(.75, .75, .75, .75) if fruit else (.5, .5, .5, .5))
    if fruit: pomegranate(x, hpos[0], hpos[1] - 50, .9)
    c.save(); c.translate(0, hy)
    face3(x, t, 'queen', SK, HR, iris=('#3a1a10', '#9a6a3a'), **hd)
    _curls_front(x, t, HR[0], HR[1], 61)
    _wreath(x, GD, '#a87a28')
    if FULL(x):
        for s in (-1, 1): shape(x, [(s * 122, 50), (s * 130, 74), (s * 122, 100, 1), (s * 114, 74)], GD, sh=3, rim=2, lw=2.6, n=2)   # earrings
    _eye_glow2(x, 'queen', '#c080ff', eyes, hd.get('turn', 0.))
    c.restore()


# ------------------------------------------------------------------ Atlas: the titan. Four arms, a small bald head sunk between huge shoulders, mottled stone skin, bronze cuffs
def atlas3(x, t, head=dict(), hl=(-440, 40), hr=(440, 40), **k):
    c, L = x.c, x.L
    SK, BR, CL = '#8a7a8e', '#a8783a', '#2e241e'
    hd = dict(dict(turn=0., angry=1., lid=.8), **head)
    F = breathe(40, t, .012, .3)
    cuff = lambda: (('lo', 0, .66, .84, 120, BR),)
    for s in (-1, 1):   # the lower pair of arms, behind
        _bare_arm(x, (s * 250, 70), (s * 560, 340 + 30 * math.sin(t * 1.3 + s)), SK, s, cuff(), w=(150, 128, 104), l=(230, 230), hs=1.25)
    shape(x, [(-80, -330), (80, -330), (150, -230), (320, -170), (350, -90), (-350, -90), (-320, -170), (-150, -230)], SK, f=F, sh=20, rim=9, lw=5.4,   # trapezius
          inner=lambda cc, p: [ink(x, [(s * 90, -300), (s * 170, -210), (s * 300, -160)], 4, f=F, a=.4) for s in (-1, 1)])
    def tin(cc, p):
        for s in (-1, 1):
            ink(x, [(s * 10, -150), (s * 160, -130), (s * 300, -60), (s * 280, 40), (s * 150, 70), (s * 20, 50)], 6, f=F, a=.55)   # pecs
            for j in range(3): ink(x, [(s * 20, 120 + 70 * j), (s * 110, 110 + 70 * j)], 5, f=F, a=.45)
            tone(x, [(s * 300, -100), (s * 350, 80), (s * 290, 400), (s * 230, 400), (s * 260, 80)], L.shade(SK), .55, f=F)
        ink(x, [(0, 60), (0, 340)], 5, f=F, a=.45)
        for s in (-1, 1):   # pec masses with the shadow under them, ab blocks
            tone(x, [(s * 20, 40), (s * 150, 70), (s * 280, 30), (s * 290, 70), (s * 150, 110), (s * 20, 90)], L.shade(SK), .6, f=F)
            tone(x, [(s * 30, -140), (s * 200, -130), (s * 280, -70), (s * 200, -100), (s * 40, -110)], L.lit(SK), .35, f=F)
            for j in range(3): tone(x, [(s * 16, 150 + 70 * j), (s * 100, 140 + 70 * j), (s * 104, 168 + 70 * j), (s * 18, 176 + 70 * j)], L.shade(SK), .4, f=F)
        x.c.drawOval(skia.Rect(*F(-10, 350), *F(10, 372)), P(L.shade(SK), .8))
        for i in range(12):
            a, b = (_hh(i + 7) - .5) * 520, -120 + _hh(i + 70) * 480; r = 30 + 40 * _hh(i + 13)
            tone(x, [(a - r, b), (a, b - r * .7), (a + r, b), (a, b + r * .7)], L.base('#b0706a' if i % 2 else '#4a3a4e'), .3, f=F)
    shape(x, [(-350, -100), (-320, -160), (-160, -200), (0, -210), (160, -200), (320, -160), (350, -100), (330, 80), (290, 260), (260, 560), (-260, 560), (-290, 260), (-330, 80)], SK, f=F, sh=26, rim=11, lw=5.6, inner=tin)
    shape(x, [(190, -190), (290, -160), (-170, 410), (-260, 380)], CL, f=F, sh=12, rim=6, lw=4.6,   # torn sash over the shoulder
          inner=lambda cc, p: [ink(x, [(150 - 60 * j, -100 + 80 * j), (210 - 60 * j, -90 + 80 * j)], 3, f=F, a=.5) for j in range(6)])
    lf = sway(0, 450, 14, t, 1.1, .01, 1.3, 160, seed=91, wind=.4)
    shape(x, [(-250, 440), (250, 440), (230, 640), (170, 590), (120, 660), (60, 600), (0, 680), (-60, 600), (-120, 660), (-170, 590), (-230, 640)], CL, f=lf, sh=12, rim=6, lw=4.6,   # torn loincloth
          inner=lambda cc, p: [ink(x, [(a, 460), (a * 1.05, 620)], 3.4, f=lf, a=.45) for a in (-180, -90, 0, 90, 180)])
    shape(x, [(-280, 380), (280, 380), (290, 450), (-290, 450)], CL, f=F, sh=10, rim=5, lw=4.6, inner=lambda cc, p: [ink(x, [(-280, 400 + 16 * j), (280, 400 + 16 * j)], 3, f=F, a=.4) for j in range(3)])
    if FULL(x):
        X_, Y_ = F(0, 414); x.c.drawCircle(X_, Y_, 40, P(L.base(BR))); x.c.drawCircle(X_, Y_, 40, stroke(L.ink, 4)); x.c.drawCircle(X_, Y_, 22, stroke(L.shade(BR), 4))
    for s, hand in ((-1, hl), (1, hr)):   # the upper pair, with deltoid caps over the shoulder
        _bare_arm(x, (s * 320, -110), hand, SK, s, cuff(), w=(170, 140, 116), l=(240, 240), hs=1.35)
        shape(x, [(s * 230, -200), (s * 330, -210), (s * 400, -140), (s * 400, -40), (s * 340, 0), (s * 270, -60)], SK, f=F, sh=14, rim=8, lw=5,
              inner=lambda cc, p, s=s: (tone(x, [(s * 340, -60), (s * 400, -100), (s * 400, -40), (s * 340, 0)], L.shade(SK), .5, f=F), ink(x, [(s * 300, -170), (s * 360, -120)], 3.4, f=F, a=.4)))
    c.save(); c.translate(0, -270 + 3 * math.sin(t * 1.6)); c.scale(.86, .86)
    face3(x, t, 'titan', (SK, '#5a4a60'), ('#2a2028', '#4a3a40'), iris=('#8a4a10', '#ffb050'), **hd)
    _eye_glow2(x, 'titan', '#ffb050', .45, hd.get('turn', 0.))
    c.restore()


# ------------------------------------------------------------------ Helios: the sun god. Young, beardless, golden curls, a crown of sun rays, blazing white eyes, gold and white
def helios3(x, t, head=dict(), **k):
    SK, HR = ('#d8a070', '#a87048'), ('#b07a18', '#f0c050')
    hd = dict(dict(turn=0., angry=.3, lid=.9), **head)
    def hf(x):
        c = x.c
        for i in range(14):   # the crown of rays, behind the head
            a = -math.pi * (.05 + .9 * i / 13); r1 = 300 + 60 * (i % 2) + 14 * math.sin(t * 5 + i)
            shape(x, [(150 * math.cos(a - .1), 150 * math.sin(a - .1) - 40), (r1 * math.cos(a), r1 * math.sin(a) - 40, 1), (150 * math.cos(a + .1), 150 * math.sin(a + .1) - 40)], '#e8b030', sh=6, rim=4, lw=3.6, n=2)
        if FULL(x): glow(c, 0, -80, 320, '#ffd060', .45)
        face3(x, t, 'sun', SK, HR, glow_eyes='#fff0b0', **hd)
        cap = [(-140, -40), (-150, -130), (-100, -200), (0, -218), (100, -200), (150, -130), (140, -40), (118, -100), (60, -150), (0, -160), (-60, -150), (-118, -100)]
        shape(x, cap, HR[0], sh=10, rim=6, lw=4.4, inner=lambda cc, p: [ink(x, [(a - 14, -170 + 14 * (i % 2)), (a, -186), (a + 14, -168)], 3.4, c=x.L.lit(HR[1]), a=.7) for i, a in enumerate(range(-110, 120, 36))])
        shape(x, [(-130, -120), (0, -168), (130, -120), (126, -100), (0, -146), (-126, -100)], '#e8b030', sh=4, rim=3, lw=3.4, n=2)   # gold band
    def extra(x, where, F):
        if where == 'chest':   # white sash with a gold border, a sun disc on the shoulder, a sun on the belt
            shape(x, [(120, -110), (200, -80), (-120, 300), (-200, 260)], '#efe6d2', f=F, sh=12, rim=6, lw=4.6, inner=lambda cc, p: ink(x, [(130, -96), (-190, 270)], 5, f=F, c=x.L.base('#d0a040')))
            for (X_, Y_, r_) in ((160, -96, 46), (0, 290, 40)):
                X2, Y2 = F(X_, Y_)
                for i in range(10):
                    a = math.tau * i / 10; x.c.drawLine(X2 + r_ * math.cos(a), Y2 + r_ * math.sin(a), X2 + r_ * 1.5 * math.cos(a), Y2 + r_ * 1.5 * math.sin(a), stroke(x.L.base('#e8b030'), 6))
                x.c.drawCircle(X2, Y2, r_, P(x.L.base('#e8b030'))); x.c.drawCircle(X2, Y2, r_, stroke(x.L.ink, 4)); x.c.drawCircle(X2, Y2, r_ * .5, stroke(x.L.shade('#e8b030'), 4))
    with style(skin=SK, hair=HR, beard='none', paint=False, scar=False, iris=None, eye_h=.9):
        warrior(x, t, head=hd, head_fn=hf, cloak='#c89a3a', stripe=False, wraps='#b8862a', achains=False, straps=False, pauldron=False,
                skirt=('#e8dcc0', '#f4ead4', '#e0d0b0', '#f4ead4', '#e8dcc0'), fur=None, collar=None, belt=True, extra=extra, **k)


# ------------------------------------------------------------------ service montage: a minotaur (bull head on the warrior body) and a gorgon
def bull_head(x, t, o=0., angry=1., eyes=1.):
    """head space like warrior_head (skull centre (0,0)); muzzle down, horns out"""
    c = x.c; sk, dk = '#5a3a2a', '#3a2418'
    for s in (-1, 1):
        shape(x, [(s * 120, -120), (s * 260, -170), (s * 360, -280), (s * 380, -380, 1), (s * 330, -290), (s * 250, -210), (s * 140, -170)], '#e0d4b8', sh=10, rim=6, lw=4.4,
              inner=lambda cc, p, s=s: [ink(x, [(s * (210 + 40 * k_), -170 - 40 * k_), (s * (226 + 40 * k_), -196 - 40 * k_)], 3, a=.5) for k_ in range(3)])
        shape(x, [(s * 140, -60), (s * 250, -90), (s * 230, -20), (s * 150, 0)], sk, sh=8, rim=5, lw=4)   # ears
    shape(x, [(-150, -150), (0, -190), (150, -150), (170, 0), (120, 120), (110, 230 + 30 * o), (-110, 230 + 30 * o), (-120, 120), (-170, 0)], sk, sh=22, rim=9, lw=5,
          inner=lambda cc, p: (tone(x, [(-150, -150), (-60, -180), (-110, 200), (-150, 40)], x.L.shade(sk), .5), ink(x, [(-60, -120), (0, -100), (60, -120)], 5, a=.6),
                               ink(x, [(-90, -60), (-40, -40)], 7 + 3 * angry), ink(x, [(90, -60), (40, -40)], 7 + 3 * angry)))
    shape(x, [(-120, 120), (120, 120), (130, 230 + 30 * o), (60, 270 + 40 * o), (-60, 270 + 40 * o), (-130, 230 + 30 * o)], '#7a5a4a', sh=10, rim=6, lw=4.6)   # muzzle
    if not FULL(x): return
    for s in (-1, 1):
        c.drawOval(skia.Rect(s * 50 - 16, 190 + 30 * o, s * 50 + 16, 214 + 30 * o), P('#120808'))
        c.drawCircle(s * 66, -30, 15, P('#ff4a2a', eyes)); c.drawCircle(s * 66, -30, 6, P('#fff0c0', eyes))
    c.drawArc(skia.Rect(-36, 220 + 30 * o, 36, 290 + 30 * o), 10, 160, False, stroke('#c8a040', 9))   # nose ring
    if o > .2: c.drawRect(skia.Rect(-80, 268 + 40 * o, 80, 280 + 50 * o), P('#1a0808'))


def minotaur3(x, t, head=dict(), weapon_a=None, **k):
    hd = dict(dict(o=0., angry=1., eyes=1.), **head)
    def hf(x): c = x.c; c.save(); c.translate(0, -30); bull_head(x, t, **hd); c.restore()
    with style(skin=('#7a5444', '#4e3428'), hair=('#2a1810', '#5a3a28'), beard='none', paint=False, scar=False, iris=('#5a1a10', '#ff6a3a'), eye_h=.85):
        warrior(x, t, head=dict(), head_fn=hf, cloak=None, stripe=False, wraps='#3a2a1e', achains=True, straps=True, pauldron=False,
                skirt=('#4a3420', '#5a4028', '#3a2a18', '#5a4028', '#4a3420'), fur='#4a3020', collar=None, belt=True, **k)
        if weapon_a is not None:
            hx, hy = k.get('hr', (235, 250)); spear(x, hx, hy, weapon_a, 420, 240, '#3a2414')
            ca, sa = math.cos(weapon_a), math.sin(weapon_a); ax, ay = hx + ca * 380, hy + sa * 380
            for sg in (-1, 1):
                shape(x, [(ax - sa * 10 * sg, ay + ca * 10 * sg), (ax - sa * 150 * sg - ca * 60, ay + ca * 150 * sg - sa * 60), (ax - sa * 170 * sg + ca * 50, ay + ca * 170 * sg + sa * 50, 1), (ax + ca * 40, ay + sa * 40)], '#8a8690', sh=12, rim=6, lw=4.4)
            fist(x, hx, hy, weapon_a, 1.06)


def _snakes(x, t, seed=0, n=9, col='#4a7a3a', col_l='#8ac860'):
    for i in range(n):
        a = math.pi * (1.0 + 1.0 * i / (n - 1)); ph = t * 3 + i * 1.7 + seed
        r0 = 140; pts = []
        for j in range(6):
            r = r0 + j * 40; aa = a + .25 * math.sin(ph + j * .9) * j / 5
            pts.append((r * math.cos(aa), r * math.sin(aa) * 1.05 - 60))
        ink(x, pts, 26, c=x.L.shade(col)); ink(x, pts, 18, c=x.L.base(col if i % 2 else col_l))
        hx, hy = pts[-1]; ang = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0])
        x.c.save(); x.c.translate(hx, hy); x.c.rotate(math.degrees(ang))
        shape(x, [(-10, -16), (30, -14), (46, 0, 1), (30, 14), (-10, 16)], col, sh=4, rim=3, lw=3, n=2)
        if FULL(x): x.c.drawCircle(26, -6, 4, P('#ffd040'))
        x.c.restore()


def gorgon3(x, t, head=dict(), eyes=1., **k):
    hd = dict(dict(angry=.9, lid=.75), **head)
    goddess3(x, t, '#1e3a24', trim='#a8a040', skin=('#8aa87a', '#5a7a4e'), hair=('#1a2a14', '#3a5a2a'), iris=('#4a4a10', '#ffe040'), head=hd, length=0., seed=41, **k)
    c = x.c; c.save(); c.translate(0, -234 + 4 * math.sin(t * 2.2)); _snakes(x, t, 3); _eye_glow(x, '#ffe040', eyes, hd.get('turn', 0.)); c.restore()


# ================================================================== Chapter 9-10 cast (11 Dec 2026)
# ------------------------------------------------------------------ the gravedigger: a stooped old man with a face of his own (gaunt), bald crown, white fringe,
# a long white beard, deep wrinkles, a patched brown robe, a shovel. smile 0..1; spark = a tiny lightning glint in the eyes (10.4)
def shovel(x, A, B, ext=(.35, 1.25), blade_col='#6a6460', shaft_col='#6a4628'):
    """a shovel along the line from grip A (top hand) through B (lower hand); the spade at the far end"""
    ax, ay = A; bx, by = B; dx, dy = bx - ax, by - ay; ln = math.hypot(dx, dy) or 1.; ux, uy = dx / ln, dy / ln
    p0 = (ax - ux * ln * ext[0], ay - uy * ln * ext[0]); p1 = (ax + ux * ln * (1 + ext[1]), ay + uy * ln * (1 + ext[1]))
    nx, ny = -uy, ux
    shape(x, [(p0[0] + nx * 11, p0[1] + ny * 11), (p1[0] + nx * 10, p1[1] + ny * 10), (p1[0] - nx * 10, p1[1] - ny * 10), (p0[0] - nx * 11, p0[1] - ny * 11)], shaft_col, sh=5, rim=3, lw=4,
          inner=lambda cc, p: [ink(x, [(lerp(p0[0], p1[0], u) + nx * 6, lerp(p0[1], p1[1], u) + ny * 6), (lerp(p0[0], p1[0], u + .05), lerp(p0[1], p1[1], u + .05))], 3, a=.4) for u in (.2, .45, .7)])
    shape(x, [(p0[0] + nx * 40 - ux * 10, p0[1] + ny * 40 - uy * 10), (p0[0] - nx * 40 - ux * 10, p0[1] - ny * 40 - uy * 10), (p0[0] - nx * 34 + ux * 14, p0[1] - ny * 34 + uy * 14), (p0[0] + nx * 34 + ux * 14, p0[1] + ny * 34 + uy * 14)], shaft_col, sh=4, rim=3, lw=3.6, n=2)   # T grip
    sx, sy = p1; w, l = 78, 170
    shape(x, [(sx + nx * w * .7, sy + ny * w * .7), (sx + nx * w + ux * l * .7, sy + ny * w + uy * l * .7), (sx + ux * l, sy + uy * l, 1), (sx - nx * w + ux * l * .7, sy - ny * w + uy * l * .7), (sx - nx * w * .7, sy - ny * w * .7)], blade_col, sh=12, rim=6, lw=4.4,
          inner=lambda cc, p: (ink(x, [(sx + ux * 20, sy + uy * 20), (sx + ux * l * .8, sy + uy * l * .8)], 4, a=.45), tone(x, [(sx + nx * w * .7, sy + ny * w * .7), (sx + ux * l, sy + uy * l), (sx + nx * w + ux * l * .7, sy + ny * w + uy * l * .7)], x.L.shade(blade_col), .5)))
    return math.atan2(uy, ux)


def _old_beard(x, t, col, col_l, smile=0., o=0.):
    hb = sway(0, 120, 6, t, 1., .006, 1.4, 300, seed=61, wind=.35)
    shape(x, [(-112, 50), (-96, 140), (-70, 250), (-40, 360), (0, 430, 1), (40, 360), (70, 250), (96, 140), (112, 50), (80, 150), (40, 176), (0, 182), (-40, 176), (-80, 150)], col, f=hb, sh=16, rim=8, lw=4.6,
          inner=lambda cc, p: [ink(x, [(a, 160 + 10 * (i % 3)), (a * .8, 260 + 20 * (i % 2)), (a * .4, 380)], 3.2, f=hb, c=x.L.lit(col_l), a=.55) for i, a in enumerate(range(-90, 100, 22))])
    for s in (-1, 1):   # the moustache over the mouth, drooping
        shape(x, [(s * 6, 104), (s * 40, 100 - 6 * smile), (s * 84, 118 - 14 * smile), (s * 100, 160 - 20 * smile), (s * 80, 150 - 14 * smile), (s * 46, 128), (s * 8, 126)], col, sh=8, rim=4, lw=4,
              inner=lambda cc, p, s=s: ink(x, [(s * 20, 112), (s * 60, 118), (s * 86, 146 - 18 * smile)], 3, c=x.L.lit(col_l), a=.6))
    if smile > .05 or o > .05:   # the mouth between moustache and beard: a slow smile
        y0 = 150
        if o > .05: shape(x, [(-34, y0), (0, y0 - 4), (34, y0), (24, y0 + 10 + 30 * o), (0, y0 + 14 + 34 * o), (-24, y0 + 10 + 30 * o)], '#2a0a0e', sh=0, lw=3.6)
        if smile > .05:   # lips parted in a thin dark crescent, corners up under the moustache
            shape(x, [(-56, y0 - 16 * smile), (-24, y0 + 6 * smile), (0, y0 + 10 * smile), (24, y0 + 6 * smile), (56, y0 - 16 * smile), (24, y0 + 14 * smile), (0, y0 + 18 * smile), (-24, y0 + 14 * smile)], '#3a1414', sh=0, lw=4.4)


def gravedigger3(x, t, head=dict(), smile=0., spark=0., hood=0., **k):
    SK, HR = ('#b08868', '#7a5a44'), ('#ece8e0', '#ffffff')
    hd = dict(dict(turn=0., angry=0., sad=.15, lid=.72, look=(0., .2)), **head)
    o_ = hd.pop('o', 0.)
    def hf(x):
        for s in (-1, 1):   # wispy white fringe round the back of the head
            shape(x, [(s * 96, -96), (s * 130, -40), (s * 146, 40), (s * 136, 110), (s * 112, 120), (s * 108, 40), (s * 100, -40)], HR[0], sh=8, rim=5, lw=4,
                  inner=lambda cc, p, s=s: [ink(x, [(s * (104 + 8 * i), -60 + 10 * i), (s * (124 + 6 * i), 100 - 6 * i)], 3, c=x.L.lit(HR[1]), a=.6) for i in range(3)])
        face3(x, t, 'gaunt', SK, HR, iris=('#5a6a7a', '#c8d8e8'), lid=hd['lid'] * (1 - .25 * smile), **{k_: v for k_, v in hd.items() if k_ != 'lid'})
        if FULL(x):
            for yy in (-120, -100, -80): ink(x, [(-70, yy + 4), (-20, yy - 2), (20, yy - 2), (70, yy + 4)], 3.2, a=.4)   # forehead lines
            for s in (-1, 1):
                for j in range(3): ink(x, [(s * 100, -6 + 12 * j), (s * 124, -14 + 18 * j)], 3, a=.45)      # crow's feet
                ink(x, [(s * 70, 40), (s * 86, 90), (s * 80, 130)], 3.6, a=.45)                              # cheek folds
            for i in range(5): x.c.drawCircle(-60 + 30 * i + 8 * math.sin(i * 3), -150 + 10 * (i % 2), 6 + 3 * (i % 2), P(x.L.shade(SK[0]), .35))   # age spots on the bald crown
        _old_beard(x, t, HR[0], HR[1], smile, o_)
        _hood(x, t, '#3a2e24', hood)
        if spark > 0 and FULL(x):   # a tiny fork of lightning across the iris
            for s in (-1, 1):
                ex = s * 54 + hd.get('turn', 0.) * 40 + hd['look'][0] * 12
                pts = [(ex - 12, -10), (ex - 1, -2), (ex - 6, 2), (ex + 10, 11)]
                glow(x.c, ex, 0, 26, '#6ab0ff', .45 * spark); x.c.drawPath(path(pts, None), stroke('#f4faff', 3.4, .95 * spark))
    def extra(x, where, F):
        if where == 'chest':   # a patched, ragged brown robe and a rope belt
            shape(x, [(-170, -90), (-60, -100), (0, -40, 1), (60, -100), (170, -90), (196, 80), (186, 330), (140, 300), (110, 340), (60, 310), (0, 345), (-60, 310), (-110, 345), (-150, 300), (-186, 330), (-196, 80)], '#5a4632', f=F, sh=20, rim=8, lw=5,
                  inner=lambda cc, p: ([ink(x, q, 6, f=F, a=.6) for q in (((-110, -50), (-130, 160), (-120, 320)), ((90, -40), (110, 200), (100, 320)))],
                                       tone(x, [(-120, 40), (-60, 40), (-60, 110), (-120, 110)], x.L.base('#6a5a3e'), .9, f=F),
                                       [ink(x, [(-120 + 12 * i, 40), (-120 + 12 * i, 110)], 2.4, f=F, a=.5) for i in range(6)],
                                       tone(x, [(70, -60), (196, 80), (186, 330), (110, 340)], x.L.shade('#5a4632'), .5, f=F)))
            ink(x, [(-190, 200), (-40, 214), (0, 216), (190, 200)], 10, f=F, c=x.L.base('#8a7a52'))
            ink(x, [(-20, 214), (-30, 300), (-14, 330)], 6, f=F, c=x.L.base('#8a7a52'))
    with style(skin=SK, hair=HR, beard='none', paint=False, scar=False, speckle=True, iris=None, eye_h=.8):
        warrior(x, t, head=hd, head_fn=hf, cloak='#3a2e24', stripe=False, wraps='#4a3a2a', achains=False, straps=False, pauldron=False,
                skirt=('#4a3828', '#5a4632', '#4a3828', '#5a4632', '#4a3828'), fur=None, collar=None, belt=False, extra=extra, **k)


# ------------------------------------------------------------------ Ares's undead legionnaires (Athens, Pandora's temple): a skull in a battered bronze helm, rotted grey skin,
# a torn red cloak, a corselet, a round shield, a short sword. jaw 0..1 opens the jaw; eyes = glow
def _skull(x, t, turn=0., jaw=0., eyes=1., col='#cfc6ae'):
    c = x.c; ox = 30 * turn
    shape(x, [(-120 + ox, 20), (-128 + ox, -80), (-96 + ox, -160), (-30 + ox, -190), (30 + ox, -190), (96 + ox, -160), (128 + ox, -80), (120 + ox, 20), (100 + ox, 80), (60 + ox, 110), (-60 + ox, 110), (-100 + ox, 80)], col, sh=18, rim=8, lw=5,
          inner=lambda cc, p: (tone(x, [(60 + ox, -170), (128 + ox, -80), (120 + ox, 20), (100 + ox, 80), (60 + ox, 60)], x.L.shade(col), .55),
                               [ink(x, [(-80 + ox + 30 * i, -150 + 6 * i), (-60 + ox + 30 * i, -110)], 3, a=.4) for i in range(3)]))
    for s in (-1, 1):   # deep sockets
        ex = s * 52 + ox * 1.2
        shape(x, [(ex - 40, -10), (ex - 30, -48), (ex, -56), (ex + 32, -44), (ex + 40, -6), (ex + 20, 18), (ex - 20, 18)], '#0a0606', sh=0, lw=4.4)
        if eyes > 0:
            glow(c, ex, -16, 44, '#ff5a2a', .55 * eyes); c.drawCircle(ex, -16, 9, P('#ffd0a0', eyes))
    shape(x, [(-14 + ox * 1.3, 30), (14 + ox * 1.3, 30), (6 + ox * 1.3, 64), (-6 + ox * 1.3, 64)], '#0a0606', sh=0, lw=3.4)   # nose hole
    jy = 120 + 50 * jaw
    shape(x, [(-80 + ox, 100), (80 + ox, 100), (84 + ox, jy + 40), (40 + ox, jy + 70), (-40 + ox, jy + 70), (-84 + ox, jy + 40)], col, sh=14, rim=6, lw=4.6,
          inner=lambda cc, p: tone(x, [(30 + ox, 100), (84 + ox, jy + 40), (40 + ox, jy + 70)], x.L.shade(col), .5))
    if jaw > .05: shape(x, [(-64 + ox, 110), (64 + ox, 110), (60 + ox, jy + 6), (-60 + ox, jy + 6)], '#140808', sh=0, lw=3)
    for row, yy in ((0, 104), (1, jy + 4)):   # teeth
        for i in range(7): shape(x, [(-54 + ox + 18 * i, yy - 10), (-40 + ox + 18 * i, yy - 10), (-40 + ox + 18 * i, yy + 12), (-54 + ox + 18 * i, yy + 12)], '#e4dcc4', sh=3, rim=2, lw=2.6, n=2)


def undead3(x, t, head=dict(), shield=True, sword_a=None, eyes=1., crest='#5a1416', **k):
    hd = dict(dict(turn=0., jaw=0.), **head)
    def hf(x):
        c = x.c
        _skull(x, t, hd.get('turn', 0.), hd.get('jaw', 0.), eyes)
        c.save(); c.translate(30 * hd.get('turn', 0.), 24); c.scale(.96, .96); _bronze_helm(x, crest, '#7a5a30'); c.restore()   # battered, dark bronze
        if FULL(x):
            for i in range(3): ink(x, [(-120 + 70 * i, -200 + 20 * (i % 2)), (-100 + 70 * i, -160)], 3, a=.6)   # dents and cracks
    def extra(x, where, F):
        if where == 'chest':
            _cuirass(x, F)
            tone(x, [(-176, -70), (176, -70), (196, 40), (176, 180), (-176, 180), (-196, 40)], x.L.base('#3a3a2a'), .45, f=F)   # grime
            for i in range(4): ink(x, [(-150 + 90 * i, 40 + 30 * (i % 2)), (-110 + 90 * i, 120)], 4, f=F, a=.6)               # gashes
    with style(skin=('#7a8270', '#4e5646'), hair=('#1a1410', '#3a3020'), beard='none', paint=False, scar=False, speckle=True, iris=None, eye_h=.8):
        warrior(x, t, head=dict(turn=hd.get('turn', 0.)), head_fn=hf, cloak='#4a1012', stripe=False, wraps='#3a3024', achains=False, straps=False, pauldron=False,
                skirt=('#4a1012', '#3a0c0e', '#4a1012', '#3a0c0e', '#4a1012'), fur=None, collar=None, belt=True, extra=extra, **k)
        if sword_a is not None:
            hx, hy = k.get('hr', (235, 250)); ca, sa = math.cos(sword_a), math.sin(sword_a)
            shape(x, [(hx + ca * 30 - sa * 18, hy + sa * 30 + ca * 18), (hx + ca * 300 - sa * 26, hy + sa * 300 + ca * 26), (hx + ca * 400, hy + sa * 400, 1), (hx + ca * 300 + sa * 26, hy + sa * 300 - ca * 26), (hx + ca * 30 + sa * 18, hy + sa * 30 - ca * 18)], '#8a8478', sh=8, rim=6, lw=4,
                  inner=lambda cc, p: ink(x, [(hx + ca * 40, hy + sa * 40), (hx + ca * 360, hy + sa * 360)], 3, a=.5))
            fist(x, hx, hy, sword_a, 1.06)
        if shield:
            hx, hy = k.get('hl', (-235, 250)); aspis(x, hx - 20, hy - 60, 250, '#3a2a1e', '#7a5a30', False)


# ------------------------------------------------------------------ Ares, full figure (11 Dec 2026, ch11): the burning god-face of cast2.ares on the pilot body,
# dark bronze armour with spiked pauldrons, a blood-red cloak, a war sword
ARES_SK = ('#8e4a34', '#5e2a1c')


def ares_head(x, t, o=0., eyes=1., angry=.85, nod=0., s=.58):
    """cast2.ares's face scaled to the warrior head (no shoulders): flame hair, iron band, eyes of fire, a beard of fire"""
    c, L = x.c, x.L; skin = ARES_SK[0]
    c.save(); c.translate(0, 6 + nod * 16); c.scale(s, s)
    if FULL(x):
        for i in range(17):   # burning hair
            a = math.pi + math.pi * i / 16; r = 205; bx, by = math.cos(a) * r * 1.02, -40 + math.sin(a) * r * .86
            for cc_, sw, sl in (('#c9341a', 1., 1.), ('#ff6a1f', .74, .82), ('#ffb02e', .48, .6), ('#fff0a6', .25, .38)):
                c.save(); c.translate(bx, by); c.rotate(math.degrees(a) + 90)
                c.drawPath(path(spl(tongue(0, 20, 120 * sw, (205 + 60 * noise(t * 2 + i, i)) * sl, t * .9, i * 1.7), True, 4)), P(cc_)); c.restore()
    shape(x, [(-110, 160), (110, 160), (140, 330), (-140, 330)], skin, sh=24, rim=10, lw=7, inner=lambda cc, p: tone(x, [(-150, 150), (150, 150), (140, 240), (-140, 240)], L.shade(skin), .9))   # neck
    def fin(cc, p):
        for s_ in (-1, 1):
            tone(x, [(s_ * 180, -60), (s_ * 60, -40), (s_ * 16, 0), (s_ * 30, 40), (s_ * 110, 50), (s_ * 170, 20)], L.shade(skin), .85)
            tone(x, [(s_ * 170, 60), (s_ * 110, 80), (s_ * 90, 150), (s_ * 130, 190)], L.shade(skin), .7)
        for q in (((-120, -150), (-100, -110), (-118, -80), (-96, -60)), ((90, 90), (112, 120), (98, 150), (118, 180)), ((60, -170), (72, -140), (58, -116))):
            ink(x, q, 6, c='#ffb02e', a=.5 + .4 * math.sin(t * 6))   # cracks of fire in the skin
    shape(x, [(-176, 0), (-170, -110), (-110, -186), (0, -206), (110, -186), (170, -110), (176, 0), (160, 110), (120, 200), (60, 252), (0, 266), (-60, 252), (-120, 200), (-160, 110)], skin, sh=26, rim=14, lw=8, inner=fin)
    def band(cc, p):
        ink(x, [(-170, -110), (-60, -150), (0, -130), (60, -150), (170, -110)], 7)
        shape(x, [(0, -190), (30, -150), (0, -104), (-30, -150)], '#c9341a', sh=8, lw=6)
    shape(x, [(-182, -70), (-120, -108), (0, -86), (120, -108), (182, -70), (186, -130), (110, -206), (0, -226), (-110, -206), (-186, -130)], '#5a4038', sh=16, rim=10, lw=7, inner=band)
    if FULL(x):
        for s_ in (-1, 1):
            e = [(s_ * 26, 6 + 10 * angry, 1), (s_ * 70, -26 + 4 * angry), (s_ * 130, -30, 1), (s_ * 110, 14), (s_ * 64, 24)]
            c.drawPath(path(spl(e)), P('#1a0808')); q = [(lerp(s_ * 78, a[0], .78), lerp(-4, a[1], .78)) + tuple(a[2:]) for a in e]
            c.drawPath(path(spl(q)), P(mixc('#5a1a10', '#fff2b0', eyes))); glow(c, s_ * 80, -4, 190, '#ff9a2a', .6 * eyes)
            shape(x, [(s_ * 14, -14 + 16 * angry, 1), (s_ * 60, -50), (s_ * 150, -64 - 10 * angry, 1), (s_ * 140, -92, 1), (s_ * 60, -76), (s_ * 10, -44 + 10 * angry, 1)], '#3a1a14', sh=8, rim=5, lw=5)
        tone(x, [(0, 0), (30, 60), (34, 84), (0, 96), (-34, 84), (-26, 60)], L.shade(skin), .8); ink(x, [(-8, 10), (14, 60), (34, 82), (4, 94), (-30, 84)], 8)
        w = 78
        def mo(cc, p):
            if o > .1: cc.drawRect(p.getBounds(), linear(0, 130, 0, 152 + 70 * o, [('#2a0608', 1.), ('#ff9a2a', 1.)]))
            tone(x, [(-w, 112), (w, 112), (w * .9, 140), (0, 146), (-w * .9, 140)], L.base('#f0dcb0'))
            for k in range(7): ink(x, [(-60 + k * 20, 118), (-60 + k * 20, 144)], 4, t0=1, t1=1)
        shape(x, [(-w, 138, 1), (-w * .5, 126), (0, 130), (w * .5, 126), (w, 138, 1), (w * .75, 146 + 50 * o), (0, 152 + 70 * o), (-w * .75, 146 + 50 * o)], '#2a0608', sh=0, lw=7, inner=mo)
        if o > .1: glow(c, 0, 170, 260, '#ff8a2a', .4 * o)
        for i in range(9):   # beard of fire
            bx = -120 + i * 30; by = 205 + 55 * math.sin(math.pi * i / 8) + 30 * o
            for cc_, sw, sl in (('#c9341a', 1., 1.), ('#ff6a1f', .72, .8), ('#ffb02e', .45, .55)):
                c.save(); c.translate(bx, by); c.rotate(180 - (i - 4) * 5); c.drawPath(path(spl(tongue(0, 14, 62 * sw, (150 + 40 * noise(t * 2.4 + i * 3, i + 40)) * sl, t, i * 2.1), True, 4)), P(cc_)); c.restore()
    c.restore()


def war_sword(x, hx, hy, ang, s=1., glow_=0.):
    """Ares's great sword: a long dark-iron blade with a red fuller and a bronze guard; local +x along the blade"""
    c, L = x.c, x.L; c.save(); c.translate(hx, hy); c.rotate(math.degrees(ang)); c.scale(s, s)
    shape(x, [(-120, -16), (0, -16), (0, 16), (-120, 16)], '#3a2420', sh=6, rim=4, lw=4.4, n=2)   # grip
    shape(x, [(-140, -26), (-118, -26), (-118, 26), (-140, 26)], '#b8843a', sh=6, rim=4, lw=4, n=2)
    shape(x, [(0, -70), (40, -84, 1), (44, 84, 1), (0, 70)], '#b8843a', sh=8, rim=5, lw=4.4, n=2)   # guard
    shape(x, [(40, -40), (760, -30), (860, 0, 1), (760, 30), (40, 40)], '#4a4450', sh=14, rim=8, lw=5,
          inner=lambda cc, p: (tone(x, [(60, 6), (760, 4), (820, 0), (60, -6)], L.base('#9a1a14'), .8), ink(x, [(60, 0), (800, 0)], 4, a=.5)))
    if glow_ > 0 and FULL(x): glow(c, 420, 0, 360, '#ff5a1a', .35 * glow_)
    c.restore()


def ares3(x, t, head=dict(), sword=None, **k):
    """Ares, waist-up, chest = (0,0). head: o (mouth open), eyes, angry, nod. sword = angle of the war sword in his right hand"""
    hd = dict(dict(o=0., eyes=1., angry=.85, nod=0.), **head)
    BRZ, IRN, RED = '#2e2628', '#3a3036', '#6a0e12'
    def extra(x, where, F):
        if where == 'chest':   # dark bronze cuirass with a red-gold sun of war, a red sash
            def ci(cc, p):
                for s_ in (-1, 1):
                    ink(x, [(s_ * 20, -100), (s_ * 150, -80), (s_ * 180, 20), (s_ * 120, 80), (s_ * 20, 70)], 6, f=F, c=x.L.base('#b8843a'), a=.8)
                    tone(x, [(s_ * 120, -90), (s_ * 190, 0), (s_ * 180, 300), (s_ * 120, 300)], x.L.shade(BRZ), .5, f=F)
                    for j in range(3): ink(x, [(s_ * 30, 150 + 60 * j), (s_ * 130, 140 + 60 * j)], 5, f=F, a=.5)
                ink(x, [(0, 80), (0, 330)], 5, f=F, a=.5); ink(x, [(-150, -100), (0, -88), (150, -100)], 7, f=F, c=x.L.base('#b8843a'), a=.9)
            shape(x, [(-150, -104), (-60, -116), (0, -92), (60, -116), (150, -104), (168, 40), (154, 340), (-154, 340), (-168, 40)], BRZ, f=F, sh=22, rim=10, lw=5.4, inner=ci)
            X_, Y_ = F(-30, 150)
            shape(x, [(-30 + 54 * math.cos(a_), 150 + 54 * math.sin(a_)) for a_ in [math.tau * i / 24 + (math.pi / 24) * (i % 2) for i in range(24)]], '#c89038', f=F, sh=6, rim=4, lw=4, n=2)   # sun of war
            shape(x, [(-30 + 30 * math.cos(a_), 150 + 30 * math.sin(a_)) for a_ in [math.tau * i / 16 for i in range(16)]], '#9a1a14', f=F, sh=6, rim=4, lw=4, n=2)
            if FULL(x): glow(x.c, X_, Y_, 90, '#ff6a2a', .35 + .15 * math.sin(t * 5))
            shape(x, [(110, -110), (190, -80), (-120, 330), (-200, 300)], RED, f=F, sh=12, rim=6, lw=4.6,
                  inner=lambda cc, p: [ink(x, [(140 - 50 * j, -60 + 70 * j), (190 - 50 * j, -50 + 70 * j)], 3, f=F, a=.45) for j in range(6)])
        if where == 'top':   # spiked iron pauldrons over both shoulders
            for s_ in (-1, 1):
                P0 = F(s_ * 180, -40)
                pts = [(P0[0] + s_ * a, P0[1] + b) for a, b in ((-70, -10), (-20, -70), (60, -76), (120, -30), (130, 40), (60, 70), (-40, 50))]
                shape(x, pts, IRN, sh=14, rim=8, lw=5, inner=lambda cc, p, P0=P0, s_=s_: [ink(x, [(P0[0] + s_ * (-40 + 30 * j), P0[1] - 50 + 8 * j), (P0[0] + s_ * (0 + 40 * j), P0[1] + 40)], 4, a=.5) for j in range(3)])
                for j in range(3):
                    bx, by = P0[0] + s_ * (-10 + 50 * j), P0[1] - 60 + 10 * j
                    shape(x, [(bx - 18, by + 8), (bx + s_ * (20 + 12 * j), by - 110 + 20 * j, 1), (bx + 20, by + 10)], '#7a6a5a', sh=8, rim=5, lw=4.4, n=3)
            if sword is not None:
                hx, hy = k.get('hr', (235, 250)); war_sword(x, hx, hy, sword, 1., .5); fist(x, hx, hy, sword, 1.06)
    with style(skin=ARES_SK, hair=('#2a0a08', '#5a1a10'), beard='none', paint=False, scar=False, iris=None, eye_h=1.):
        warrior(x, t, head=hd, head_fn=lambda x: ares_head(x, t, **hd), cloak='#5a0c10', stripe=False, wraps='#3a3036', achains=False, straps=False, pauldron=False,
                skirt=(IRN, '#5a4a4a', IRN, '#5a4a4a', IRN), fur=None, collar=None, belt=True, extra=extra, **k)
