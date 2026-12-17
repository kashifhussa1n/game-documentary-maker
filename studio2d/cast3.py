"""New cast for GoW Part 1: robed figures (women, old men), kids, giants and props.
Same conventions as cast/cast2: draw into a Ctx x (x.c canvas, x.L light, x.mode 'outer'/'full').
Full figures stand with feet at (0,0); heads use the warrior_head frame (skull centre 0,0, ~340 tall)."""
import math, random
import cast, cast2, cast_k
from cast import *
from cast import _hh
from cast2 import hand_

TAU = math.tau
TOON_FACE = False   # pilot-style faces (bigger bright eyes, heavy brows, eye shadow); gods.py turns it on
def _g(a, b, u): return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))

# ---------------------------------------------------------------------------------- faces
def simple_head(x, t, skin='#e0b896', hair='#3a2418', style='bun', beard=None, eye='#6a4a2a', look=(0., 0.), lid=1., o=0., smile=0., sad=0., angry=0.,
                age=0., kid=False, fem=True, eyes_glow=0., glow_c='#ffffff', helmet=None, crown=None, wind=.3, blink=1., mark=0., paint=0., scar=0., socket=1.):
    c, L = x.c, x.L
    hf = sway(0, -100, 8, t, 1.1, .008, 1.3, 220, seed=11, wind=wind)
    D = L.shade(skin)
    # hair behind the head
    if style == 'long':
        shape(x, [(-120, -60), (-132, 80), (-150, 230), (-90, 280), (0, 250), (90, 280), (150, 230), (132, 80), (120, -60), (0, -190)], hair, f=hf, sh=16, rim=7, lw=4.6,
              inner=lambda cc, p: [ink(x, [(k * 40 - 100, 40), (k * 44 - 110, 160), (k * 46 - 115, 250)], 4, f=hf, a=.5) for k in range(6)])
    elif style == 'bun':
        shape(x, [(-60, -200), (-30, -250), (30, -262), (76, -230), (80, -180), (30, -170), (-40, -176)], hair, sh=10, rim=6, lw=4.4)
    elif style == 'braids':
        for s in (-1, 1):
            q = [(s * 104, -20), (s * 116, 80), (s * 112, 180), (s * 104, 250)]
            shape(x, limb_pts(q, [44, 40, 36, 24]), hair, raw=True, f=hf, sh=8, rim=5, lw=4.2,
                  inner=lambda cc, p, s=s: [ink(x, [(s * 92, 40 + k * 46), (s * 116, 54 + k * 46), (s * 130, 40 + k * 46)], 3.4, f=hf, a=.7) for k in range(5)])
    elif style == 'split':   # long hair falling behind the shoulders, open under the chin
        for s in (-1, 1):
            shape(x, [(s * 30, -176), (s * 118, -126), (s * 140, -10), (s * 150, 110), (s * 176, 250, 1), (s * 126, 232), (s * 108, 136), (s * 98, 40), (s * 70, -60)], hair, f=hf, sh=14, rim=7, lw=4.6,
                  inner=lambda cc, p, s=s: [ink(x, [(s * (112 + k * 12), -40), (s * (122 + k * 12), 100), (s * (134 + k * 12), 220)], 3.6, f=hf, a=.5) for k in range(3)])
    elif style == 'wild':
        pts = []
        for k in range(13):
            a = math.pi + math.pi * k / 12; r = 190 + 50 * (k % 2)
            pts.append((math.cos(a) * r * .9, math.sin(a) * r * .75 - 40 + (0 if k % 2 else 30), 1))
        shape(x, pts + [(150, 120), (60, 40), (-60, 40), (-150, 120)], hair, f=hf, sh=12, rim=6, lw=4.4, n=3)
    if style == 'hood':
        shape(x, [(-150, 170), (-164, 10), (-134, -110), (-50, -190), (30, -206, 1), (90, -170), (150, -90), (168, 20), (152, 170), (0, 200)], mixc(hair, '#000000', .35), f=hf, sh=20, rim=10, lw=5.4)
    # ears
    if style not in ('hood', 'long', 'split') and helmet is None:
        for s in (-1, 1):
            shape(x, [(s * 100, -30), (s * 124, -38), (s * 128, -2), (s * 116, 30), (s * 98, 26)], skin, sh=5, lw=4)
    fw = 96 if kid else (100 if fem else 112)
    sk = [(-fw - 4, -10), (-fw, -92), (-fw * .7, -152), (0, -176), (fw * .7, -152), (fw, -92), (fw + 4, -10), (fw * .92, 62), (fw * .66, 118), (fw * .28, 146), (0, 150),
          (-fw * .28, 146), (-fw * .66, 118), (-fw * .92, 62)]
    if not fem and not kid:
        sk = [(-114, -10), (-110, -96), (-80, -156), (0, -180), (80, -156), (110, -96), (114, -10), (110, 64), (90, 118, 1), (40, 152), (0, 156), (-40, 152), (-90, 118, 1), (-110, 64)]
    def fin(cc, p):
        tone(x, [(-fw, -40), (-60, -56), (-14, -40), (-10, -16), (-56, -6), (-fw, -10)], D, .35 * socket)
        tone(x, [(fw, -40), (60, -56), (14, -40), (10, -16), (56, -6), (fw, -10)], D, .3 * socket)
        tone(x, [(fw * .5, 70), (fw, 0), (fw + 4, 60), (fw * .7, 130), (fw * .3, 150)], D, .45)
        if fem and not kid and x.mode == 'full':
            for s in (-1, 1): cc.drawCircle(s * 62, 48, 22, P('#e07a6a', .22))
        if kid and x.mode == 'full':
            for s in (-1, 1): cc.drawCircle(s * 60, 50, 24, P('#e07a6a', .28))
        for k in range(int(3 * age)):
            ink(x, [(-50, -100 + k * 16), (0, -106 + k * 16), (50, -100 + k * 16)], 3, a=.5)
        cc.drawRect(skia.Rect(-220, -220, 220, 180), linear(0, -200, 0, 40, [('#fff6e2', .22), ('#000000', 0.)]))
        if mark > 0:   # Deimos's birthmark: a ragged red patch over his left eye, up into the hairline
            mk = [(8, -150), (40, -172), (74, -160), (96, -120), (104, -70), (98, -20), (86, 24), (60, 36), (34, 20), (22, -12), (6, -40), (16, -70), (2, -100), (14, -124)]
            tone(x, mk, L.base('#b8241c'), .85 * mark)
            for a_, b_, r_ in ((108, 44, 9), (90, 58, 6), (-2, -142, 7), (110, 4, 6)): cc.drawCircle(a_, b_, r_, P(L.base('#b8241c'), .8 * mark))
        if paint > 0:  # Kratos's red stripe, painted on from the crown down (0..1)
            cc.save(); cc.clipRect(skia.Rect(-300, -200, 300, -200 + 360 * paint))
            tone(x, [(34, -186), (70, -176), (86, -100), (84, -30), (80, 40), (70, 110), (56, 140), (36, 146), (40, 100), (46, 30), (40, -40), (30, -110)], L.base('#a3161c'), .92)
            cc.restore()
    shape(x, sk, skin, inner=fin, sh=16, rim=8, lw=5)
    # front hair
    if style in ('bun', 'long', 'braids', 'split'):
        shape(x, [(-fw - 6, -20), (-fw - 4, -100), (-70, -164), (0, -186), (70, -164), (fw + 4, -100), (fw + 6, -20), (fw - 10, -60), (60, -120), (8, -132, 1), (-40, -110), (-80, -80), (-fw + 8, -50)], hair, sh=10, rim=6, lw=4.4,
              inner=lambda cc, p: [ink(x, [(k * 30 - 70, -150), (k * 30 - 60, -120), (k * 26 - 50, -96)], 3.4, a=.5) for k in range(5)])
    elif style == 'kid_m':
        shape(x, [(-fw - 6, -40), (-fw, -110), (-60, -170), (0, -186), (60, -170), (fw, -110), (fw + 6, -40), (fw - 16, -80), (40, -110, 1), (20, -96), (-10, -112, 1), (-40, -96), (-70, -108, 1), (-fw + 12, -70)], hair, sh=10, rim=6, lw=4.4, n=4)
    elif style == 'short':
        shape(x, [(-116, -30), (-112, -110), (-70, -168), (0, -186), (70, -168), (112, -110), (116, -30), (100, -70), (40, -120), (-40, -120), (-100, -70)], hair, sh=10, rim=6, lw=4.4)
    if crown == 'dead':
        for k in range(9):
            a = math.pi * (1.08 + .84 * k / 8); r = 150
            px, py = math.cos(a) * r * .82, math.sin(a) * r * .7 - 70
            shape(x, [(px + 26 * math.cos(q * TAU / 6), py + 26 * math.sin(q * TAU / 6) * .8) for q in range(6)], ('#4a3a42', '#6a5260', '#3a2a30')[k % 3], sh=5, rim=3, lw=3.6, n=3,
                  inner=lambda cc, p, px=px, py=py: cc.drawCircle(px, py, 8, P(L.base('#a89050'))))
    if helmet == 'owl':
        hp = [(-128, 20, 1), (-132, -90), (-96, -170), (0, -206), (96, -170), (132, -90), (128, 20, 1), (100, 30), (96, -40), (60, -96), (0, -110), (-60, -96), (-96, -40), (-100, 30)]
        shape(x, hp, '#c9a24a', sh=14, rim=8, lw=5, inner=lambda cc, p: (tone(x, [(-120, -100), (0, -200), (120, -100), (60, -150), (-60, -150)], L.lit('#c9a24a'), .5),
                                                                       ink(x, [(-30, -150), (0, -136), (30, -150)], 5), ink(x, [(-30, -150), (-20, -170)], 4), ink(x, [(30, -150), (20, -170)], 4)))
        shape(x, [(-20, -196), (-60, -290), (0, -330), (90, -300), (140, -240, 1), (60, -246), (24, -200)], '#3a6ab0', f=hf, sh=10, rim=6, lw=4.4,
              inner=lambda cc, p: [ink(x, [(-30 + k * 20, -290), (0 + k * 22, -250), (20 + k * 10, -206)], 3.4, f=hf, a=.6) for k in range(5)])
    if x.mode == 'outer': return
    # eyes
    er = 15 if kid else 12; KE = 1.35 if TOON_FACE else 1.
    for s in (-1, 1):
        ex, ey = s * 44, -8
        if TOON_FACE and not kid:
            tone(x, [(ex - s * 40, ey - 4), (ex - s * 4, ey - 32), (ex + s * 40, ey - 18), (ex + s * 34, ey + 22), (ex - s * 22, ey + 22)], L.shade(skin), .35 if fem else .6)
        c.save(); c.translate(ex, ey); c.scale(KE, KE); c.translate(-ex, -ey)
        lh = (20 if kid else 15) * lid * blink
        e = [(ex - s * 26, ey + 2 + 4 * angry - 4 * sad, 1), (ex - s * 6, ey - lh + 6 * angry), (ex + s * 16, ey - lh * .8), (ex + s * 28, ey - 2 + 6 * sad - 2 * angry, 1), (ex + s * 12, ey + lh * .6), (ex - s * 8, ey + lh * .6)]
        ix, iy = ex + look[0] * 10, ey + look[1] * 6
        def ei(cc, p, ix=ix, iy=iy):
            cc.drawCircle(ix, iy, er, P(L.ink)); cc.drawCircle(ix, iy, er - 2.4, P(eye))
            cc.drawCircle(ix, iy, er * .42, P('#120809')); cc.drawCircle(ix - er * .32, iy - er * .32, er * .24, P('#ffffff'))
        if blink > .15:
            shape(x, e, '#f2ead8', inner=ei, sh=0, lw=3)
            ink(x, e[:4], 6.5 if fem else 7, t0=.2, t1=.3)
            if fem and not kid: ink(x, [(ex + s * 22, ey - lh * .7), (ex + s * 34, ey - lh * 1.1)], 3.4)
        else:
            ink(x, [(ex - s * 24, ey + 2), (ex, ey + 6), (ex + s * 26, ey + 1)], 5)
        if eyes_glow > .02:
            glow(c, ix, iy, 70, glow_c, .7 * eyes_glow); c.drawCircle(ix, iy, er + 2, P(glow_c, eyes_glow))
        c.restore()
        bw = (10 if fem else 19) if TOON_FACE else (7 if fem else 11); by_ = -6 if TOON_FACE else 0; bx_ = 1.25 if TOON_FACE else 1.
        ink(x, [(ex - s * 26 * bx_, ey - 30 + by_ + 10 * angry - 8 * sad), (ex, ey - 40 + by_ + 2 * angry), (ex + s * 28 * bx_, ey - 34 + by_ - 6 * angry + 10 * sad)], bw, c=L.base(mixc(hair, '#000000', .2)) if not (style == 'bald' and age > .5) else L.base('#c8c0b8'))
    if TOON_FACE and not fem and not kid and angry > .3:
        for k in range(2): ink(x, [(-44, -84 - k * 18 + 6 * angry), (0, -92 - k * 18), (44, -84 - k * 18 + 6 * angry)], 4, a=.45)
    if scar > 0:   # the cut over his right eye (viewer's left)
        ink(x, [(-60, -86), (-48, -40), (-40, 10), (-34, 40)], 7, c=mixc(L.base('#8a1a1a'), L.base(skin), 1 - scar), t1=1 - min(1., scar * 1.5))
    # nose, mouth
    ink(x, [(4, 4), (10, 34), (0, 46), (-8, 44)], 4.4 if fem else 5)
    mw = 26 if fem else 32; my = 82 if fem else 90
    if o > .05:
        shape(x, [(-mw * .7, my, 1), (0, my - 6), (mw * .7, my, 1), (mw * .5, my + 10 + 26 * o), (0, my + 14 + 30 * o), (-mw * .5, my + 10 + 26 * o)], '#4a1418', sh=0, lw=4,
              inner=lambda cc, p: tone(x, [(-mw * .4, my + 16 + 20 * o), (mw * .4, my + 16 + 20 * o), (0, my + 30 + 30 * o)], L.base('#c45a5a')))
    else:
        cy = 10 * smile - 10 * sad
        ink(x, [(-mw, my - cy * .6), (0, my + cy * .5), (mw, my - cy * .6)], 5)
    if beard:
        bc = {'white': '#e8e2d6', 'grey': '#a8a29a', 'dark': '#2a1c18'}.get(beard, beard)
        bf = sway(0, 120, 6, t, 1.2, .01, 1.3, 180, seed=3, wind=wind)
        shape(x, [(-108, 20), (-100, 110), (-70, 220), (-30, 300), (0, 330, 1), (30, 300), (70, 220), (100, 110), (108, 20), (70, 70), (40, 110), (0, 118), (-40, 110), (-70, 70)], bc, f=bf, sh=12, rim=6, lw=4.6,
              inner=lambda cc, p: [ink(x, [(k * 26 - 80, 120), (k * 28 - 86, 200), (k * 20 - 60, 280)], 3.6, f=bf, a=.5) for k in range(7)])
        for s in (-1, 1):
            shape(x, [(0, 74), (s * 30, 62), (s * 70, 76), (s * 84, 110), (s * 50, 100), (s * 20, 92), (0, 90)], bc, sh=6, rim=3, lw=4)


# ---------------------------------------------------------------------------------- robed full figure
def robed(x, t, robe='#8a4a3a', trim='#d8b060', skin='#e0b896', hl=None, hr=None, head=dict(), hs=.55, sw=84, belt='#5a3a28', armor=None,
          wings=None, wind=.4, hold_l=None, hold_r=None, skirt=110, nod=0., tilt=0., hood=False, cape=None, kidlegs=False, H=1.):
    """feet at (0,0), ~670 tall. hl/hr: hand targets. hold_*: callables (x, hand_pos, ang) drawn after the hand."""
    c, L = x.c, x.L
    br = breathe(-400, t, .012, .4)
    rf = chain(sway(0, -300, 12, t, 1.1, .006, 1.25, 260, seed=4, wind=wind), br)
    shy = -450 * H; ny = -472 * H
    S_l, S_r = (-sw, shy), (sw, shy)
    hl = hl or (-sw - 24, -230 * H); hr = hr or (sw + 24, -230 * H)
    if wings:
        for s in (-1, 1):
            wf = sway(s * 60, -420, 20, t, 1.6, .01, 1.2, 200, seed=5 + s, wind=.6)
            pts = [(s * 50, -440), (s * 200, -620), (s * 380, -700, 1), (s * 360, -560), (s * 420, -500, 1), (s * 330, -440), (s * 380, -360, 1), (s * 280, -340), (s * 300, -250, 1), (s * 180, -300), (s * 80, -330)]
            shape(x, pts, wings, f=wf, sh=14, rim=8, lw=4.6, n=4, inner=lambda cc, p, s=s, wf=wf: [ink(x, [(s * 70, -420), (s * (200 + 40 * k), -560 + 90 * k), (s * (330 + 20 * k), -620 + 100 * k)], 4, f=wf, a=.6) for k in range(3)])
    if cape:
        cf = sway(0, -440, 24, t, 1.0, .005, 1.25, 260, seed=7, wind=wind)
        shape(x, [(-sw - 10, shy - 10), (sw + 10, shy - 10), (sw + 70, -200), (sw + 110, -20), (-sw - 110, -20), (-sw - 70, -200)], cape, f=cf, sh=20, rim=8, lw=5)
    # legs / feet
    if kidlegs:
        for s in (-1, 1): shape(x, [(s * 14, -180 * H), (s * 54, -180 * H), (s * 50, -10), (s * 64, 0), (s * 10, 0), (s * 12, -10)], skin, sh=8, lw=4.2)
    for s in (-1, 1): shape(x, [(s * 20, -14), (s * 70, -16), (s * 82, 0), (s * 14, 2)], '#4a3020', sh=4, lw=4)
    # robe
    def rin(cc, p):
        for k in range(5):
            xx = -skirt * .6 + k * skirt * .3
            ink(x, [(xx * .4, -300 * H), (xx * .8, -150 * H), (xx, -20)], 5, f=rf, a=.55)
        tone(x, [(-sw, shy), (-sw * .3, shy + 20), (-skirt * .5, -20), (-skirt, -20), (-sw - 30, -300 * H)], L.shade(robe), .55, f=rf)
        tone(x, [(-skirt, -40), (skirt, -40), (skirt, -10), (-skirt, -10)], L.base(trim), .9, f=rf)
    hem = -20 if not kidlegs else -180 * H
    shape(x, [(-sw + 8, shy - 4), (-30, ny + 6), (30, ny + 6), (sw - 8, shy - 4), (sw + 14, -300 * H), (skirt * .9, -150 * H if kidlegs else -160), (skirt, hem), (0, hem + 6), (-skirt, hem), (-skirt * .9, -150 * H if kidlegs else -160), (-sw - 14, -300 * H)],
          robe, f=rf, sh=22, rim=10, lw=5.2, inner=rin)
    if armor:
        shape(x, [(-sw + 4, shy + 10), (0, ny + 30), (sw - 4, shy + 10), (sw - 8, -300 * H), (0, -280 * H), (-sw + 8, -300 * H)], armor, f=rf, sh=14, rim=8, lw=4.6,
              inner=lambda cc, p: (ink(x, [(-40, shy + 60), (0, shy + 80), (40, shy + 60)], 5, f=rf), ink(x, [(0, shy + 40), (0, -300 * H)], 4, f=rf, a=.6),
                                   tone(x, [(-sw, shy + 10), (-10, ny + 30), (-30, -300 * H), (-sw, -300 * H)], L.lit(armor), .35, f=rf)))
    shape(x, [(-sw - 6, -320 * H), (sw + 6, -320 * H), (sw + 8, -290 * H), (-sw - 8, -290 * H)], belt, f=rf, sh=6, rim=3, lw=4.4)
    # arms
    def arm(S, Hd, s, hold):
        e = max((ik(S, Hd, 120 * H, 116 * H, 1), ik(S, Hd, 120 * H, 116 * H, -1)), key=lambda q: s * q[0] + .3 * q[1])
        shape(x, limb_pts([S, _g(S, e, .5), e], [70 * H, 62 * H, 54 * H]), robe, raw=True, f=rf, sh=12, rim=6, lw=4.8)
        shape(x, limb_pts([e, _g(e, Hd, .5), Hd], [44 * H, 40 * H, 34 * H]), skin, raw=True, sh=8, rim=5, lw=4.4)
        ang = math.atan2(Hd[1] - e[1], Hd[0] - e[0])
        fist(x, Hd[0], Hd[1], ang, .62 * H, skin)
        if hold: hold(x, Hd, ang)
    arm(rf(*S_l), hl, -1, hold_l); arm(rf(*S_r), hr, 1, hold_r)
    # neck + head
    shape(x, [(-34, ny + 20), (-30, ny - 50), (30, ny - 50), (34, ny + 20)], skin, f=rf, sh=8, lw=4.4)
    hp = rf(0, ny - 4)
    c.save(); c.translate(hp[0], hp[1] - 150 * hs + nod * 8); c.rotate(tilt); c.scale(hs, hs)
    if callable(head): head(x)
    else: simple_head(x, t, **dict(dict(skin=skin, wind=wind), **head))
    c.restore()


# ---------------------------------------------------------------------------------- characters (presets)
def lysandra(x, t, **k):
    h = dict(hair='#3a2216', style='bun', eye='#5a3a1a'); h.update(k.pop('head', {}))
    robed(x, t, robe='#b05a3a', trim='#e8c070', skin='#d9a27a', head=h, **k)


def callisto(x, t, **k):
    h = dict(hair='#5a4436', style='bun', eye='#4a5a6a', age=.7); h.update(k.pop('head', {}))
    robed(x, t, robe='#4a5a7a', trim='#c0a878', skin='#d09a72', head=h, **k)


def calliope(x, t, **k):
    h = dict(hair='#4a2a18', style='braids', eye='#6a4a2a', kid=True, smile=.6); h.update(k.pop('head', {}))
    k.setdefault('hs', .62); k.setdefault('sw', 60); k.setdefault('skirt', 84); k.setdefault('H', .62)
    robed(x, t, robe='#e0a040', trim='#fff0c0', skin='#e3ad84', head=h, **k)


def athena(x, t, **k):
    h = dict(hair='#2a2030', style='long', eye='#7ab0e8', helmet='owl'); h.update(k.pop('head', {}))
    spear = k.pop('spear', True)
    def sp(x_, Hd, ang):
        shape(x_, [(Hd[0] - 7, Hd[1] + 260), (Hd[0] - 7, Hd[1] - 520), (Hd[0] + 7, Hd[1] - 520), (Hd[0] + 7, Hd[1] + 260)], '#6a4a2e', sh=4, lw=4, n=3)
        shape(x_, [(Hd[0] - 24, Hd[1] - 520), (Hd[0], Hd[1] - 640, 1), (Hd[0] + 24, Hd[1] - 520)], '#d8dce8', sh=6, rim=5, lw=4.4, n=3)
    k.setdefault('hr', (120, -360)); k.setdefault('hold_r', sp if spear else None)
    robed(x, t, robe='#3a5a9a', trim='#e8d090', skin='#e8d4c8', armor='#c9a24a', head=h, **k)


def persephone(x, t, **k):
    h = dict(hair='#1a1420', style='long', eye='#a070c0', crown='dead'); h.update(k.pop('head', {}))
    robed(x, t, robe='#3a2440', trim='#8a6a9a', skin='#e4dce4', head=h, **k)


def fury(x, t, v=0, **k):
    h = dict(hair=('#2a1a2a', '#3a1820', '#1a2a2a')[v], style='wild', eye='#ff3a2a', eyes_glow=.8, glow_c='#ff4a2a', angry=1.); h.update(k.pop('head', {}))
    robed(x, t, robe=('#2a1a30', '#301820', '#1a2428')[v], trim='#6a2a3a', skin=('#8a7a92', '#927a7a', '#7a8a8a')[v], wings=('#1a1020', None, '#202a20')[v], head=h, **k)


def oldman(x, t, kind='konstantinos', **k):
    if kind == 'konstantinos':
        h = dict(skin='#d09a72', hair='#a8a29a', style='bald', beard='grey', fem=False, eye='#3a3a4a', age=1., angry=.4)
        def staff(x_, Hd, ang):
            shape(x_, [(Hd[0] - 9, Hd[1] + 230), (Hd[0] - 9, Hd[1] - 330), (Hd[0] + 9, Hd[1] - 330), (Hd[0] + 9, Hd[1] + 230)], '#6a4a2e', sh=5, lw=4.4, n=3)
        k.setdefault('hr', (110, -300)); k.setdefault('hold_r', staff); robe, cape = '#8a7a64', '#8e1b22'
    elif kind == 'gravedigger':
        h = dict(skin='#c8a88a', hair='#4a3a30', style='hood', beard='white', fem=False, eye='#5a5a6a', age=1., look=(.2, .2), lid=.75)
        robe, cape = '#5a4a3a', None
    else:   # zeus, drawn as a backlit silhouette by the caller's light
        h = dict(skin='#d8c0a8', hair='#e8e2d6', style='short', beard='white', fem=False, eye='#ffffff', eyes_glow=1., glow_c='#ffffff')
        robe, cape = '#e8e2d6', '#3a4a8a'
    h.update(k.pop('head', {}))
    robed(x, t, robe=robe, trim='#c0a878', skin=h['skin'], head=h, sw=96, cape=cape, **k)


def shovel(x, Hd, ang, length=520):
    shape(x, [(Hd[0] - 8, Hd[1] - 160), (Hd[0] - 8, Hd[1] + length - 160), (Hd[0] + 8, Hd[1] + length - 160), (Hd[0] + 8, Hd[1] - 160)], '#6a4a2e', sh=4, lw=4, n=3)
    y0 = Hd[1] + length - 160
    shape(x, [(Hd[0] - 44, y0), (Hd[0] + 44, y0), (Hd[0] + 40, y0 + 110), (Hd[0], y0 + 140, 1), (Hd[0] - 40, y0 + 110)], '#8a8e9a', sh=8, rim=6, lw=4.4)


# ---------------------------------------------------------------------------------- kids
def kid(x, t, who='kratos', hl=(-90, -150), hr=(90, -150), head=dict(), wind=.4, sword_=None, tunic='#a82a22', H=1., arm_mark=False, nod=0.):
    """spartan boy, feet at (0,0), ~430 tall (H scales the body; teen ~1.2). who: kratos | deimos | vasilis | teen"""
    c, L = x.c, x.L; SK = cast.SKN.c
    br = breathe(-200, t, .012, .45); rf = chain(sway(0, -200, 6, t, 1.1, .006, 1.2, 200, seed=8, wind=wind), br)
    for s in (-1, 1):
        shape(x, [(s * 12, -130 * H), (s * 50, -130 * H), (s * 46, -14), (s * 62, 0), (s * 8, 0), (s * 10, -14)], SK, sh=8, lw=4.2, inner=lambda cc, p, s=s: ink(x, [(s * 30, -90 * H), (s * 32, -60 * H)], 3, a=.4))
        shape(x, [(s * 6, -14), (s * 64, -16), (s * 70, 0), (s * 4, 2)], '#5a3a24', sh=4, lw=4)
    shape(x, [(-62, -290 * H), (62, -290 * H), (74, -130 * H), (0, -120 * H), (-74, -130 * H)], tunic, f=rf, sh=14, rim=6, lw=4.6,
          inner=lambda cc, p: (tone(x, [(-62, -290 * H), (-20, -280 * H), (-40, -130 * H), (-74, -130 * H)], L.shade(tunic), .5, f=rf),
                               [ink(x, [(-40 + k * 26, -200 * H), (-44 + k * 30, -134 * H)], 4, f=rf, a=.5) for k in range(4)]))
    shape(x, [(-64, -214 * H), (64, -214 * H), (64, -194 * H), (-64, -194 * H)], '#5a3a24', f=rf, sh=4, lw=4)
    def arm(S, Hd, s):
        e = max((ik(S, Hd, 80 * H, 78 * H, 1), ik(S, Hd, 80 * H, 78 * H, -1)), key=lambda q: s * q[0] + .3 * q[1])
        shape(x, limb_pts([S, _g(S, e, .5), e, _g(e, Hd, .5), Hd], [46 * H, 42 * H, 38 * H, 34 * H, 30 * H]), SK, raw=True, sh=9, rim=5, lw=4.4,
              inner=(lambda cc, p: tone(x, [(S[0], S[1] + 20), (e[0] + 10 * s, e[1]), (e[0] - 10, e[1] + 30), (S[0] - 14 * s, S[1] + 40)], L.base(cast.PAINT), .9)) if (arm_mark and s < 0) else None)
        ang = math.atan2(Hd[1] - e[1], Hd[0] - e[0]); fist(x, Hd[0], Hd[1], ang, .5 * H, SK)
        return ang
    S_l, S_r = rf(-62, -280 * H), rf(62, -280 * H)
    arm(S_l, hl, -1); ang = arm(S_r, hr, 1)
    if sword_ is not None:
        a_ = sword_ if isinstance(sword_, float) else ang - 1.2
        c.save(); c.translate(*hr); c.rotate(math.degrees(a_))
        shape(x, [(10, -12), (200, -14), (220, 0, 1), (200, 14), (10, 12)], '#a8784a', sh=6, rim=4, lw=4, inner=lambda cc, p: ink(x, [(20, 0), (190, 0)], 3, a=.5))
        shape(x, [(0, -30), (14, -30), (14, 30), (0, 30)], '#6a4a2e', sh=4, lw=4); c.restore()
    shape(x, [(-24, -300 * H), (-22, -334 * H), (22, -334 * H), (24, -300 * H)], SK, f=rf, sh=6, lw=4.2)
    hp = rf(0, -330 * H)
    c.save(); c.translate(hp[0], hp[1] - 150 * .62 + nod * 6); c.scale(.62, .62)
    if who in ('kratos', 'teen'):
        hk = dict(skin=SK, hair='#2a1a12', style='bald', kid=(who == 'kratos'), fem=False, eye='#8a6a2a', angry=1.2, smile=-1.3); hk.update(head)
        simple_head(x, t, **hk)
    elif who == 'deimos':
        hk = dict(skin=SK, hair='#1e1612', style='kid_m', kid=True, fem=False, eye='#5a4030', sad=.25, mark=1.); hk.update(head)
        simple_head(x, t, **hk)
    else:
        hk = dict(skin=SK, hair='#5a3a20', style='kid_m', kid=True, fem=False, eye='#5a4a3a', sad=.5); hk.update(head)
        simple_head(x, t, **hk)
    c.restore()


# ---------------------------------------------------------------------------------- giants and creatures
def cronos(x, t, o=0., eyes=1., chains=True):
    """titan head + shoulders, frame: face centre (0,0), ~1000 wide; stone skin"""
    c, L = x.c, x.L; st, st2 = '#7a7064', '#5a5248'
    shape(x, [(-520, 600), (-500, 300), (-360, 180), (-200, 150), (200, 150), (360, 180), (500, 300), (520, 600)], st, sh=40, rim=14, lw=7,
          inner=lambda cc, p: [ink(x, [(-420 + k * 120, 260 + 30 * (k % 2)), (-400 + k * 120, 360), (-430 + k * 120, 480)], 7, a=.5) for k in range(8)])
    if chains:
        chain_links(x, [(-480, 330), (-200, 420), (100, 440), (420, 340)], 22)
    def fin(cc, p):
        tone(x, [(-220, -60), (-80, -90), (-30, -20), (-120, 10), (-220, -10)], L.shade(st), .8)
        tone(x, [(220, -60), (80, -90), (30, -20), (120, 10), (220, -10)], L.shade(st), .8)
        for k in range(9): ink(x, [(-200 + k * 50, -260 + 20 * (k % 3)), (-190 + k * 48, -200), (-210 + k * 52, -150)], 5, a=.45)
    shape(x, [(-240, 0), (-230, -200), (-140, -320), (0, -350), (140, -320), (230, -200), (240, 0), (210, 150), (0, 200), (-210, 150)], st, sh=30, rim=12, lw=7, inner=fin)
    bf = sway(0, 120, 6, t, .8, .004, 1.2, 300, seed=2, wind=.3)
    shape(x, [(-230, 40), (-240, 200), (-180, 400), (-80, 520), (0, 560, 1), (80, 520), (180, 400), (240, 200), (230, 40), (150, 110), (60, 130), (-60, 130), (-150, 110)], st2, f=bf, sh=20, rim=10, lw=6,
          inner=lambda cc, p: [ink(x, [(-170 + k * 40, 160), (-180 + k * 44, 320), (-120 + k * 30, 480)], 6, f=bf, a=.6) for k in range(9)])
    if x.mode == 'outer': return
    for s in (-1, 1):
        ex = s * 100
        c.drawOval(skia.Rect(ex - 46, -70, ex + 46, -26), P('#1a1410'))
        glow(c, ex, -48, 90, '#ffb040', .7 * eyes); c.drawOval(skia.Rect(ex - 30, -60, ex + 30, -36), P('#ffd070', eyes))
        ink(x, [(ex - s * 80, -120), (ex, -110 + 0), (ex + s * 90, -96)], 22, c=L.base(st2))
    ink(x, [(-20, -40), (10, 40), (-24, 70)], 9)
    shape(x, [(-90, 110, 1), (0, 96 - 10 * o), (90, 110, 1), (60, 120 + 70 * o), (0, 126 + 90 * o), (-60, 120 + 70 * o)], '#1a0c0c', sh=0, lw=6)


def titan_body(x, t, skin='#6a7a9a', arms=4, chains=True, legs=True, kick=0.):
    """Atlas: four-armed titan, arms raised, frame: chest (0,0), ~900 tall above; legs to about +800 (kick: legs flail, for falling)"""
    c, L = x.c, x.L
    if legs:   # thighs, knees, shins and bare feet; shackles trail from the ankles when chained
        for s in (-1, 1):
            sw = kick * 60 * math.sin(t * 3.1 + s * 1.7)
            hip, knee = (s * 110, 270), (s * 180 + sw, 520 - .5 * abs(sw)); foot = (s * 150 + sw * 1.8, 760 - abs(sw))
            shape(x, limb_pts([hip, knee, foot], [150, 118, 84]), skin, raw=True, sh=18, rim=10, lw=6,
                  inner=lambda cc, p, knee=knee, s=s: (ink(x, [(knee[0] - 40, knee[1] - 10), (knee[0], knee[1] + 8), (knee[0] + 40, knee[1] - 10)], 4.4, a=.6),
                                                       ink(x, [(s * 60, 330), (s * 100, 420), (knee[0] - s * 10, knee[1] - 40)], 4, a=.45)))
            shape(x, [(foot[0] - s * 46, foot[1] - 30), (foot[0] + s * 96, foot[1] - 10), (foot[0] + s * 110, foot[1] + 24, 1), (foot[0] - s * 54, foot[1] + 30, 1)], skin, sh=10, rim=6, lw=5, n=3)
            if chains: chain_links(x, [(foot[0], foot[1] - 40), (foot[0] + s * 60, foot[1] + 120), (foot[0] + s * 40, foot[1] + 260)], 18)
    for i, (ax, ay) in enumerate(((-330, -520), (330, -520), (-420, -260), (420, -260))[:arms]):
        s = -1 if ax < 0 else 1; S = (s * 180, -160 if i < 2 else -60)
        e = _g(S, (ax, ay), .5); e = (e[0] + s * 60, e[1] + 40)
        shape(x, limb_pts([S, e, (ax, ay)], [150, 120, 100]), skin, raw=True, sh=18, rim=10, lw=6)
        fist(x, ax, ay, -math.pi / 2, 1.8, skin)
        if chains: chain_links(x, [(ax, ay + 60), (ax + s * 80, ay + 160), (ax + s * 120, ay + 300)], 18)
    shape(x, [(-260, -200), (0, -260), (260, -200), (240, 100), (160, 300), (-160, 300), (-240, 100)], skin, sh=30, rim=12, lw=6,
          inner=lambda cc, p: (ink(x, [(-140, -120), (0, -60), (140, -120)], 6), ink(x, [(0, -60), (0, 200)], 5, a=.6),
                               [ink(x, [(-60, 40 + k * 60), (0, 50 + k * 60), (60, 40 + k * 60)], 5, a=.5) for k in range(3)]))
    if legs:   # hide-and-cloth loincloth over the hips
        lf = sway(0, 300, 14, t, 1.3, .01, 1.3, 160, seed=7, wind=.4 + kick)
        shape(x, [(-250, 230), (250, 230), (236, 330), (130, 430, 1), (60, 360), (0, 440, 1), (-60, 360), (-130, 430, 1), (-236, 330)], '#5a3a2a', f=lf, sh=14, rim=8, lw=5.4,
              inner=lambda cc, p: [ink(x, [(-180 + k * 72, 250), (-170 + k * 70, 360)], 4, f=lf, a=.5) for k in range(6)])
        shape(x, [(-256, 220), (256, 220), (252, 262), (-252, 262)], '#3a2a1e', sh=6, rim=4, lw=5, n=2)
    c.save(); c.translate(0, -360); c.scale(.9, .9)
    simple_head(x, t, skin=skin, hair='#2a2a3a', style='wild', beard='#3a3a4a', fem=False, eye='#ffd070', eyes_glow=.6, glow_c='#ffd070', angry=1., o=.4)
    c.restore()


def hydra_head(x, t, o=0., hurt=0.):
    """serpent head, facing right, jaw hinge at (0,0), ~420 long"""
    c, L = x.c, x.L; sk, bel = '#4a7a5a', '#c8b87a'
    shape(x, [(-60, -80), (120, -110), (300, -70), (420, -10, 1), (300, 10 - 10 * o), (120, 20), (-40, 40)], sk, sh=14, rim=8, lw=5.4,
          inner=lambda cc, p: (tone(x, [(-40, 20), (120, 10), (300, 0), (380, -4), (120, 30)], L.lit(sk), .3), [ink(x, [(60 + k * 60, -96), (80 + k * 60, -70)], 4, a=.6) for k in range(5)]))
    shape(x, [(-40, 40), (120, 30 + 50 * o), (300, 30 + 160 * o), (360, 50 + 190 * o, 1), (280, 70 + 170 * o), (120, 90 + 60 * o), (-40, 80)], bel, sh=10, rim=6, lw=5)
    if x.mode == 'outer': return
    for k in range(6): shape(x, [(140 + k * 40, 16 + 40 * o * k / 5), (150 + k * 40, 50 + 60 * o * k / 5, 1), (160 + k * 40, 18 + 40 * o * k / 5)], '#f2ead8', sh=0, lw=2.4, n=3)
    c.drawOval(skia.Rect(220, -70, 270, -40), P('#ffd040')); c.drawOval(skia.Rect(240, -66, 252, -44), P('#120809'))
    ink(x, [(200, -84), (240, -96), (290, -80)], 9)


def serpent_neck(x, pts, w=110, sk='#4a7a5a'):
    shape(x, limb_pts(pts, [w * 1.3] + [w] * (len(pts) - 2) + [w * .8]), sk, raw=True, sh=16, rim=8, lw=5.4,
          inner=lambda cc, p: [ink(x, [(a - 20, b + 20), (a, b + 30), (a + 20, b + 20)], 4, a=.4) for a, b in pts[1:-1]])


def cyclops(x, t, o=0., hl=(-260, -200), hr=(260, -260)):
    """one-eyed brute, feet at (0,0), ~900 tall"""
    c, L = x.c, x.L; sk = '#8a9a6a'
    for s in (-1, 1): shape(x, [(s * 40, -300), (s * 170, -300), (s * 160, 0), (s * 40, 0)], sk, sh=16, rim=8, lw=5.4)
    shape(x, [(-200, -360), (200, -360), (210, -260), (-210, -260)], '#5a4030', sh=10, lw=5)
    for s, Hd in ((-1, hl), (1, hr)):
        S = (s * 200, -660); e = _g(S, Hd, .5); e = (e[0] + s * 60, e[1] + 30)
        shape(x, limb_pts([S, e, Hd], [110, 96, 80]), sk, raw=True, sh=14, rim=8, lw=5)
        fist(x, Hd[0], Hd[1], 0, 1.3, sk)
    shape(x, [(-230, -700), (0, -760), (230, -700), (250, -500), (210, -340), (-210, -340), (-250, -500)], sk, sh=26, rim=10, lw=6,
          inner=lambda cc, p: (ink(x, [(-120, -560), (0, -520), (120, -560)], 6, a=.6), tone(x, [(-230, -700), (-100, -720), (-150, -360), (-210, -340)], L.shade(sk), .5)))
    shape(x, [(-130, -760), (-130, -880), (-70, -960), (70, -960), (130, -880), (130, -760), (60, -720), (-60, -720)], sk, sh=16, rim=8, lw=5.4)
    if x.mode == 'outer': return
    c.drawCircle(0, -870, 50, P('#f2ead8')); c.drawCircle(0, -870, 26, P('#c84020')); c.drawCircle(0, -870, 12, P('#120809')); c.drawCircle(-9, -878, 7, P('#ffffff'))
    ink(x, [(-70, -930), (0, -910), (70, -930)], 12)
    shape(x, [(-70, -790, 1), (0, -800), (70, -790, 1), (50, -780 + 50 * o), (-50, -780 + 50 * o)], '#3a0c14', sh=0, lw=4.4,
          inner=lambda cc, p: [shape(x, [(k * 28 - 50, -790), (k * 28 - 40, -768, 1), (k * 28 - 30, -790)], '#f2ead8', sh=0, lw=2, n=3) for k in range(4)])


def harpy(x, t, flap=0.):
    c, L = x.c, x.L; a = math.sin(t * 14 + flap) * 40
    for s in (-1, 1):
        shape(x, [(s * 20, -10), (s * 120, -80 - a), (s * 220, -40 - a * 1.4, 1), (s * 150, -10 - a * .6), (s * 180, 20 - a * .5, 1), (s * 60, 20)], '#4a3a3a', sh=8, rim=5, lw=4, n=4)
    shape(x, [(-30, -40), (30, -40), (40, 40), (0, 70, 1), (-40, 40)], '#6a4a4a', sh=8, rim=4, lw=4)
    shape(x, [(-24, -80), (24, -80), (26, -40), (-26, -40)], '#b89a8a', sh=6, lw=4)
    if x.mode == 'full':
        for s in (-1, 1): c.drawCircle(s * 10, -62, 4, P('#ff3a2a'))


def owl(x, t):
    c, L = x.c, x.L
    shape(x, [(-60, 40), (-70, -40), (-50, -90, 1), (-20, -70), (20, -70), (50, -90, 1), (70, -40), (60, 40), (0, 70)], '#8a7a64', sh=10, rim=5, lw=4.4,
          inner=lambda cc, p: [ink(x, [(-30 + k * 20, 10), (-20 + k * 20, 24), (-10 + k * 20, 10)], 3, a=.6) for k in range(3)])
    if x.mode == 'full':
        for s in (-1, 1): c.drawCircle(s * 24, -36, 18, P('#f2e0a0')); c.drawCircle(s * 24, -36, 9, P('#120809'))
        shape(x, [(-6, -20), (6, -20), (0, -4, 1)], '#d8a040', sh=0, lw=2.4, n=3)


# ---------------------------------------------------------------------------------- props
def flute(x, px, py, ang=0., s=1.):
    c = x.c; c.save(); c.translate(px, py); c.rotate(math.degrees(ang)); c.scale(s, s)
    shape(x, [(-120, -12), (120, -12), (126, 0), (120, 12), (-120, 12), (-126, 0)], '#b07a46', sh=5, rim=4, lw=4,
          inner=lambda cc, p: (tone(x, [(-120, 2), (120, 2), (120, 12), (-120, 12)], x.L.shade('#b07a46'), .6), [cc.drawCircle(-60 + k * 34, -2, 5, P(x.L.ink)) for k in range(5)],
                               ink(x, [(-100, -12), (-100, 12)], 3, a=.6), ink(x, [(100, -12), (100, 12)], 3, a=.6)))
    c.restore()


def pandora_box(x, px, py, s=1., glow_=0., op=0.):
    c, L = x.c, x.L; c.save(); c.translate(px, py); c.scale(s, s)
    shape(x, [(-120, -60), (120, -60), (120, 80), (-120, 80)], '#6a4a2a', sh=12, rim=6, lw=5, n=3,
          inner=lambda cc, p: (ink(x, [(-120, 0), (120, 0)], 6, c=L.base('#c9a24a')), [ink(x, [(k, -60), (k, 80)], 6, c=L.base('#c9a24a')) for k in (-80, 80)]))
    c.save(); c.translate(-120, -60); c.rotate(-50 * op); c.translate(120, 60)
    shape(x, [(-130, -100), (130, -100), (130, -60), (-130, -60)], '#7a5a32', sh=8, rim=6, lw=5, n=3)
    c.restore()
    if x.mode == 'full':
        c.drawCircle(0, -60, 22, P(L.base('#e8c060'))); c.drawCircle(0, -60, 22, stroke(L.ink, 4))
        if glow_ > .02: glow(c, 0, -60, 200 * (1 + op), '#fff0b0', .7 * glow_); c.drawCircle(0, -60, 10, P('#ffffff', glow_))
    c.restore()


def scroll(x, w, h, txt_lines=(), title=None, font='Georgia'):
    """unrolled parchment, top-left (0,0)"""
    c, L = x.c, x.L
    shape(x, [(0, 0), (w, 0), (w, h), (0, h)], '#e8d6a8', sh=10, rim=4, lw=5, n=3, inner=lambda cc, p: tone(x, [(0, 0), (30, 0), (30, h), (0, h)], L.shade('#e8d6a8'), .5))
    for y in (0, h):
        shape(x, [(-20, y - 22), (w + 20, y - 22), (w + 20, y + 22), (-20, y + 22)], '#c8a870', sh=6, rim=4, lw=5, n=3)
    if x.mode != 'full': return
    if title:
        f = skia.Font(skia.Typeface(font, skia.FontStyle.Bold()), 64); tw = f.measureText(title); c.drawString(title, w / 2 - tw / 2, 100, f, P('#3a1a10'))
    f2 = skia.Font(skia.Typeface(font), 30)
    for i, s in enumerate(txt_lines):
        tw = f2.measureText(s); c.drawString(s, w / 2 - tw / 2, 160 + i * 44, f2, P('#3a1a10'))
