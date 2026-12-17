"""v2 gods and titans: detailed full-body figures (Zeus, Poseidon, Hades, Hera, Demeter, Hestia, Cronos, Rhea, Gaia, Athena).
Conventions as cast3: draw into a Ctx x (x.c canvas, x.L light, x.mode 'outer'/'full').
Feet at (0,0). Men are ~1020 tall, women ~970. Everything is drawn in code."""
import math, skia
import cast, cast2
from cast import *
from cast2 import hand_
import cast3
from cast3 import simple_head, _g
cast3.TOON_FACE = True

GLD, GLD_D, IRON = '#d9a842', '#9a6a24', '#4a4448'
FULL = lambda x: x.mode == 'full'
# pilot ('toon') proportions: short legs/skirts (leg factor) and big heads. Set TOON = False for realistic proportions.
TOON = True
KL_M, HS_M = (.56, .95) if TOON else (1., .62)    # men: leg factor, head scale
KL_W, HS_W = (.58, .88) if TOON else (1., .56)    # women: gown factor, head scale
AF = .84 if TOON else 1.                           # arm length factor


# ------------------------------------------------------------------------------ small parts
def key_band(x, x0, x1, y, h, col=GLD, f=None):
    """trim band with a Greek key line"""
    q = [(x0, y, 1), (x1, y, 1), (x1, y + h, 1), (x0, y + h, 1)]
    if f: q = [f(a, b) + (1,) for a, b, _ in q]
    shape(x, q, col, sh=4, rim=3, lw=3.6, n=2)
    if not FULL(x): return
    s = h * 1.5; u = x0 + h * .3; y0, y1 = y + h * .2, y + h * .8; hh = y1 - y0
    p = skia.Path()
    while u + s <= x1 - h * .2:
        pts = [(u + .8 * s, y1), (u + .8 * s, y0), (u + .1 * s, y0), (u + .1 * s, y0 + .7 * hh), (u + .5 * s, y0 + .7 * hh), (u + .5 * s, y0 + .38 * hh)]
        if f: pts = [f(*a) for a in pts]
        p.moveTo(*pts[0]); [p.lineTo(*a) for a in pts[1:]]; u += s
    x.c.drawPath(p, stroke(x.L.shade(col), max(2., h * .1), .9))


def gem(x, px, py, r, col):
    if not FULL(x): return
    x.c.drawCircle(px, py, r + 3, P(x.L.ink)); x.c.drawCircle(px, py, r, P(x.L.base(col)))
    x.c.drawCircle(px - r * .3, py - r * .3, r * .3, P('#ffffff', .8))


def band_on(x, a, b, u0, u1, w0, w1, col, lines=2):
    """a gold band around a limb from a to b, between fractions u0..u1"""
    q = limb_pts([_g(a, b, u0), _g(a, b, (u0 + u1) / 2), _g(a, b, u1)], [w0, (w0 + w1) / 2, w1])
    def li(cc, p):
        for k in range(lines):
            m = _g(a, b, lerp(u0, u1, (k + 1) / (lines + 1))); dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1
            nx, ny = -dy / l, dx / l; w = lerp(w0, w1, (k + 1) / (lines + 1)) * .5
            ink(x, [(m[0] + nx * w, m[1] + ny * w), (m[0] + dx * .02, m[1] + dy * .02), (m[0] - nx * w, m[1] - ny * w)], 3.6, a=.7)
    shape(x, q, col, raw=True, sh=6, rim=4, lw=4.2, inner=li)


def sandal_foot(x, s, skin, strap=GLD_D, big=1.):
    shape(x, [(s * 20 * big, -8), (s * 150 * big, -8), (s * 150 * big, 10), (s * 18 * big, 10)], '#3a2418', sh=3, lw=3.6, n=2)
    shape(x, [(s * 30 * big, -52), (s * 96 * big, -52), (s * 132 * big, -22), (s * 146 * big, -4), (s * 126 * big, 4), (s * 26 * big, 4), (s * 22 * big, -24)], skin, sh=6, rim=3, lw=4.2)
    if FULL(x):
        for k in range(3): ink(x, [(s * (118 + k * 8) * big, -10), (s * (122 + k * 8) * big, 2)], 2.6, a=.6)
        ink(x, [(s * 34 * big, -40), (s * 120 * big, -18)], 6, c=x.L.base(strap)); ink(x, [(s * 96 * big, -48), (s * 40 * big, -16)], 6, c=x.L.base(strap))


def laces(x, s, y0, n, strap=GLD_D, xa=46, xb=92):
    if not FULL(x): return
    for k in range(n):
        y = y0 - k * 38
        ink(x, [(s * xa, y), (s * xb, y - 28)], 5, c=x.L.base(strap)); ink(x, [(s * xb, y), (s * xa, y - 28)], 5, c=x.L.base(strap))


# ------------------------------------------------------------------------------ the heroic male body
def male(x, t, skin, hl=None, hr=None, open_l=False, open_r=False, hold_l=None, hold_r=None, back=None, skirt=None, drape=None,
         head=None, bracer=GLD, armlet=GLD, strap=GLD_D, extra=None, wind=.4, legs=True, shins=4, top=None):
    """feet at (0,0); hips -470, chest -720, shoulders -790, head centre -935 (scale .5)"""
    c, L = x.c, x.L
    br = breathe(-700, t, .010, .4)
    SH = 470 * (1 - KL_M)
    if back:
        c.save(); c.scale(1, (846 - SH) / 846); back(x); c.restore()
    S_ = L.shade(skin)
    # legs
    for s in (-1, 1):
        sandal_foot(x, s, skin, strap)
        c.save(); c.scale(1, KL_M)
        if legs:
            def thi(cc, p, s=s):
                ink(x, [(s * 26, -470), (s * 44, -380), (s * 56, -312)], 4.4, a=.55)
                tone(x, [(s * 100, -500), (s * 124, -420), (s * 104, -320), (s * 92, -360)], S_, .6)
            shape(x, limb_pts([(s * 56, -506), (s * 66, -392), (s * 70, -296)], [132, 116, 86]), skin, raw=True, sh=12, rim=6, lw=4.6, inner=thi)
        def shin(cc, p, s=s):
            ink(x, [(s * 52, -300), (s * 70, -282), (s * 88, -298)], 4, a=.6)
            ink(x, [(s * 96, -250), (s * 104, -190), (s * 88, -120)], 4.2, a=.55)
            tone(x, [(s * 96, -270), (s * 112, -200), (s * 92, -110), (s * 84, -200)], S_, .6)
        shape(x, limb_pts([(s * 70, -304), (s * 76, -200), (s * 64, -48)], [86, 94, 52]), skin, raw=True, sh=10, rim=6, lw=4.6, inner=shin)
        laces(x, s, -64 / KL_M, max(1, round(shins * KL_M)), strap)
        c.restore()
    if skirt:
        c.save(); c.scale(1, KL_M); skirt(x); c.restore()
    c.save(); c.translate(0, SH)
    # traps + torso
    shape(x, [(-42, -876), (-118, -830), (-164, -808), (164, -808), (118, -830), (42, -876)], skin, sh=8, lw=4.4)
    tp = [(-60, -840), (60, -840), (150, -820), (178, -792), (164, -734), (152, -684), (126, -612), (106, -562), (114, -502), (104, -462), (0, -452), (-104, -462), (-114, -502), (-106, -562), (-126, -612), (-152, -684), (-164, -734), (-178, -792), (-150, -820)]
    def tin(cc, p):
        if not FULL(x): return
        for s in (-1, 1):
            ink(x, [(s * 22, -816), (s * 70, -806), (s * 130, -814)], 4, a=.6)
            tone(x, [(s * 6, -738), (s * 60, -708), (s * 132, -720), (s * 158, -762), (s * 144, -712), (s * 84, -694), (s * 22, -700)], S_, .75)
            ink(x, [(s * 4, -748), (s * 30, -714), (s * 92, -704), (s * 146, -730)], 6.5)
            for k in range(3):
                yy = -684 + k * 46
                tone(x, [(s * 6, yy + 34), (s * 50, yy + 28), (s * 60, yy + 8), (s * 56, yy + 40), (s * 18, yy + 46)], S_, .6)
                ink(x, [(s * 6, yy + 40), (s * 34, yy + 40), (s * 56, yy + 26), (s * 58, yy + 8)], 4.4)
            for k in range(3): ink(x, [(s * (138 - k * 6), -700 + k * 24), (s * (114 - k * 4), -690 + k * 26)], 4, a=.8)
            ink(x, [(s * 106, -600), (s * 92, -540), (s * 62, -490)], 4.4, a=.8)
            ink(x, [(s * 96, -540), (s * 56, -492), (s * 22, -468)], 4, a=.6)
        ink(x, [(0, -800), (2, -720), (0, -640), (2, -556)], 4.6)
        ink(x, [(-7, -536), (0, -528), (7, -536)], 4)
        cc.drawRect(skia.Rect(-220, -860, 220, -440), linear(0, -760, 0, -450, [('#000000', 0.), (L.shadec, .45)]))
        tone(x, [(-110, -846), (110, -846), (100, -812), (50, -786), (0, -778), (-50, -786), (-100, -812)], S_, .85)   # under-chin shadow
        if extra: extra(x, 'torso')
    shape(x, tp, skin, f=br, sh=22, rim=10, lw=5, inner=tin)
    if drape: drape(x)
    # neck + head
    def nk(cc, p):
        for s in (-1, 1): ink(x, [(s * 30, -884), (s * 14, -836)], 3.6, a=.6)
    shape(x, [(-44, -822), (-40, -894), (40, -894), (44, -822)], skin, sh=8, lw=4.4, inner=nk)
    if extra: extra(x, 'neck')
    if head:
        hp = br(0, -879 - 150 * HS_M); c.save(); c.translate(*hp); c.scale(HS_M, HS_M); head(x); c.restore()
    # arms (in front of everything)
    def arm(s, Hd, opn, hold):
        S = br(s * 138, -770)
        e = max((ik(S, Hd, 200 * AF, 182 * AF, 1), ik(S, Hd, 200 * AF, 182 * AF, -1)), key=lambda q: s * q[0] + .25 * q[1])
        def up(cc, p):
            if not FULL(x): return
            ink(x, [_g(S, e, .3), _g(S, e, .6), _g(S, e, .85)], 4, a=.6)
        shape(x, limb_pts([_g(S, e, .1), _g(S, e, .45), e], [96, 92, 68]), skin, raw=True, sh=14, rim=7, lw=4.6, inner=up)
        if FULL(x): ink(x, [(S[0] - s * 16, S[1] + 70), (S[0] + s * 10, S[1] + 84), (S[0] + s * 44, S[1] + 62)], 4, a=.6)
        if armlet: band_on(x, S, e, .64, .78, 96, 90, armlet)
        shape(x, limb_pts([e, _g(e, Hd, .5), Hd], [74, 74, 50]), skin, raw=True, sh=12, rim=6, lw=4.6)
        if bracer: band_on(x, e, Hd, .55, .88, 80, 62, bracer, 2)
        ang = math.atan2(Hd[1] - e[1], Hd[0] - e[0])
        if opn: hand_(x, Hd[0], Hd[1], ang, .54, (.35, .45, .55, .65) if opn == 'rest' else (0, 0, 0, 0), .3, skin, flip=s)
        else: fist(x, Hd[0], Hd[1], ang, .7, skin)
        if hold: hold(x, Hd, ang)
    arm(-1, hl or (-200, -470), open_l, hold_l); arm(1, hr or (200, -470), open_r, hold_r)
    if top: top(x)
    c.restore()


# ------------------------------------------------------------------------------ male heads
def _flow(x, t, col, seed, w=1., length=1., curls=False):
    """hair mass behind the head, falling to the shoulders"""
    hf = sway(0, -60, 10, t, 1.0, .007, 1.3, 240, seed=seed, wind=.5)
    L_ = length
    pts = [(-120, -150), (-180 * w, -110), (-226 * w, -10), (-244 * w, 110 * L_), (-270 * w, 240 * L_, 1), (-206 * w, 206 * L_), (-212 * w, 310 * L_, 1), (-146 * w, 250 * L_),
           (-116 * w, 330 * L_, 1), (-86, 230 * L_), (86, 230 * L_), (116 * w, 330 * L_, 1), (146 * w, 250 * L_), (212 * w, 310 * L_, 1), (206 * w, 206 * L_), (270 * w, 240 * L_, 1),
           (244 * w, 110 * L_), (226 * w, -10), (180 * w, -110), (120, -150), (0, -200)]
    def li(cc, p):
        if not FULL(x): return
        for s in (-1, 1):
            for k in range(3):
                ink(x, [(s * (140 + k * 26) * w, -80 + k * 10), (s * (178 + k * 22) * w, 60 * L_ + k * 20), (s * (196 + k * 16) * w, 200 * L_ + k * 10)], 3.6, f=hf, a=.45)
            if curls:
                for k in range(6):
                    cx_, cy_ = s * (150 + 30 * (k % 3)) * w, -20 + k * 46 * L_
                    ink(x, [(cx_ - 14, cy_), (cx_, cy_ - 14), (cx_ + 14, cy_), (cx_, cy_ + 10)], 3.4, f=hf, a=.55)
    shape(x, pts, col, f=hf, sh=18, rim=8, lw=5, inner=li)


def _beard(x, t, col, seed, long_=1., curls=False, o=0.):
    bf = sway(0, 120, 6, t, 1.2, .01, 1.3, 180, seed=seed, wind=.5)
    b = [(-116, -14), (-112, 80), (-94, 170 * long_), (-62, 250 * long_), (-32, 300 * long_, 1), (-12, 272 * long_), (0, 322 * long_, 1), (12, 272 * long_), (32, 300 * long_, 1),
         (62, 250 * long_), (94, 170 * long_), (112, 80), (116, -14), (98, 30), (80, 82), (46, 110), (0, 118), (-46, 110), (-80, 82), (-98, 30)]
    def li(cc, p):
        if not FULL(x): return
        for k in range(7): ink(x, [(k * 30 - 90, 118), (k * 32 - 96, 190 * long_), (k * 22 - 66, 270 * long_)], 3.4, f=bf, a=.45)
        if curls:
            for k in range(8):
                cx_, cy_ = -70 + (k % 4) * 46, 150 + (k // 4) * 70 * long_
                ink(x, [(cx_ - 12, cy_), (cx_, cy_ - 12), (cx_ + 12, cy_), (cx_, cy_ + 9)], 3.2, f=bf, a=.6)
        tone(x, [(-116, -14), (-98, 30), (-80, 82), (-46, 110), (-60, 200), (-100, 120)], x.L.shade(col), .5, f=bf)
    shape(x, b, col, f=bf, sh=12, rim=6, lw=4.6, inner=li)
    for s in (-1, 1):
        shape(x, [(0, 70), (s * 34, 62), (s * 78, 78), (s * 100, 124, 1), (s * 62, 104), (s * 24, 96), (0, 94)], col, sh=6, rim=3, lw=4)
    if FULL(x):
        shape(x, [(-22, 106), (0, 102), (22, 106), (16, 112 + 16 * o), (0, 116 + 20 * o), (-16, 112 + 16 * o)], '#3a1414', sh=0, lw=4)


def _cap(x, t, col, seed, curls=False):
    """hair over the scalp, swept back, stopping above the brows"""
    hf = sway(0, -60, 10, t, 1.0, .007, 1.3, 240, seed=seed, wind=.5)
    if curls:
        pts = []
        for k in range(15):
            a = math.pi * (1.02 + .96 * k / 14); r = 196 if k % 2 else 176
            pts.append((math.cos(a) * r * .68, math.sin(a) * r * .98 + 10, 0 if k % 2 else 1))
        pts += [(120, -40), (100, -86), (50, -112), (0, -100, 1), (-50, -112), (-100, -86), (-120, -40)]
        q = pts
    else:
        q = [(-122, -30), (-124, -110), (-90, -170), (-20, -198), (40, -202), (100, -176), (126, -112), (122, -30), (104, -60), (96, -104), (60, -126), (20, -112, 1), (-10, -128), (-60, -118), (-96, -100), (-104, -60)]
    def li(cc, p):
        if not FULL(x): return
        for k in range(6): ink(x, [(-90 + k * 36, -118), (-70 + k * 34, -158), (-30 + k * 30, -188)], 3.4, f=hf, a=.45)
    shape(x, q, col, f=hf, sh=10, rim=7, lw=4.6, inner=li, n=4 if curls else 7)


def zeus_head(x, t, look=(0., 0.), angry=.55, o=0., lid=1., glow_=0.):
    WH = '#eee8de'
    _flow(x, t, WH, 31, 1.05, 1.0)
    simple_head(x, t, skin='#e2b48c', hair='#b8b0a4', style='bald', fem=False, eye='#7ab4ee', look=look, angry=angry, lid=lid, eyes_glow=glow_, glow_c='#bfe6ff')
    _cap(x, t, WH, 32)
    _beard(x, t, WH, 33, 1.0, o=o)
    if FULL(x):   # gold laurel
        for s in (-1, 1):
            for k in range(6):
                a = math.pi * (1.5 + s * (.12 + .07 * k)); px, py = math.cos(a) * 128, math.sin(a) * 150 - 40
                x.c.save(); x.c.translate(px, py); x.c.rotate(math.degrees(a) + 90 + s * 30)
                shape(x, [(0, -20), (10, 0), (0, 20), (-10, 0)], GLD, sh=3, rim=2, lw=3, n=4); x.c.restore()


def poseidon_head(x, t, look=(0., 0.), angry=.6, o=0., lid=1.):
    DK = '#2a1c16'
    _flow(x, t, DK, 41, .9, .95, curls=True)
    simple_head(x, t, skin='#c98e64', hair=DK, style='bald', fem=False, eye='#3ab0b0', look=look, angry=angry, lid=lid)
    _cap(x, t, DK, 42, curls=True)
    _beard(x, t, DK, 43, 1.15, curls=True, o=o)
    # gold crown with five points and a sea-green stone
    shape(x, [(-126, -92, 1), (-120, -132), (-60, -152), (0, -158), (60, -152), (120, -132), (126, -92, 1), (60, -114), (0, -120), (-60, -114)], GLD, sh=8, rim=5, lw=4.4)
    for k in range(-2, 3):
        h = 60 + (30 if k == 0 else 0) - abs(k) * 8
        shape(x, [(k * 48 - 16, -140 + abs(k) * 6, 1), (k * 50, -140 - h + abs(k) * 6, 1), (k * 48 + 16, -140 + abs(k) * 6, 1)], GLD, sh=4, rim=3, lw=4, n=2)
    gem(x, 0, -132, 13, '#2ec4b6')


def hades_head(x, t, glow_=1.):
    IR = '#3a302c'
    for s in (-1, 1):
        def hn(cc, p, s=s):
            for k in range(4): ink(x, [(s * (126 + k * 24), -146 - k * 18), (s * (140 + k * 24), -176 - k * 20)], 3.4, a=.6)
        shape(x, [(s * 96, -120), (s * 164, -150), (s * 214, -206), (s * 238, -296, 1), (s * 196, -244), (s * 150, -206), (s * 104, -180)], '#6a5a4a', sh=10, rim=6, lw=5, inner=hn)
    def fin(cc, p):
        if not FULL(x): return
        for k in range(9):
            a = math.pi * (1.1 + .8 * k / 8); cc.drawCircle(math.cos(a) * 128, math.sin(a) * 160 - 10, 7, P(x.L.lit('#8a7a70')))
        ink(x, [(0, -214), (0, -90)], 6)
        tone(x, [(-150, -20), (150, -20), (140, 60), (0, 176), (-140, 60)], x.L.shade(IR), .7)
    shape(x, [(-144, 60), (-152, -80), (-122, -172), (-50, -212), (0, -218), (50, -212), (122, -172), (152, -80), (144, 60), (112, 152), (0, 180), (-112, 152)], IR, sh=18, rim=10, lw=6, inner=fin)
    shape(x, [(-86, -86), (86, -86), (80, 100), (0, 134), (-80, 100)], '#221a18', sh=8, rim=4, lw=5)
    if FULL(x):
        for k in range(4):
            sx = -51 + k * 34
            r = skia.RRect.MakeRectXY(skia.Rect(sx - 9, -62, sx + 9, 78), 9, 9)
            x.c.drawRRect(r, linear(0, -62, 0, 78, [('#ffe08a', glow_), ('#ff7a1a', glow_), ('#5a1a08', 1.)]))
        glow(x.c, 0, 0, 200, '#ff8a2a', .45 * glow_)


def cronos_head(x, t, o=0., eyes=1., angry=.85):
    ST, STD = '#a8967e', '#6e6252'
    simple_head(x, t, skin=ST, hair=STD, style='bald', fem=False, eye='#ffd070', angry=angry, eyes_glow=.8 * eyes, glow_c='#ffb040', o=o)
    if FULL(x):
        for q in (((-60, -170), (-40, -130), (-56, -100)), ((40, -176), (56, -140), (44, -110), (60, -84)), ((-96, -60), (-80, -40))):
            ink(x, q, 4, c='#ff9a3a', a=.6)
    _beard(x, t, STD, 51, 1.25, o=o)


# ------------------------------------------------------------------------------ the gods (men)
def zeus(x, t, hl=(-200, -470), hr=(220, -1040), bolt=1., look=(0., 0.), angry=.55, o=0., glow_=0.):
    SK = '#e2b48c'; RB, RBD = '#f2ece2', '#c8bca8'
    def skirt(x):
        rf = sway(0, -300, 10, t, 1.1, .008, 1.25, 260, seed=61, wind=.5)
        q = [(-118, -540), (118, -540), (138, -380), (156, -200), (170, -100, 1), (100, -86), (20, -96), (-60, -86), (-170, -100, 1), (-156, -200), (-138, -380)]
        def li(cc, p):
            if not FULL(x): return
            for k in range(6): ink(x, [(-80 + k * 32, -520), (-96 + k * 38, -320), (-120 + k * 48, -110)], 4, f=rf, a=.5)
            tone(x, [(-118, -540), (-60, -530), (-110, -100), (-170, -100), (-150, -300)], x.L.shade(RB), .5, f=rf)
        shape(x, q, RB, f=rf, sh=20, rim=10, lw=5, inner=li)
        key_band(x, -168, 168, -130, 30, GLD, f=rf)
    def drape(x):
        q = [(40, -842), (150, -822), (180, -790), (150, -730), (60, -640), (-40, -580), (-110, -540), (-126, -504), (-60, -520), (40, -572), (120, -640), (90, -700)]
        def li(cc, p):
            if not FULL(x): return
            for k in range(4): ink(x, [(150 - k * 14, -800 + k * 10), (60 - k * 30, -680 + k * 26), (-60 - k * 10, -560 + k * 6)], 4, a=.5)
        shape(x, q, RB, sh=14, rim=8, lw=4.8, inner=li)
        ink(x, [(150, -730), (60, -640), (-40, -580), (-110, -540)], 7, c=x.L.base(GLD))
        shape(x, [(-120, -548, 1), (120, -548, 1), (124, -508, 1), (-124, -508, 1)], GLD, sh=6, rim=4, lw=4.4, n=2,
              inner=lambda cc, p: [ink(x, [(-110 + k * 22, -546), (-100 + k * 22, -510)], 3, a=.5) for k in range(11)])
        shape(x, [(-20, -548), (20, -548), (26, -480, 1), (6, -500), (-10, -470, 1), (-24, -506)], GLD, sh=5, rim=3, lw=4)
        gem(x, 0, -528, 11, '#5aa0e8')
        # cloak falling behind the far shoulder
    def back(x):
        cf = sway(0, -700, 18, t, 1.0, .005, 1.25, 300, seed=62, wind=.6)
        shape(x, [(-170, -820), (-60, -846), (60, -846), (170, -820), (230, -500), (260, -160, 1), (120, -200), (0, -170), (-120, -200), (-260, -160, 1), (-230, -500)], '#26386a', f=cf, sh=24, rim=10, lw=5,
              inner=lambda cc, p: [ink(x, [(-180 + k * 72, -780), (-200 + k * 80, -480), (-230 + k * 92, -200)], 4, f=cf, a=.45) for k in range(6)])
    def bolt_(x, Hd, ang):
        if bolt <= 0: return
        hx, hy = Hd; z = [(-14, 40), (30, -120), (0, -120), (50, -300), (14, -300), (60, -470, 1), (-30, -250), (6, -250), (-40, -90), (-6, -90), (-50, 60, 1)]
        q = [(hx + p_[0], hy + p_[1]) + tuple(p_[2:]) for p_ in z]
        if FULL(x): glow(x.c, hx + 10, hy - 200, 300, '#9ad8ff', .55 * bolt)
        shape(x, q, '#fff8d0', sh=0, rim=6, lw=5, n=1)
        if FULL(x): ink(x, [(hx + 10, hy - 40), (hx + 26, hy - 200), (hx + 40, hy - 380)], 6, c='#ffffff', a=.9)
    male(x, t, SK, hl, hr, open_l='rest', hold_r=bolt_, back=back, skirt=skirt, drape=drape,
         head=lambda x: zeus_head(x, t, look, angry, o, glow_=glow_), legs=False, shins=3)


def poseidon(x, t, hl=(-200, -470), hr=(230, -640), look=(0., 0.), angry=.6, o=0.):
    SK = '#c98e64'; SEA, SEAD = '#2a8a8a', '#1a5a62'
    def skirt(x):
        rf = sway(0, -300, 10, t, 1.1, .008, 1.25, 260, seed=71, wind=.5)
        q = [(-120, -540), (120, -540), (140, -400), (150, -300, 1), (60, -320), (0, -290, 1), (-70, -320), (-150, -300, 1), (-140, -400)]
        def li(cc, p):
            if not FULL(x): return
            for k in range(5): ink(x, [(-70 + k * 34, -520), (-90 + k * 44, -330)], 4, f=rf, a=.5)
            for k in range(7):   # wave trim
                wx = -140 + k * 40; ink(x, [(wx, -330), (wx + 14, -352), (wx + 30, -346), (wx + 24, -332)], 4, f=rf, c='#bff0e8', a=.8)
        shape(x, q, SEA, f=rf, sh=18, rim=9, lw=5, inner=li)
    def drape(x):
        q = [(-150, -822), (-40, -842), (-60, -800), (20, -700), (110, -600), (130, -540), (90, -540), (0, -620), (-130, -740)]
        shape(x, q, SEAD, sh=12, rim=7, lw=4.6, inner=lambda cc, p: [ink(x, [(-120 + k * 20, -790), (0 + k * 20, -660), (80 + k * 10, -560)], 3.6, a=.5) for k in range(3)])
        shape(x, [(-122, -550, 1), (122, -550, 1), (126, -510, 1), (-126, -510, 1)], GLD, sh=6, rim=4, lw=4.4, n=2)
        # shell buckle
        shape(x, [(-30, -500), (-34, -540), (-16, -566), (0, -572), (16, -566), (34, -540), (30, -500), (0, -510)], '#f0dcc0', sh=6, rim=3, lw=4,
              inner=lambda cc, p: [ink(x, [(0, -508), (k * 9, -560)], 2.6, a=.6) for k in range(-3, 4)])
    def tattoo(x, where):
        if where != 'torso' or not FULL(x): return
        for q in (((60, -800), (110, -790), (140, -760), (120, -740), (100, -754)), ((90, -720), (140, -700), (150, -660), (126, -650))):
            ink(x, q, 4, c='#7ae0d8', a=.65)
    def trident(x, Hd, ang):
        hx, hy = Hd
        shape(x, [(hx - 8, hy + 420, 1), (hx - 8, hy - 520, 1), (hx + 8, hy - 520, 1), (hx + 8, hy + 420, 1)], GLD_D, sh=4, rim=3, lw=4, n=2)
        shape(x, [(hx - 70, hy - 520), (hx + 70, hy - 520), (hx + 60, hy - 556), (hx - 60, hy - 556)], GLD, sh=4, rim=3, lw=4, n=2)
        for k in (-1, 0, 1):
            px = hx + k * 62; h = 170 if k == 0 else 130
            shape(x, [(px - 12, hy - 550, 1), (px - 6, hy - 550 - h + 30), (px, hy - 550 - h, 1), (px + 6, hy - 550 - h + 30), (px + 12, hy - 550, 1)], GLD, sh=4, rim=4, lw=4, n=3)
            if k: shape(x, [(px - k * 6, hy - 560 - h + 40), (px - k * 30, hy - 560 - h + 70), (px - k * 6, hy - 560 - h + 60)], GLD, sh=2, lw=3.4, n=2)
        gem(x, hx, hy - 538, 12, '#2ec4b6')
        if FULL(x):
            for k in range(4):   # water drips
                dx, dy = hx + (-50 + k * 34), hy - 470 + 60 * ((t * .8 + k * .3) % 1) * 4
                x.c.drawCircle(dx, dy, 6, P('#bff0ff', .8))
    male(x, t, SK, hl, hr, open_l='rest', hold_r=trident, skirt=skirt, drape=drape, extra=tattoo, bracer=GLD, armlet=SEAD,
         head=lambda x: poseidon_head(x, t, look, angry, o), shins=4)


def hades(x, t, hl=(-210, -480), hr=(216, -470), glow_=1.):
    SK = '#6a4c40'
    def skirt(x):
        rf = sway(0, -300, 10, t, 1.1, .008, 1.25, 260, seed=81, wind=.5)
        q = [(-124, -540), (124, -540), (138, -400), (130, -290, 1), (90, -330), (60, -250, 1), (20, -320), (-20, -240, 1), (-60, -320), (-100, -270, 1), (-140, -330), (-138, -420)]
        shape(x, q, '#2a2224', f=rf, sh=16, rim=7, lw=5, inner=lambda cc, p: [ink(x, [(-90 + k * 40, -520), (-100 + k * 46, -320)], 4, f=rf, a=.5) for k in range(5)])
    def scars(x, where):
        if not FULL(x): return
        if where == 'torso':
            for q in (((-120, -780), (-60, -730), (-20, -660)), ((60, -800), (100, -720)), ((40, -620), (110, -580)), ((-100, -620), (-60, -560), (-70, -500))):
                ink(x, q, 5, c=x.L.lit('#a07a68'), a=.8); ink(x, [(a + 3, b + 3) for a, b in q], 3, a=.6)
    def drape(x):
        chain_links(x, [(-160, -800), (-60, -720), (40, -620), (130, -540)], 13)
        chain_links(x, [(150, -800), (60, -700), (-60, -600), (-140, -520)], 13)
        shape(x, [(-130, -560, 1), (130, -560, 1), (134, -514, 1), (-134, -514, 1)], '#3a2a22', sh=6, rim=4, lw=4.4, n=2)
        for k in range(5):   # bone studs
            shape(x, [(-80 + k * 40 - 10, -548), (-80 + k * 40 + 10, -548), (-80 + k * 40, -520)], '#e8dcc0', sh=2, lw=3.4, n=2)
    def chains_hold(x, Hd, ang):
        chain_links(x, [(Hd[0], Hd[1] + 20), (Hd[0] + (20 if Hd[0] > 0 else -20), Hd[1] + 200), (Hd[0] + (60 if Hd[0] > 0 else -60), Hd[1] + 420)], 14)
    male(x, t, SK, hl, hr, hold_l=chains_hold, hold_r=chains_hold, skirt=skirt, drape=drape, extra=scars, bracer=IRON, armlet=None, strap='#3a2a22',
         head=lambda x: hades_head(x, t, glow_), shins=5)


def cronos(x, t, hl=(-250, -480), hr=(250, -480), o=0., eyes=1., angry=.85):
    """the Titan king, stone-tan skin, chained. Scale him up in the scene (he is a giant)."""
    SK = '#a8967e'
    def skirt(x):
        rf = sway(0, -300, 8, t, .9, .006, 1.25, 260, seed=91, wind=.3)
        q = [(-126, -540), (126, -540), (146, -380), (130, -250, 1), (40, -280), (0, -230, 1), (-50, -280), (-140, -250, 1), (-146, -380)]
        shape(x, q, '#5a5048', f=rf, sh=18, rim=8, lw=5, inner=lambda cc, p: [ink(x, [(-100 + k * 40, -520), (-110 + k * 46, -280)], 4.4, f=rf, a=.5) for k in range(6)])
        shape(x, [(-128, -556, 1), (128, -556, 1), (132, -510, 1), (-132, -510, 1)], GLD_D, sh=6, rim=4, lw=4.4, n=2)
    def cracks(x, where):
        if not FULL(x): return
        if where == 'torso':
            for q in (((-140, -760), (-110, -700), (-124, -640), (-96, -600)), ((120, -680), (96, -620), (112, -560)), ((-30, -600), (-10, -560), (-26, -500))):
                ink(x, q, 4, c='#ff9a3a', a=.55); ink(x, q, 1.6, c='#fff0b0', a=.6)
        if where == 'neck':   # iron collar with chain
            shape(x, [(-66, -880, 1), (66, -880, 1), (72, -836, 1), (-72, -836, 1)], IRON, sh=8, rim=5, lw=5, n=2,
                  inner=lambda cc, p: [cc.drawCircle(-50 + k * 25, -858, 5, P(x.L.lit('#8a8488'))) for k in range(5)])
    def shackle(x, Hd, ang):
        ca, sa = math.cos(ang), math.sin(ang); w0, w1 = (Hd[0] - ca * 86, Hd[1] - sa * 86), (Hd[0] - ca * 40, Hd[1] - sa * 40)
        shape(x, limb_pts([w0, _g(w0, w1, .5), w1], [74, 74, 72]), IRON, raw=True, sh=6, rim=4, lw=4.6,
              inner=lambda cc, p: ink(x, [_g(w0, w1, .5), _g(w0, w1, .52)], 3, a=.5))
        s = 1 if Hd[0] > 0 else -1
        chain_links(x, [(w1[0] + s * 30, w1[1]), (Hd[0] + s * 80, Hd[1] + 120), (Hd[0] + s * 150, Hd[1] + 300)], 15)
    male(x, t, SK, hl, hr, hold_l=shackle, hold_r=shackle, skirt=skirt, extra=cracks, bracer=None, armlet=GLD_D, strap='#4a3a2a',
         head=lambda x: cronos_head(x, t, o, eyes, angry), shins=2)


# ------------------------------------------------------------------------------ the goddess body
def goddess(x, t, dress, skin, head, trim=GLD, over=None, over_trim=GLD, veil=None, hl=None, hr=None, hold_l=None, hold_r=None,
            open_l='rest', open_r='rest', belt=GLD, wind=.4, hem_extra=None, front=None, armlet=GLD, cape=None, mid=None, back=None, neck_c=None):
    """feet at (0,0); waist -580, shoulders -768, head centre -895 (scale .46)"""
    c, L = x.c, x.L
    br = breathe(-650, t, .010, .4)
    rf = chain(sway(0, -500, 14, t, 1.0, .006, 1.25, 300, seed=101, wind=wind), br)
    SH = 590 * (1 - KL_W)
    if back:
        c.save(); c.translate(0, SH); back(x); c.restore()
    c.save(); c.scale(1, (790 - SH) / 790)
    if cape:
        cf = sway(0, -700, 20, t, .9, .005, 1.2, 300, seed=103, wind=wind)
        shape(x, [(-120, -790), (120, -790), (210, -460), (250, -40, 1), (120, -70), (0, -50), (-120, -70), (-250, -40, 1), (-210, -460)], cape, f=cf, sh=24, rim=10, lw=5,
              inner=lambda cc, p: [ink(x, [(-150 + k * 60, -740), (-190 + k * 76, -400), (-220 + k * 88, -80)], 4, f=cf, a=.45) for k in range(6)])
    c.restore(); c.save(); c.scale(1, (1000 - SH) / 1000)
    if veil:
        vf = sway(0, -700, 20, t, .9, .005, 1.2, 300, seed=102, wind=wind)
        shape(x, [(-110, -960), (110, -960), (150, -680), (172, -320), (190, -50, 1), (100, -70), (0, -56), (-100, -70), (-190, -50, 1), (-172, -320), (-150, -680)], veil, f=vf, sh=20, rim=8, lw=5,
              inner=lambda cc, p: [ink(x, [(-150 + k * 60, -820), (-180 + k * 72, -400), (-210 + k * 84, -80)], 4, f=vf, a=.4) for k in range(6)])
    c.restore()
    for s in (-1, 1):
        shape(x, [(s * 24, -26), (s * 84, -28), (s * 112, -8), (s * 104, 6), (s * 20, 6)], skin, sh=4, lw=4)
        if FULL(x): ink(x, [(s * 40, -24), (s * 92, -6)], 5, c=L.base(GLD_D))
    # gown
    c.save(); c.scale(1, KL_W)
    sk = [(-98, -590), (98, -590), (132, -420), (168, -220), (204, -40, 1), (140, -20), (60, -30), (0, -18), (-60, -30), (-140, -20), (-204, -40, 1), (-168, -220), (-132, -420)]
    def sin(cc, p):
        if not FULL(x): return
        for k in range(7):
            xx = -150 + k * 50; ink(x, [(xx * .35, -560), (xx * .7, -320), (xx, -50)], 4.2, f=rf, a=.45)
        tone(x, [(-98, -590), (-40, -570), (-90, -30), (-204, -40), (-150, -300)], L.shade(dress), .45, f=rf)
    shape(x, sk, dress, f=rf, sh=24, rim=10, lw=5, inner=sin)
    key_band(x, -200, 200, -84, 32, trim, f=rf)
    if hem_extra: hem_extra(x, rf)
    # over-dress: hangs from the waist on the near side, opened to the front
    if over:
        q = [(-104, -600), (40, -600), (20, -420), (-20, -200), (-60, -110, 1), (-130, -130), (-180, -150, 1), (-150, -320), (-126, -460)]
        shape(x, q, over, f=rf, sh=20, rim=10, lw=5, inner=lambda cc, p: [ink(x, [(-80 + k * 30, -580), (-110 + k * 30, -360), (-150 + k * 34, -140)], 4, f=rf, a=.45) for k in range(4)])
        ink(x, [(40, -600), (20, -420), (-20, -200), (-60, -110)], 8, f=rf, c=L.base(over_trim))
    c.restore(); c.save(); c.translate(0, SH)
    # bodice
    bd = [(-62, -800), (62, -800), (114, -780), (126, -736), (112, -666), (100, -584), (-100, -584), (-112, -666), (-126, -736), (-114, -780)]
    def bin_(cc, p):
        if not FULL(x): return
        for s in (-1, 1):
            ink(x, [(s * 16, -722), (s * 56, -696), (s * 100, -712)], 4, a=.5)
            for k in range(3): ink(x, [(s * (20 + k * 22), -690), (s * (16 + k * 26), -600)], 3.4, a=.4)
        tone(x, [(-126, -736), (-60, -700), (-100, -584), (-112, -666)], L.shade(dress if not over else over), .4)
    shape(x, bd, over or dress, f=br, sh=16, rim=9, lw=5, inner=bin_)
    shape(x, [(-60, -804), (60, -804), (14, -744), (0, -730), (-14, -744)], skin, f=br, sh=4, lw=4)
    if over: ink(x, [(-62, -800), (-14, -744), (0, -730), (14, -744), (62, -800)], 7, f=br, c=L.base(over_trim))
    # belt with ties
    shape(x, [(-104, -614, 1), (104, -614, 1), (102, -574, 1), (-102, -574, 1)], belt, f=br, sh=6, rim=4, lw=4.4, n=2)
    for s in (-1, 1): shape(x, [(s * 6, -580), (s * 26, -580), (s * 34, -440, 1), (s * 14, -460)], belt, f=rf, sh=4, rim=3, lw=4, n=3)
    gem(x, 0, -594, 13, '#c0303a' if belt == GLD else '#e8c060')
    if mid: mid(x)
    # arms (bare, with short sleeves)
    def arm(s, Hd, opn, hold):
        S = br(s * 108, -768)
        e = max((ik(S, Hd, 160 * AF, 150 * AF, 1), ik(S, Hd, 160 * AF, 150 * AF, -1)), key=lambda q: s * q[0] + .25 * q[1])
        shape(x, limb_pts([S, _g(S, e, .5), e], [62, 56, 44]), skin, raw=True, sh=10, rim=6, lw=4.4)
        shape(x, limb_pts([S, _g(S, e, .2), _g(S, e, .42)], [84, 80, 70]), over or dress, raw=True, sh=8, rim=5, lw=4.4)
        if armlet: band_on(x, S, e, .62, .76, 60, 56, armlet, 1)
        shape(x, limb_pts([e, _g(e, Hd, .5), Hd], [44, 42, 32]), skin, raw=True, sh=8, rim=5, lw=4.2)
        if armlet: band_on(x, e, Hd, .74, .86, 46, 40, armlet, 1)
        ang = math.atan2(Hd[1] - e[1], Hd[0] - e[0])
        if opn: hand_(x, Hd[0], Hd[1], ang, .44, (.35, .45, .55, .65) if opn == 'rest' else (0, 0, 0, 0), .3, skin, flip=s)
        else: fist(x, Hd[0], Hd[1], ang, .52, skin)
        if hold: hold(x, Hd, ang)
    # neck, necklace, head
    shape(x, [(-28, -790), (-24, -848), (24, -848), (28, -790)], skin, f=br, sh=6, lw=4.2)
    if neck_c is not False:
        shape(x, [(-58, -800), (0, -762), (58, -800), (50, -808), (0, -776), (-50, -808)], neck_c or GLD, f=br, sh=4, rim=3, lw=3.8)
        gem(x, *br(0, -756), 9, '#3a8ae0')
    hp = br(0, -834 - 150 * HS_W); c.save(); c.translate(*hp); c.scale(HS_W, HS_W); head(x); c.restore()
    arm(-1, hl or (-150, -500), open_l, hold_l); arm(1, hr or (150, -500), open_r, hold_r)
    if front: front(x)
    c.restore()


# ------------------------------------------------------------------------------ goddess heads
def _veil_front(x, col):
    q = [(-130, -60), (-138, -150), (-92, -212), (0, -238), (92, -212), (138, -150), (130, -60), (150, 60), (176, 210, 1), (124, 190), (120, 40), (114, -100), (60, -166), (0, -180), (-60, -166), (-114, -100), (-120, 40), (-124, 190), (-176, 210, 1), (-150, 60)]
    shape(x, q, col, sh=12, rim=7, lw=4.6, inner=lambda cc, p: tone(x, [(-150, 60), (-120, 40), (-124, 190), (-176, 210)], x.L.shade(col), .5))


def hera_head(x, t, look=(0., 0.), angry=.35, sad=0., lid=1.):
    simple_head(x, t, skin='#e4b490', hair='#2a1810', style='split', eye='#6a3a7a', look=look, angry=angry, sad=sad, lid=lid)
    _veil_front(x, '#efe4cc')
    shape(x, [(-112, -140), (-100, -176), (-50, -204), (0, -250, 1), (50, -204), (100, -176), (112, -140), (60, -164), (0, -174), (-60, -164)], GLD, sh=8, rim=5, lw=4.4)
    gem(x, 0, -196, 14, '#c0303a')
    for s in (-1, 1):
        gem(x, s * 64, -174, 7, '#3a8ae0')
        if FULL(x): ink(x, [(s * 118, 10), (s * 120, 40)], 3, c=GLD); gem(x, s * 120, 48, 8, GLD)


def demeter_head(x, t, look=(0., 0.), angry=.3, sad=0., lid=1.):
    simple_head(x, t, skin='#e0a87c', hair='#5a3420', style='split', eye='#5a7a2a', look=look, angry=angry, sad=sad, lid=lid)
    if not FULL(x):
        shape(x, [(-140, -120), (0, -230), (140, -120), (0, -150)], '#4a6a2a', sh=8, lw=4); return
    for k in range(11):   # leaf + flower crown
        a = math.pi * (1.1 + .8 * k / 10); px, py = math.cos(a) * 126, math.sin(a) * 140 - 60
        x.c.save(); x.c.translate(px, py); x.c.rotate(math.degrees(a) + 90)
        shape(x, [(0, -26), (12, 0), (0, 24), (-12, 0)], '#5a8a34', sh=3, rim=2, lw=3, n=4); x.c.restore()
    for k in range(6):
        a = math.pi * (1.18 + .64 * k / 5); px, py = math.cos(a) * 130, math.sin(a) * 146 - 66
        col_ = ('#f0a0b8', '#fff0f0', '#f6c060')[k % 3]
        for q in range(5):
            b = q * math.tau / 5 + k; x.c.drawCircle(px + 13 * math.cos(b), py + 13 * math.sin(b), 11, P(x.L.ink)); x.c.drawCircle(px + 13 * math.cos(b), py + 13 * math.sin(b), 8.5, P(x.L.base(col_)))
        x.c.drawCircle(px, py, 7, P(x.L.base('#e8b020')))
    for s in (-1, 1):   # vines in the hair
        ink(x, [(s * 120, -40), (s * 136, 60), (s * 128, 160), (s * 140, 240)], 4, c=x.L.base('#4a6a2a'))
        for k in range(4):
            px, py = s * (128 + 8 * (k % 2)), 10 + k * 60
            shape(x, [(px, py - 14), (px + s * 18, py), (px, py + 12), (px - s * 6, py)], '#5a8a34', sh=2, lw=2.8, n=3)


def hestia_head(x, t, look=(0., 0.), angry=.2, sad=.2, lid=1.):
    simple_head(x, t, skin='#e2ac84', hair='#6a2a18', style='bun', eye='#8a4a1a', look=look, angry=angry, sad=sad, lid=lid)
    _veil_front(x, '#d8a060')
    shape(x, [(-120, -120), (0, -150), (120, -120), (118, -104), (0, -132), (-118, -104)], GLD, sh=4, rim=3, lw=3.6)


def rhea_head(x, t, look=(0., 0.), angry=0., sad=.5, lid=1.):
    simple_head(x, t, skin='#d9a27a', hair='#1e1210', style='split', eye='#7a5a9a', look=look, angry=angry, sad=sad, lid=lid)
    shape(x, [(-122, -110), (-110, -150), (0, -172), (110, -150), (122, -110), (100, -126), (0, -146), (-100, -126)], GLD, sh=6, rim=4, lw=4)
    for k in range(-2, 3): gem(x, k * 44, -150 - (8 if k == 0 else 0), 7 if k else 10, '#9a5ad0' if k else '#e8d070')


def gaia_head(x, t, look=(0., 0.), angry=.2, sad=.2, lid=1., eyes=1.):
    hf = sway(0, -60, 10, t, .8, .006, 1.3, 240, seed=111, wind=.4)
    LV, LVD = '#4a7a30', '#2a4a1e'
    shape(x, [(-130, -160), (-220, -60), (-250, 100), (-270, 260, 1), (-180, 230), (-160, 340, 1), (-90, 240), (90, 240), (160, 340, 1), (180, 230), (270, 260, 1), (250, 100), (220, -60), (130, -160), (0, -230)],
          LVD, f=hf, sh=16, rim=8, lw=5)
    simple_head(x, t, skin='#9a7a54', hair=LVD, style='bald', eye='#9aff7a', look=look, angry=angry, sad=sad, lid=lid, eyes_glow=.7 * eyes, glow_c='#9aff7a')
    if FULL(x):
        for q in (((-90, -120), (-70, -60), (-86, -20)), ((80, -110), (60, -50)), ((-40, 60), (-60, 120)), ((70, 70), (90, 130))):
            ink(x, q, 3, a=.45)
    for k in range(16):   # leaf crown / hair
        a = math.pi * (1.0 + k / 15); r = 150 + 30 * (k % 2)
        px, py = math.cos(a) * r * .95, math.sin(a) * r - 50
        x.c.save(); x.c.translate(px, py); x.c.rotate(math.degrees(a) + 90)
        shape(x, [(0, -44), (20, -6), (0, 30), (-20, -6)], LV if k % 2 else '#6a9a3a', sh=4, rim=3, lw=3.4, n=4,
              inner=lambda cc, p: ink(x, [(0, -36), (0, 24)], 2.4, a=.5)); x.c.restore()


def athena_head(x, t, look=(0., 0.), angry=.4, sad=0., lid=1.):
    hf = sway(0, -200, 14, t, 1.3, .008, 1.3, 220, seed=121, wind=.5)
    simple_head(x, t, skin='#e8cdb8', hair='#2a2030', style='split', eye='#6ab0f0', look=look, angry=angry, sad=sad, lid=lid)
    # crested gold helmet pushed up on the head
    shape(x, [(-20, -210), (-70, -300), (-20, -360), (80, -350), (170, -290, 1), (90, -280), (30, -214)], '#2a5aa8', f=hf, sh=10, rim=6, lw=4.4,
          inner=lambda cc, p: [ink(x, [(-30 + k * 22, -300), (k * 24, -260), (20 + k * 12, -216)], 3.4, f=hf, a=.6) for k in range(5)])
    def hi(cc, p):
        if not FULL(x): return
        tone(x, [(-120, -100), (0, -214), (120, -100), (60, -160), (-60, -160)], x.L.lit(GLD), .5)
        ink(x, [(0, -224), (0, -120)], 4, a=.6)
        for s in (-1, 1): ink(x, [(s * 30, -150), (s * 80, -130), (s * 110, -90)], 3.6, a=.6)
    shape(x, [(-130, -60, 1), (-134, -130), (-96, -196), (0, -226), (96, -196), (134, -130), (130, -60, 1), (104, -80), (60, -120), (0, -130), (-60, -120), (-104, -80)], GLD, sh=12, rim=8, lw=5, inner=hi)
    for s in (-1, 1): shape(x, [(s * 126, -80), (s * 140, 20), (s * 120, 60, 1), (s * 108, -40)], GLD, sh=6, rim=4, lw=4)


# ------------------------------------------------------------------------------ the goddesses
def hera(x, t, hl=None, hr=(150, -640), look=(0., 0.), angry=.35, sad=0.):
    def scepter(x, Hd, ang):
        hx, hy = Hd
        shape(x, [(hx - 7, hy + 300, 1), (hx - 7, hy - 300, 1), (hx + 7, hy - 300, 1), (hx + 7, hy + 300, 1)], GLD_D, sh=4, rim=3, lw=4, n=2)
        shape(x, [(hx, hy - 300), (hx + 30, hy - 340), (hx, hy - 400, 1), (hx - 30, hy - 340)], GLD, sh=6, rim=4, lw=4.4)
        gem(x, hx, hy - 342, 12, '#c0303a')
    goddess(x, t, '#efe6d2', '#e4b490', lambda x: hera_head(x, t, look, angry, sad), over='#5a2a70', over_trim=GLD, veil='#e8dcc0', hr=hr, hl=hl, hold_r=scepter)


def demeter(x, t, hl=(-130, -560), hr=(150, -520), look=(0., 0.), angry=.3):
    def wheat(x, Hd, ang):
        hx, hy = Hd
        for k in range(7):
            a = -math.pi / 2 + (k - 3) * .12; L_ = 320 + 20 * (k % 2)
            tx, ty = hx + math.cos(a) * L_, hy + math.sin(a) * L_
            ink(x, [(hx, hy + 80), (lerp(hx, tx, .5), lerp(hy, ty, .5)), (tx, ty)], 4, c=x.L.base('#c8a040'))
            shape(x, [(tx, ty - 50), (tx + 12, ty - 10), (tx, ty + 30), (tx - 12, ty - 10)], '#e8c050', sh=3, rim=2, lw=3, n=4,
                  inner=lambda cc, p, tx=tx, ty=ty: [ink(x, [(tx - 8, ty - 30 + q * 14), (tx + 8, ty - 30 + q * 14)], 2, a=.6) for q in range(4)])
        shape(x, [(hx - 22, hy - 16), (hx + 22, hy - 16), (hx + 22, hy + 16), (hx - 22, hy + 16)], '#7a4a2a', sh=3, lw=3.4, n=2)
    def vines(x, rf):
        if not FULL(x): return
        for s in (-1, 1):
            ink(x, [(s * 190, -60), (s * 150, -200), (s * 160, -330), (s * 120, -460)], 4, f=rf, c=x.L.base('#3a5a22'))
            for k in range(5):
                px, py = rf(s * (170 - k * 10), -100 - k * 80)
                shape(x, [(px, py - 18), (px + s * 22, py), (px, py + 14), (px - s * 6, py)], '#5a8a34', sh=2, lw=2.8, n=3)
    goddess(x, t, '#5a7a34', '#e0a87c', lambda x: demeter_head(x, t, look, angry), trim='#d8b060', over='#7a9a44', over_trim='#e8d090', hl=hl, hr=hr, hold_r=wheat,
            hem_extra=vines, belt='#8a6a3a')


def hestia(x, t, look=(0., .2), f=1.):
    def bowl(x):
        shape(x, [(-80, -560), (80, -560), (60, -510), (0, -496), (-60, -510)], GLD_D, sh=6, rim=4, lw=4.4, inner=lambda cc, p: ink(x, [(-70, -548), (0, -540), (70, -548)], 3, a=.6))
        if FULL(x):
            glow(x.c, 0, -640, 220, '#ffb050', .6 * f)
            flame(x.c, 0, -560, 90, 170 * f, t, 3, n=4)
    goddess(x, t, '#a0482a', '#e2ac84', lambda x: hestia_head(x, t, look), trim='#e8b060', over='#c8703a', over_trim='#f0c070', veil='#c88a50',
            hl=(-60, -548), hr=(60, -548), open_l=True, open_r=True, front=bowl, belt='#e8b060')


def rhea_v2(x, t, hl=(-150, -520), hr=(150, -520), look=(0., 0.), sad=.5, angry=0., hold=None):
    goddess(x, t, '#3a2050', '#d9a27a', lambda x: rhea_head(x, t, look, angry, sad), trim=GLD, over='#6a3a80', over_trim=GLD, veil='#2a1838',
            hl=hl, hr=hr, hold_r=hold)


def gaia(x, t, hl=(-170, -520), hr=(170, -520), look=(0., 0.), eyes=1.):
    def roots(x, rf):
        for k in range(7):
            px = -190 + k * 64; s = -1 if px < 0 else 1
            shape(x, limb_pts([(px, -60), (px + s * 30, -10), (px + s * 90, 20)], [30, 22, 8]), '#5a4028', raw=True, sh=4, rim=3, lw=3.6)
        if FULL(x):
            for k in range(9):
                px, py = rf(-180 + k * 45, -140 - 40 * (k % 3))
                shape(x, [(px, py - 22), (px + 16, py), (px, py + 18), (px - 16, py)], ('#6a9a3a', '#4a7a30', '#8aba4a')[k % 3], sh=2, lw=2.8, n=4)
    def bark(x):
        if not FULL(x): return
        for k in range(3): ink(x, [(-90 + k * 70, -800), (-80 + k * 70, -740)], 3, a=.4)
    goddess(x, t, '#3a5a2a', '#9a7a54', lambda x: gaia_head(x, t, look, eyes=eyes), trim='#8a6a3a', over='#5a3a22', over_trim='#6a9a3a',
            hl=hl, hr=hr, hem_extra=roots, armlet='#6a9a3a', belt='#6a4a2a', mid=bark)


def athena_v2(x, t, hl=(-150, -600), hr=(150, -620), look=(0., 0.), angry=.4):
    def spear(x, Hd, ang):
        hx, hy = Hd
        shape(x, [(hx - 7, hy + 380, 1), (hx - 7, hy - 420, 1), (hx + 7, hy - 420, 1), (hx + 7, hy + 380, 1)], '#6a4a2e', sh=4, lw=4, n=2)
        shape(x, [(hx - 26, hy - 420), (hx, hy - 560, 1), (hx + 26, hy - 420), (hx, hy - 400)], '#dfe4ee', sh=6, rim=5, lw=4.4)
    def shield(x):
        cx_, cy_ = -170, -560
        q = [(cx_ + 150 * math.cos(a), cy_ + 150 * math.sin(a)) for a in [math.tau * k / 24 for k in range(24)]]
        def si(cc, p):
            if not FULL(x): return
            cc.drawCircle(cx_, cy_, 124, stroke(x.L.ink, 4)); cc.drawCircle(cx_, cy_, 124, stroke(x.L.base(GLD), 10, .9))
            for s in (-1, 1):   # owl face
                cc.drawCircle(cx_ + s * 34, cy_ - 10, 28, P(x.L.ink)); cc.drawCircle(cx_ + s * 34, cy_ - 10, 20, P(x.L.base('#e8d090')))
                cc.drawCircle(cx_ + s * 34, cy_ - 10, 9, P(x.L.ink))
                ink(x, [(cx_ + s * 6, cy_ - 50), (cx_ + s * 40, cy_ - 50), (cx_ + s * 70, cy_ - 74)], 5)
            shape(x, [(cx_ - 10, cy_ + 20), (cx_ + 10, cy_ + 20), (cx_, cy_ + 46, 1)], '#e8b040', sh=2, lw=3, n=2)
            tone(x, [(cx_ - 150, cy_), (cx_ - 100, cy_ - 110), (cx_ - 40, cy_ - 146), (cx_ - 80, cy_ - 60)], x.L.lit('#b07a3a'), .4)
        shape(x, q, '#9a6a34', sh=16, rim=8, lw=5, inner=si)
    def armor(x):
        def ai(cc, p):
            if not FULL(x): return
            for s in (-1, 1): ink(x, [(s * 16, -732), (s * 56, -700), (s * 98, -716)], 4.4, a=.7)
            ink(x, [(0, -760), (0, -620)], 3.6, a=.5)
            tone(x, [(-110, -780), (0, -790), (-20, -650), (-100, -640)], x.L.lit(GLD), .4)
        shape(x, [(-104, -790), (104, -790), (112, -720), (96, -620), (-96, -620), (-112, -720)], GLD, sh=12, rim=8, lw=5, inner=ai)
        for k in range(6):
            px = -96 + k * 38
            shape(x, [(px, -610, 1), (px + 32, -610, 1), (px + 30, -540, 1), (px + 2, -540, 1)], '#c8a050', sh=3, lw=3.4, n=2)
    goddess(x, t, '#f0eadc', '#e8cdb8', lambda x: athena_head(x, t, look, angry), trim='#3a6ab0', over=None, cape='#2a4a8a',
            hl=hl, hr=hr, hold_r=spear, mid=armor, front=shield)
