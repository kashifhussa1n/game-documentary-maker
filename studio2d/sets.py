"""Backgrounds: Greek village on fire, temple court. Vector, inked, lit. Static parts are cached as images."""
from cast import *
import random
BW, BH, OX, OY = 2520, 1420, 300, 170            # cached layers are bigger than the frame so the camera can roam


def big(draw, blur=0, scale=1.):
    def d(c):
        c.translate(OX, OY); draw(c)
    return layer(d, BW, BH, scale, blur), scale


def putbig(c, im):
    put(c, im[0], -OX, -OY, im[1])


def sky_night(c, hor=640, cols=('#140d2b', '#34194a', '#7a2a4a', '#d8552f', '#ffb04a')):
    c.drawRect(skia.Rect(-OX, -OY, W + OX, H + OY), linear(0, -OY, 0, hor, list(cols), [0, .35, .64, .86, 1.]))
    rs = random.Random(5)
    for _ in range(150):
        y = rs.uniform(-OY, hor * .5); c.drawCircle(rs.uniform(-OX, W + OX), y, rs.uniform(.6, 2.2), P('#fff0d8', rs.uniform(.15, .8) * (1 - y / hor)))


def cloud(c, x, y, s, base, lit, shade, seed=0, a=1.):
    """flat-bottomed cartoon cloud with a lit belly and curl strokes"""
    rs = random.Random(seed); pts = []; n = 7
    for i in range(n + 1):
        u = i / n; pts.append((x + (u - .5) * 520 * s, y - math.sin(math.pi * u) ** .7 * (70 + rs.uniform(0, 70)) * s))
    pts += [(x + 330 * s, y + 10 * s), (x + 230 * s, y + 34 * s), (x + 130 * s, y + 18 * s), (x + 20 * s, y + 42 * s), (x - 90 * s, y + 20 * s), (x - 190 * s, y + 36 * s), (x - 330 * s, y + 12 * s)]
    p = path(spl(pts, True, 8)); c.drawPath(p, P(base, a)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    inv_fill(c, p, P(lit, a * .8), 4 * s, -9 * s)
    inv_fill(c, p, P(shade, a * .8), -26 * s, 34 * s)
    c.restore()
    x_ = Ctx(c, Light(ink='#140a18'))
    for i in range(4):
        cx, cy = x + rs.uniform(-200, 200) * s, y - rs.uniform(10, 70) * s; r = rs.uniform(24, 54) * s
        ink(x_, [(cx + r * (1 - k / 11) * math.cos(k * .7), cy + r * (1 - k / 11) * .7 * math.sin(k * .7)) for k in range(9)], 5 * s, c=shade, a=.8 * a)


def column(x, X, Y, w, h, fill='#c8b098', flutes=6, broken=0., seed=0):
    """standing on (X, Y)"""
    c, L = x.c, x.L; rs = random.Random(seed)
    shape(x, [(X - w * .86, Y, 1), (X - w * .86, Y - w * .3, 1), (X + w * .86, Y - w * .3, 1), (X + w * .86, Y, 1)], fill, sh=10, rim=5, lw=5, n=2)
    shape(x, [(X - w * .66, Y - w * .3), (X - w * .72, Y - w * .42), (X - w * .6, Y - w * .52), (X + w * .6, Y - w * .52), (X + w * .72, Y - w * .42), (X + w * .66, Y - w * .3)], fill, sh=8, rim=4, lw=4.4)
    top = Y - h
    tp = [(X - w * .42, top, 1), (X + w * .42, top, 1)]
    if broken:
        tp = [(X - w * .44, top, 1), (X - w * .2, top + w * .5, 1), (X - .02 * w, top + w * .16, 1), (X + w * .2, top + w * .7, 1), (X + w * .43, top + w * .4, 1)]
    def fl(cc, p):
        cc.drawRect(skia.Rect(X - w, top - 10, X + w, Y), linear(X - w * .5, 0, X + w * .5, 0, [(L.lit(fill), .3 * L.flick), (L.base(fill), 0.), (L.shade(fill), .95)], [0, .42, 1]))
        for i in range(flutes + 1):
            u = i / flutes; fx_ = math.sin((u - .5) * math.pi)
            ink(x, [(X + fx_ * w * .5, Y - w * .5), (X + fx_ * w * .47, (Y + top) / 2), (X + fx_ * w * .41, top)], 5 - 2 * abs(fx_), a=.55, t0=.5, t1=.5)
            tone(x, [(X + fx_ * w * .5 + 3, Y - w * .5), (X + fx_ * w * .41 + 3, top), (X + fx_ * w * .41 + w * .055, top), (X + fx_ * w * .5 + w * .06, Y - w * .5)], L.shade(fill), .45, n=2)
        for i in range(5):
            a, b = X + rs.uniform(-.4, .4) * w, rs.uniform(top, Y); ink(x, [(a, b), (a + rs.uniform(-18, 18), b + 22), (a + rs.uniform(-26, 26), b + 60)], 4, a=.7)
        for i in range(6):
            a, b = X + rs.uniform(-.4, .4) * w, rs.uniform(top, Y); tone(x, [(a, b), (a + 14, b + 4), (a + 10, b + 20), (a - 6, b + 14)], L.shade(fill), .6)
    shape(x, [(X - w * .52, Y - w * .5, 1)] + [(X - w * .5, (Y + top) / 2)] + tp + [(X + w * .5, (Y + top) / 2), (X + w * .52, Y - w * .5, 1)], fill, sh=0, rim=7, lw=5.4, inner=fl, n=5)
    if not broken:
        shape(x, [(X - w * .44, top + 6), (X - w * .64, top - w * .2), (X - w * .68, top - w * .3), (X + w * .68, top - w * .3), (X + w * .64, top - w * .2), (X + w * .44, top + 6)], fill, sh=9, rim=5, lw=5)
        for s in (-1, 1):
            q = [(X + s * w * .62 + w * .15 * (1 - k / 12) * math.cos(k * .75), top - w * .14 + w * .15 * (1 - k / 12) * math.sin(k * .75)) for k in range(11)]
            ink(x, q, 5)
        shape(x, [(X - w * .8, top - w * .3, 1), (X - w * .8, top - w * .48, 1), (X + w * .8, top - w * .48, 1), (X + w * .8, top - w * .3, 1)], fill, sh=8, rim=5, lw=5, n=2)


def meander(x, X, Y, w, h, color):
    n = int(w / (h * 1.5)); s = w / n
    for i in range(n):
        a = X + i * s
        pts = [(a, Y + h), (a, Y), (a + s * .72, Y), (a + s * .72, Y + h * .7), (a + s * .34, Y + h * .7), (a + s * .34, Y + h * .4)]
        p = path(pts, False); x.c.drawPath(p, stroke(color, h * .13, .85))


def hut(x, X, Y, w, h, seed=0, wall='#b99a7a', roof='#8a3f2c', fire=True):
    """gabled house, front-on, base centre (X,Y)"""
    c, L = x.c, x.L; rs = random.Random(seed)
    def wl(cc, p):
        cc.drawRect(skia.Rect(X - w, Y - h, X + w, Y), linear(0, Y - h, 0, Y, [(L.shade(wall), .2), (L.shade(wall), .9)]))
        for i in range(26):
            a, b = X + rs.uniform(-.48, .48) * w, Y - rs.uniform(0, h); bw, bh = rs.uniform(26, 58), rs.uniform(14, 24)
            tone(x, [(a, b, 1), (a + bw, b, 1), (a + bw, b + bh, 1), (a, b + bh, 1)], L.shade(wall) if rs.random() < .6 else L.lit(wall), .3, n=2)
            ink(x, [(a, b + bh), (a + bw * .5, b + bh + 2), (a + bw, b + bh)], 3.4, a=.6)
    shape(x, [(X - w / 2, Y, 1), (X - w / 2, Y - h, 1), (X, Y - h - w * .3, 1), (X + w / 2, Y - h, 1), (X + w / 2, Y, 1)], wall, sh=26, rim=8, lw=5.4, inner=wl, n=2)
    dw, dh = w * .2, h * .66
    shape(x, [(X - dw / 2, Y, 1), (X - dw / 2, Y - dh, 1), (X + dw / 2, Y - dh, 1), (X + dw / 2, Y, 1)], '#ff9a3a' if fire else '#2a1820', sh=0, lw=5, n=2, inner=lambda cc, p: (cc.drawRect(skia.Rect(X - dw, Y - dh, X + dw, Y), linear(0, Y - dh, 0, Y, [('#ffdf86', 1.), ('#ff6a1f', 1.)]) if fire else P('#1c1018')), None))
    for s in (-1, 1):
        ww = w * .13; wx, wy = X + s * w * .3, Y - h * .56
        shape(x, [(wx - ww / 2, wy + ww * .6, 1), (wx - ww / 2, wy - ww * .6, 1), (wx + ww / 2, wy - ww * .6, 1), (wx + ww / 2, wy + ww * .6, 1)], '#ffb84a' if fire else '#2a1820', sh=0, lw=5, n=2, inner=lambda cc, p, wx=wx, wy=wy: (cc.drawRect(skia.Rect(wx - 200, wy - 200, wx + 200, wy + 200), radial(wx, wy, ww, '#fff0b0', 1, '#ff7a1f', 1) if fire else P('#1c1018')), ink(x, [(wx, wy - ww), (wx, wy + ww)], 6, t0=1, t1=1), ink(x, [(wx - ww, wy), (wx + ww, wy)], 6, t0=1, t1=1)))
    ov = w * .09
    def rf(cc, p):
        for r in range(5):
            for k in range(13):
                u = (k + .5 * (r % 2)) / 13; a0 = X - w / 2 - ov + u * (w + 2 * ov); d = abs(a0 - X) / (w / 2 + ov)
                yy = Y - h - w * .37 + d * (w * .36) + r * 13 - 8
                ink(x, [(a0 - 22, yy), (a0 - 6, yy + 16), (a0 + 14, yy + 6)], 4.4, a=.8)
    shape(x, [(X - w / 2 - ov, Y - h + 26, 1), (X - w / 2 - ov - 4, Y - h - 8, 1), (X - 8, Y - h - w * .41, 1), (X + 8, Y - h - w * .41, 1), (X + w / 2 + ov + 4, Y - h - 8, 1), (X + w / 2 + ov, Y - h + 26, 1), (X, Y - h - w * .27, 1)], roof, sh=12, rim=8, lw=5.4, inner=rf, n=2)


def ground(c, x, y0, base='#5a3138', far='#b4553a', seed=2):
    L = x.L; rs = random.Random(seed)
    c.drawRect(skia.Rect(-OX, y0, W + OX, H + OY), linear(0, y0, 0, H + 60, [far, base, '#22111f'], [0, .4, 1.]))
    for i in range(70):
        d = rs.random() ** 1.7; yy = y0 + 12 + d * (H - y0 + 60); l = 40 + 260 * d; xx = rs.uniform(-OX, W + OX)
        tone(x, [(xx, yy), (xx + l * .5, yy - 5 - 8 * d), (xx + l, yy), (xx + l * .5, yy + 5 + 10 * d)], mixc(base, far if rs.random() < .4 else '#22111f', rs.uniform(.3, .7)), .55)
    for i in range(26):
        d = rs.random() ** 1.4; yy = y0 + 20 + d * (H - y0); xx = rs.uniform(-OX, W + OX); l = 30 + 150 * d
        ink(x, [(xx, yy), (xx + l * .3, yy + 10 * d), (xx + l * .6, yy - 8 * d), (xx + l, yy + 6 * d)], 2 + 6 * d, a=.75)
    for i in range(46):
        d = rs.random() ** 1.5; yy = y0 + 18 + d * (H - y0 + 30); xx = rs.uniform(-OX, W + OX); r = 5 + 30 * d * rs.uniform(.4, 1)
        shape(x, [(xx - r, yy), (xx - r * .7, yy - r * .6), (xx, yy - r * .85), (xx + r * .8, yy - r * .5), (xx + r * 1.1, yy), (xx, yy + r * .3)], '#7a5a52', sh=r * .3, rim=r * .16, lw=1.6 + 3 * d)


def debris(x, X, Y, s, seed):
    rs = random.Random(seed)
    for i in range(5):
        a = rs.uniform(-.6, .6) + (math.pi if rs.random() < .5 else 0); l = rs.uniform(120, 230) * s; px, py = X + rs.uniform(-120, 120) * s, Y - rs.uniform(0, 46) * s; w = 18 * s
        dx, dy = math.cos(a) * l / 2, math.sin(a) * l / 2; nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
        shape(x, [(px - dx + nx, py - dy + ny, 1), (px + dx + nx, py + dy + ny, 1), (px + dx * 1.1, py + dy * 1.1, 1), (px + dx - nx, py + dy - ny, 1), (px - dx - nx, py - dy - ny, 1)], '#3c241f', sh=6, rim=4, lw=4, n=2, inner=lambda cc, p: ink(x, [(px - dx, py - dy), (px, py + 3), (px + dx, py + dy)], 3.5, a=.7))


def hut34(x, X, Y, w, h, face=1, seed=0, wall='#b99a7a', roof='#93432e', door=True, holes=True, lamp=False):
    """burning house in three-quarter view. (X,Y) = foot of the corner between front and side; face=1 -> side wall recedes to the right"""
    c, L = x.c, x.L; rs = random.Random(seed); f = face; sw = w * 1.15; up = .20
    fr = lambda u, v: (X - f * w * u, Y - h * v + w * u * .07)                        # front: u outwards, v up
    sd = lambda u, v: (X + f * sw * u, Y - h * v * (1 - up * u) - h * .10 * u)          # side: recedes
    def bricks(g, dark, nU):
        def q(cc, p):
            cc.drawRect(p.getBounds(), linear(0, Y - h * 1.5, 0, Y, [(L.shade(wall), dark), (L.shade(wall), .95)]))
            for r in range(11):
                for k in range(nU):
                    u0, v0 = (k + .5 * (r % 2)) / nU, r / 8
                    a, b, c_, d = g(u0, v0), g(u0 + .86 / nU, v0), g(u0 + .86 / nU, v0 + .1), g(u0, v0 + .1)
                    z = rs.random()
                    if z < .4: tone(x, [a + (1,), b + (1,), c_ + (1,), d + (1,)], L.shade(wall) if z < .25 else L.lit(wall), .34, n=2)
                    if z > .3: ink(x, [a, b], 3.2, a=.55); ink(x, [a, d], 2.8, a=.5)
        return q
    shape(x, [sd(0, 0) + (1,), sd(1, 0) + (1,), sd(1, 1) + (1,), sd(0, 1) + (1,)], wall, sh=0, lw=5.4, n=2, inner=bricks(sd, .85, 8))
    for u in (.3, .66):
        shape(x, [sd(u, .42) + (1,), sd(u + .15, .42) + (1,), sd(u + .15, .74) + (1,), sd(u, .74) + (1,)], '#ff9a3a', sh=0, lw=5, n=2, inner=lambda cc, p: cc.drawRect(p.getBounds(), linear(0, p.getBounds().top(), 0, p.getBounds().bottom(), [('#8a4418', 1.), ('#f0a050', 1.)] if lamp else [('#ff6a1f', 1.), ('#ffe08a', 1.)])))
        for k in (0, 1):
            e = u - .075 + k * .225
            shape(x, [sd(e, .40) + (1,), sd(e + .07, .40) + (1,), sd(e + .07, .76) + (1,), sd(e, .76) + (1,)], '#5a3424', sh=5, rim=3, lw=4.4, n=2)
    ap = fr(.5, 1.52)
    shape(x, [fr(0, 0) + (1,), fr(1, 0) + (1,), fr(1, 1) + (1,), ap + (1,), fr(0, 1) + (1,)], wall, sh=14, rim=8, lw=5.4, n=2, inner=bricks(fr, .25, 6))
    if door:
        d = [fr(.33, 0) + (1,), fr(.33, .5), fr(.40, .66), fr(.5, .70), fr(.60, .66), fr(.67, .5), fr(.67, 0) + (1,)]
        dc = [('#2a140c', 1.), ('#6a3416', 1.), ('#e0903a', 1.)] if lamp else [('#c9341a', 1.), ('#ff8a2a', 1.), ('#fff0a6', 1.)]   # lamp: a lived-in doorway, not a fire
        shape(x, d, '#ffb04a', sh=0, lw=6, inner=lambda cc, p: cc.drawRect(p.getBounds(), linear(0, p.getBounds().top(), 0, p.getBounds().bottom(), dc, [0, .45, 1])))
        for k in range(7):
            u = .30 + k * .066; v = .60 + .13 * math.sin(math.pi * k / 6)
            a = fr(u, v); shape(x, [(a[0] - 15, a[1] + 12, 1), (a[0] - 13, a[1] - 15, 1), (a[0] + 14, a[1] - 16, 1), (a[0] + 15, a[1] + 11, 1)], '#a98a70', sh=5, rim=3, lw=3.6, n=2)
        c0 = fr(.5, 1.12); shape(x, [(c0[0] + w * .07 * math.cos(q), c0[1] + w * .07 * math.sin(q)) for q in [math.tau * k / 10 for k in range(10)]], '#3a2016' if lamp else '#ff8a2a', sh=0, lw=5)
    # roof: far slope end, then the near slab with tiles
    bk = sd(1.06, 1); rg0, rg1 = ap, (ap[0] + f * sw * 1.02, ap[1] + h * .13)
    ev0, ev1 = (X - f * w * .02 + f * 10, Y - h * .93), (bk[0], bk[1] + h * .05)
    def tiles(cc, p):
        cc.drawRect(p.getBounds(), linear(0, p.getBounds().top(), 0, p.getBounds().bottom(), [(L.lit(roof), .25 * L.flick), (L.shade(roof), .8)]))
        for r in range(8):
            v = r / 7
            A_, B_ = (lerp(rg0[0], ev0[0], v), lerp(rg0[1], ev0[1], v)), (lerp(rg1[0], ev1[0], v), lerp(rg1[1], ev1[1], v))
            for k in range(13):
                u = (k + .5 * (r % 2)) / 13; a = (lerp(A_[0], B_[0], u), lerp(A_[1], B_[1], u)); b = (lerp(A_[0], B_[0], u + 1 / 13), lerp(A_[1], B_[1], u + 1 / 13))
                ink(x, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + h * .06), b], 4.6, a=.85)
                if rs.random() < .25: tone(x, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + h * .06), b], L.shade(roof) if rs.random() < .6 else L.lit(roof), .5)
        for k in range(3 if holes else 0):                                   # burned-through holes
            u, v = rs.uniform(.15, .85), rs.uniform(.25, .75); hx_ = lerp(lerp(rg0[0], rg1[0], u), lerp(ev0[0], ev1[0], u), v); hy_ = lerp(lerp(rg0[1], rg1[1], u), lerp(ev0[1], ev1[1], u), v)
            R = h * rs.uniform(.09, .16); q = [(hx_ + R * (1.3 if j % 2 else .75) * math.cos(j * .7), hy_ + R * (.8 if j % 2 else .5) * math.sin(j * .7)) + (1,) for j in range(9)]
            tone(x, q, L.ink, 1., n=3); tone(x, [(lerp(hx_, a_, .72), lerp(hy_, b_, .72), 1) for a_, b_, _ in q], '#ffb04a', 1., n=3)
    shape(x, [rg0 + (1,), rg1 + (1,), ev1 + (1,), ev0 + (1,)], roof, sh=0, rim=9, lw=5.6, n=2, inner=tiles)
    fe = fr(1.1, .9)
    shape(x, [(ap[0] - f * 4, ap[1] - 14, 1), (ap[0] + f * 22, ap[1] - 8, 1), (ev0[0] + f * 8, ev0[1] + 22, 1), (ev0[0] - f * 20, ev0[1] + 16, 1), (ap[0], ap[1] + 26, 1), (fe[0] + f * 10, fe[1] + 26, 1), (fe[0] - f * 14, fe[1] + 8, 1)], '#5a3424', sh=8, rim=6, lw=5, n=2)


def amphora(x, X, Y, s, fill='#a8562f', tilt=0):
    c = x.c; c.save(); c.translate(X, Y); c.rotate(tilt); c.scale(s, s)
    for k in (-1, 1): ink(x, [(k * 12, -104), (k * 40, -100), (k * 36, -70), (k * 26, -62)], 13, t0=.8, t1=.8)
    shape(x, [(-12, 0), (-24, -20), (-38, -56), (-26, -84), (-13, -98), (-19, -116), (19, -116), (13, -98), (26, -84), (38, -56), (24, -20), (12, 0)], fill, sh=11, rim=6, lw=4.6, inner=lambda cc, p: (tone(x, [(-50, -62), (50, -62), (50, -50), (-50, -50)], x.L.base('#2a1418'), n=2), tone(x, [(-50, -36), (50, -36), (50, -31), (-50, -31)], x.L.base('#2a1418'), n=2)))
    c.restore()


def cart(x, X, Y, s):
    c = x.c; c.save(); c.translate(X, Y); c.scale(s, s); c.rotate(-9)
    for k in range(5): shape(x, [(-150 + k * 62, -120, 1), (-92 + k * 62, -124, 1), (-92 + k * 62, -60, 1), (-150 + k * 62, -58, 1)], '#6a4028', sh=8, rim=5, lw=4.6, n=2, inner=lambda cc, p, k=k: ink(x, [(-130 + k * 62, -118), (-126 + k * 62, -60)], 3.6, a=.7))
    shape(x, [(-170, -66, 1), (300, -70, 1), (300, -46, 1), (-170, -40, 1)], '#4a2c1e', sh=7, rim=4, lw=4.6, n=2)
    for wx in (-70, 90):
        ring = [(wx + 62 * math.cos(a), -10 + 62 * math.sin(a)) for a in [math.tau * k / 16 for k in range(16)]]
        shape(x, ring, '#4a2c1e', sh=9, rim=5, lw=5)
        if x.mode == 'full':
            c.drawCircle(wx, -10, 44, P(x.L.shade('#2a1820')))
            for k in range(4):
                a = k * math.pi / 4 + .3; c.drawLine(wx - 46 * math.cos(a), -10 - 46 * math.sin(a), wx + 46 * math.cos(a), -10 + 46 * math.sin(a), stroke(x.L.ink, 15)); c.drawLine(wx - 46 * math.cos(a), -10 - 46 * math.sin(a), wx + 46 * math.cos(a), -10 + 46 * math.sin(a), stroke(x.L.base('#6a4028'), 8))
            c.drawCircle(wx, -10, 44, stroke(x.L.ink, 5))
        shape(x, [(wx + 14 * math.cos(a), -10 + 14 * math.sin(a)) for a in [math.tau * k / 8 for k in range(8)]], '#8a5a3a', sh=4, lw=4)
    c.restore()


def crag(x, pts, fill='#7a3a58', seed=0):
    L = x.L; rs = random.Random(seed)
    def q(cc, p):
        b = p.getBounds()
        cc.drawRect(b, linear(0, b.top(), 0, b.bottom(), [(L.lit(fill), .25), (L.shade(fill), .9)]))
        for i in range(30):
            a, t_ = rs.uniform(b.left(), b.right()), rs.uniform(b.top(), b.bottom()); l = rs.uniform(30, 110)
            tone(x, [(a, t_, 1), (a + l * .28, t_ + l * .2, 1), (a + l * .2, t_ + l, 1), (a - l * .1, t_ + l * .8, 1)], L.shade(fill), .5, n=2)
            ink(x, [(a, t_), (a + l * .1, t_ + l * .5), (a - l * .08, t_ + l)], 4, a=.6)
    shape(x, pts, fill, sh=14, rim=9, lw=4.6, inner=q)
