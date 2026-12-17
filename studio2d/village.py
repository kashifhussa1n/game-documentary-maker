"""Set dressing for lived-in Greek scenes (Dec 2026, "detailed backgrounds" pass).
Everything is drawn in the engine's own ink + cel style: call inside both(c, L, lambda x: ...) or with a Ctx."""
import math, random, skia
from sets import *


def olive_tree(x, X, Y, s=1., seed=0, leaf='#6e7a46', leaf_l='#b4b878', trunk='#5a4632', t=0.):
    """gnarled olive: twisted trunk, overlapping round silver-green leaf clouds. (X, Y) = foot of the trunk.
    All random choices are made up front so the outline pass and the fill pass draw the same tree."""
    c, L = x.c, x.L; rs = random.Random(seed)
    lean = rs.uniform(-.15, .15)
    cl = [(rs.uniform(-150, 150) + lean * 300, rs.uniform(-480, -340), rs.uniform(110, 160), rs.random()) for k in range(5)]
    cl.sort(key=lambda q: q[1])                               # back (higher) clusters first
    c.save(); c.translate(X, Y); c.scale(s, s)
    tr = [(-46, 0), (-30, -80), (-52, -170), (-20, -260), (-60, -330), (-10, -340), (10, -250), (40, -300), (70, -290), (30, -200), (44, -90), (60, 0)]
    tr = [(a + lean * -b, b) for a, b in tr]
    shape(x, tr, trunk, sh=12, rim=6, lw=4.6, inner=lambda cc, p: [ink(x, [(-20 + k * 14, -20), (-10 + k * 12 + lean * 150, -150), (k * 10 + lean * 280, -280)], 3.6, a=.5) for k in range(4)])
    sw = math.sin(t * .9 + seed) * 4
    for k, (cx, cy, r, ph) in enumerate(cl):
        pts = [(cx + sw + r * 1.2 * math.cos(a) * (1 + .1 * math.sin(i * 2.3 + ph * 9)), cy + r * .78 * math.sin(a) * (1 + .1 * math.cos(i * 1.7 + ph * 5)))
               for i, a in enumerate([math.tau * i / 16 for i in range(16)])]
        def li(cc, p, cx=cx, cy=cy, r=r, k=k):
            lr = random.Random(seed * 31 + k)
            tone(x, [(cx - r * 1.3, cy + r * .1), (cx + r * 1.3, cy + r * .1), (cx + r * 1.3, cy + r), (cx - r * 1.3, cy + r)], L.shade(leaf), .55)   # dark underside
            for j in range(34):
                a_, d_ = lr.uniform(0, math.tau), lr.uniform(0, r * .95)
                lx, ly = cx + sw + d_ * math.cos(a_) * 1.15, cy + d_ * math.sin(a_) * .72; up = ly < cy
                ang = lr.uniform(-.6, .6); dx, dy = 15 * math.cos(ang), 15 * math.sin(ang)
                tone(x, [(lx - dx, ly - dy), (lx - dy * .35, ly + dx * .35), (lx + dx, ly + dy), (lx + dy * .35, ly - dx * .35)], L.lit(leaf_l) if up else L.shade(leaf), .75 if up else .6, n=2)
        shape(x, pts, leaf, sh=14, rim=8, lw=4.2, n=4, inner=li)
    c.restore()


def cypress(x, X, Y, s=1., col='#1e3424'):
    c = x.c; c.save(); c.translate(X, Y); c.scale(s, s)
    shape(x, [(-8, 0), (-40, -60), (-54, -200), (-36, -330), (0, -420, 1), (36, -330), (54, -200), (40, -60), (8, 0)], col, sh=10, rim=5, lw=4,
          inner=lambda cc, p: [ink(x, [(-30 + k * 12, -40 - k * 50), (0, -70 - k * 50), (30 - k * 12, -40 - k * 50)], 3, a=.4) for k in range(6)])
    c.restore()


def stone_wall(x, X0, X1, Y, h=70, seed=0, col='#9a8268'):
    """dry-stone courtyard wall from X0 to X1, base at Y"""
    rs = random.Random(seed); xx = X0; row = 0
    shape(x, [(X0, Y), (X0, Y - h), (X1, Y - h), (X1, Y)], col, sh=8, rim=5, lw=4.4, n=2,
          inner=lambda cc, p: [tone(x, [(a, Y - h + 4), (a + 60, Y - h + 4), (a + 60, Y - h + 16), (a, Y - h + 16)], x.L.lit(col), .4, n=2) for a in range(int(X0), int(X1), 90)])
    for r in range(3):
        xx = X0 + (r % 2) * 30
        while xx < X1 - 20:
            w = rs.uniform(50, 90); y0 = Y - h + r * h / 3
            ink(x, [(xx, y0 + 4), (xx + w * .5, y0 + 2), (xx + w - 6, y0 + 5)], 3, a=.5)
            ink(x, [(xx + w - 4, y0 + 4), (xx + w - 2, y0 + h / 3 - 2)], 3, a=.45)
            xx += w


def washing_line(x, A, B, t, cloths=(('#c8b89a', .25), ('#8a2a22', .5), ('#d8ccb0', .74))):
    """sagging rope with cloth pegged on it, swaying in the breeze"""
    mid = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2 + 40)
    def on_line(u): return ((1 - u) ** 2 * A[0] + 2 * u * (1 - u) * mid[0] + u * u * B[0], (1 - u) ** 2 * A[1] + 2 * u * (1 - u) * mid[1] + u * u * B[1])
    for k, (col_, u) in enumerate(cloths):
        p0, p1 = on_line(u - .08), on_line(u + .08); sw = 8 * math.sin(t * 1.6 + k * 1.3); hh = 120 + 20 * k % 40
        bot = [(p1[0] + sw, p1[1] + hh, 1)] + [(lerp(p1[0], p0[0], j / 4) + sw * 1.1, lerp(p1[1], p0[1], j / 4) + hh + (8 if j % 2 else -4)) for j in range(1, 4)] + [(p0[0] + sw * 1.2, p0[1] + hh + 6, 1)]
        shape(x, [p0 + (1,), p1 + (1,)] + bot, col_, sh=8, rim=4, lw=3.8, n=3,
              inner=lambda cc, p, p0=p0, p1=p1, sw=sw, hh=hh: [ink(x, [(lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q) + 8), (lerp(p0[0], p1[0], q) + sw, lerp(p0[1], p1[1], q) + hh - 10)], 3, a=.35) for q in (.33, .66)])
    ink(x, [A, on_line(.25), on_line(.5), on_line(.75), B], 5, t0=1, t1=1)
    if x.mode == 'full':
        for k, (col_, u) in enumerate(cloths):
            for q in (u - .06, u + .06):
                px, py = on_line(q); x.c.drawRect(skia.Rect(px - 4, py - 10, px + 4, py + 10), P(x.L.base('#8a6a44'))); x.c.drawRect(skia.Rect(px - 4, py - 10, px + 4, py + 10), stroke(x.L.ink, 2.4))


def bench(x, X, Y, s=1., col='#7a5638'):
    c = x.c; c.save(); c.translate(X, Y); c.scale(s, s)
    for a in (-80, 70): shape(x, [(a, 0), (a, -50), (a + 14, -50), (a + 14, 0)], col, sh=5, rim=3, lw=3.8, n=2)
    shape(x, [(-110, -50), (110, -50), (110, -66), (-110, -66)], col, sh=6, rim=4, lw=4, n=2, inner=lambda cc, p: ink(x, [(-100, -58), (100, -58)], 2.6, a=.4))
    c.restore()


def woodpile(x, X, Y, s=1., seed=0, col='#8a5a36'):
    rs = random.Random(seed); c = x.c; c.save(); c.translate(X, Y); c.scale(s, s)
    for r in range(3):
        for k in range(5 - r):
            cx, cy = -80 + k * 40 + r * 20, -18 - r * 34
            shape(x, [(cx + 19 * math.cos(a), cy + 17 * math.sin(a)) for a in [math.tau * i / 8 for i in range(8)]], col, sh=4, rim=3, lw=3.4,
                  inner=lambda cc, p, cx=cx, cy=cy: (cc.drawCircle(cx, cy, 10, P(x.L.lit('#c8945a'))), cc.drawCircle(cx, cy, 5, stroke(x.L.shade(col), 2))) if x.mode == 'full' else None)
    c.restore()


def ground_patches(x, X0, X1, Y0, Y1, n=18, seed=0, dark='#5a3a26', light='#c8a070'):
    rs = random.Random(seed)
    for i in range(n):
        a, b = rs.uniform(X0, X1), rs.uniform(Y0, Y1); w = rs.uniform(40, 140) * (.6 + .6 * (b - Y0) / max(1, Y1 - Y0))
        tone(x, [(a - w, b), (a - w * .3, b - w * .12), (a + w, b - w * .05), (a + w * .4, b + w * .1)], x.L.base(dark if i % 3 else light), .35)
    for i in range(n * 2):
        a, b = rs.uniform(X0, X1), rs.uniform(Y0, Y1)
        tone(x, [(a - 7, b), (a, b - 5), (a + 8, b), (a, b + 4)], x.L.shade('#6a4a34'), .7, n=2)


def grass(x, X0, X1, Y, n=40, seed=0, col='#4a5a2e', hgt=(30, 70), t=0.):
    rs = random.Random(seed)
    for i in range(n):
        a = rs.uniform(X0, X1); hh = rs.uniform(*hgt); b = Y + rs.uniform(-6, 10); w_ = 2 * math.sin(t * 1.4 + a * .01)
        for k in (-1, 0, 1):
            ink(x, [(a + k * 6, b), (a + k * 10 + w_, b - hh * (.7 + .3 * (k == 0)))], 4.4, c=x.L.base(col))


def flowers(x, X0, X1, Y, n=10, seed=0, cols=('#e0c040', '#d86a4a', '#e8e0c8')):
    rs = random.Random(seed)
    for i in range(n):
        a, b = rs.uniform(X0, X1), Y + rs.uniform(-8, 8); cl = cols[i % len(cols)]
        ink(x, [(a, b), (a + 2, b - 28)], 3, c=x.L.base('#4a5a2e'))
        if x.mode == 'full': x.c.drawCircle(a + 2, b - 30, 7, P(x.L.base(cl))); x.c.drawCircle(a + 2, b - 30, 7, stroke(x.L.ink, 2.4))


def path_stones(x, X, Y, n=6, seed=0, col='#6e5c4a', dx=-60, dy=60):
    rs = random.Random(seed)
    for i in range(n):
        a, b = X + i * dx + rs.uniform(-14, 14), Y + i * dy; w = 46 + i * 10
        shape(x, [(a - w, b), (a - w * .6, b - w * .3), (a + w * .6, b - w * .32), (a + w, b), (a + w * .5, b + w * .25), (a - w * .5, b + w * .25)], col, sh=7, rim=4, lw=3.6, n=4,
              inner=lambda cc, p, a=a, b=b, w=w: tone(x, [(a - w * .6, b - w * .2), (a + w * .5, b - w * .24), (a + w * .2, b - w * .1)], x.L.lit(col), .5))


def hill_town(x, X, Y, s=1., seed=0, wall='#c8a888', roof='#8a4a36'):
    """a far hill with houses climbing it and a small temple on top. (X, Y) = hill foot centre"""
    c = x.c; rs = random.Random(seed); c.save(); c.translate(X, Y); c.scale(s, s)
    shape(x, [(-520, 0), (-300, -120), (-140, -230), (0, -270), (140, -230), (320, -110), (560, 0)], '#6a4a4a', sh=20, rim=8, lw=4, n=5)
    for i in range(14):
        hx = rs.uniform(-380, 380); hy = -max(10, 250 - abs(hx) * .62) + rs.uniform(0, 40); w = rs.uniform(36, 56)
        shape(x, [(hx - w / 2, hy), (hx - w / 2, hy - w * .6), (hx + w / 2, hy - w * .6), (hx + w / 2, hy)], wall, sh=5, rim=3, lw=3, n=2)
        shape(x, [(hx - w / 2 - 6, hy - w * .6), (hx, hy - w * .95), (hx + w / 2 + 6, hy - w * .6)], roof, sh=4, rim=3, lw=3, n=2)
        if x.mode == 'full' and rs.random() < .5: x.c.drawRect(skia.Rect(hx - 5, hy - w * .4, hx + 5, hy - w * .2), P('#ffb04a', .9))
    shape(x, [(-90, -270), (90, -270), (90, -282), (-90, -282)], wall, sh=4, lw=3, n=2)
    for k in range(6): shape(x, [(-80 + k * 32, -282), (-70 + k * 32, -282), (-70 + k * 32, -340), (-80 + k * 32, -340)], wall, sh=3, lw=2.6, n=2)
    shape(x, [(-96, -340), (96, -340), (0, -380)], wall, sh=4, rim=3, lw=3, n=2)
    c.restore()


def chimney_smoke(c, X, Y, t, a=.5, col='#8a7a80'):
    for i in range(7):
        u = ((t * .18 + i / 7) % 1); r = 14 + 60 * u
        c.drawCircle(X + 30 * u + 12 * math.sin(t + i), Y - 260 * u, r, P(col, a * (1 - u) * .6))


def birds(c, t, n=5, y=220, seed=0, col='#1a0c14'):
    rs = random.Random(seed)
    for i in range(n):
        bx = (rs.uniform(0, 1920) + t * rs.uniform(40, 70)) % 2200 - 140; by = y + rs.uniform(-60, 60) + 6 * math.sin(t * 2 + i)
        fl = 10 * math.sin(t * 9 + i * 2); w = rs.uniform(10, 16)
        p = path([(bx - w, by - fl), (bx - w * .4, by - 4), (bx, by + 2), (bx + w * .4, by - 4), (bx + w, by - fl)])
        c.drawPath(p, stroke(col, 3.2))


def motes(c, t, n=40, seed=0, col='#ffd8a0', area=(0, 0, 1920, 1080)):
    """warm dust in the light, drifting up slowly"""
    rs = random.Random(seed)
    for i in range(n):
        x0, y0 = rs.uniform(area[0], area[2]), rs.uniform(area[1], area[3]); sp = rs.uniform(8, 22)
        mx = x0 + 18 * math.sin(t * .7 + i); my = area[1] + (y0 - area[1] - t * sp) % (area[3] - area[1])
        r = rs.uniform(1.5, 3.6); a = .35 + .3 * math.sin(t * 2 + i)
        c.drawCircle(mx, my, r * 2.4, P(col, a * .25)); c.drawCircle(mx, my, r, P(col, a))
