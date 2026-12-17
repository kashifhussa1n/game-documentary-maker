"""Second cast file: hands, side-view hero, barbarian king, god of war, oracle, crowds."""
from cast import *
from cast import _hh
import cast
import random


def C_D(h): return mixc(h, '#000000', .42)


# ------------------------------------------------------------------ hands
def hand_(x, px, py, ang=0., s=1., curl=(0, 0, 0, 0), thumb=.2, skin=None, flip=1, back=False, spread=1.):
    """open/closing hand, fingers pointing along +x. curl 0 = straight, 1 = folded. flip mirrors the thumb side"""
    c, L = x.c, x.L; skin = skin or SKN.c
    c.save(); c.translate(px, py); c.rotate(math.degrees(ang)); c.scale(s, s * flip)
    lens = (92, 104, 98, 78)
    def finger(i):
        cu = clamp(curl[i]); y0 = -44 + i * 29; a = (-.20 + i * .135) * spread * (1 - cu); l = lens[i]
        x0 = 44; w = 31 if i < 3 else 27
        if cu < .5:
            k = cu / .5; bend = a + k * .5
            m1 = (x0 + math.cos(a) * l * .5 * (1 - .25 * k), y0 + math.sin(a) * l * .5)
            m2 = (m1[0] + math.cos(bend) * l * .55 * (1 - .62 * k), m1[1] + math.sin(bend) * l * .5 * (1 - .4 * k))
        else:
            k = (cu - .5) / .5
            m1 = (x0 + l * .37 - 10 * k, y0 + 2); m2 = (x0 + l * .30 - 44 * k, y0 + 7)
        shape(x, limb_pts([(x0 - 26, y0), m1, m2], [w + 3, w + 1, w - 5], 7), skin, raw=True, sh=6, rim=3, lw=4.2)
        if x.mode == 'full' and cu < .5:
            if not back:
                for u in (.34, .68):
                    ux, uy = lerp(x0, m2[0], u), lerp(y0, m2[1], u); ink(x, [(ux - 2, uy - 10), (ux + 2, uy), (ux - 2, uy + 10)], 3.2, a=.6)
            else:
                shape(x, [(m2[0] + 1, m2[1] - 8), (m2[0] + 12, m2[1] - 6), (m2[0] + 13, m2[1] + 6), (m2[0] + 1, m2[1] + 8)], mixc(skin, '#fff0e0', .5), sh=0, lw=2.4)
    def pin(cc, p):
        if not back:
            for q in (((-20, -34), (6, -14), (44, -20)), ((-26, -16), (8, 8), (46, 12)), ((-34, -30), (-18, 6), (-22, 38))): ink(x, q, 4.2, a=.65)
        else:
            for i in range(4): ink(x, [(50, -42 + i * 28), (34, -40 + i * 27), (16, -34 + i * 24)], 4, a=.5)
    def palm():
        shape(x, [(-58, -34), (-30, -50), (30, -62), (58, -54), (64, 0), (56, 50), (26, 58), (-30, 46), (-58, 30)], skin, sh=12, rim=5, lw=4.6, inner=pin)
    order = sorted(range(4), key=lambda i: curl[i])
    straight = [i for i in order if curl[i] < .5]; folded = [i for i in order if curl[i] >= .5]
    if back:
        for i in folded[::-1] + straight: finger(i)
        palm()
    else:
        for i in straight: finger(i)
        palm()
        for i in folded: finger(i)
    th = clamp(thumb)
    shape(x, limb_pts([(-34, -40), (lerp(-6, 8, th), lerp(-84, -52, th)), (lerp(34, 52, th), lerp(-104, -24, th))], [44, 36, 27], 7), skin, raw=True, sh=6, rim=3, lw=4.4)
    c.restore()


def forearm(x, e, h, w0=120, w1=86, skin=None, burn=0., chains=0., t=0.):
    """big forearm for close-ups, from elbow e to wrist h"""
    c, L = x.c, x.L; skin = skin or SKN.c
    dx, dy = h[0] - e[0], h[1] - e[1]; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l; nx, ny = -uy, ux
    g = lambda u, v=0.: (e[0] + dx * u + nx * v, e[1] + dy * u + ny * v)
    def mus(cc, p):
        ink(x, [g(.1, w0 * .18), g(.4, w0 * .3), g(.75, w0 * .12)], 6, a=.7)
        ink(x, [g(.2, -w0 * .2), g(.5, -w0 * .28), g(.8, -w0 * .1)], 5, a=.6)
        ink(x, [g(.35, 0), g(.55, w0 * .06), g(.8, -w0 * .02)], 4, a=.5)
    shape(x, limb_pts([g(0), g(.42, w0 * .06), g(1)], [w0, w0 * 1.06, w1]), skin, raw=True, sh=20, rim=10, lw=5.4, inner=mus)
    if chains > 0:
        for k in range(int(9 * chains + .999)):
            u = .9 - k * .085; a = clamp(chains * 9 - k); W_ = lerp(w1, w0, 1 - u) * .52 + 3
            if x.mode == 'full' and burn > 0:
                mid = g(u); glow(c, mid[0], mid[1], W_ * 1.25, '#ff5a1a', .5 * burn * a)
                ink(x, [g(u + .02, W_), g(u + .035, 0), g(u + .05, -W_)], 26, c='#ff7a2a', a=.75 * burn * a, t0=.6, t1=.6)
            j = 5 * math.sin(t * 50 + k) * burn
            p0, p1, p2 = g(u, W_), (g(u + .015)[0] + j, g(u + .015)[1]), g(u + .04, -W_)
            chain_links(x, [p0, (lerp(p0[0], p1[0], .5), lerp(p0[1], p1[1], .5)), p1, (lerp(p1[0], p2[0], .5), lerp(p1[1], p2[1], .5)), p2], 17)


# ------------------------------------------------------------------ hero, side view (faces right, feet at y = 0, ~560 tall)
def head_side(x, t, o=0., angry=.7, lid=.9, hot=0., wind=.4):
    c, L = x.c, x.L
    def skin_in(cc, p):
        tone(x, [(36 + 5 * math.sin(i * 2.7), -190 + i * 24) for i in range(12)] + [(84 + 6 * math.sin(i * 2.1), -190 + i * 24) for i in range(12)][::-1], L.base(PAINT))
        tone(x, [(60, -34), (130, -30), (124, 14), (84, 26), (50, 6)], L.shade(SKN.c), .6)
        tone(x, [(-130, 20), (-60, 40), (-40, 120), (-130, 110)], L.shade(SKN.c), .55)
        for i in range(9): cc.drawCircle(-90 + 24 * i, -120 + 37 * math.sin(i * 4), 2.4, P(L.shade(SKN.d), .5))
        ink(x, [(-60, 128), (-92, 80), (-104, 40)], 5, a=.5)
    gt = cast.BEARD == 'goatee'
    sp = [(-120, 30), (-134, -56), (-98, -140), (-12, -174), (74, -156), (122, -98), (130, -46), (146, -26), (132, -6), (162, 30), (160, 42), (134, 48), (128, 96), (70, 146), (-40, 140), (-100, 96)]
    if gt: sp = sp[:12] + [(136, 104), (122, 152), (96, 172, 1), (40, 160), (-14, 130, 1), (-96, 92)]
    shape(x, sp, SKN.c, sh=18, rim=9, lw=5, inner=skin_in)
    shape(x, [(-34, -22), (-8, -34), (16, -14), (8, 24), (-16, 34), (-36, 10)], SKN.c, sh=7, rim=3, lw=4.4); ink(x, [(-20, -10), (0, -16), (2, 10), (-14, 18)], 4.4)
    bf = sway(0, 60, 10, t, 1.3, .012, 1.4, 170, seed=2, wind=-wind)
    bz = lambda a, b: bf(a, b + o * 22 * clamp((b - 70) / 50))
    bd = [(-8, 30, 1), (14, 64), (60, 70), (104, 58), (140, 62), (152, 76, 1), (138, 96), (150, 120, 1), (128, 140), (134, 186, 1), (104, 180), (96, 236, 1), (68, 200), (46, 246, 1), (28, 196), (-2, 220, 1), (-10, 172), (-40, 180, 1), (-32, 130), (-40, 80, 1), (-18, 60)]
    if gt:
        tone_ = lambda cc, p: [ink(x, [(96 + k * 9, 116), (94 + k * 8, 160), (92 + k * 6, 214)], 5, f=bz, c=L.base(HAIR_L) if k % 2 else L.ink, a=.75) for k in range(5)]
        shape(x, [(90, 112), (122, 106), (142, 116), (144, 150), (128, 196), (104, 246, 1), (94, 206), (80, 160)], HAIR, f=bz, sh=10, rim=6, lw=4.4, inner=tone_)
    else:
        shape(x, bd, HAIR, f=bz, sh=15, rim=7, lw=4.6, inner=lambda cc, p: [ink(x, [(0 + k * 16, 80 + 6 * (k % 3)), (6 + k * 13, 130), (10 + k * 10, 190)], 7, f=bz, c=L.base(HAIR_L) if k % 2 else L.ink, a=.75) for k in range(8)])
    if x.mode == 'full' and o > .06:
        shape(x, [(84, 92, 1), (112, 80), (146, 84, 1), (142, 94 + 30 * o), (112, 104 + 34 * o)], '#3a0c14', sh=0, lw=4.4, outer=False, inner=lambda cc, p: tone(x, [(80, 74), (150, 74), (146, 92 + 4 * o), (84, 96 + 4 * o)], L.base('#f3e9d4')))
    if not gt: shape(x, [(60, 56), (106, 46), (150, 56), (156, 70), (146, 88, 1), (122, 80), (90, 92), (70, 116, 1), (52, 92)], HAIR, sh=7, rim=4, lw=4.2)
    elif x.mode == 'full' and o <= .06: ink(x, [(104, 92), (124, 88), (146, 90)], 5)
    if x.mode == 'outer': return
    ey = -4 + (4 if gt else 0); lh = (21 if gt else 26) * lid
    def eye(cc, p):
        r_ = .8 if gt else 1.
        cc.drawCircle(106, ey + 1, 17 * r_, P(L.ink)); cc.drawCircle(106, ey + 1, 13.5 * r_, P(mixc('#b8661a', '#ff8a1f', hot)))
        cc.drawCircle(107, ey + 1, 6 * r_, P('#140a0c')); cc.drawCircle(103, ey - 3, 3 * r_, P('#ffffff'))
    shape(x, [(70, ey + 6, 1), (96, ey - lh * .7), (124, ey - 3 - lh * .2, 1), (120, ey + lh * .5), (94, ey + lh * .55)], '#f6ecd9', sh=0, lw=3.4, inner=eye)
    ink(x, [(64, ey + 8), (96, ey - lh * .74), (128, ey - 4 - lh * .2)], 8, t0=.3)
    if hot > .05: glow(c, 106, ey, 70, '#ff7a1a', .6 * hot)
    shape(x, [(142, -20 + 12 * angry, 1), (120, -38 + 10 * angry), (70, -52 - 4 * angry), (40, -42 - 12 * angry, 1), (56, -66 - 8 * angry), (84, -76 - 4 * angry, 1), (120, -62 + 4 * angry), (146, -44 + 12 * angry, 1)] if not gt else [(142, -12 + 12 * angry, 1), (120, -30 + 12 * angry), (70, -44), (40, -36 - 12 * angry, 1), (56, -60), (84, -68, 1), (120, -54 + 8 * angry), (146, -36 + 14 * angry, 1)], HAIR, sh=5, rim=3, lw=3.8)
    ink(x, [(134, -8), (160, 26), (150, 42), (134, 44)], 5)


def warrior_side(x, t, hip=(0, -262), lean=0., nod=0., fa=(60, 0), fb=(-60, 0), ha=(70, -250), hb=(-60, -250), ba=None, bb=None, head=dict(), wind=.6, hot=0., bs=.62, armor=True, toe=(0., 0.)):
    """fa/ha = near foot/hand, fb/hb = far ones (same coords as hip). blade angles or None"""
    c, L = x.c, x.L
    hx, hy = hip; la = math.radians(lean)
    up = lambda d, s=0: (hx + math.sin(la) * d + math.cos(la) * s, hy - math.cos(la) * d + math.sin(la) * s)
    sh = up(176)
    def leg(ft, te, far):
        st = (hx + (-10 if far else 8), hy + 6); an = (ft[0] - 8, ft[1] - 34)
        kn = max((ik(st, an, 128, 126, 1), ik(st, an, 128, 126, -1)), key=lambda q: q[0])
        shape(x, limb_pts([st, ((st[0] + kn[0]) / 2 + 4, (st[1] + kn[1]) / 2), kn], [112, 98, 78]), SKN.c, raw=True, sh=15, rim=7, lw=4.6)
        shape(x, limb_pts([kn, ((kn[0] + an[0]) / 2 - 8, (kn[1] + an[1]) / 2), an], [78, 80, 58]), SKN.c, raw=True, sh=13, rim=6, lw=4.6)
        g = lambda u: (lerp(kn[0], an[0], u), lerp(kn[1], an[1], u))
        shape(x, limb_pts([g(.2), g(.6), g(1.)], [88, 86, 70]), GOLD_D if far else GOLD, raw=True, sh=11, rim=6, lw=4.6, inner=lambda cc, p: ink(x, [g(.15), g(.6), g(1.)], 4.4, a=.8))
        c.save(); c.translate(*ft); c.rotate(te)
        shape(x, [(-44, 2), (-46, -36), (-8, -46), (30, -32), (72, -14), (78, 2, 1), (20, 5)], LEATHER, sh=9, rim=4, lw=4.6, inner=lambda cc, p: (ink(x, [(-40, -8), (10, -8), (74, -6)], 4, t0=.5), ink(x, [(-30, -36), (0, -22), (30, -30)], 5)))
        c.restore()
    def arm(hd, ang, far):
        s0 = up(160, 2 if far else -6)
        e = max((ik(s0, hd, 108, 112, 1), ik(s0, hd, 108, 112, -1)), key=lambda q: q[1] - q[0] * .6)
        if ang is not None: blade(x, hd[0], hd[1], ang, bs, hot)
        shape(x, limb_pts([s0, ((s0[0] + e[0]) / 2, (s0[1] + e[1]) / 2 - 3), e], [100, 88, 66]), SKN.c, raw=True, sh=14, rim=7, lw=4.6)
        shape(x, limb_pts([e, ((e[0] + hd[0]) / 2, (e[1] + hd[1]) / 2), hd], [68, 72, 50]), SKN.c, raw=True, sh=12, rim=6, lw=4.6)
        g = lambda u: (lerp(e[0], hd[0], u), lerp(e[1], hd[1], u))
        shape(x, limb_pts([g(.28), g(.58), g(.86)], [80, 76, 60]), LEATHER, raw=True, sh=10, rim=5, lw=4.4)
        dx, dy = hd[0] - e[0], hd[1] - e[1]; l = math.hypot(dx, dy) or 1; nx, ny = -dy / l, dx / l
        if armor != 'young':
            for u in (.4, .62):
                a = g(u); chain_links(x, [(a[0] + nx * 40, a[1] + ny * 40), a, (a[0] - nx * 40, a[1] - ny * 40)], 8)
        fist(x, hd[0], hd[1], math.atan2(dy, dx), .82)
    if hb: arm(hb, bb, True)
    leg(fb, toe[1], True)
    cf = sway(sh[0] - 20, sh[1], 30, t, 1.15, .006, 1.2, 230, seed=1, wind=-wind)
    a, b = up(188, -10), up(176, 40)
    def cin(cc, p):
        for q in (((a[0] - 30, a[1] + 40), (a[0] - 100, a[1] + 180), (a[0] - 200, a[1] + 300)), ((a[0] - 10, a[1] + 50), (a[0] - 60, a[1] + 190), (a[0] - 130, a[1] + 320)), ((a[0] + 2, a[1] + 60), (a[0] - 24, a[1] + 200), (a[0] - 70, a[1] + 320))):
            ink(x, q, 9, f=cf); tone(x, [(m[0] - 20, m[1]) for m in q] + [(m[0] - 9, m[1]) for m in q[::-1]], L.lit(CLOAK), .28, f=cf)
    shape(x, [(b[0], b[1] - 6), a, (a[0] - 50, a[1] + 26), (a[0] - 110, a[1] + 120), (a[0] - 170, a[1] + 220), (a[0] - 250, a[1] + 300, 1), (a[0] - 196, a[1] + 306), (a[0] - 190, a[1] + 366, 1), (a[0] - 130, a[1] + 332), (a[0] - 96, a[1] + 372, 1), (a[0] - 50, a[1] + 310), (a[0] - 10, a[1] + 200), (a[0] + 16, a[1] + 80)], CLOAK, f=cf, sh=18, rim=9, lw=4.8, inner=cin)
    def ti(cc, p):
        tone(x, [up(200, 14), up(200, 46), up(100, 40), up(-10, 34), up(-10, 2), up(100, 10)], L.base(PAINT))
        ink(x, [up(140, 70), up(112, 58), up(108, 20)], 6); ink(x, [up(84, 64), up(82, 40)], 5); ink(x, [up(54, 58), up(52, 36)], 5)
        tone(x, [up(190, -80), up(190, -30), up(60, -36), up(0, -70)], L.shade(SKN.c), .6)
    shape(x, [up(-6, -60), up(50, -62), up(110, -72), up(160, -66), up(188, -20), up(186, 34), up(150, 78), up(100, 70), up(40, 54), up(-6, 60)], SKN.c, sh=18, rim=9, lw=5, inner=ti)
    shape(x, [up(176, -50), up(184, -18), up(60, 62), up(34, 58)], LEATHER, sh=8, rim=4, lw=4.4)
    leg(fa, toe[0], False)
    sf = sway(hx, hy - 10, 12, t, 1.4, .01, 1.2, 120, seed=4, wind=-wind * .6)
    for k, cc_ in enumerate((LEATHER, '#7d2418', LEATHER_D, '#7d2418')):
        q = -70 + k * 34
        shape(x, [(hx + q, hy - 18), (hx + q + 38, hy - 18), (hx + q + 42, hy + 70), (hx + q + 20, hy + 102, 1), (hx + q - 4, hy + 70)], cc_, f=sf, sh=9, rim=4, lw=4.4)
    shape(x, [up(0, -66), up(24, -66), up(26, 64), up(2, 66)], GOLD_D, sh=8, rim=5, lw=4.6)
    c.save(); hp = up(196, 10); c.translate(hp[0] + 10, hp[1] - 74); c.rotate(nod); c.scale(.6, .6); head_side(x, t, wind=wind, **head); c.restore()
    if ha: arm(ha, ba, False)
    if armor:
        s0 = up(164, -6)
        for k, w in enumerate((46, 53, 58)):
            yy = 40 - k * 21
            shape(x, [(s0[0] - w, s0[1] + yy + 4), (s0[0] - w * .8, s0[1] + yy - 34), (s0[0], s0[1] + yy - 50), (s0[0] + w * .8, s0[1] + yy - 34), (s0[0] + w, s0[1] + yy + 4), (s0[0], s0[1] + yy + 16)], GOLD, sh=10, rim=6, lw=4.6)


def walk_pose(u, A=92, lift=42, hipy=-262, bob=10):
    """u = cycle phase 0..1; returns kwargs for warrior_side"""
    def foot(p):
        p %= 1
        if p < .58: return (lerp(A, -A, p / .58), 0.), lerp(-10, 26, clamp((p - .38) / .2)) if p > .38 else lerp(-16, 0, clamp(p / .1))
        q = (p - .58) / .42; return (lerp(-A, A, sm(q)), -lift * math.sin(math.pi * q) ** .9), lerp(30, -18, sm(q))
    a, ta = foot(u); b, tb = foot(u + .5); s = math.cos(math.tau * u)
    return dict(hip=(0, hipy - bob * math.cos(math.tau * 2 * u + .4)), fa=a, fb=b, toe=(ta, tb), lean=4 + 1.5 * math.sin(math.tau * 2 * u), ha=(-s * 84 + 10, hipy - 14 - 16 * abs(s)), hb=(s * 84 + 10, hipy - 14 - 16 * abs(s)), nod=2 * math.sin(math.tau * 2 * u + 1))


# ------------------------------------------------------------------ the barbarian king (waist-up, chest = 0,0)
def king(x, t, o=0., grin=1., look=(0., .2), axe=(0., 0.), axe_a=-1.2, tilt=0., hl=(-330, 190)):
    c, L = x.c, x.L; skin = '#b98562'; hairc, hl_ = '#8a3a17', '#c9662a'; furc = '#5a4436'
    F = breathe(40, t, .02, .3)
    cf = sway(0, -100, 20, t, .9, .006, 1.2, 300, seed=3, wind=.3)
    shape(x, [(-300, -120), (300, -120), (420, 120), (470, 520), (-470, 520), (-420, 120)], '#3a2a26', f=cf, sh=26, rim=10, lw=6)
    sr = F(250, -40); e = max((ik(sr, axe, 220, 220, 1), ik(sr, axe, 220, 220, -1)), key=lambda q: q[0])
    c.save(); c.translate(*axe); c.rotate(math.degrees(axe_a))
    shape(x, [(-220, -15, 1), (430, -18, 1), (430, 16, 1), (-220, 15, 1)], '#5d3824', sh=8, rim=4, lw=5, n=2, inner=lambda cc, p: [ink(x, [(-200 + k * 70, -16), (-190 + k * 70, 16)], 4) for k in range(9)])
    for s in (-1, 1):
        def axin(cc, p, s=s):
            tone(x, [(290, s * 150), (370, s * 190), (470, s * 160), (440, s * 130), (370, s * 154), (310, s * 130)], mixc(L.base(STEEL), '#ffffff', .6))
            ink(x, [(340, s * 40), (360, s * 90), (350, s * 130)], 5); ink(x, [(390, s * 40), (400, s * 80), (420, s * 120)], 5)
        shape(x, [(300, s * 14, 1), (330, s * 70), (290, s * 150, 1), (370, s * 190), (470, s * 160, 1), (430, s * 80), (420, s * 14, 1)], STEEL, sh=14, rim=9, lw=6, inner=axin)
    c.restore()
    shape(x, limb_pts([sr, ((sr[0] + e[0]) / 2 + 8, (sr[1] + e[1]) / 2), e], [180, 160, 124]), skin, raw=True, sh=22, rim=10, lw=5.4)
    shape(x, limb_pts([e, ((e[0] + axe[0]) / 2, (e[1] + axe[1]) / 2), axe], [128, 130, 92]), skin, raw=True, sh=20, rim=10, lw=5.4, inner=lambda cc, p: [ink(x, [(lerp(e[0], axe[0], .3 + k * .16) - 60, lerp(e[1], axe[1], .3 + k * .16)), (lerp(e[0], axe[0], .34 + k * .16) + 60, lerp(e[1], axe[1], .36 + k * .16))], 13, c=L.base('#2a4a5a'), t0=.5, t1=.5) for k in range(3)])
    fist(x, axe[0], axe[1], axe_a + 1.57, 1.5, skin)
    def bin_(cc, p):
        for s in (-1, 1): ink(x, [(s * 6, 70), (s * 90, 130), (s * 200, 100), (s * 240, 40)], 8, f=F)
        ink(x, [(0, 0), (4, 120), (0, 260)], 6, f=F)
        for k in (0, 1, 4, 5): ink(x, [(-170 + k * 66, 170), (-150 + k * 66, 230), (-170 + k * 66, 290)], 12, f=F, c=L.base('#2a4a5a'), a=.8)
        tone(x, [(-170, -140), (170, -140), (150, -40), (0, 20), (-150, -40)], L.shade(skin), .9, f=F)
        tone(x, [(-200, 300), (0, 250), (200, 300), (220, 460), (-220, 460)], L.shade(skin), .4, f=F)
    shape(x, [(-210, -120), (0, -150), (210, -120), (290, 0), (262, 160), (240, 330), (256, 520), (-256, 520), (-240, 330), (-262, 160), (-290, 0)], skin, f=F, sh=30, rim=12, lw=6, inner=bin_)
    shape(x, [(-262, 380), (262, 380), (266, 440), (-266, 440)], LEATHER_D, f=F, sh=12, rim=6, lw=5.4)
    def skull(cc, p):
        cc.drawCircle(-15, 404, 10, P(L.ink)); cc.drawCircle(15, 404, 10, P(L.ink))
        for k in range(3): ink(x, [(-14 + k * 14, 432), (-14 + k * 14, 450)], 5, t0=1, t1=1)
    shape(x, [(44 * math.cos(a), 410 + 44 * math.sin(a)) for a in [math.tau * k / 10 for k in range(10)]], '#d8cbb0', f=F, sh=10, rim=5, lw=5, inner=skull)
    sl = F(-250, -40); e2 = min((ik(sl, hl, 220, 210, 1), ik(sl, hl, 220, 210, -1)), key=lambda q: q[0])
    shape(x, limb_pts([sl, ((sl[0] + e2[0]) / 2 - 8, (sl[1] + e2[1]) / 2), e2], [184, 164, 126]), skin, raw=True, sh=22, rim=10, lw=5.4)
    shape(x, limb_pts([e2, ((e2[0] + hl[0]) / 2, (e2[1] + hl[1]) / 2), hl], [130, 132, 94]), skin, raw=True, sh=20, rim=10, lw=5.4)
    g = lambda u: (lerp(e2[0], hl[0], u), lerp(e2[1], hl[1], u))
    shape(x, limb_pts([g(.35), g(.6), g(.9)], [140, 132, 104]), furc, raw=True, sh=14, rim=7, lw=5)
    fist(x, hl[0], hl[1], 1.5, 1.5, skin)
    fr = []
    for k in range(21):
        a = -340 + k * 34; b = -60 + 46 * math.sin(math.pi * k / 20) + (26 if k % 2 else 0)
        fr += [(a, b + 60, 1), (a + 17, b + 10)]
    fr += [(350, -70), (230, -170), (-230, -170), (-350, -70)]
    ff = sway(0, -120, 8, t, 1.2, .01, 1.2, 250, seed=8, wind=.3)
    shape(x, fr, furc, f=ff, sh=18, rim=9, lw=5.4, inner=lambda cc, p: [ink(x, [(-320 + (k * 53) % 640, -140 + (k * 37) % 120), (-314 + (k * 53) % 640, -110 + (k * 37) % 120), (-322 + (k * 53) % 640, -80 + (k * 37) % 120)], 8, f=ff, c=L.base('#8a6a50') if k % 2 else L.ink, a=.7) for k in range(26)])
    # head
    c.save(); hp = F(0, -150); c.translate(hp[0], hp[1] - 130); c.rotate(tilt)
    for s in (-1, 1):
        shape(x, [(s * 120, -110), (s * 196, -120), (s * 262, -190), (s * 270, -290, 1), (s * 232, -220), (s * 176, -176), (s * 116, -160)], '#d8cbb0', sh=14, rim=8, lw=5.4, inner=lambda cc, p, s=s: [ink(x, [(s * (150 + k * 24), -100 - k * 22), (s * (140 + k * 24), -190 - k * 18)], 5, a=.7) for k in range(4)])
    def fin(cc, p):
        tone(x, [(-160, -60), (160, -60), (150, -14), (0, 4), (-150, -14)], L.shade(skin), .8)
        for s in (-1, 1): tone(x, [(s * 90, 50), (s * 60, 40), (s * 40, 60), (s * 70, 76)], L.base('#c0583a'), .5)
        ink(x, [(70, -40), (84, 20), (76, 80)], 7, c=L.shade('#7a3a2a'))
    shape(x, [(-150, 0), (-142, -90), (-90, -150), (0, -166), (90, -150), (142, -90), (150, 0), (158, 90), (110, 160), (0, 182), (-110, 160), (-158, 90)], skin, sh=22, rim=10, lw=5.6, inner=fin)
    bf = sway(0, 90, 10, t, 1.1, .01, 1.3, 190, seed=5, wind=.3)
    bz = lambda a, b: bf(a, b + 26 * o * clamp((b - 110) / 60))
    shape(x, [(-156, 20, 1), (-168, 110), (-190, 150, 1), (-158, 170), (-166, 230, 1), (-120, 220), (-100, 300, 1), (-60, 250), (-40, 250), (40, 250), (60, 250), (100, 300, 1), (120, 220), (166, 230, 1), (158, 170), (190, 150, 1), (168, 110), (156, 20, 1), (120, 84), (70, 76), (0, 70), (-70, 76), (-120, 84)], hairc, f=bz, sh=18, rim=9, lw=5.4, inner=lambda cc, p: [ink(x, [(-140 + k * 25, 100), (-130 + k * 23, 160), (-120 + k * 21, 230)], 9, f=bz, c=L.base(hl_) if k % 2 else L.ink, a=.75) for k in range(12)])
    for s in (-1, 1):
        for k in range(4):
            shape(x, [(s * 34 - 24, 226 + k * 40), (s * 34, 214 + k * 40), (s * 34 + 24, 226 + k * 40), (s * 34 + 18, 258 + k * 40), (s * 34, 268 + k * 40), (s * 34 - 18, 258 + k * 40)], hairc, f=bz, sh=8, rim=5, lw=4.6)
        shape(x, [(s * 34 - 20, 378), (s * 34 + 20, 378), (s * 34 + 18, 402), (s * 34 - 18, 402)], GOLD, f=bz, sh=6, rim=4, lw=4.4)
    if x.mode == 'full':
        w = 84
        def min_(cc, p):
            for k in (0, 1, 2, 4, 5):
                shape(x, [(-70 + k * 24, 100, 1), (-50 + k * 24, 100, 1), (-52 + k * 24, 124, 1), (-68 + k * 24, 124, 1)], '#e8dcb8', sh=3, lw=3, n=2)
            tone(x, [(-50, 160 + 20 * o), (0, 138 + 24 * o), (50, 160 + 20 * o)], L.base('#b3424a'))
        shape(x, [(-w, 112 - 12 * grin, 1), (-w * .5, 106), (0, 108), (w * .5, 106), (w, 112 - 12 * grin, 1), (w * .7, 132 + 30 * o), (0, 142 + 40 * o), (-w * .7, 132 + 30 * o)], '#3a0c14', sh=0, lw=5, inner=min_)
    shape(x, [(0, 66), (-40, 58), (-100, 74), (-140, 130, 1), (-100, 112), (-50, 106), (0, 100), (50, 106), (100, 112), (140, 130, 1), (100, 74), (40, 58)], hairc, sh=9, rim=5, lw=5, inner=lambda cc, p: [ink(x, [(s * (14 + k * 24), 72), (s * (40 + k * 24), 92), (s * (60 + k * 22), 108)], 6, c=L.base(hl_), a=.8) for s in (-1, 1) for k in range(3)])
    shape(x, [(-30, 20), (-44, 52), (-30, 72), (0, 78), (30, 72), (44, 52), (30, 20), (0, 0)], skin, sh=10, rim=5, lw=5, inner=lambda cc, p: (cc.drawCircle(-18, 66, 6, P(L.ink)), cc.drawCircle(18, 66, 6, P(L.ink))))
    if x.mode == 'full':
        for s in (-1, 1):
            def ein(cc, p, s=s):
                cc.drawCircle(s * 70 + look[0] * 14, 2 + look[1] * 10, 11, P(L.ink)); cc.drawCircle(s * 70 + look[0] * 14 - 3, look[1] * 10 - 2, 3, P('#ffffff'))
            shape(x, [(s * 40, 4, 1), (s * 66, -16), (s * 100, -8, 1), (s * 84, 16), (s * 58, 18)], '#f3ead2', sh=0, lw=4, inner=ein)
            ink(x, [(s * 36, 6), (s * 66, -18), (s * 106, -8)], 10, t0=.3)
    def helm(cc, p):
        ink(x, [(-150, -70), (0, -100), (150, -70)], 6); ink(x, [(0, -196), (0, -100)], 6)
        tone(x, [(-110, -130), (-60, -166), (-40, -120), (-100, -90)], mixc(L.base('#6f6a72'), '#ffffff', .5), .8)
        for k in range(8): cc.drawCircle(-130 + k * 37, -66 - 22 * math.sin(math.pi * k / 7), 7, P(L.base(GOLD)))
        ink(x, [(-70, -140), (-50, -110), (-66, -90)], 5)
    shape(x, [(-158, -34), (-150, -110), (-90, -176), (0, -196), (90, -176), (150, -110), (158, -34), (110, -54), (40, -50), (16, 10, 1), (0, 24, 1), (-16, 10, 1), (-40, -50), (-110, -54)], '#6f6a72', sh=18, rim=10, lw=5.6, inner=helm)
    for s in (-1, 1):
        shape(x, [(s * 52, -40), (s * 116, -44), (s * 120, -18), (s * 70, -8), (s * 40, -6, 1)], hairc, sh=5, rim=3, lw=4)
    c.restore()


# ------------------------------------------------------------------ the god of war (giant head and shoulders)
def ares(x, t, o=0., eyes=1., angry=.8):
    c, L = x.c, x.L; skin = '#8e4a34'
    if x.mode == 'full':
        for i in range(17):
            a = math.pi + math.pi * i / 16; r = 205; bx, by = math.cos(a) * r * 1.02, -40 + math.sin(a) * r * .86
            for cc_, sw, sl in (('#c9341a', 1., 1.), ('#ff6a1f', .74, .82), ('#ffb02e', .48, .6), ('#fff0a6', .25, .38)):
                c.save(); c.translate(bx, by); c.rotate(math.degrees(a) + 90)
                c.drawPath(path(spl(tongue(0, 20, 120 * sw, (250 + 70 * noise(t * 2 + i, i)) * sl, t * .9, i * 1.7), True, 4)), P(cc_)); c.restore()
    for s in (-1, 1):
        def pin(cc, p, s=s):
            for k in range(3): ink(x, [(s * (180 + k * 40), 300 + k * 60), (s * (340 + k * 20), 270 + k * 66), (s * (540 + k * 10), 380 + k * 60)], 9)
            tone(x, [(s * 230, 270), (s * 400, 262), (s * 480, 320), (s * 300, 310)], L.lit('#4a3038'), .5)
        shape(x, [(s * 130, 360), (s * 230, 250), (s * 420, 250), (s * 560, 360), (s * 600, 620), (s * 120, 620)], '#4a3038', sh=26, rim=14, lw=8, inner=pin)
        for k in range(3):
            bx, by = s * (270 + k * 110), 262 + k * 34
            shape(x, [(bx - 34, by + 16), (bx + s * (30 + k * 26), by - 150 + k * 26, 1), (bx + 36, by + 22)], '#7a6a5a', sh=12, rim=8, lw=7, n=4)
    shape(x, [(-130, 200), (130, 200), (170, 420), (150, 640), (-150, 640), (-170, 420)], skin, sh=30, rim=12, lw=8, inner=lambda cc, p: (tone(x, [(-180, 190), (180, 190), (170, 320), (0, 400), (-170, 320)], L.shade(skin), .9), ink(x, [(-60, 420), (0, 470), (60, 420)], 9)))
    shape(x, [(-330, 470), (-250, 380), (-120, 350), (0, 400), (120, 350), (250, 380), (330, 470), (340, 700), (-340, 700)], '#5a3a3a', sh=24, rim=14, lw=8, inner=lambda cc, p: ([ink(x, [(s * 10, 440), (s * 120, 520), (s * 260, 480)], 9) for s in (-1, 1)], ink(x, [(0, 420), (0, 700)], 8)))
    def fin(cc, p):
        for s in (-1, 1):
            tone(x, [(s * 180, -60), (s * 60, -40), (s * 16, 0), (s * 30, 40), (s * 110, 50), (s * 170, 20)], L.shade(skin), .85)
            tone(x, [(s * 170, 60), (s * 110, 80), (s * 90, 150), (s * 130, 190)], L.shade(skin), .7)
        for q in (((-120, -150), (-100, -110), (-118, -80), (-96, -60)), ((90, 90), (112, 120), (98, 150), (118, 180)), ((60, -170), (72, -140), (58, -116))):
            ink(x, q, 6, c='#ffb02e', a=.5 + .4 * math.sin(t * 6))
    shape(x, [(-176, 0), (-170, -110), (-110, -186), (0, -206), (110, -186), (170, -110), (176, 0), (160, 110), (120, 200), (60, 252), (0, 266), (-60, 252), (-120, 200), (-160, 110)], skin, sh=26, rim=14, lw=8, inner=fin)
    def band(cc, p):
        ink(x, [(-170, -110), (-60, -150), (0, -130), (60, -150), (170, -110)], 7)
        shape(x, [(0, -190), (30, -150), (0, -104), (-30, -150)], '#c9341a', sh=8, lw=6)
    shape(x, [(-182, -70), (-120, -108), (0, -86), (120, -108), (182, -70), (186, -130), (110, -206), (0, -226), (-110, -206), (-186, -130)], '#5a4038', sh=16, rim=10, lw=7, inner=band)
    if x.mode == 'full':
        for s in (-1, 1):
            e = [(s * 26, 6 + 10 * angry, 1), (s * 70, -26 + 4 * angry), (s * 130, -30, 1), (s * 110, 14), (s * 64, 24)]
            c.drawPath(path(spl(e)), P('#1a0808')); q = [(lerp(s * 78, a[0], .78), lerp(-4, a[1], .78)) + tuple(a[2:]) for a in e]
            c.drawPath(path(spl(q)), P(mixc('#5a1a10', '#fff2b0', eyes))); glow(c, s * 80, -4, 190, '#ff9a2a', .6 * eyes)
            shape(x, [(s * 14, -14 + 16 * angry, 1), (s * 60, -50), (s * 150, -64 - 10 * angry, 1), (s * 140, -92, 1), (s * 60, -76), (s * 10, -44 + 10 * angry, 1)], '#3a1a14', sh=8, rim=5, lw=5)
        tone(x, [(0, 0), (30, 60), (34, 84), (0, 96), (-34, 84), (-26, 60)], L.shade(skin), .8); ink(x, [(-8, 10), (14, 60), (34, 82), (4, 94), (-30, 84)], 8)
        w = 78
        def mo(cc, p):
            if o > .1: cc.drawRect(p.getBounds(), linear(0, 130, 0, 152 + 70 * o, [('#2a0608', 1.), ('#ff9a2a', 1.)]))
            tone(x, [(-w, 112), (w, 112), (w * .9, 140), (0, 146), (-w * .9, 140)], L.base('#f0dcb0'))
            for k in range(7): ink(x, [(-60 + k * 20, 118), (-60 + k * 20, 144)], 4, t0=1, t1=1)
        shape(x, [(-w, 138, 1), (-w * .5, 126), (0, 130), (w * .5, 126), (w, 138, 1), (w * .75, 146 + 50 * o), (0, 152 + 70 * o), (-w * .75, 146 + 50 * o)], '#2a0608', sh=0, lw=7, inner=mo)
        if o > .1: glow(c, 0, 170, 260, '#ff8a2a', .4 * o)
        for i in range(9):
            bx = -120 + i * 30; by = 205 + 55 * math.sin(math.pi * i / 8) + 30 * o
            for cc_, sw, sl in (('#c9341a', 1., 1.), ('#ff6a1f', .72, .8), ('#ffb02e', .45, .55)):
                c.save(); c.translate(bx, by); c.rotate(180 - (i - 4) * 5); c.drawPath(path(spl(tongue(0, 14, 62 * sw, (150 + 40 * noise(t * 2.4 + i * 3, i + 40)) * sl, t, i * 2.1), True, 4)), P(cc_)); c.restore()


# ------------------------------------------------------------------ the oracle (waist-up, chest = 0,0)
def oracle(x, t, o=0., glowe=0., hand=(-170, -60), curl=(0, 0, 0, 0), tilt=0., nod=0.):
    c, L = x.c, x.L; skin = '#c9b59a'; robe, robe_l = '#3f5a62', '#6f8f8f'
    rf = sway(0, -60, 16, t, 1., .006, 1.2, 260, seed=2, wind=.3)
    c.save(); c.rotate(4 + 1.5 * math.sin(t))
    shape(x, [(176, -330), (196, -330), (204, 520), (180, 520)], '#4a3426', sh=6, rim=4, lw=5, n=4, inner=lambda cc, p: [ink(x, [(184, -300 + k * 90), (192, -260 + k * 90), (186, -230 + k * 90)], 4) for k in range(8)])
    shape(x, [(186, -320), (140, -340), (124, -400), (160, -450), (214, -446), (244, -400), (226, -346)], '#6a4a2e', sh=10, rim=6, lw=5.4, inner=lambda cc, p: ink(x, [(140, -370), (150, -420), (200, -436)], 6))
    if x.mode == 'full': glow(c, 184, -398, 150, '#7ae8d8', .5 + .4 * glowe)
    shape(x, [(150, -398, 1), (184, -422), (220, -398, 1), (184, -374)], '#d8fff4', sh=0, lw=5, inner=lambda cc, p: (cc.drawCircle(184, -398, 13, P('#1f8a84')), cc.drawCircle(184, -398, 6, P('#08201f'))))
    c.restore()
    def rin(cc, p):
        for q in (((-60, -40), (-110, 160), (-170, 480)), ((10, -20), (0, 200), (-30, 500)), ((70, -40), (110, 180), (130, 480))):
            ink(x, q, 10, f=rf); tone(x, [(a + 8, b) for a, b in q] + [(a + 40, b + 10) for a, b in q[::-1]], L.shade(robe), .7, f=rf)
        tone(x, [(-120, -100), (120, -100), (90, -20), (0, 20), (-90, -20)], L.shade(robe), .9, f=rf)
    shape(x, [(-130, -80), (0, -120), (130, -80), (190, 60), (236, 260), (280, 520), (-280, 520), (-236, 260), (-190, 60)], robe, f=rf, sh=26, rim=11, lw=5.6, inner=rin)
    shape(x, [(-110, -40), (0, 0), (110, -40), (120, 0), (20, 60), (0, 130, 1), (-20, 60), (-120, 0)], robe_l, f=rf, sh=10, rim=6, lw=5, inner=lambda cc, p: [ink(x, [(-96 + k * 24, -16), (-84 + k * 24, -4), (-74 + k * 24, -14)], 4, f=rf) for k in range(8)])
    shape(x, limb_pts([(150, 0), (196, 90), (190, 170)], [110, 104, 84]), robe, raw=True, sh=14, rim=7, lw=5); fist(x, 190, 176, 1.4, .72, skin)
    c.save(); c.translate(0, -190 + nod * 10); c.rotate(tilt)
    hf = sway(0, 60, 6, t, 1., .01, 1.2, 200, seed=6, wind=.2)
    shape(x, [(-158, 140), (-172, 10), (-140, -110), (-50, -190), (30, -206, 1), (90, -170), (152, -90), (174, 20), (158, 140), (0, 176)], C_D(robe), f=hf, sh=20, rim=10, lw=5.6)
    for s in (-1, 1):
        for k in range(3):
            shape(x, lock((s * (84 - k * 12), -30 + k * 8), (s * (120 - k * 22), 190 - k * 20), 34, s * 16), '#e2e0da', f=sway(0, 0, 12, t, 1.2, .01, 1.3, 180, seed=k + 3 * s, wind=.4), sh=6, rim=4, lw=4)
    def fin(cc, p):
        tone(x, [(-110, -120), (110, -120), (104, -40), (0, -16), (-104, -40)], L.shade(skin), .85)
        for s in (-1, 1):
            tone(x, [(s * 108, 20), (s * 60, 40), (s * 50, 80), (s * 80, 110)], L.shade(skin), .7); ink(x, [(s * 30, 60), (s * 56, 80), (s * 52, 112)], 4.6, a=.8)
            for k in range(3): ink(x, [(s * (70 + 8 * k), -8 + k * 11), (s * (90 + 4 * k), -12 + k * 12)], 3.4, a=.7)
        for k in range(3): ink(x, [(-50, -62 + k * 14), (0, -70 + k * 14), (50, -62 + k * 14)], 3.6, a=.55)
    shape(x, [(-104, 0), (-96, -76), (-40, -112), (40, -112), (96, -76), (104, 0), (84, 82), (40, 136), (0, 150), (-40, 136), (-84, 82)], skin, sh=18, rim=8, lw=5, inner=fin)
    if x.mode == 'full':
        for s in (-1, 1):
            ex = s * 42
            shape(x, [(ex - s * 30, 2, 1), (ex - 6, -16), (ex + s * 30, -8, 1), (ex + 6, 14)], '#e8f4ef', sh=0, lw=4, inner=lambda cc, p, ex=ex: (cc.drawCircle(ex, -1, 12, P('#b8d8d0')), cc.drawCircle(ex, -1, 5, P('#8ab0a8'))))
            if glowe > .02: glow(c, ex, -1, 110, '#7af0dc', .6 * glowe); c.drawPath(path(spl([(ex - s * 28, 2, 1), (ex - 6, -14), (ex + s * 28, -7, 1), (ex + 6, 12)])), P('#eafff8', glowe))
            ink(x, [(ex - s * 34, 4), (ex, -20), (ex + s * 36, -8)], 7, t0=.3); ink(x, [(ex - s * 24, 22), (ex, 28), (ex + s * 26, 18)], 3.8, a=.7)
            ink(x, [(ex - s * 30, -32), (ex, -42), (ex + s * 34, -28)], 10, c=L.base('#d8d4ca'))
        ink(x, [(-2, -10), (14, 34), (24, 50), (0, 60), (-16, 52)], 6)
        w = 34
        shape(x, [(-w, 92, 1), (0, 84), (w, 92, 1), (w * .6, 96 + 22 * o), (0, 98 + 28 * o), (-w * .6, 96 + 22 * o)], '#3a1414', sh=0, lw=4.6, inner=lambda cc, p: tone(x, [(-6, 80), (10, 80), (9, 96), (-5, 96)], L.base('#e8dcb8')))
    shape(x, [(-150, 130), (-164, 10), (-132, -100), (-46, -176), (30, -194, 1), (84, -160), (144, -84), (166, 20), (150, 130), (112, 60), (116, -20), (84, -88), (0, -116), (-84, -88), (-116, -20), (-112, 60)], robe, f=hf, sh=16, rim=10, lw=5.6, inner=lambda cc, p: [ink(x, q, 8, f=hf) for q in (((-130, 60), (-138, -20), (-110, -100)), ((132, 60), (142, -20), (112, -94)), ((-30, -150), (20, -170), (60, -140)))])
    c.restore()
    s0 = (-140, 0); e = max((ik(s0, hand, 130, 130, 1), ik(s0, hand, 130, 130, -1)), key=lambda q: q[1])
    g = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u))
    shape(x, limb_pts([e, g(e, hand, .5), hand], [56, 52, 42]), skin, raw=True, sh=9, rim=5, lw=4.6)
    sl = sway(s0[0], s0[1], 10, t, 1.3, .01, 1.2, 160, seed=9, wind=.3); wr = g(e, hand, .5)
    shape(x, [(s0[0] - 60, s0[1] - 40), (s0[0] + 50, s0[1] - 30), (e[0] + 60, e[1] - 10), (wr[0] + 44, wr[1] - 8), (wr[0] + 30, wr[1] + 60), (wr[0] + 4, wr[1] + 130, 1), (e[0] - 30, e[1] + 90), (e[0] - 70, e[1] + 10)], robe, f=sl, sh=14, rim=8, lw=5.4, inner=lambda cc, p: ink(x, [(s0[0], s0[1]), (e[0], e[1]), (wr[0] + 10, wr[1] + 70)], 8, f=sl))
    hand_(x, hand[0], hand[1], math.atan2(hand[1] - e[1], hand[0] - e[0]), .62, curl, .0, skin)


# ------------------------------------------------------------------ crowds (cheap, cached)
def small_soldier(x, v=0):
    c, L = x.c, x.L; sk = ('#d89b6c', '#b9774c', '#e0aa80')[v % 3]
    if v % 2: shape(x, [(50, -20), (54, -340), (62, -340), (60, -20)], '#6a4226', sh=3, lw=3.4, n=3); shape(x, [(44, -330), (58, -384, 1), (72, -330)], STEEL, sh=4, rim=3, lw=3.4, n=3)
    for s in (-1, 1): shape(x, [(s * 8, -60), (s * 34, -60), (s * 34, 0), (s * 8, 0)], sk, sh=6, lw=3.6)
    shape(x, [(-44, -84), (44, -84), (54, -40), (-54, -40)], '#8e1f1f', sh=7, lw=3.8)
    shape(x, [(-46, -150), (46, -150), (52, -100), (40, -72), (-40, -72), (-52, -100)], '#c48a3e', sh=10, rim=5, lw=3.8)
    shape(x, [(-46, -200), (-40, -252), (0, -270), (40, -252), (46, -200), (38, -156), (0, -144), (-38, -156)], sk, sh=9, rim=4, lw=3.8)
    if x.mode == 'full':
        for s in (-1, 1): c.drawCircle(s * 15, -202, 5, P(L.ink)); ink(x, [(s * 6, -218), (s * 16, -222), (s * 26, -216)], 5)
        ink(x, [(-12, -172), (0, -168 + 4 * (v % 3 - 1)), (12, -172)], 4)
    shape(x, [(-52, -196), (-46, -258), (0, -284), (46, -258), (52, -196), (48, -152, 1), (34, -176), (34, -214), (0, -226), (-34, -214), (-34, -176), (-48, -152, 1)], '#c48a3e', sh=8, rim=5, lw=3.8)
    shape(x, [(-8, -280), (-16, -322), (30, -336), (72, -300), (70, -240, 1), (40, -280), (8, -286)], '#b3221f', sh=7, rim=4, lw=3.8)
    shape(x, [(-60 + 46 * math.cos(a), -110 + 50 * math.sin(a)) for a in [math.tau * k / 12 for k in range(12)]], '#c48a3e', sh=8, rim=5, lw=3.8, inner=lambda cc, p: (cc.drawCircle(-60, -110, 30, P(L.base('#8e1f1f'))), ink(x, [(-74, -92), (-60, -130), (-46, -92)], 6, c=L.base('#f0d090'))))


def small_barb(x, v=0):
    c, L = x.c, x.L; rs = random.Random(v * 7 + 1); sk = ('#b98562', '#a8744e', '#c99470')[v % 3]; hc = ('#8a3a17', '#3a2a20', '#c9a24a')[(v // 2) % 3]
    ax = 60 + rs.uniform(-10, 14)
    shape(x, [(ax - 6, -60), (ax + 2, -320), (ax + 12, -320), (ax + 6, -60)], '#4a2f20', sh=3, lw=3.6, n=3)
    if v % 2: shape(x, [(ax, -300, 1), (ax + 46, -330), (ax + 60, -280), (ax + 40, -240), (ax + 2, -260, 1)], STEEL, sh=7, rim=5, lw=3.8)
    else: shape(x, [(ax - 12, -316), (ax + 6, -372, 1), (ax + 22, -316)], STEEL, sh=5, rim=4, lw=3.8, n=3)
    for s in (-1, 1): shape(x, [(s * 8, -70), (s * 42, -70), (s * 40, 0), (s * 8, 0)], '#4a3426', sh=6, lw=3.6)
    shape(x, [(-64, -170), (64, -170), (70, -100), (50, -56), (-50, -56), (-70, -100)], sk, sh=12, rim=6, lw=4)
    fr = []
    for k in range(9): fr += [(-76 + k * 19, -130 + (k % 2) * 16, 1), (-66 + k * 19, -150)]
    shape(x, fr + [(84, -160), (60, -190), (-60, -190), (-84, -160)], '#5a4436', sh=8, rim=5, lw=3.8)
    shape(x, [(-50, -210), (-44, -262), (0, -280), (44, -262), (50, -210), (40, -164), (0, -152), (-40, -164)], sk, sh=9, rim=5, lw=4)
    shape(x, [(-52, -206, 1), (-50, -160), (-30, -130, 1), (-14, -140), (0, -112, 1), (14, -140), (30, -130, 1), (50, -160), (52, -206, 1), (24, -184), (-24, -184)], hc, sh=8, rim=5, lw=3.8)
    if x.mode == 'full':
        for s in (-1, 1): c.drawCircle(s * 17, -212, 5, P(L.ink)); ink(x, [(s * 4, -216), (s * 18, -228), (s * 32, -230)], 7)
        shape(x, [(-18, -176), (18, -176), (12, -160), (-12, -160)], '#3a0c14', sh=0, lw=3, inner=lambda cc, p: tone(x, [(-16, -180), (16, -180), (14, -170), (-14, -170)], L.base('#e8dcb8')))
    for s in (-1, 1): shape(x, [(s * 40, -252), (s * 72, -262), (s * 92, -320, 1), (s * 64, -292), (s * 36, -276)], '#d8cbb0', sh=5, rim=4, lw=3.8)
    shape(x, [(-54, -226), (-46, -268), (0, -292), (46, -268), (54, -226), (0, -240)], '#6f6a72', sh=7, rim=5, lw=3.8)
