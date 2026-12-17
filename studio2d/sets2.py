"""More places and effects: day plain, storm vortex, temple outside/inside, floor inserts, slashes, lightning, ash."""
from sets import *
from cast2 import *
from cast import _hh


def dk(fn, *a): return lambda c: fn(c, *a)


# ------------------------------------------------------------------ open plain
def plain(F, c, t, X, Y, z, hr, pal='day', blur=0, key='p', hor=640):
    """F = film helpers (cached, cam). pal: day | dusk | storm"""
    P_ = dict(day=(('#23679c', '#4f9fc0', '#c9c79a', '#e0ac68'), '#e6dccb', '#f7efe0', '#a8949c', '#7f9aa8', '#a8a07a', '#8a6a3a', '#e0b870', '#ffe9b0'),
              dusk=(('#3a2050', '#a83a4a', '#f0743a', '#ffc65a'), '#b8506a', '#ffb070', '#5a2a58', '#6a3a5a', '#8a4a4a', '#5a3434', '#c9683a', '#ffcf7a'),
              storm=(('#120a1c', '#3a1024', '#8a1f1f', '#e8552a'), '#3a1a2c', '#a83a2a', '#1a0c18', '#2c1424', '#4a1c24', '#2a1418', '#7a2c22', '#ff8a3a'))[pal]
    sk, cb, cl, cs, m1, m2, gb, gf, sun = P_
    sc = .5 if blur else 1.
    c.save(); F.cam(c, .1, X, Y, z, hr)
    def skyf(cc):
        cc.drawRect(skia.Rect(-OX, -OY, W + OX, H + OY), linear(0, -OY, 0, hor + 40, list(sk), [0, .42, .8, 1.]))
        if pal != 'storm':
            cc.drawCircle(1420, hor - 150, 92, P(sun)); g = radial(1420, hor - 150, 620, sun, .22); g.setBlendMode(skia.BlendMode.kPlus); cc.drawCircle(1420, hor - 150, 700, g)
    putbig(c, F.cached('sky' + pal + key, lambda: big(skyf))); c.restore()
    c.save(); F.cam(c, .16, X, Y, z, hr); c.translate(t * (14 if pal != 'storm' else 40), 0)
    putbig(c, F.cached('cl' + pal + key, lambda: big(lambda cc: [cloud(cc, a, b, s, cb, cl, cs, i, .95) for i, (a, b, s) in enumerate(((60, 250, 1.1), (560, 130, .8), (1010, 300, 1.), (1560, 170, 1.3), (2060, 330, 1.), (-240, 400, .9)))], blur * .6, sc))); c.restore()
    def far(cc):
        x = Ctx(cc, Light('#ffffff', '#7f7aa8', '#fff0d0', mixc(m1, '#000000', .55), (-.6, -.7)), lw=3)
        rs = random.Random(8)
        for j, (yy, colr, amp) in enumerate(((hor - 40, m1, 230), (hor - 6, mixc(m1, m2, .6), 110))):
            for i in range(9):
                cx = -OX + 60 + i * 290 + rs.uniform(-60, 60); h = amp * rs.uniform(.5, 1.); w = h * rs.uniform(1.1, 1.6)
                pk = (cx + rs.uniform(-30, 30), yy - h)
                def facets(ccc, p, pk=pk, w=w, h=h, yy=yy):
                    tone(x, [pk + (1,), (pk[0] + w * .16, yy - h * .62, 1), (pk[0] + w * .05, yy - h * .4, 1), (pk[0] + w * .22, yy, 1), (pk[0] + w, yy, 1)], mixc(colr, '#1a1430', .35), .7, n=2)
                    for k in range(3): ink(x, [(pk[0] - w * (.1 + k * .14), yy - h * (.7 - k * .2)), (pk[0] - w * (.14 + k * .14), yy - h * (.5 - k * .2)), (pk[0] - w * (.1 + k * .2), yy - h * (.36 - k * .16))], 4, a=.5)
                shape(x, [(cx - w, yy + 60, 1), (cx - w * .5, yy - h * .48), (cx - w * .3, yy - h * .56, 1), pk + (1,), (cx + w * .3, yy - h * .6), (cx + w * .46, yy - h * .4, 1), (cx + w, yy + 60, 1)], colr, sh=0, rim=5, lw=3, inner=facets)
        cc.drawRect(skia.Rect(-OX, hor - 160, W + OX, hor + 60), linear(0, hor - 160, 0, hor + 60, [(sk[-1], 0.), (sk[-1], .55)]))
    c.save(); F.cam(c, .28, X, Y, z, hr); putbig(c, F.cached('far' + pal + key, lambda: big(far, blur * .7, sc))); c.restore()
    def gr(cc):
        x = Ctx(cc, Light('#ffffff' if pal == 'day' else '#d8a8a0', '#7f7aa8', sun, '#22121a', (-.6, -.7)), lw=3.4); ground(cc, x, hor, gb, gf, 6)
        rs = random.Random(12)
        for i in range(70):
            d = rs.random() ** 1.3; yy = hor + 14 + d * (H - hor + 40); xx = rs.uniform(-OX, W + OX); s = .25 + 1.1 * d
            for k in range(5): tone(x, [(xx + (k - 2) * 9 * s, yy, 1), (xx + (k - 2) * 9 * s + 8 * s, yy, 1), (xx + (k - 2) * 20 * s, yy - rs.uniform(20, 46) * s, 1)], mixc(m2, gb, .4) if k % 2 else mixc(gb, '#1a1018', .4), .95, n=2)
    c.save(); F.cam(c, .55, X, Y, z, hr); putbig(c, F.cached('gr' + pal + key, lambda: big(gr, blur, sc))); c.restore()


def strip(F, name, fn, n, gap, scale, L, seed=0, h=420):
    """cached row of little people; returns (image, feet offset)"""
    def mk():
        wid = int(n * gap * scale + 260); hh = int(h * scale + 40)
        def d(cc):
            rs = random.Random(seed)
            for i in range(n):
                cc.save(); cc.translate(130 + i * gap * scale + rs.uniform(-.12, .12) * gap * scale, hh - 18 + rs.uniform(-10, 8) * scale); cc.scale(scale, scale)
                both(cc, L, lambda x: fn(x, rs.randrange(6)), 6.5, 3.6); cc.restore()
        return layer(d, wid, hh), hh - 18
    return F.cached(name, mk)


def row(c, st, x, y, a=1.):
    c.drawImage(st[0], x, y - st[1], skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=a))


# ------------------------------------------------------------------ storm vortex
def vortex(c, t, X, Y, z, hr, F, hot=1., cx=960, cy=330, sq=.52):
    c.save(); F.cam(c, .2, X, Y, z, hr)
    c.drawRect(skia.Rect(-OX, -OY, W + OX, H + OY), linear(0, -OY, 0, 900, ['#14081a', '#4a1224', '#c23a1f', '#ff8a3a'], [0, .4, .8, 1.]))
    for k in range(11):
        u = 1 - k / 11; R = 160 + 1250 * u ** 1.2; n = 44; q = []
        sp = t * (.16 + .5 * (1 - u)) * (1 if k % 2 else .8) + k * .9
        for j in range(n):
            th = math.tau * j / n; rr = R * (1 + .09 * abs(math.sin(th * 3.5 + k)) + .05 * math.sin(th * 7 + k * 2))
            q.append((cx + math.cos(th + sp) * rr, cy + math.sin(th + sp) * rr * sq))
        base = mixc(mixc('#1c0c1e', '#7a1f22', 1 - u), '#ff9a3a', hot * max(0, 1 - u * 1.9))
        p = path(spl(q, True, 2)); c.drawPath(p, P(base)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        inv_fill(c, p, P(mixc(base, '#ff7a3a', .35), .9), 14, 20); c.restore()
        for j in range(5):
            th0 = sp + j * 1.3 + k; pts = [(cx + math.cos(th0 + m * .06) * R * .93, cy + math.sin(th0 + m * .06) * R * .93 * sq) for m in range(9)]
            ink(Ctx(c, Light(ink='#12060f')), pts, 5 + 4 * u, a=.6)
    glow(c, cx, cy, 620, '#ffb04a', .6 * hot * (.85 + .15 * noise(t * 7, 2)))
    c.restore()


def bolt(c, x0, y0, x1, y1, t, seed, a=1., w=11, color='#fff2d8', g='#ff9a5a'):
    k = int(t * 22) + seed * 91; pts = []
    for i in range(13):
        u = i / 12; j = (1 - abs(2 * u - 1)) * 90
        pts.append((lerp(x0, x1, u) + (_hh(k * 13 + i) - .5) * 2 * j, lerp(y0, y1, u)))
    for ww, cc_, aa in ((w * 4, g, .28), (w * 1.7, g, .6), (w, color, 1.)):
        c.drawPath(path(pts, False), skia.Paint(AntiAlias=True, Color=col(cc_, a * aa), Style=skia.Paint.kStroke_Style, StrokeWidth=ww, StrokeJoin=skia.Paint.kMiter_Join, BlendMode=skia.BlendMode.kPlus))
    for b in (4, 7, 9):
        q = [pts[b]] + [(pts[b][0] + (m + 1) * 34 * (1 if b % 2 else -1) + (_hh(k + b * 7 + m) - .5) * 40, pts[b][1] + (m + 1) * 42) for m in range(4)]
        c.drawPath(path(q, False), skia.Paint(AntiAlias=True, Color=col(color, a * .8), Style=skia.Paint.kStroke_Style, StrokeWidth=w * .5, BlendMode=skia.BlendMode.kPlus))


# ------------------------------------------------------------------ temple
def doors(x, X, Y, w, h, op=0.):
    """bronze double doors, base centre (X,Y); op opens inward"""
    c, L = x.c, x.L
    shape(x, [(X - w * .62, Y, 1), (X - w * .62, Y - h * 1.1, 1), (X + w * .62, Y - h * 1.1, 1), (X + w * .62, Y, 1)], '#8f8a86', sh=14, rim=8, lw=6, n=2)
    meander(x, X - w * .58, Y - h * 1.075, w * 1.16, h * .05, L.base('#4a3a3a'))
    shape(x, [(X - w / 2, Y, 1), (X - w / 2, Y - h, 1), (X + w / 2, Y - h, 1), (X + w / 2, Y, 1)], '#0c0810', sh=0, lw=6, n=2)
    for s in (-1, 1):
        e = w / 2 * (1 - .8 * op); o = X + s * (w / 2 - e)
        def din(cc, p, s=s, e=e, o=o):
            for r in range(4):
                for k in range(2):
                    a = o + s * e * (.1 + k * .45); y0 = Y - h * (.95 - r * .235)
                    shape(x, [(a, y0, 1), (a + s * e * .36, y0, 1), (a + s * e * .36, y0 + h * .19, 1), (a, y0 + h * .19, 1)], '#7a5a2e', sh=6, rim=5, lw=3.6, n=2)
                    cc.drawCircle(a + s * e * .18, y0 + h * .095, h * .022, P(L.base('#c9a050'))); cc.drawCircle(a + s * e * .18, y0 + h * .095, h * .022, stroke(L.ink, 3))
        shape(x, [(o, Y, 1), (o, Y - h, 1), (o + s * e, Y - h * (1 - .0), 1), (o + s * e, Y, 1)], '#8a6a36', sh=10, rim=7, lw=5, n=2, inner=din)


def temple_front(cc, L, op=0.):
    x = Ctx(cc, L, lw=4.6)
    ground(cc, x, 880, '#2a3040', '#4a5264', 3)
    for k in range(4): shape(x, [(260 - k * 0 - (3 - k) * 70, 900 + (k - 3) * -0 - k * 34 + 60, 1), (1660 + (3 - k) * 70, 960 - k * 34, 1), (1660 + (3 - k) * 70, 994 - k * 34, 1), (260 - (3 - k) * 70, 994 - k * 34, 1)], '#8a8f9c', sh=9, rim=6, lw=4.6, n=2)
    shape(x, [(240, 860, 1), (240, 110, 1), (1680, 110, 1), (1680, 860, 1)], '#6a7080', sh=0, lw=5, n=2, inner=lambda c_, p: [(ink(x, [(240 + (r % 2) * 60 + k * 120, 130 + r * 60), (240 + (r % 2) * 60 + k * 120, 186 + r * 60)], 3.6, a=.5, t0=1, t1=1), ink(x, [(240, 130 + r * 60), (1680, 130 + r * 60)], 3.6, a=.5, t0=1, t1=1)) for r in range(13) for k in range(12)])
    doors(x, 960, 860, 420, 600, op)
    for a in (330, 560, 1360, 1590): column(x, a, 862, 96, 730, '#a4a8b4', 6, 0, a)
    shape(x, [(180, 110, 1), (180, 30, 1), (1740, 30, 1), (1740, 110, 1)], '#9aa0ae', sh=12, rim=7, lw=5.4, n=2); meander(x, 200, 48, 1520, 46, L.base('#3a4258'))
    shape(x, [(150, 30, 1), (960, -230, 1), (1770, 30, 1)], '#8a90a0', sh=14, rim=9, lw=5.6, n=2, inner=lambda c_, p: (shape(x, [(300, 14, 1), (960, -190, 1), (1620, 14, 1)], '#6a7080', sh=10, lw=4, n=2), [tone(x, [(960 + s * (60 + k * 110), 6), (960 + s * (90 + k * 110), -70 + k * 22), (960 + s * (130 + k * 110), 6)], L.lit('#8a90a0'), .5) for s in (-1, 1) for k in range(4)], shape(x, [(920, 8), (900, -70), (960, -130), (1020, -70), (1000, 8)], '#a4a8b4', sh=8, rim=5, lw=4)))


def temple_inside(cc, L, vx=960, vy=470):
    """one-point perspective hall"""
    x = Ctx(cc, L, lw=4.6)
    pr = lambda sx, sy, d: (vx + (sx - vx) / d, vy + (sy - vy) / d)
    cc.drawRect(skia.Rect(-OX, -OY, W + OX, H + OY), P(L.shade('#3a3f52')))
    # floor tiles
    cols = ('#6a7088', '#565c74')
    for r in range(13):
        d0, d1 = 1 + r * .42, 1 + (r + 1) * .42
        for k in range(-9, 9):
            q = [pr(960 + k * 300, 1330, d0), pr(960 + (k + 1) * 300, 1330, d0), pr(960 + (k + 1) * 300, 1330, d1), pr(960 + k * 300, 1330, d1)]
            fade = clamp(1 - r / 13)
            cc.drawPath(path(q), P(mixc(L.base(cols[(r + k) % 2]), L.shadec, .55 * (1 - fade)))); cc.drawPath(path(q), stroke(L.ink, 1.2 + 3 * fade, .8))
            if _hh(r * 31 + k) > .72:
                a, b = q[0], q[2]; ink(x, [a, ((a[0] + b[0]) / 2 + 14 * fade, (a[1] + b[1]) / 2), b], 2 + 4 * fade, a=.6)
    for q in (-1, 1):                                    # side walls
        w_ = [pr(960 + q * 1500, 1330, .9), pr(960 + q * 1500, 1330, 6), pr(960 + q * 1500, -700, 6), pr(960 + q * 1500, -700, .9)]
        cc.drawPath(path(w_), linear(960 + q * 1700, 0, 960 + q * 180, 0, [(L.shade('#2c3250'), 1.), (L.base('#4a5274'), 1.)]))
        for r in range(12):
            a, b = pr(960 + q * 1500, 1330 - r * 170, .9), pr(960 + q * 1500, 1330 - r * 170, 6); cc.drawLine(a[0], a[1], b[0], b[1], stroke(L.ink, 2.4, .55))
            for k in range(9):
                d = 1 + k * .55 + .27 * (r % 2); a, b = pr(960 + q * 1500, 1330 - r * 170, d), pr(960 + q * 1500, 1330 - (r + 1) * 170, d); cc.drawLine(a[0], a[1], b[0], b[1], stroke(L.ink, 2.2, .45))
    # back wall, statue
    bw = [pr(-300, -500, 6), pr(2220, -500, 6), pr(2220, 1330, 6), pr(-300, 1330, 6)]
    shape(x, [p + (1,) for p in bw], '#4a5068', sh=0, lw=4, n=2, inner=lambda c_, p: cc.drawRect(p.getBounds(), linear(0, 300, 0, 640, [('#2a3048', .9), ('#8a98b8', .5)])))
    shape(x, [(915, 612), (920, 520), (900, 470), (925, 430), (945, 424), (940, 396), (960, 380), (980, 396), (975, 424), (995, 430), (1020, 470), (1000, 520), (1005, 612)], '#7a8298', sh=10, rim=6, lw=3.6, inner=lambda c_, p: [ink(x, [(930 + k * 15, 600), (934 + k * 13, 540), (944 + k * 8, 480)], 4) for k in range(5)])
    for d in (4.6, 3.4, 2.5, 1.8):
        for s in (-1, 1):
            bx, by = pr(960 + s * 1130, 1330, d); tx, ty = pr(960 + s * 1130, -420, d)
            column(x, bx, by, 190 / d, by - ty, mixc('#9aa2b8', '#3a4058', (d - 1.8) / 4), 6, 0, int(d * 10 + s))
    for d0, d1 in ((4.6, 3.4), (3.4, 2.5), (2.5, 1.8)):
        for s in (-1, 1):
            shape(x, [pr(960 + s * 960, -420, d0) + (1,), pr(960 + s * 960, -420, d1) + (1,), pr(960 + s * 960, -620, d1) + (1,), pr(960 + s * 960, -620, d0) + (1,)], '#6a7088', sh=5, rim=4, lw=3.6, n=2)


def floor_close(cc, L, seed=1):
    x = Ctx(cc, L, lw=4.6); rs = random.Random(seed)
    cc.drawRect(skia.Rect(-OX, -OY, W + OX, H + OY), P(L.base('#5a6078')))
    for r in range(-1, 6):
        for k in range(-3, 8):
            o = (r * 190 * .5) % 340; X_, Y_ = k * 340 + o - 200, r * 240 - 60
            shape(x, [(X_, Y_, 1), (X_ + 330, Y_ - 8, 1), (X_ + 336, Y_ + 226, 1), (X_ + 6, Y_ + 232, 1)], ('#6a7088', '#5c627a', '#747a92')[rs.randrange(3)], sh=9, rim=5, lw=5, n=2, inner=lambda c_, p: [(ink(x, [(X_ + rs.uniform(20, 300), Y_ + rs.uniform(20, 200)), (X_ + rs.uniform(20, 300), Y_ + rs.uniform(20, 200)), (X_ + rs.uniform(20, 300), Y_ + rs.uniform(20, 200))], 4, a=.45) if rs.random() < .08 else tone(x, [(X_ + a_, Y_ + b_), (X_ + a_ + 26, Y_ + b_ + 4), (X_ + a_ + 18, Y_ + b_ + 18)], L.shade('#5a6078'), .5)) for a_, b_ in ((rs.uniform(20, 290), rs.uniform(20, 200)) for _ in range(4))])


# ------------------------------------------------------------------ action effects
def slash(c, cx, cy, r, a0, a1, u, w=90, color='#fff6dc', edge='#ff8a2a', sq=1.):
    """crescent smear; u = 0..1 life"""
    if not 0 <= u <= 1: return
    head = lerp(a0, a1, sm5(clamp(u * 2.4))); tail = lerp(a0, a1, .86 * sm5(clamp(u * 1.5 - .4))); n = 26
    for k, (cc_, ww, aa) in enumerate(((edge, 1.35, .75), (color, 1., 1.), ('#ffffff', .45, 1.))):
        O, I = [], []
        for i in range(n + 1):
            v = i / n; a = lerp(tail, head, v); th = w * ww * math.sin(math.pi * v ** 1.6) ** .8 * (1 - u * .6)
            O.append((cx + math.cos(a) * (r + th * .5), cy + math.sin(a) * (r + th * .5) * sq)); I.append((cx + math.cos(a) * (r - th * .5), cy + math.sin(a) * (r - th * .5) * sq))
        c.drawPath(path(O + I[::-1]), P(cc_, aa * clamp((1 - u) * 2.2)))


def streaks(c, t, n=40, speed=5200, color='#ffe0b0', a=.4, y0=0, y1=H, wid=5, ang=0):
    c.save(); c.translate(W / 2, H / 2); c.rotate(ang); c.translate(-W / 2, -H / 2); x = Ctx(c, Light(ink=color))
    for i in range(n):
        sp = speed * (.6 + .8 * _hh(i)); l = 260 + 620 * _hh(i + 50); xx = W + 600 - (t * sp + _hh(i + 9) * (W + 1800)) % (W + 1800); yy = lerp(y0, y1, _hh(i + 31))
        ink(x, [(xx, yy), (xx + l * .5, yy), (xx + l, yy)], wid * (.4 + _hh(i + 5)), a=a, n=2)
    c.restore()


def ash(c, t, n=90, seed=0, speed=60, wind=40, size=4., color='#d8d2cc', a=.9, area=(0, 0, W, H)):
    x0, y0, x1, y1 = area
    for i in range(n):
        r1, r2, r3 = _hh(i * 3 + seed), _hh(i * 5 + seed + 1), _hh(i * 11 + seed + 2); Hh = y1 - y0 + 120
        y = y0 - 60 + (t * speed * (.5 + r3) + r2 * Hh) % Hh; xx = x0 + (r1 * (x1 - x0) + t * wind * (.4 + r2) + 50 * noise(t * .5 + i, i)) % (x1 - x0)
        s = size * (.5 + r3 * 1.2); rot = t * (1 + r1) + i
        c.save(); c.translate(xx, y); c.rotate(math.degrees(rot)); c.scale(1, .35 + .65 * abs(math.sin(rot * 1.3)))
        c.drawPath(path([(-s, -s * .4), (s * .3, -s * .8), (s, s * .1), (0, s * .8)]), P(color, a * (.5 + .5 * r2))); c.restore()


def dust(c, x, y, u, seed=0, s=1., color='#d8b080', n=7):
    """kicked-up puff; u = 0..1"""
    if not 0 < u < 1: return
    for i in range(n):
        a = math.pi + math.pi * (i + .5) / n; d = 150 * s * back(u) * (.6 + .6 * _hh(i + seed)); r = 46 * s * (.5 + .7 * _hh(i * 3 + seed)) * (1 - u) ** .6 * (.5 + u)
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * .42 - 22 * u
        q = [(px + math.cos(k * .52) * r * (.86 + .14 * abs(math.sin(k * 1.8 + i))), py + math.sin(k * .52) * r * .8) for k in range(12)]
        c.drawPath(path(spl(q, True, 4)), P(color, .9 * (1 - u))); c.drawPath(path(spl([(a_ - r * .12, b_ - r * .16) for a_, b_ in q][5:11], True, 4)), P(mixc(color, '#ffffff', .5), .6 * (1 - u)))


def card(c, txt, u, y=560, size=170, color='#fff0d0', ink_='#1a0a10', font='Impact', spacing=0):
    """slammed lettering"""
    if u < 0: return
    f = skia.Font(skia.Typeface(font), size); w = f.measureText(txt); k = 1 + 1.2 * max(0, 1 - u / .12) ** 2; j = 6 * math.exp(-u * 7) * math.sin(u * 90)
    c.save(); c.translate(W / 2 + j, y); c.scale(k, k); c.translate(-w / 2, 0)
    c.drawString(txt, 0, 10, f, P('#000000', .5 * clamp(u / .08))); c.drawString(txt, 0, 0, f, stroke(ink_, 22, clamp(u / .08))); c.drawString(txt, 0, 0, f, P(color, clamp(u / .08))); c.restore()


def says(c, who, txt, u, dur, color):
    """speaker name + line, bottom centre"""
    if not 0 <= u <= dur: return
    k = back(clamp(u / .18)); a = clamp(u / .1) * clamp((dur - u) / .12)
    f1, f2 = skia.Font(skia.Typeface('Trebuchet MS', skia.FontStyle.Bold()), 34), skia.Font(skia.Typeface('Trebuchet MS', skia.FontStyle.Bold()), 50)
    for s, f, y, cc in ((who, f1, 946, color), (txt, f2, 1006, '#fff6e4')):
        w = f.measureText(s); c.save(); c.translate(W / 2, y); c.scale(.85 + .15 * k, .85 + .15 * k); c.translate(-w / 2, 0)
        c.drawString(s, 0, 0, f, stroke('#120914', 11, a)); c.drawString(s, 0, 0, f, P(cc, a)); c.restore()
