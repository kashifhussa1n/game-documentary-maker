k=open('ink2d.py',encoding='utf8').read()
a=k.index("def flame("); b=k.index("def embers(")
k=k[:a]+'''def tongue(x, y, w, h, t, ph, lean=0., tw=1.):
    """one S-bent tongue of fire; the bend travels upward"""
    L_, R_ = [], []; m = 9
    for i in range(m + 1):
        u = i / m
        bend = math.sin(t * 5.2 * tw + ph - u * 4.4) * w * .42 * u ** 1.15 + lean * h * u * u
        wd = w * .5 * (1 - u) ** .62 * (1 + .28 * math.sin(u * math.pi)) * (1 if u > .02 else .82)
        yy = y - h * u
        L_.append((x + bend - wd, yy)); R_.append((x + bend + wd, yy))
    return L_[:-1] + [(L_[-1][0], L_[-1][1], 1)] + R_[:-1][::-1] + [(x, y + w * .16)]


def flame(c, x, y, w, h, t, seed=0, cols=FIRE, n=4, lean=0., a=1.):
    """hand-drawn fire: overlapping curling tongues in hard colour bands"""
    T = []
    for i in range(n):
        u = (i + .5) / n; env = .45 + .55 * math.sin(math.pi * u); k = i + seed * 13
        hh = h * env * (.78 + .26 * noise(t * 2.1 + k * 7.1, k) + .08 * math.sin(t * 8 + k))
        T.append((x + (u - .5) * w * .74, w / n * (1.75 + .3 * _h(k)), hh, k * 2.1, .85 + .35 * _h(k + 3)))
    for cc, sw, shh in zip(cols, (1., .74, .5, .26), (1., .8, .58, .34)) if False else zip(cols, (1., .74, .5, .26), (1., .8, .58, .34)):
        p = skia.Path()
        for tx, tw_, th, ph, sp in T:
            p.addPath(path(spl(tongue(tx, y, tw_ * sw, th * shh, t, ph, lean, sp), True, 4)))
        p.setFillType(skia.PathFillType.kWinding)
        b = path(spl([(x - w * .5 * sw, y - h * .02), (x - w * .3 * sw, y - h * .16 * shh), (x + w * .3 * sw, y - h * .16 * shh), (x + w * .5 * sw, y - h * .02), (x + w * .3 * sw, y + h * .05), (x - w * .3 * sw, y + h * .05)], True, 5))
        c.drawPath(p, P(cc, a)); c.drawPath(b, P(cc, a))
    for i in range(3):                                             # licks that tear off
        q = (t * (.7 + .25 * _h(i + seed * 31)) + _h(i * 7 + seed)) % 1; gen = int(t * (.7 + .25 * _h(i + seed * 31)) + _h(i * 7 + seed))
        lx = x + (_h(gen * 3 + i + seed) - .5) * w * .5 + lean * h * q * .6; ly = y - h * (.62 + q * .5); r = w * .12 * (1 - q) * clamp(q * 9)
        if r > 1:
            c.drawPath(path(spl(tongue(lx, ly, r * 1.5, r * 3.4, t, i + gen, lean), True, 4)), P(cols[1], a))
            c.drawPath(path(spl(tongue(lx, ly, r * .8, r * 1.9, t, i + gen, lean), True, 4)), P(cols[2], a))


'''+k[b:]
a=k.index("def smoke("); b=k.index("def shaft(")
k=k[:a]+'''def smoke(c, x, y, t, seed=0, n=16, rise=520, r=90, cols=('#2a1526', '#4a2233', '#8a3a35'), drift=160, a=1., speed=.11):
    """billowing column: cauliflower puffs with a fire-lit belly, rolling as they climb"""
    Q = []
    for i in range(n):
        u = (t * speed + i / n + _h(i + seed * 17) * .03) % 1
        Q.append((u, x + drift * u * u + 34 * noise(i * 2.3 + t * .3, seed + i) * (.3 + u), y - rise * u, r * (.5 + 1.3 * u) * (.82 + .34 * _h(i * 9 + seed)) * sm(u * 7) , i))
    Q.sort(key=lambda p: -p[0])
    bb = skia.Rect(x - r * 5 - 60, y - rise - r * 4, x + abs(drift) + r * 5 + 60, y + r * 2)
    c.saveLayer(bb, skia.Paint(Alphaf=a))
    for u, px, py, pr, i in Q:
        if pr < 2: continue
        rot = i * 1.7 + t * .25 * (1 if i % 2 else -1)
        def puff(sc, ox, oy):
            q = []
            for j in range(40):
                th = math.tau * j / 40
                rr = pr * sc * (.84 + .16 * abs(math.sin(th * 3.5 + rot)) + .04 * math.sin(th * 2 + t * .8 + i))
                q.append((px + ox * pr + math.cos(th) * rr, py + oy * pr + math.sin(th) * rr * .88))
            return path(q)
        p = puff(1., 0, 0)
        c.drawPath(p, P(cols[0])); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        hot = clamp(1.15 - u * 1.3)
        c.drawPath(puff(.9, -.1, .22), P(mixc(cols[0], cols[1], .35 + .65 * hot)))
        c.drawPath(puff(.66, -.16, .48), P(mixc(cols[1], cols[2], hot)))
        c.restore()
    fp = linear(0, y - rise * 1.0, 0, y - rise * .35, [('#000000', 0.), ('#000000', 1.)]); fp.setBlendMode(skia.BlendMode.kDstIn)
    c.drawRect(bb, fp); c.restore()


'''+k[b:]
open('ink2d.py','w',encoding='utf8').write(k)

s=open('cast.py',encoding='utf8').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("el = ik(shl, hl, 150, 150, 1); er = ik(shr, hr, 150, 150, -1)",
"""def elbow(S, Hd, s):
        a, b = ik(S, Hd, 150, 150, 1), ik(S, Hd, 150, 150, -1)
        return max((a, b), key=lambda e: e[1]) if Hd[1] < S[1] - 10 else max((a, b), key=lambda e: s * e[0])
    el, er = elbow(shl, hl, -1), elbow(shr, hr, 1)""")
r("c.rotate(math.degrees(math.atan2(el[1] - shl[1], el[0] - shl[0])) - 90)","c.rotate(clamp(((math.degrees(math.atan2(el[1] - shl[1], el[0] - shl[0])) - 90 + 180) % 360 - 180) * .8, -20, 62))")
r("for k, (w, yy) in enumerate(((78, 66), (92, 30), (104, -8))):\n        sx, sy = shl[0] + (el[0] - shl[0]) * (yy + 10) / 260, shl[1] + (el[1] - shl[1]) * (yy + 10) / 260",
  "pa = math.radians(clamp(((math.degrees(math.atan2(el[1] - shl[1], el[0] - shl[0])) - 90 + 180) % 360 - 180) * .8, -20, 62) + 90)\n    for k, (w, yy) in enumerate(((78, 66), (92, 30), (104, -8))):\n        sx, sy = shl[0] + math.cos(pa) * yy * .9, shl[1] + math.sin(pa) * yy * .9")
r("(fx(ex + 60, 46), up + 12), (fx(ex - 60, 46), up + 12)], L.shade(ASH), .8)","(fx(ex + 60, 46), up + 7), (fx(ex - 60, 46), up + 7)], L.shade(ASH), .7)")
# back of the head: ears, skull planes, neck rolls
r("    shape(x, [(-74, -420 + b), (-70, -474 + b)","    for s in (-1, 1):\n        shape(x, [(s * 66, -446 + b), (s * 90, -452 + b), (s * 94, -428 + b), (s * 80, -402 + b), (s * 64, -404 + b)], ASH, sh=5, rim=4, lw=4)\n    shape(x, [(-74, -420 + b), (-70, -474 + b)")
r("ink(x, [(-30, -372), (0, -380), (30, -372)], 5), ink(x, [(-26, -386), (0, -392), (26, -386)], 4)))",
  "tone(x, [(10, -530), (80, -500), (90, -380), (30, -350), (50, -430)], L.shade(ASH), .7), tone(x, [(-80, -400), (-30, -388), (40, -388), (80, -400), (60, -350), (-60, -350)], L.shade(ASH), .6), ink(x, [(-34, -374), (0, -382), (34, -374)], 6), ink(x, [(-28, -390), (0, -397), (28, -390)], 5), ink(x, [(44, -480), (52, -450), (48, -426)], 5, a=.7), [cc.drawCircle(-10 + 17 * math.sin(i * 5.1), -430 - 60 * _hh(i), 1.8, P(L.shade(ASH_D), .7)) for i in range(9)]))")
open('cast.py','w',encoding='utf8').write(s)

s=open('sets.py',encoding='utf8').read()
r("q.offset(8 * s, -22 * s); q.setFillType(skia.PathFillType.kInverseWinding); c.drawPath(q, P(lit, a))","q.offset(4 * s, -9 * s); q.setFillType(skia.PathFillType.kInverseWinding); c.drawPath(q, P(lit, a * .8))")
r("pts += [(x + 300 * s, y + 18 * s), (x + 120 * s, y + 30 * s), (x - 60 * s, y + 20 * s), (x - 300 * s, y + 22 * s)]","pts += [(x + 330 * s, y + 10 * s), (x + 230 * s, y + 34 * s), (x + 130 * s, y + 18 * s), (x + 20 * s, y + 42 * s), (x - 90 * s, y + 20 * s), (x - 190 * s, y + 36 * s), (x - 330 * s, y + 12 * s)]")
s+='''

def hut34(x, X, Y, w, h, face=1, seed=0, wall='#b99a7a', roof='#93432e', door=True):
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
        shape(x, [sd(u, .42) + (1,), sd(u + .15, .42) + (1,), sd(u + .15, .74) + (1,), sd(u, .74) + (1,)], '#ff9a3a', sh=0, lw=5, n=2, inner=lambda cc, p: cc.drawRect(p.getBounds(), linear(0, p.getBounds().top(), 0, p.getBounds().bottom(), [('#ff6a1f', 1.), ('#ffe08a', 1.)])))
        for k in (0, 1):
            e = u - .075 + k * .225
            shape(x, [sd(e, .40) + (1,), sd(e + .07, .40) + (1,), sd(e + .07, .76) + (1,), sd(e, .76) + (1,)], '#5a3424', sh=5, rim=3, lw=4.4, n=2)
    ap = fr(.5, 1.52)
    shape(x, [fr(0, 0) + (1,), fr(1, 0) + (1,), fr(1, 1) + (1,), ap + (1,), fr(0, 1) + (1,)], wall, sh=14, rim=8, lw=5.4, n=2, inner=bricks(fr, .25, 6))
    if door:
        d = [fr(.33, 0) + (1,), fr(.33, .5), fr(.40, .66), fr(.5, .70), fr(.60, .66), fr(.67, .5), fr(.67, 0) + (1,)]
        shape(x, d, '#ffb04a', sh=0, lw=6, inner=lambda cc, p: cc.drawRect(p.getBounds(), linear(0, p.getBounds().top(), 0, p.getBounds().bottom(), [('#c9341a', 1.), ('#ff8a2a', 1.), ('#fff0a6', 1.)], [0, .45, 1])))
        for k in range(7):
            u = .30 + k * .066; v = .60 + .13 * math.sin(math.pi * k / 6)
            a = fr(u, v); shape(x, [(a[0] - 15, a[1] + 12, 1), (a[0] - 13, a[1] - 15, 1), (a[0] + 14, a[1] - 16, 1), (a[0] + 15, a[1] + 11, 1)], '#a98a70', sh=5, rim=3, lw=3.6, n=2)
        c0 = fr(.5, 1.12); shape(x, [(c0[0] + w * .07 * math.cos(q), c0[1] + w * .07 * math.sin(q)) for q in [math.tau * k / 10 for k in range(10)]], '#ff8a2a', sh=0, lw=5)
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
        for k in range(3):                                   # burned-through holes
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
'''
open('sets.py','w',encoding='utf8').write(s)

s=open('film.py',encoding='utf8').read()
a=s.index("        for i in range(8): column(x, 820"); b=s.index("    c.save(); cam(c, .3, X, Y, z, hr); putbig(c, cached('s1far'")
s=s[:a]+"""        crag(x, [(600, 820), (650, 640, 1), (700, 600), (720, 500, 1), (770, 440, 1), (1190, 436, 1), (1240, 520, 1), (1290, 590), (1330, 660, 1), (1400, 820)], '#8a4660', 3)
        for i in range(9): column(x, 800 + i * 45, 440, 24, 128, '#e8b48a', 3)
        shape(x, [(760, 300, 1), (1200, 300, 1), (1200, 268, 1), (980, 196, 1), (760, 268, 1)], '#e8b48a', sh=7, rim=5, lw=3.4, n=2); meander(x, 770, 276, 420, 18, '#5a2430')
        shape(x, [(745, 458, 1), (745, 438, 1), (1215, 438, 1), (1215, 458, 1)], '#e8b48a', sh=4, rim=3, lw=3.4, n=2)
        for a_, b_, s_ in ((610, 700, .5), (1330, 690, .55), (500, 720, .45), (1450, 715, .5)): hut(x, a_, b_, 190 * s_ * 1.4, 110 * s_ * 1.4, int(a_), fire=True)
"""+s[b:]
r("((880, 340), (1090, 330), (560, 560), (1420, 570))): flame(c, a, b, 70, 110,","((850, 262), (1100, 250), (980, 440), (610, 640), (1330, 630), (500, 680), (1450, 670))): flame(c, a, b, 74, 120,")
r("((930, 300), (560, 520), (1400, 540)))","((960, 230), (560, 600), (1390, 600)))")
a=s.index("        for X_, Y_, w, h, sd in"); b=s.index("    if boom > 0:                                               # roof")
s=s[:a]+"""        hut34(x, 560, 800, 170, 130, -1, 3); hut34(x, 1370, 800, 180, 135, 1, 4)
        hut34(x, 300, 880, 330, 250, -1, 1); hut34(x, 1640, 890, 350, 262, 1, 2)
        for a, b, s_ in ((700, 850, .55), (740, 858, .5), (1200, 852, .6), (455, 900, .85), (1500, 905, .9)): amphora(x, a, b, s_, '#a8562f', (a % 7) * 3 - 9)
    c.save(); cam(c, .55, X, Y, z, hr)
    for i, (a, b, r) in enumerate(((330, 560, 96), (1640, 540, 110), (610, 620, 56), (1330, 620, 60))): smoke(c, a, b, T, i, 18, 680, r, ('#24102a', '#4a2138', '#c0522f'), 220)
    putbig(c, cached('s1mid', lambda: big(mid)))
    for i, (a, b, w, h) in enumerate(((150, 560, 170, 240), (330, 560, 200, 300), (1560, 560, 190, 290), (1800, 560, 220, 320), (640, 660, 100, 150), (480, 680, 90, 140), (1300, 660, 110, 160), (1460, 680, 100, 150))):
        flame(c, a, b, w, h * (1 + (.7 * math.exp(-boom * 1.2) if boom > 0 and i in (2, 3) else 0)), T * 1.1 + i * 3, i, lean=.22)
        glow(c, a, b - h * .4, h * 1.4, '#ff6a1f', .17 * f)
"""+s[b:]
s=s.replace("1590 + math.cos(a) * v * tt, 560","1680 + math.cos(a) * v * tt, 540").replace("glow(c, 1590, 540, 900","glow(c, 1680, 540, 900")
r("ground(cc, x, 790); debris(x, 300, 930, 1.1, 3); debris(x, 1640, 940, 1.2, 4)","ground(cc, x, 800); cart(x, 420, 1010, .95); debris(x, 1480, 985, 1.1, 4); debris(x, 130, 960, 1., 5)")
# ground sits behind the houses' feet: draw it before them
g0=s.index("    # ground\n"); g1=s.index("    # hero, long shadow first")
gr=s[g0:g1]; s=s[:g0]+s[g1:]
m=s.index("    # mid houses")
s=s[:m]+gr+s[m:]
r("((330, 905), (1640, 915), (1560, 925))): flame(c, a, b, 90, 110,","((1450, 965), (1540, 972), (120, 940))): flame(c, a, b, 100, 130,")
r("column(x, 30, 1330, 190, 1500, '#6a4a4a')","column(x, -70, 1330, 170, 1500, '#6a4a4a')")
r("glow(c, a + dx, 620, 560, '#ff7a2a', .17 * flick(t, i))","glow(c, a + dx, 620, 560, '#ff7a2a', .09 * flick(t, i))")
r("court(c, t, X, Y, z, hr, 10, 'b')","court(c, t, X, Y, z, hr, 4.5, 'b')"); r("court(c, t, X, Y, z, hr, 8, 'c', -120)","court(c, t, X, Y, z, hr, 4, 'c', -120)"); r("hr - 1.5, 7, 'd')","hr - 1.5, 4, 'd')")
r("W // 2, H // 2, 1., 7); put(c, s, 0, 0, .5); c.restore()\n    def arch","W // 2, H // 2, 1., 4); put(c, s, 0, 0, .5); c.restore()\n    def arch")
r("Light('#b27a6c', '#54406e', '#ffb04e', '#1a0c1c', (-.6, -.7)), lw=5)\n        for i, a in enumerate((-160","Light('#a06a68', '#4c3a6c', '#ffb04e', '#1a0c1c', (-.6, -.7)), lw=5)\n        for i, a in enumerate((-160")
r("hl = (lerp(60, -300, q), lerp(150, -110, q)); hr_ = (lerp(-40, 300, q), lerp(210, -120, q))","hl = (lerp(60, -405, q), lerp(150, -150, q)); hr_ = (lerp(-40, 405, q), lerp(210, -160, q))")
r("(1.12, 1.15, back), (2.9, 1.0)","(1.12, 1.5, back), (2.9, 1.3)")
r("grain=.045","grain=.026")
open('film.py','w',encoding='utf8').write(s)
