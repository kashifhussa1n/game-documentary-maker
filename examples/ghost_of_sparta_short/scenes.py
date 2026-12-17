"""The Ghost of Sparta - second staging of the 62 s pilot (same script, audio, engine and characters).
python scenes.py stills | python scenes.py part I N | python scenes.py info"""
import sys, os, math, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'studio2d'))
from sets2 import *
import cast, cast2
from cast import _hh
import film as F
from film import cached, cam, flick, drift, person, full

FPS = 60
TIM = json.load(open(os.path.join(ROOT, 'projects', 'ghost_of_sparta', 'voice', 'timing.json')))
STARTS = [0.0, 3.32, 5.02, 8.72, 10.37, 11.43, 14.2, 18.21, 21.75, 25.3, 28.13, 30.3, 33.44, 36.44, 39.2, 41.24, 43.25, 46.74, 48.24, 50.18, 55.22, 57.26]
END = 61.86
TITLE = 59.585
FR = os.path.join(HERE, 'frames')
TAU = math.tau


# ------------------------------------------------------------------ helpers
def skin(kind, u=1.):
    """tan = mortal, ash = cursed; u blends tan -> ash"""
    if kind == 'tan': u = 0.
    elif kind == 'ash': u = 1.
    c = mixc(TAN, ASH, u); d = mixc(TAN_D, ASH_D, u)
    cast.SKN.c, cast.SKN.d = c, d
    p = mixc(c, '#a3161c', clamp(u * 1.6 - .6))
    cast.PAINT = cast2.PAINT = p


def words(b): return [w for w in TIM['words'] if w['b'] == b]


def mouth(T, b, amp=1.):
    """open amount from word timing, global time T"""
    for w in words(b):
        if w['s'] <= T < w['e']:
            u = (T - w['s']) / max(.05, w['e'] - w['s'])
            return amp * (.3 + .7 * abs(math.sin(u * math.pi * max(1, round((w['e'] - w['s']) / .2))))) * clamp((1 - u) * 5)
    return 0.


def shake(t, t0, k=26, d=5.):
    u = t - t0
    if u < 0: return 0., 0.
    e = k * math.exp(-u * d)
    return e * math.sin(u * 71), e * math.sin(u * 59 + 1.3)


def flash(c, t, t0, color='#fff4e0', a=.8, d=.18):
    u = (t - t0) / d
    if 0 <= u < 1: c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=col(color, a * (1 - u) ** 1.6), BlendMode=skia.BlendMode.kPlus))


def bg(c, cols, y0=0, y1=H, stops=None):
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), linear(0, y0, 0, y1, cols, stops))


def grade(left='#ffb060', right='#1a1450', a=.9, cx=960, cy=560, r=1050, dark=.85):
    return [(full(linear(0, 0, W, 0, [(left, a), (left, .1), (right, a)], [0, .45, 1.])), skia.BlendMode.kSoftLight, .95),
            (full(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(cx, cy), r, [col('#000000', 0), col('#100616', dark)], [.38, 1]))), skia.BlendMode.kMultiply, .9)]


def at(c, x, y, s, draw, L, lights=(), rot=0., sx=1., **k):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s)
    k.setdefault('outer', 8 / max(1., s * .7)); k.setdefault('lw', 4.2 / max(1., s * .55))
    person(c, L, draw, lights, **k); c.restore()


def inked(c, L, draw, lw=4.4, outer=8):
    both(c, L, draw, outer, lw)


def shadow(c, x, y, rx, ry, a=.55):
    p = P('#07030a', a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), p)


def fires(c, t, xs, y, w, h, blur=10, seed=40):
    im = layer(lambda cc: (cc.scale(.5, .5), [flame(cc, a, y, w * (.8 + .4 * ((i * 7) % 3) / 2), h * (.75 + .5 * ((i * 5) % 4) / 3), t * 1.2 + i * .7, seed + i) for i, a in enumerate(xs)]), W // 2, H // 2, 1., blur * .5)
    put(c, im, 0, 0, .5)


def burst(c, x, y, u, n=18, r=420, color='#fff0c0', w=13):
    if not 0 <= u < 1: return
    x_ = Ctx(c, Light(ink=color))
    for i in range(n):
        a = TAU * (i + .5 * math.sin(i * 7.1)) / n; r0 = r * (.15 + .85 * sm(u)); r1 = r0 + r * .55 * (1 - u)
        ink(x_, [(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * (r0 + r1) / 2, y + math.sin(a) * (r0 + r1) / 2), (x + math.cos(a) * r1, y + math.sin(a) * r1)], w * (1 - u), n=2)
    glow(c, x, y, r * .8, color, .8 * (1 - u))


def rain(c, t, a=.28):
    streaks(c, t, 70, 3400, '#aabce0', a, -500, H + 500, 3, -68)


def sword(x, px, py, ang, L_=330):
    """plain spartan sword, grip at (px,py), blade along +x"""
    c = x.c
    c.save(); c.translate(px, py); c.rotate(math.degrees(ang))
    shape(x, [(30, -19, 1), (L_ * .72, -25), (L_, 0, 1), (L_ * .72, 25), (30, 19, 1)], '#c4c6d4', sh=9, rim=6, lw=4.4, inner=lambda cc, p: ink(x, [(40, 0), (L_ * .5, 0), (L_ * .88, 0)], 4))
    shape(x, [(16, -52), (36, -48), (36, 48), (16, 52)], '#d19a3e', sh=8, rim=4, lw=4.4)
    shape(x, [(-52, -12), (18, -13), (18, 13), (-52, 12)], '#3b2217', sh=6, lw=4)
    c.drawCircle(-60, 0, 17, P(x.L.base('#d19a3e'))); c.drawCircle(-60, 0, 17, stroke(x.L.ink, 4))
    c.restore()


def star(c, x, y, u, r=190):
    if not 0 <= u < 1: return
    k = math.sin(math.pi * u) ** .7; glow(c, x, y, r * k, '#fff4c8', .8 * k)
    for ang, l in ((0, 1.), (90, 1.), (45, .45), (135, .45)):
        c.save(); c.translate(x, y); c.rotate(ang + u * 40); c.drawPath(path([(-r * l * k, 0), (0, -9 * k), (r * l * k, 0), (0, 9 * k)]), P('#ffffff')); c.restore()


# ------------------------------------------------------------------ s01 the hand
def s01(c, t, d):
    skin('ash'); f = flick(t, 1)
    close = kf(t, (0, .02), (1.1, .1), (1.9, 0.), (2.3, 1., sm5))
    hx, hy, hr = drift(t, 1., 1); qx, qy = shake(t, 2.3, 30)
    z = 1 + .035 * t + .07 * kf(t, (2.25, 0), (2.4, 1, back))
    bg(c, ['#0d0716', '#2c0f22', '#7a2418', '#d1581f'], 0, H, [0, .45, .82, 1])
    c.save(); cam(c, .4, hx, hy, z, hr); fires(c, t, (120, 520, 1450, 1840), 1230, 380, 620, 26, 11); smoke(c, 1500, 1000, t, 3, 10, 800, 130, a=.7); c.restore()
    L = Light(mixc('#bc9c9c', '#d4b0a4', f), '#4a386e', '#ff9c46', '#150b16', (-.5, -.85), 1., f)
    def arm(x):
        ex, ey = -420, 640
        wx, wy = 40 - 14 * close, 20 - 10 * close
        forearm(x, (ex, ey), (wx, wy), 250, 150, cast.SKN.c, burn=.35 + .1 * math.sin(t * 5), chains=.62, t=t)
        hand_(x, wx - 6, wy + 4, -.62 - .06 * close + .02 * math.sin(t * 2.1), 1.9,
              tuple(clamp(close * 1.25 - .08 * i) * .98 + .06 * (1 - close) * (1 + math.sin(t * 2 + i)) for i in (3, 2, 1, 0)), .1 + .8 * close, cast.SKN.c)
    c.save(); cam(c, 1., hx + qx, hy + qy, z, hr)
    at(c, 920, 600, 1.12, arm, L, grade('#ff9a50', '#201a60', .9, 1000, 520, 1000), outer=9, lw=4.6)
    c.restore()
    burst(c, 1130, 440, (t - 2.3) / .4, 18, 430, '#ff9a50', 9)
    ash(c, t, 70, 5, 70, 60, 6); embers(c, t, 40, 8, speed=190, wind=50, size=4)
    flash(c, t, 2.3, '#ff9a50', .18)
    if t < .5: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', 1 - sm(t / .5)))


# ------------------------------------------------------------------ s02 the face
def s02(c, t, d):
    skin('ash'); f = flick(t, 2); hx, hy, hr = drift(t, .7, 2)
    z = 1.0 + .07 * t + .06 * kf(t, (.66, 0), (.8, 1, back))
    bg(c, ['#0c0a1c', '#1c1436', '#4a1c34', '#9a3a24'])
    c.save(); cam(c, .3, hx, hy, z, hr); fires(c, t, (1500, 1790, 2050), 1200, 420, 800, 34, 21); smoke(c, 260, 1150, t, 6, 12, 1000, 130, ('#17102a', '#2a1c42', '#4a2c4a')); c.restore()
    L = Light(mixc('#d8c8d0', '#f0dcd4', f), '#4a4080', '#ff9a48', '#120a18', (-.85, -.4), 1., f)
    c.save(); cam(c, 1., hx, hy, z, hr)
    at(c, 900, 625, 3.3, lambda x: warrior_head(x, t, turn=kf(t, (0, .42), (.9, .08)), nod=kf(t, (0, .35), (.8, 0)), angry=kf(t, (0, .45), (.66, .5), (.86, .95, back)),
                                                lid=kf(t, (0, .28), (.5, .34), (.62, .05), (.84, 1.05, back)), look=(kf(t, (0, -.25), (.9, .05)), 0), wind=.45, hot=0.),
       L, grade('#7a8ae0', '#ff7a30', .85, 940, 520, 1050), outer=4, lw=2.4, rimc='#ff9a48', rimd=(-9, 0), rima=.7)
    c.restore()
    ash(c, t * 1.2 + 3, 55, 12, 90, -30, 7); embers(c, t, 18, 30, speed=130, wind=-70, size=4)


# ------------------------------------------------------------------ marching ground
def march_ground():
    def d(cc):
        x = Ctx(cc, Light('#ffffff', '#8a6a8a', '#ffe9b0', '#2a1820', (-.6, -.7)), lw=3.4)
        cc.drawRect(skia.Rect(0, 700, W, H), linear(0, 700, 0, H, ['#d8a864', '#9a6c3a', '#4a2c24'], [0, .45, 1]))
        rs = random.Random(5)
        for i in range(130):
            q = rs.random() ** 1.5; yy = 716 + q * 360; xx = rs.uniform(0, W); r = 4 + 30 * q * rs.uniform(.4, 1)
            for o in (-W, 0, W):
                if i % 3 == 0:
                    for k in range(5): tone(x, [(xx + o + (k - 2) * r * .4, yy, 1), (xx + o + (k - 2) * r * .4 + r * .35, yy, 1), (xx + o + (k - 2) * r, yy - r * rs.uniform(1.0, 1.8), 1)], '#6a5a2a', .95, n=2)
                elif i % 3 == 1:
                    shape(x, [(xx + o - r, yy), (xx + o - r * .6, yy - r * .55), (xx + o + r * .2, yy - r * .7), (xx + o + r, yy - r * .2), (xx + o + r * .6, yy + r * .2)], '#a88a6a', sh=r * .3, rim=r * .2, lw=1.5 + 2.5 * q)
                else:
                    ink(x, [(xx + o, yy), (xx + o + r * 2, yy - r * .3), (xx + o + r * 4, yy + r * .1)], 2 + q * 5, a=.55)
    return layer(d)


def scroll(c, im, off):
    o = -(off % W); c.drawImage(im, o, 0); c.drawImage(im, o + W - 1, 0)


def wrapped(c, st, off, y, a=1.):
    w = st[0].width() - 200
    o = -(off % w) - 130
    while o < W:
        row(c, st, o, y, a); o += w


def s03(c, t, d):
    skin('tan'); f = flick(t, 3); hx, hy, hr = drift(t, .7, 3)
    z = kf(t, (0, 1.12), (d, 1.0), ease=lambda u: u)
    plain(F, c, t, -90 + 40 * t + hx, hy, z, hr, 'day', 2.5, 'm', 640)
    la = Light('#d8cbc8', '#8a86ac', '#ffe0a8', '#3a2a3a', (-.6, -.7))
    lb = Light('#ffffff', '#8a72a0', '#ffe9b0', '#241420', (-.6, -.7))
    r1 = strip(F, 'm1', small_soldier, 26, 110, .62, la, 3)
    r2 = strip(F, 'm2', small_soldier, 18, 140, .98, lb, 9)
    c.save(); cam(c, .7, hx, hy, z, hr)
    scroll(c, cached('mg', march_ground), 300 * t)
    bob = lambda ph: -9 * abs(math.sin(math.pi * (t * 2.24 + ph)))
    wrapped(c, r1, 110 * t, 745 + bob(.3)); wrapped(c, r2, 205 * t + 400, 860 + bob(.65))
    c.restore()
    wp = walk_pose(t * 1.12 - .056)
    S = 1.38
    c.save(); cam(c, 1., hx, hy, z, hr)
    shadow(c, 980, 1022, 230, 26)
    at(c, 960, 1020, S, lambda x: warrior_side(x, t, head=dict(angry=.55, lid=.9), wind=.75, armor='young', **wp), lb,
       [(full(linear(0, 0, W, H, [('#ffe0a0', .9), ('#ffe0a0', 0), ('#2a2a70', .7)], [0, .5, 1])), skia.BlendMode.kSoftLight, .8)], rimc='#fff0c0', rimd=(-6, -3), rima=.6)
    for k in range(9):
        tk = .05 + .446 * k
        dust(c, 1090 - 300 * max(0, t - tk), 1020, (t - tk) / .55, k * 3, .75, '#e8c890', 6)
    wrapped(c, strip(F, 'm3', small_soldier, 5, 640, 1.9, Light('#6a5668', '#5a4a7a', '#ffd090', '#160c14', (-.6, -.7)), 14, 420), 520 * t + 250, 1560 + 2 * bob(.1))
    c.restore()
    streaks(c, t, 10, 900, '#ffe8c0', .18, 780, 1060, 4)
    embers(c, t, 26, 4, speed=24, wind=-260, size=2.6, color='#ffe8b8', a=.7)


# ------------------------------------------------------------------ s04 undefeated
def s04(c, t, d):
    skin('tan'); hx, hy, hr = drift(t, .5, 4); z = 1 + .06 * t + .05 * (1 - sm(t / .22))
    bg(c, ['#2c3468', '#a8486a', '#f48a3e', '#ffd470'], 0, 900, [0, .4, .75, 1])
    c.save(); cam(c, .15, hx, hy, z, hr)
    glow(c, 960, 690, 640, '#fff0b0', .8); c.drawCircle(960, 720, 250, P('#fff0bc'))
    for i in range(14):
        a = math.pi + math.pi * (i + .5) / 14 + .03 * math.sin(t + i); shaft(c, 960, 720, 960 + math.cos(a) * 1500, 720 + math.sin(a) * 1500, 14, 130, '#ffe0a0', .2)
    c.restore()
    back_ = Light('#7a4658', '#5a3a6a', '#ffc060', '#1c0c18', (0, -1))
    st = strip(F, 'v1', small_soldier, 22, 108, .85, back_, 17)
    st2 = strip(F, 'v2', small_soldier, 16, 138, 1.25, Light('#52304a', '#4a2c5a', '#ffb050', '#14080f', (0, -1)), 23)
    c.save(); cam(c, .45, hx, hy, z, hr)
    cheer = lambda p: -22 * abs(math.sin(math.pi * (t * 2.6 + p))) * sm(t / .3)
    row(c, st, -330, 905 + cheer(0)); row(c, st2, -260, 1080 + cheer(.45)); c.restore()
    L = Light('#e8c0a8', '#6a4474', '#ffd470', '#170b14', (.1, -1), 1.)
    lift = kf(t, (0, 0), (.42, 1, back))
    hand = (330 - 20 * (1 - lift), lerp(140, -300, lift))
    def hero(x):
        sword(x, hand[0], hand[1], lerp(-.7, -1.32, lift), 360)
        warrior(x, t, hl=(-230, 250), hr=hand, head=dict(turn=-.1, nod=-.25, angry=.7, lid=.8, look=(0, -.1)), wind=.8)
    c.save(); cam(c, 1., hx, hy, z, hr)
    at(c, 860, 750, .98, hero, L, [(full(radial(960, 560, 900, '#ffe0a0', .0, '#1a0c30', .85)), skia.BlendMode.kSoftLight, 1.)], rimc='#ffe090', rimd=(0, 8), rima=.8)
    c.restore()
    tipx, tipy = 860 + .98 * (hand[0] + 340 * math.cos(-1.32)), 750 + .98 * (hand[1] + 340 * math.sin(-1.32))
    star(c, tipx, tipy, (t - .9) / .55, 260)
    embers(c, t, 34, 9, speed=90, wind=30, size=3.5, color='#ffe090')


# ------------------------------------------------------------------ s05 "uh... captain?"
def s05(c, t, d):
    skin('tan'); hx, hy, hr = drift(t, 1.6, 5); z = 1.03 + .09 * sm(t / d)
    plain(F, c, t, 130 + hx, 20 + hy, z * 1.12, hr, 'dusk', 7, 'q', 600)
    st = strip(F, 'q1', small_soldier, 20, 130, 1.1, Light('#a87878', '#6a4a7a', '#ffc080', '#2a1420', (.5, -.8)), 31)
    c.save(); cam(c, .5, hx, hy, z, hr); im = cached('q1b', lambda: layer(lambda cc: row(cc, st, -300, 960), W, H, 1., 6)); put(c, im, 0, 0); c.restore()
    L = Light('#ffe0cc', '#745490', '#ffb060', '#1c0e16', (.7, -.7))
    pt = kf(t, (0, 0), (.16, 0), (.42, 1, back))
    tremble = 3.5 * math.sin(t * 46) * pt
    c.save(); cam(c, 1., hx, hy, z, hr)
    at(c, 1190 + tremble, 750, 1.45, lambda x: soldier(x, t, turn=-.75, lid=1.25, o=mouth(STARTS[4] + t, 'b04', .85) + .12 * pt, fear=1., look=(-.8, -.25), nod=-.12,
                                                       tilt=-6 * pt, hand=(lerp(-120, -420, pt), lerp(230, -140, pt)), point=pt, wind=.6),
       L, grade('#6a6ad0', '#ffb060', .7, 1080, 520, 1100, .65), rimc='#ffc070', rimd=(-6, -2), rima=.5)
    c.restore()
    if .9 < t:
        u = clamp((t - .9) / .15)
        c.save(); c.translate(1480, 300 + 40 * sm((t - .9) / .16)); p = path(spl([(0, -50, 1), (24, 0), (22, 26), (0, 38), (-22, 26), (-24, 0)], True, 6)); c.drawPath(p, P('#a8e0f8', u)); c.drawPath(p, stroke('#1c0e16', 5, u)); c.restore()
    says(c, 'SOLDIER', 'Uh... Captain?', t - .12, d - .12, '#ffc060')


# ------------------------------------------------------------------ s06 ten thousand
def s06(c, t, d):
    skin('tan'); hx, hy, hr = drift(t, .8, 6); qx, qy = shake(t, 1.35, 34, 4.5)
    z = kf(t, (0, 1.2), (1.3, 1.02), (d, 1.0))
    hx += qx + 2.5 * math.sin(t * 38) * clamp(t); hy += qy
    plain(F, c, t, hx, hy + kf(t, (0, 50), (1.5, -10)), z, hr, 'storm', 0, 'h', 560)
    c.save(); cam(c, .55, hx, hy, z, hr)
    for i in range(7):
        u = (t - .1 - .13 * i) / .3
        if u <= 0: continue
        s = .27 + .035 * i + .019 * i * i
        L = Light(mixc('#d0786a', '#a8606a', i / 6), '#64386a', mixc('#ff8a4a', '#ffb060', i / 6), mixc('#4a1c24', '#14080e', i / 6), (0, -1))
        st = strip(F, 'b%d' % i, small_barb, int(2500 / (104 * s)) + 1, 104, s, L, 40 + i)
        y = 585 + 26 * i + 19 * i * i
        rise = back(clamp(u), 1.4)
        jump = -(5 + 3 * i) * abs(math.sin(math.pi * (t * 2.2 + i * .37)))
        row(c, st, -330 - (i % 2) * 55 - 14 * i * t, y + (1 - rise) * (90 + 30 * i) + jump, clamp(u * 2.5))
        dust(c, 300 + (i * 397) % 1400, y, u / 2.2, i * 11, .5 + .16 * i, '#8a4a3a', 7)
    c.restore()
    if 1.35 < t: c.drawRect(skia.Rect(0, 0, W, H), P('#16040a', .28 * clamp((t - 1.35) / .15)))
    card(c, '10,000', t - 1.35, 480, 380, '#ffe8c0')
    if t > 1.7: card(c, 'BARBARIANS', t - 1.75, 620, 110, '#ff9a5a')
    embers(c, t, 50, 61, speed=130, wind=-220, size=3.5)
    flash(c, t, 1.35, '#ff7a3a', .55)


# ------------------------------------------------------------------ s07 the axe
def s07(c, t, d):
    skin('tan'); f = flick(t, 7); hx, hy, hr = drift(t, .7, 7); qx, qy = shake(t, 2.08, 18, 4)
    z = 1.0 + .028 * t + .05 * kf(t, (1.9, 0), (2.15, 1, back))
    hx += qx; hy += qy
    vortex(c, t * .6, hx, hy - 20, z, hr, F, .8, 1240, 260)
    st = strip(F, 'k1', small_barb, 24, 105, .72, Light('#4a2430', '#3a2048', '#ff7a40', '#10060c', (0, -1)), 71)
    c.save(); cam(c, .45, hx, hy, z, hr); row(c, st, -300, 800)
    c.drawRect(skia.Rect(-400, 790, W + 400, H + 400), linear(0, 790, 0, H, ['#3a161c', '#12070e'])); c.restore()
    up = kf(t, (0, 0.), (1.45, .06), (1.7, -.1), (2.08, 1., back))
    axe = (lerp(360, 340, up) + 3 * math.sin(t * 30) * clamp((t - 2.2) * 2), lerp(160, -235, up))
    LK = Light(mixc('#c89088', '#e0a490', f), '#4a2e62', '#ff8a3a', '#14080e', (.2, -1), 1., f)
    c.save(); cam(c, .75, hx, hy, z, hr)
    at(c, 1270, 650, .93, lambda x: king(x, t, o=kf(t, (1.8, 0), (2.15, .9, back)) + .2 * max(0, math.sin(t * 9)) * (t < 1.2), grin=1., look=(.8, .7), axe=axe, axe_a=lerp(-1.25, -.22, up), tilt=-4 - 5 * up, hl=(-330, 250)),
       LK, grade('#ff7a40', '#24185a', .85, 1250, 420, 1100), rimc='#ff8a3a', rimd=(0, 7), rima=.65, sx=-1)
    c.restore()
    LH = Light('#c8a8b0', '#44306a', '#ff9a50', '#12070e', (.8, -.6), 1., f)
    lift = kf(t, (2.35, 0), (3.2, 1))
    br = math.sin(t * 5.6)
    def beaten(x):
        warrior_side(x, t, hip=(-20, -150 + 4 * br), lean=34 - 12 * lift, nod=30 - 40 * lift, fa=(130, 0), fb=(-210, -14), ha=(150, -62), hb=(80, -52),
                     head=dict(angry=lerp(.25, 1., lift), lid=lerp(.25, 1., lift), o=.2 * max(0, br)), wind=.5, armor='young', toe=(0, 52))
    c.save(); cam(c, 1., hx, hy, z, hr)
    shadow(c, 520, 1030, 330, 34, .7)
    at(c, 520, 1025, 1.36, beaten, LH, [(full(linear(0, 0, W, 0, [('#101040', .85), ('#101040', .3), ('#ff8a40', .9)], [0, .3, .65])), skia.BlendMode.kSoftLight, .9)], rimc='#ff9a50', rimd=(7, -4), rima=.8)
    c.save(); c.translate(235, 1000); c.rotate(-8); inked(c, LH, lambda x: sword(x, 0, 0, .05, 270)); c.restore()
    c.restore()
    embers(c, t, 36, 77, speed=100, wind=-130, size=3.4)
    flash(c, t, 2.08, '#ffd0a0', .4)
    c.drawRect(skia.Rect(0, 0, W, 46 * sm(t / .5)), P('#000000')); c.drawRect(skia.Rect(0, H - 46 * sm(t / .5), W, H), P('#000000'))


# ------------------------------------------------------------------ s08 the plea
def s08(c, t, d):
    skin('tan'); T = STARTS[7] + t; ww = words('b07')
    strikes = [TIM['beats']['b07'][0] - STARTS[7]] + [ww[i]['s'] - STARTS[7] for i in (1, 4, 6)]
    last = max([s for s in strikes if s <= t], default=-9); k = math.exp(-(t - last) * 7)
    qx, qy = shake(t, last, 20, 7); hx, hy, hr = drift(t, 1.2, 8); hx += qx; hy += qy
    z = kf(t, (0, 1.16), (d, 1.0), ease=lambda u: u)
    plain(F, c, t * 1.6, hx, hy - 30, z, hr - 2.5, 'storm', 1.5, 'p8', 780)
    c.save(); cam(c, .2, hx, hy, z, hr)
    for i, s in enumerate(strikes):
        u = t - s
        if 0 <= u < .34:
            bx = (330, 1590, 560, 1380)[i]; bolt(c, bx + (180 if bx < 960 else -180), -200, bx, 800, t, i + 2, 1 - u / .34, 12 + 3 * i)
            glow(c, bx, 780, 460, '#ffd0a0', .7 * (1 - u / .34))
    c.restore()
    o = mouth(T, 'b07', 1.)
    L = Light(mixc('#a888a0', '#ffe8dc', clamp(k * 1.2)), '#40306e', mixc('#ff8a40', '#e8f0ff', clamp(k * 1.5)), '#120810', (-.3, -1), 1.)
    spread = kf(t, (0, 0), (1.55, .1), (2.0, 1, back))
    def hero(x):
        warrior(x, t, hl=(lerp(-280, -420, spread), lerp(230, -60, spread)), hr=(lerp(250, 420, spread), lerp(240, -60, spread)),
                head=dict(turn=.12 * math.sin(t * 1.7), nod=-.85, angry=.85, lid=1.05, look=(0, -.8), o=o, sad=.25), hy=-6, tilt=-3, wind=1.1)
    c.save(); cam(c, 1., hx, hy, z, hr - 1)
    at(c, 960, 730 - 14 * spread, 1.12, hero, L, grade('#8090e0', '#ff7a40', .8, 960, 480, 1000, .8), rimc='#dce8ff', rimd=(3, 8), rima=.35 + .55 * k)
    c.restore()
    rain(c, t, .3 + .2 * k)
    for s in strikes: flash(c, t, s, '#cfe0ff', .5, .16)
    says(c, 'KRATOS', 'Ares! Destroy my enemies!', t - strikes[0], 1.5, '#ff9a5a')
    says(c, 'KRATOS', 'And my life is yours!', t - (ww[4]['s'] - STARTS[7]), d - (ww[4]['s'] - STARTS[7]), '#ff9a5a')


# ------------------------------------------------------------------ s09 the god answers
def s09(c, t, d):
    T = STARTS[8] + t; yes = TIM['beats']['b09'][0] - STARTS[8]
    hx, hy, hr = drift(t, .8, 9); qx, qy = shake(t, yes, 30, 3.2); hx += qx; hy += qy
    z = 1 + .03 * t + .09 * kf(t, (yes - .05, 0), (yes + .12, 1, back))
    vortex(c, t, hx, hy, z, hr, F, kf(t, (0, .45), (1.2, .85), (yes, .85), (yes + .15, 1.15)), 960, 420, .6)
    emerge = kf(t, (0, 0), (1.25, 1, sm5))
    o = max(mouth(T, 'b09', 1.), kf(t, (yes, 0), (yes + .12, .8), (yes + .75, .5), (yes + 1.1, .15)))
    L = Light(mixc('#7a3a48', '#ffd0b0', emerge), '#3a1c4a', '#ffb040', '#14060c', (.1, 1), 1.)
    c.save(); cam(c, .6, hx, hy, z, hr)
    for s in (-1, 1): bolt(c, 960 + s * 880, -150, 960 + s * 520, 760, t * .8, 5 + s, (.55 if (int(t * 7) + s) % 4 == 0 else 0.) + kf(t, (yes, 0), (yes + .01, 1), (yes + .5, 0)))
    c.restore()
    c.save(); cam(c, .85, hx, hy, z, hr)
    at(c, 960, lerp(900, 455, emerge), lerp(1.05, 1.34, emerge), lambda x: ares(x, t, o=o, eyes=kf(t, (0, .1), (.7, .2), (.95, 1.2, back)), angry=.8),
       L, [(full(linear(0, 120, 0, H, [('#ff8a30', 0), ('#3a0c20', .35), ('#14040c', 1.)], [0, .65, 1])), skia.BlendMode.kSrcOver, .9)], rimc='#ffb040', rimd=(0, -8), rima=.5)
    c.restore()
    c.save(); cam(c, 1.1, hx, hy, z, hr)
    for i in range(3): smoke(c, 150 + i * 810, 1260, t * 1.4 + i, 20 + i, 11, 420, 150, ('#1a0a18', '#42162a', '#a83a2a'), 120 if i else -120)
    skin('tan')
    at(c, 400, 1062, .86, lambda x: warrior_back(x, t, wind=1.1, blades=False), Light('#4a2430', '#2a1440', '#ff9a40', '#0c0408', (.6, -.8)), rimc='#ffb050', rimd=(7, -5), rima=.9)
    c.restore()
    embers(c, t, 55, 91, speed=240, wind=30, size=4)
    flash(c, t, yes, '#ffb060', .55, .3)
    says(c, 'ARES', 'Yes.', t - yes, d - yes, '#ff5a3a')


# ------------------------------------------------------------------ s10 the blades
def s10(c, t, d):
    skin('tan'); f = flick(t, 10); hx, hy, hr = drift(t, 1., 10)
    qx, qy = shake(t, .78, 46, 6); hx += qx; hy += qy
    burn = sm((t - 1.5) / .9)
    if burn > 0: hx += 5 * burn * math.sin(t * 83); hy += 5 * burn * math.sin(t * 97)
    z = 1.0 + .03 * t + .08 * kf(t, (1.45, 0), (2.7, 1))
    bg(c, ['#0a0510', '#240a18', '#5a1418', '#a83018'])
    c.save(); cam(c, .3, hx, hy, z, hr)
    glow(c, 960, 380, 900, '#ff5a20', .22 + .35 * burn)
    fires(c, t, (80, 480, 960, 1440, 1850), 1260, 360, 380 + 380 * burn, 24, 101)
    c.restore()
    L = Light(mixc('#d8a090', '#ffc0a0', f), '#4c2a62', '#ff8a30', '#140810', (0, -1), 1., f)
    fly = clamp(t / .78); e = fly ** 2.1
    grip = kf(t, (.74, 0), (.82, 1, back))
    c.save(); cam(c, 1., hx, hy, z, hr)
    for s in (-1, 1):
        hand = (960 + s * (430 + 24 * (1 - grip)), 640 - 16 * grip - 34 * burn)
        elbow = (960 + s * 200, 1260)
        bx, by = lerp(960 + s * 90, hand[0], e), lerp(-420, hand[1], e)
        spin = (1 - e) * 11 * s
        final = -math.pi / 2 + s * .5
        def chainf(x, s=s, bx=bx, by=by):
            sag = math.sin(t * 9 + s) * 60 * (1 - .6 * burn)
            chain_links(x, [(bx - 40 * s * (1 - e), by + 40), (960 + s * (620 + sag), lerp(-100, 460, e) + 40 * (1 - grip)), (960 + s * (690 - sag * .5), 860), (elbow[0] + s * 90, 1060), elbow], 19)
        def art(x, s=s, hand=hand, elbow=elbow, bx=bx, by=by, spin=spin, final=final):
            chainf(x)
            blade(x, bx, by, final + spin, 1.12, .35 + .65 * max(burn, math.exp(-abs(t - .78) * 5)), t=t)
            forearm(x, elbow, hand, 290, 170, cast.SKN.c, burn=burn, chains=clamp((t - 1.5) / 1.0), t=t)
            ang = math.atan2(hand[1] - elbow[1], hand[0] - elbow[0])
            hand_(x, hand[0] - 8 * math.cos(ang), hand[1] - 8 * math.sin(ang), ang + .1 * s * (1 - grip), 1.55, (grip,) * 4, .15 + .8 * grip, cast.SKN.c, flip=s)
        if fly < 1:
            for g in (1, 2, 3):
                ee = max(0, fly - .05 * g) ** 2.1
                glow(c, lerp(960 + s * 90, hand[0], ee), lerp(-420, hand[1], ee), 150 - 30 * g, '#ff7a2a', .5)
        at(c, 0, 0, 1., art, L, grade('#ff8a40', '#2a1858', .75, 960, 560, 1100, .7), outer=9, lw=4.8)
        burst(c, hand[0], hand[1], (t - .78) / .4, 16, 360, '#ffe0a0', 15)
        if burn > 0: flame(c, lerp(elbow[0], hand[0], .62), lerp(elbow[1], hand[1], .62) + 60, 150 * burn, 330 * burn, t * 1.7 + s, 110 + s, a=.55)
    c.restore()
    embers(c, t, int(20 + 80 * burn), 103, speed=220 + 260 * burn, wind=20, size=4)
    flash(c, t, .78, '#fff0d0', .75); flash(c, t, 1.5, '#ff6a20', .45, .35)


# ------------------------------------------------------------------ s11 the scream
def s11(c, t, d):
    skin('tan'); f = flick(t, 11); ig = kf(t, (.42, 0), (.58, 1, back))
    hx, hy, hr = drift(t, 1., 11); k = kf(t, (0, .25), (.45, .5), (.58, 1.4), (d, .75))
    hx += 12 * k * math.sin(t * 67); hy += 11 * k * math.sin(t * 79)
    z = 1.0 + .12 * kf(t, (0, 0), (.45, .15), (.62, .8, back), (d, 1.2))
    bg(c, ['#1c0610', '#6a1014', '#e04a18', '#ffb030'], 0, H, [0, .4, .8, 1])
    c.save(); cam(c, .35, hx, hy, z, hr); fires(c, t * 1.5, (-40, 330, 680, 1260, 1620, 1960), 1220, 520, 700 + 380 * ig, 12, 120); c.restore()
    for i in range(52):
        a = TAU * (i + _hh(i + int(t * 24) * 11)) / 52; r0 = 610 + 220 * _hh(i * 3 + int(t * 24))
        ink(Ctx(c, Light(ink='#2a0408')), [(960 + math.cos(a) * r0, 540 + math.sin(a) * r0 * .66), (960 + math.cos(a) * 1050, 540 + math.sin(a) * 700), (960 + math.cos(a) * 1600, 540 + math.sin(a) * 1050)], 26, t1=1., a=.55, n=2)
    L = Light(mixc('#e8b098', '#ffd0a8', f), '#58285a', '#ffc040', '#180608', (.1, 1), 1., f)
    c.save(); cam(c, 1., hx, hy, z, hr)
    at(c, 960, 640 - 30 * ig, 3.35, lambda x: warrior_head(x, t, turn=-.1 + .05 * math.sin(t * 21), nod=kf(t, (0, .5), (.5, -.35, back)), angry=1.15, lid=kf(t, (0, .12), (.42, .2), (.55, 1.25, back)),
                                                           look=(0, -.1), o=kf(t, (0, .2), (.14, .85, back), (1.6, 1.0), (d, .7)) + .06 * math.sin(t * 47), wide=1.15, teeth=1., wind=1.1, hot=ig, frown=.6),
       L, grade('#ffb040', '#7a1030', .75, 960, 620, 1050, .75), outer=4, lw=2.5, rimc='#ffd060', rimd=(0, 9), rima=.65)
    if ig > 0:
        for s in (-1, 1):
            ex, ey = 960 + s * 150, 570 - 30 * ig
            glow(c, ex, ey, 210, '#ffd050', .5 * ig * f)
            shaft(c, ex, ey, ex + s * 760, ey - 70, 12, 80, '#ffa030', .5 * math.exp(-max(0, t - .6) * 2.5), 18)
    c.restore()
    embers(c, t, 80, 112, speed=640, wind=60, size=5)
    flash(c, t, .5, '#ffd070', .8, .28)


# ------------------------------------------------------------------ s12 years of war
HITS = (.58, 1.36, 2.20)


def fight_pose(t):
    # time, hip x, hip y, lean, near hand, far hand, near blade angle, far blade angle, near foot, far foot
    K = [(0.00, -40, -245, 6, -110, -300, -170, -250, -2.6, 2.7, 70, -100),
         (0.38, -80, -230, -8, -170, -400, -150, -230, -2.9, 2.6, 60, -110),
         (0.58, 90, -200, 24, 220, -240, -120, -290, .35, 2.9, 190, -90),
         (0.92, 90, -215, 18, 150, -130, -160, -330, 1.2, -2.8, 190, -80),
         (1.16, 70, -225, -6, -60, -190, -190, -390, 2.5, -2.8, 150, -100),
         (1.36, 170, -205, 22, 60, -330, 200, -300, -2.2, -.1, 270, 0),
         (1.72, 150, -240, 4, -80, -420, 130, -190, -2.0, .8, 220, 60),
         (1.98, 120, -330, -14, -60, -520, -110, -500, -2.0, -2.5, 170, 50),
         (2.20, 260, -170, 36, 220, -150, 160, -110, .95, .6, 380, 130),
         (3.20, 265, -180, 30, 230, -140, 160, -110, .85, .55, 380, 130)]
    v = [kf(t, *[(k[0], k[i]) for k in K], ease=sm) for i in range(1, 12)]
    hx, hy, lean, ax, ay, bx, by, a1, a2, f1, f2 = v
    air = 120 * math.sin(math.pi * clamp((t - 1.76) / .44))
    return dict(hip=(hx, hy - air * .35), lean=lean, ha=(hx + ax - 30, ay - air * .3), hb=(hx + bx + 20, by - air * .3), ba=a1, bb=a2, fa=(f1, -air), fb=(f2, -air * .7), toe=(air * .15, air * .2))


def s12(c, t, d):
    skin('tan'); hx, hy, hr = drift(t, .9, 12)
    for h in HITS:
        qx, qy = shake(t, h, 30, 8); hx += qx; hy += qy
    z = kf(t, (0, 1.02), (HITS[0], 1.09, back), (1.0, 1.02), (HITS[1], 1.1, back), (1.8, 1.02), (HITS[2], 1.14, back), (d, 1.1))
    pan = kf(t, (0, -40), (d, 90))
    plain(F, c, t, pan + hx, hy, z, hr, 'dusk', 3.5, 'f', 660)
    c.drawRect(skia.Rect(0, 0, W, H), P('#2a1038', .3))
    c.save(); cam(c, .5, pan * .8 + hx, hy, z, hr)
    for a, s in ((260, 31), (1720, 37)): smoke(c, a, 800, t, s, 12, 620, 80, ('#241024', '#4a1c30', '#a8442c'), 170, .85)
    c.restore()
    LH = Light('#f0c0a8', '#5a3874', '#ffc060', '#16080e', (.7, -.7))
    LB = Light('#b08488', '#4a2e66', '#ff9a50', '#16080e', (-.6, -.7))
    S = 1.3
    c.save(); cam(c, 1., pan + hx, hy, z, hr)
    foes = ((HITS[0], 1250, 1, 1000, -720), (HITS[1], 1330, 4, 850, -880), (HITS[2], 1520, 2, 1100, -520))
    for i, (h, hitx, v, vx, vy) in enumerate(foes):
        u = t - h
        if u < 0:
            q = clamp((t - h + .85) / .85); px, py, rot = lerp(hitx + 950, hitx, q), 1000 - 40 * abs(math.sin(q * math.pi * 3)) * (1 - q), -10 - 5 * math.sin(t * 17 + i)
        else:
            px, py, rot = hitx + vx * u, 1000 + vy * u + 1500 * u * u, 420 * u
        if t > h - .85 and px < 2300:
            if u < 0: shadow(c, px, 1005, 120, 18)
            c.save(); c.translate(px, py - 190); c.rotate(rot)
            person(c, LB, lambda x: (x.c.save(), x.c.scale(-1.45, 1.45), x.c.translate(0, 130), small_barb(x, v), x.c.restore()), rimc='#ff9a50', rimd=(5, -3), rima=.6, outer=7, lw=3.6)
            c.restore()
    p = fight_pose(t)
    shadow(c, 700 + p['hip'][0] * S, 1014, 250, 26)
    ox, oy = 640, 1010
    at(c, ox, oy, S, lambda x: warrior_side(x, t, head=dict(angry=1.1, lid=1.05, o=.25 + .6 * max(math.exp(-abs(t - h) * 9) for h in HITS), hot=1.), wind=.9, hot=.8, bs=.78, **p),
       LH, [(full(linear(0, 0, W, 0, [('#201a60', .8), ('#201a60', .1), ('#ffb050', .9)], [0, .4, .9])), skia.BlendMode.kSoftLight, .85)], rimc='#ffc060', rimd=(6, -4), rima=.8)
    slash(c, 910, 700, 330, -2.5, .75, (t - .50) / .3, 120)
    slash(c, 1010, 760, 360, 2.9, -.55, (t - 1.28) / .3, 125, sq=.55)
    slash(c, 1090, 700, 370, -2.4, 1.45, (t - 2.11) / .36, 165)
    for i, (h, hitx, v, vx, vy) in enumerate(foes):
        burst(c, hitx + 40, 760, (t - h) / .24, 12, 190, '#ffe0a0', 11)
    dust(c, 1130, 1012, (t - 2.2) / .6, 41, 2.1, '#d89870', 11)
    c.restore()
    for h in HITS: flash(c, t, h, '#ffd8a0', .28, .1)
    streaks(c, t, 20, 4200, '#ffd8a0', .22, 150, 1000, 4)
    embers(c, t, 40, 121, speed=170, wind=-320, size=3.6)


# ------------------------------------------------------------------ s13 the village
def village(cc):
    L = Light('#6a6aa8', '#34285a', '#a8b8ff', '#0c0818', (-.5, -.8), .8)
    x = Ctx(cc, L, lw=3.8)
    for k, (a, h) in enumerate(((-100, 210), (420, 150), (900, 250), (1420, 170), (1960, 260))):
        shape(x, [(a - 460, 760, 1), (a - 190, 720 - h * .7), (a, 720 - h), (a + 220, 720 - h * .62), (a + 480, 760, 1)], '#2c3058', sh=18, rim=8, lw=3)
    ground(cc, x, 720, '#22223e', '#34345a', 13)
    for X_, Y_, w, h, s in ((250, 760, 90, 120, 1), (560, 735, 76, 100, 2), (1480, 750, 84, 110, 3), (1800, 790, 100, 140, 4), (860, 750, 70, 96, 5)):
        hut(x, X_, Y_ + 20, w * 1.35, h * 1.35, s, '#b9a68a', '#8a4a3c', False)
    for X_, Y_, w, h, s in ((120, 960, 150, 200, 11), (520, 880, 120, 165, 12), (1060, 850, 130, 180, 13), (1560, 930, 160, 220, 14), (1950, 1040, 170, 240, 15)):
        hut(x, X_, Y_ + 40, w * 1.4, h * 1.4, s, '#c0ac90', '#93432e', False)


def s13(c, t, d):
    f = flick(t, 13); hx, hy, hr = drift(t, .6, 13); qx, qy = shake(t, .78, 16, 4); hx += qx; hy += qy
    z = 1.0 + .045 * t
    mark = sm((t - .75) / .5)
    c.save(); cam(c, .12, hx, hy, z, hr)
    putbig(c, cached('v_sky', lambda: big(lambda cc: sky_night(cc, 720, ('#070a1e', '#111a42', '#24336a', '#3e5290', '#6a7cb0')))))
    c.drawCircle(300, 200, 74, P('#e8ecff')); glow(c, 300, 200, 330, '#a8b8ff', .45)
    c.restore()
    c.save(); cam(c, .2, hx, hy, z, hr); c.translate(t * 22, 0)
    putbig(c, cached('v_cl', lambda: big(lambda cc: [cloud(cc, a, b, s, '#1c2250', '#4a5694', '#101434', i + 3) for i, (a, b, s) in enumerate(((60, 300, 1.2), (640, 140, 1.), (1180, 220, 1.5), (1750, 120, 1.3), (-220, 90, 1.))) ]))); c.restore()
    c.save(); cam(c, .55, hx, hy, z, hr)
    putbig(c, cached('v_set', lambda: big(village)))
    for i, (a, b) in enumerate(((120, 860), (525, 782), (1062, 742), (1558, 815), (250, 668), (1480, 655))):
        w = 24 if i < 4 else 14
        c.drawRect(skia.Rect(a - w, b, a + w, b + w * 1.7), P('#ffc860', .9 * flick(t, i)))
        glow(c, a, b + w, w * 6, '#ff9a30', .35 * flick(t, i + 3))
    glow(c, 1062, 800, 460, '#ff2a14', .85 * mark)
    if mark > 0: c.drawOval(skia.Rect(1062 - 300 * mark, 850 - 62 * mark, 1062 + 300 * mark, 850 + 62 * mark), stroke('#ff4a24', 8, .85))
    c.restore()
    ext = kf(t, (0, 0), (.3, .12), (.75, 1, back))
    wx, wy = lerp(2050, 1440, ext), lerp(-360, 300, ext) + 5 * math.sin(t * 2.4)
    ex, ey = wx + 560, wy - 470
    ang = math.atan2(760 - 300, 1062 - 1440)
    LA = Light(mixc('#b0605a', '#d0746a', f), '#2c1844', '#ff6a34', '#10040c', (-.6, .8), 1.)
    def godhand(x):
        forearm(x, (ex, ey), (wx, wy), 390, 205, '#a8583c', burn=0., chains=0., t=t)
        hand_(x, wx, wy, ang, 2.05, (kf(t, (.4, .45), (.75, 0)), kf(t, (.3, .2), (.75, .96)), kf(t, (.3, .2), (.75, 1.)), kf(t, (.3, .2), (.75, 1.))), kf(t, (.3, .1), (.75, .85)), '#a8583c', flip=-1)
    c.save(); cam(c, .85, hx, hy, z, hr)
    glow(c, wx + 160, wy - 140, 520, '#c9241c', .42)
    at(c, 0, 0, 1., godhand, LA, [(full(linear(1900, 0, 1100, 800, [('#10041a', .9), ('#10041a', 0)])), skia.BlendMode.kSrcOver, .7)], rimc='#ff5a2a', rimd=(-8, 7), rima=.85, outer=10, lw=5)
    smoke(c, 2010, 230, t * 1.3, 51, 13, 360, 120, ('#1c0a1c', '#44162c', '#9a2c24'), 90)
    tip = (wx + math.cos(ang) * 375, wy + math.sin(ang) * 375)
    if mark > 0:
        glow(c, tip[0], tip[1], 120, '#ff7a3a', .8 * mark)
        shaft(c, tip[0], tip[1], 1062, 850, 6, 130, '#ff3a1a', .55 * mark, 22)
    c.restore()
    embers(c, t, 18, 133, speed=50, wind=30, size=2.6, color='#c8d4ff', a=.7)
    flash(c, t, .75, '#ff3a20', .35, .35)


# ------------------------------------------------------------------ s14 the oracle
def s14(c, t, d):
    T = STARTS[13] + t; hx, hy, hr = drift(t, .7, 14); z = 1.0 + .05 * t
    glo = kf(t, (0, .1), (.25, .4), (1.3, .7), (1.75, 1.), (d, .8))
    bg(c, ['#050a14', '#0e2430', '#1c4448', '#0a1820'])
    c.save(); cam(c, .35, hx, hy, z * 1.06, hr)
    L0 = Light('#4a7a8a', '#1c2c4c', '#8ae8d8', '#050c14', (.3, -1))
    putbig(c, cached('or_bg', lambda: big(lambda cc: temple_inside(cc, L0, 960, 500), 5, .5)))
    for a in (200, 1730):
        flame(c, a, 760, 130, 270, t * 1.2 + a, 140 + a % 7, ('#0e5a60', '#1f9a90', '#7ae8c8', '#e8fff4')); glow(c, a, 640, 380, '#3ad8c0', .35 * flick(t, a % 5))
    c.restore()
    c.save(); cam(c, .7, hx, hy, z, hr)
    for i in range(3): smoke(c, 420 + i * 560, 1220, t * .8 + i * 2, 60 + i, 11, 640, 105, ('#0e222c', '#1c4048', '#4a8a88'), 100, .75, .07)
    c.restore()
    L = Light('#c8e8e0', '#34406e', '#8af0da', '#07121a', (.5, -.8), 1.)
    raise_ = kf(t, (.05, 0), (.35, 1, back))
    c.save(); cam(c, 1., hx, hy, z, hr)
    at(c, 950, 625 + 6 * math.sin(t * 1.8), 1.18, lambda x: oracle(x, t, o=mouth(T, 'b13', .8), glowe=glo, hand=(lerp(-150, -290, raise_), lerp(230, -110, raise_)), curl=(0, 0, 0, 0),
                                                                    tilt=-3 * math.sin(t * 1.3), nod=kf(t, (1.2, 0), (1.45, .25, back))),
       L, grade('#8af0e0', '#2a1c6a', .7, 940, 430, 950, .88), rimc='#8af0da', rimd=(-6, -3), rima=.6)
    c.restore()
    embers(c, t, 40, 141, speed=70, wind=14, size=3.4, color='#a8ffe8', a=.8)
    says(c, 'ORACLE', 'Do not enter the temple.', t - (TIM['beats']['b13'][0] - STARTS[13]), d - .2, '#8af0da')
    flash(c, t, 0, '#7ae8d8', .35, .3)


# ------------------------------------------------------------------ s15 past the warning
def s15(c, t, d):
    skin('tan'); hx, hy, hr = drift(t, .8, 15)
    steps = [.08 + .263 * i for i in range(5)]
    for s in steps:
        qx, qy = shake(t, s, 8, 14); hy += abs(qy) + qx * .3
    op = kf(t, (1.4, 0), (1.56, 1, back))
    qx, qy = shake(t, 1.42, 40, 5); hx += qx; hy += qy
    z = kf(t, (0, 1.0), (1.42, 1.11, lambda u: u), (1.56, 1.2, back), (d, 1.25))
    L0 = Light('#7a7ab0', '#38305e', '#b0c0ff', '#0c0a18', (-.6, -.8))
    c.save(); cam(c, .15, hx, hy, z, hr); putbig(c, cached('v_sky', lambda: big(lambda cc: sky_night(cc, 720, ('#070a1e', '#111a42', '#24336a', '#3e5290', '#6a7cb0'))))); c.restore()
    c.save(); cam(c, .75, hx, hy, z, hr)
    putbig(c, cached('tf', lambda: big(lambda cc: temple_front(cc, L0, 0.))))
    inked(c, L0, lambda x: doors(x, 960, 860, 420, 600, op), 4.6)
    if op > 0:
        c.drawRect(skia.Rect(960 - 168 * op, 262, 960 + 168 * op, 858), linear(0, 262, 0, 860, [('#4a0808', .9 * op), ('#c83a18', .95 * op)]))
        glow(c, 960, 640, 520, '#ff4a18', .35 * op)
        for i in range(9): shaft(c, 960, 640, 960 + (i - 4) * 330, 1150, 20, 90, '#ff7a30', .13 * op, 20)
    for a in (760, 1160):
        flame(c, a + (a - 960) * 1.9, 760, 70, 170, t * 1.4 + a, 150 + a % 5); glow(c, a + (a - 960) * 1.9, 700, 260, '#ff9a30', .35 * flick(t, a % 3))
    if t > 1.42:
        u = t - 1.42
        x = Ctx(c, L0, lw=3)
        for i in range(24):
            a = math.pi * (.9 + 1.2 * _hh(i + 3)); sp = 500 + 900 * _hh(i + 40); px = 960 + math.cos(a) * sp * u * 1.2; py = 620 + math.sin(a) * sp * u * .7 + 900 * u * u; r = 8 + 24 * _hh(i + 7)
            c.save(); c.translate(px, py); c.rotate(u * 600 * (_hh(i) - .5)); inked(c, L0, lambda x: shape(x, [(-r, -r * .4, 1), (r * .3, -r * .8, 1), (r, r * .3, 1), (-r * .3, r * .6, 1)], '#8a6a36', sh=4, rim=3, lw=3, n=2), 3, 4); c.restore()
        for s in (-1, 1): dust(c, 960 + s * 220, 872, u / .75, 150 + s, 1.5, '#a89098', 9)
    run = clamp(t / 1.42); pos = run ** .82
    ph = (t - .08) / .263
    bounce = -abs(math.sin(math.pi * ph)) * 46 * (t < 1.42)
    kx, ky = lerp(620, 950, pos), lerp(1180, 892, pos)
    S = lerp(1.65, .82, pos)
    if t > 1.42: S = lerp(.82, .66, sm((t - 1.42) / .5)); ky = lerp(892, 868, sm((t - 1.42) / .5))
    shadow(c, kx, ky + 6, 90 * S, 14 * S)
    at(c, kx, ky + bounce * S, S, lambda x: warrior_back(x, t * 3, wind=1.2, step=math.sin(math.pi * ph), blades=True, hot=.5), Light('#8a7498', '#34265a', '#ff9a50', '#0c0610', (0, -1)),
       rimc=mixc('#a8b8ff', '#ff8a3a', op), rimd=(0, -6), rima=.85, rot=4.5 * math.sin(math.pi * ph) * (t < 1.42))
    for i, s in enumerate(steps):
        q = clamp(s / 1.42) ** .82; dust(c, lerp(620, 950, q), lerp(1185, 897, q), (t - s) / .45, i * 7, lerp(1.1, .45, q), '#8a86a8', 6)
    c.restore()
    c.save(); cam(c, 1.15, hx, hy, z, hr)
    turn = kf(t, (.35, 0), (.75, 1))
    at(c, 1640 + 60 * turn, 800, .92, lambda x: oracle(x, t, o=.35 * (t < .6) * abs(math.sin(t * 17)), glowe=.7, hand=(lerp(-300, -240, turn), lerp(-70, 40, turn)), tilt=lerp(-5, 3, turn)),
       Light('#7aa0b0', '#2a2c5a', '#8af0da', '#060c16', (-.6, -.7)), rimc='#8af0da', rimd=(-7, -3), rima=.7)
    c.restore()
    if t < 1.42: streaks(c, t, 12, 2600, '#b8c4ff', .15, 100, 1000, 4, 24)
    flash(c, t, 1.42, '#ffb060', .6, .22)


# ------------------------------------------------------------------ s16 red
def s16(c, t, d):
    skin('tan'); beats = [.05 + .47 * i for i in range(5)]
    i = max([k for k, s in enumerate(beats) if s <= t], default=0); u = t - beats[i]
    hx, hy, hr = drift(t, 1.5, 16); qx, qy = shake(t, beats[i], 34, 9); hx += qx; hy += qy
    z = 1.0 + .12 * math.exp(-max(0, u) * 9) + .02 * t
    side = 1 if i % 2 == 0 else -1
    bg(c, ['#4a0008', '#b00c10', '#e8241a', '#7a040c'], 0, H, [0, .35, .65, 1])
    c.save(); cam(c, .3, hx, hy, z, hr + 4 * side)
    for k in range(34):
        a = TAU * k / 34 + t * .35 * side
        c.drawPath(path([(960, 540), (960 + math.cos(a) * 1700, 540 + math.sin(a) * 1700), (960 + math.cos(a + .075) * 1700, 540 + math.sin(a + .075) * 1700)]), P('#3a0006', .38))
    glow(c, 960, 520, 700, '#ff6a3a', .4)
    c.restore()
    poses = (dict(hip=(0, -200), lean=26, fa=(180, 0), fb=(-170, 0), ha=(250, -240), hb=(-170, -330), ba=.45, bb=-2.8),
             dict(hip=(0, -215), lean=-6, fa=(110, 0), fb=(-130, 0), ha=(70, -520), hb=(-160, -470), ba=-1.2, bb=-2.2),
             dict(hip=(0, -185), lean=34, fa=(200, -20), fb=(-190, 0), ha=(230, -130), hb=(150, -380), ba=1.15, bb=-.5),
             dict(hip=(0, -330), lean=-12, fa=(90, -150), fb=(-110, -90), ha=(-60, -590), hb=(120, -560), ba=-2.1, bb=-.9),
             dict(hip=(0, -190), lean=20, fa=(170, 0), fb=(-160, 0), ha=(260, -280), hb=(-190, -250), ba=0., bb=3.0))
    pose = dict(poses[i])
    sw = (1 - sm(u / .12)) * 90
    pose['ha'] = (pose['ha'][0] - sw, pose['ha'][1] - sw * .6); pose['ba'] -= sw / 70
    s = surf(); cc = s.getCanvas(); cc.clear(0)
    cam(cc, 1., hx, hy, z, hr + 3 * side)
    cc.translate(960 - side * 150 + side * 130 * sm(u / .47), 985); cc.scale(side * 1.18, 1.18)
    both(cc, Light(ink='#0a0004'), lambda x: warrior_side(x, t, head=dict(angry=1.2, o=.8, hot=1.), wind=1.2, hot=1., bs=.84, **pose), 8, 4.4)
    im = s.makeImageSnapshot()
    c.drawImage(im, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(col('#12000a'), skia.BlendMode.kSrcIn)))
    edge(c, im, -side * 7, -4, '#ff5a2a', .95)
    c.save(); c.concat(cc.getTotalMatrix())
    sx, sy = pose['hip'][0] + math.sin(math.radians(pose['lean'])) * 196 + 36, pose['hip'][1] - math.cos(math.radians(pose['lean'])) * 196 - 82
    glow(c, sx, sy, 70, '#fff0a0', 1.); c.drawOval(skia.Rect(sx - 15, sy - 5, sx + 15, sy + 5), P('#fffbe0'))
    for hnd, ang in ((pose['ha'], pose['ba']), (pose['hb'], pose['bb'])):
        glow(c, hnd[0] + math.cos(ang) * 190, hnd[1] + math.sin(ang) * 190, 150, '#ff9a30', .6)
    c.restore()
    angs = ((-2.7, .7), (.5, -2.9), (-2.2, 1.4), (2.6, -.9), (-3.0, .3))[i]
    slash(c, 960 + side * 170, 560, 470, angs[0] + .0, angs[1], u / .34, 170, '#ffffff', '#12000a', .7)
    slash(c, 960 - side * 90, 520, 640, angs[1] + 2.6, angs[0] + 2.6, (u - .09) / .34, 75, '#ffd0b0', '#ff4a20', .55)
    streaks(c, t, 26, 6500, '#12000a', .6, 0, H, 8, -22 * side)
    flash(c, t, beats[i], '#ffffff', .65, .11)
    embers(c, t, 45, 161, speed=420, wind=200 * side, size=5, color='#ffb070')


# ------------------------------------------------------------------ s17 the hall
def covered(x, X, Y, w, h, seed=0):
    """a still shape under a sheet: lengthways, base line Y"""
    rs = random.Random(seed)
    pts = [(X - w, Y, 1), (X - w * .9, Y - h * .45), (X - w * .72, Y - h * .98), (X - w * .52, Y - h * .78), (X - w * .28, Y - h * .88), (X + w * .1, Y - h * .62), (X + w * .45, Y - h * .52), (X + w * .78, Y - h * .62), (X + w * .93, Y - h * .3), (X + w * 1.06, Y, 1), (X + w * .6, Y + h * .17), (X + w * .1, Y + h * .09), (X - w * .45, Y + h * .2)]
    def folds(cc, p):
        for k in range(7):
            a = X - w * .75 + k * w * .25 + rs.uniform(-12, 12)
            ink(x, [(a, Y - h * rs.uniform(.45, .75)), (a + w * .07, Y - h * .28), (a + w * .02, Y + h * .08)], 5, a=.75)
            tone(x, [(a + 6, Y - h * .5), (a + w * .13, Y - h * .1), (a + w * .06, Y + h * .2), (a + w * .02, Y - h * .1)], x.L.shade('#c8c4d4'), .6)
    shape(x, pts, '#d4d0dc', sh=h * .17, rim=h * .1, lw=4.4, inner=folds)


def s17(c, t, d):
    skin('tan'); hx, hy, hr = drift(t, .5, 17); qx, qy = shake(t, 2.5, 16, 7); hx += qx; hy += qy
    z = kf(t, (0, 1.14), (d, 1.0))
    clear = sm(t / 1.5)
    L0 = Light('#8a90bc', '#3a3866', '#c8d8ff', '#0c0c1a', (-.4, -.9))
    c.save(); cam(c, .5, hx, hy, z, hr)
    putbig(c, cached('hall', lambda: big(lambda cc: temple_inside(cc, L0, 960, 430))))
    for a, w in ((900, 190), (1240, 120)):
        shaft(c, a + 420, -250, a + (60 if a < 1000 else 0), 800, 50, w, '#b8ccff', .34, 36)
    c.restore()
    c.save(); cam(c, .8, hx, hy, z, hr)
    L1 = Light('#b8bede', '#46427a', '#e0ecff', '#10101e', (.4, -.9))
    for a, b, w, h in ((1070, 815, 310, 150), (1560, 850, 175, 100)):
        shadow(c, a + 10, b + 12, w * 1.15, h * .24)
        inked(c, L1, lambda x: covered(x, a, b, w, h, a), 4.4, 7)
    glow(c, 1120, 740, 440, '#a8c0ff', .22)
    c.restore()
    c.save(); cam(c, 1.05, hx, hy, z, hr)
    slump = sm((t - 2.55) / .7)
    KX, KY, S = 470, 1000, 1.5
    L = Light('#8a7a98', '#322a5c', '#b8ccff', '#0a0812', (.8, -.5))
    shadow(c, KX, KY + 4, 190, 28, .7)
    at(c, KX, KY + 14 * slump, S, lambda x: warrior_back(x, t * (.8 - .4 * slump), wind=.25, blades=False), L, [(full(linear(0, 0, W, 0, [('#2a1c50', .8), ('#c8d8ff', .6)], [.15, .45])), skia.BlendMode.kSoftLight, .8)], rimc='#c8dcff', rimd=(7, -4), rima=.8, rot=2.5 * slump)
    fall = clamp((t - 2.25) / .25) ** 2
    land = t - 2.5
    for s in (-1, 1):
        x0, y0 = KX + s * 150, KY - 290
        if t < 2.5:
            bx, by, ang = x0 + s * 50 * fall, lerp(y0, 950, fall), math.pi / 2 - s * .22 + s * 1.15 * fall + .015 * math.sin(t * 31 + s) * sm((t - 1.2))
        else:
            hop = abs(math.sin(land * 17)) * 62 * math.exp(-land * 7)
            bx, by, ang = x0 + s * (50 + 55 * (1 - math.exp(-land * 5))), 950 - hop + (s > 0) * 18, math.pi / 2 + s * .93 + s * .75 * (1 - math.exp(-land * 6))
        c.save(); inked(c, L, lambda x: (chain_links(x, [(bx - 70 * math.cos(ang), by - 70 * math.sin(ang)), ((bx + KX + s * 120) / 2 + s * 40, min(985, (by + KY - 330) / 2 + 80 + 120 * fall)), (KX + s * 104, lerp(KY - 330, KY - 300, fall))], 10), blade(x, bx, by, ang, .86, .12 * (1 - clamp(land * 2)) if land > 0 else .35 * (1 - clear)))); c.restore()
        burst(c, bx + s * 110, 965, land / .25, 9, 140, '#e8f0ff', 8)
        dust(c, bx + s * 90, 975, land / .6, 170 + s, .7, '#8a90b8', 6)
    c.restore()
    if clear < 1:
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=col('#d81410', (1 - clear) * .95), BlendMode=skia.BlendMode.kMultiply))
        c.drawRect(skia.Rect(0, 0, W, H), P('#b00810', .45 * (1 - clear) ** 2))
    ash(c, t * .7, 40, 171, 36, 10, 3.2, '#d0d8f0', .55)
    flash(c, t, 0, '#ff2a1a', .45, .45)


# ------------------------------------------------------------------ s18 / s19 inserts
def floor_bg(c, key, z, hx, hy, hr, L):
    c.save(); cam(c, .75, hx, hy, z, hr); putbig(c, cached(key, lambda: big(lambda cc: floor_close(cc, L, len(key) + 3), 2.2, .6))); c.restore()


def s18(c, t, d):
    hx, hy, hr = drift(t, .45, 18); z = 1.02 + .06 * t
    L0 = Light('#7a80b0', '#34325e', '#c0d0ff', '#0c0c1a', (-.5, -.8))
    floor_bg(c, 'fl18', z, hx, hy, hr, L0)
    L = Light('#d0c8e0', '#4c447c', '#d8e4ff', '#14101e', (-.55, -.8))
    womans = '#d8a68a'
    c.save(); cam(c, 1., hx, hy, z, hr)
    shadow(c, 1050, 730, 520, 90, .6)
    def hand(x):
        e, w = (2080, 380), (1230, 640)
        forearm(x, e, w, 190, 92, womans, t=t)
        ang = math.atan2(w[1] - e[1], w[0] - e[0])
        hand_(x, w[0] + 6, w[1] - 2, ang - .04, 1.36, (.2, .34, .44, .52), .25, womans, flip=-1, spread=.8)
        dx, dy = (e[0] - w[0]), (e[1] - w[1]); l = math.hypot(dx, dy); ux, uy = dx / l, dy / l; nx, ny = -uy, ux
        for k, (off, wid, cl) in enumerate(((40, 26, '#d8a84a'), (84, 13, '#e8c86a'), (112, 13, '#c89040'), (150, 30, '#d8a84a'))):
            r = 52 + off * .09; a = (w[0] + ux * off, w[1] + uy * off)
            pt = lambda s, q: (a[0] + nx * r * s + ux * (q + 13 * (1 - s * s)), a[1] + ny * r * s + uy * (q + 13 * (1 - s * s)))
            shape(x, [pt(-1.04, 0), pt(-.5, 0), pt(0, 0), pt(.5, 0), pt(1.04, 0), pt(1.04, wid), pt(.5, wid), pt(0, wid), pt(-.5, wid), pt(-1.04, wid)], cl, sh=7, rim=6, lw=4)
            if wid > 20:
                for s in (-.55, 0, .55):
                    q = pt(s, wid * .5); x.c.drawCircle(q[0], q[1], 7, P(x.L.base('#8a1c2c' if k == 0 else '#2a6a7a'))); x.c.drawCircle(q[0], q[1], 7, stroke(x.L.ink, 2.4))
        shape(x, [(1640, 330), (1790, 250), (2200, 160), (2250, 640), (1960, 690), (1800, 600), (1720, 640), (1660, 520), (1700, 440)], '#cfcbda', sh=30, rim=14, lw=5.4,
              inner=lambda cc, p: [ink(x, [(1690 + k * 70, 340 - k * 30), (1760 + k * 90, 450 - k * 20), (1740 + k * 110, 640 - k * 10)], 7) for k in range(5)])
    at(c, -80, 20, 1., hand, L, grade('#c8d8ff', '#1c1050', .8, 1000, 620, 860, .92), rimc='#d0e0ff', rimd=(-5, -4), rima=.5, outer=9, lw=4.6)
    shaft(c, 360, -300, 1080, 700, 60, 300, '#b0c4ff', .2, 50)
    star(c, 1255, 566, (t - .55) / .7, 80)
    c.restore()
    ash(c, t + 9, 28, 181, 30, 14, 4, '#d8e0f8', .7)


def flower(x, X, Y, r, petal, rot):
    for k in range(5):
        a = rot + TAU * k / 5
        shape(x, [(X + math.cos(a) * r * .2, Y + math.sin(a) * r * .14), (X + math.cos(a - .55) * r * .85, Y + math.sin(a - .55) * r * .6), (X + math.cos(a) * r * 1.15, Y + math.sin(a) * r * .82), (X + math.cos(a + .55) * r * .85, Y + math.sin(a + .55) * r * .6)], petal, sh=r * .18, rim=r * .1, lw=3)
    x.c.drawCircle(X, Y, r * .27, P(x.L.base('#f4c030'))); x.c.drawCircle(X, Y, r * .27, stroke(x.L.ink, 2.6))


def horse(x):
    """carved wooden toy, feet at (0,0), faces left"""
    wood, dark = '#b87a42', '#7a4a28'
    shape(x, [(-215, 18), (-120, 40), (120, 40), (215, 14), (222, 36), (120, 70), (-120, 72), (-222, 40)], dark, sh=10, rim=6, lw=4.6)
    for a, s, cl in ((-96, -26, dark), (112, 22, dark), (-140, -34, wood), (68, 30, wood)):
        shape(x, [(a - 20, -132), (a + 24, -132), (a + 16 + s, 38, 1), (a - 20 + s, 38, 1)], cl, sh=8, rim=5, lw=4.4)
    grain = lambda cc, p: [ink(x, [(-130, -190 + k * 30), (-10, -176 + k * 30), (130, -192 + k * 31)], 3.4, a=.55) for k in range(4)]
    shape(x, [(128, -180), (196, -168), (230, -100), (206, -66, 1), (188, -118), (130, -130)], '#4a2c1e', sh=8, rim=4, lw=4.4)
    shape(x, [(-150, -190), (-90, -214), (40, -204), (140, -206), (168, -160), (140, -108), (20, -96), (-110, -102), (-164, -140)], wood, sh=22, rim=11, lw=5, inner=grain)
    shape(x, [(-150, -160), (-186, -262), (-196, -300), (-262, -270), (-286, -296), (-256, -340), (-196, -372), (-170, -418, 1), (-146, -368), (-104, -330), (-70, -202)], wood, sh=18, rim=10, lw=5, inner=lambda cc, p: ink(x, [(-130, -320), (-120, -260), (-96, -210)], 4, a=.6))
    for k in range(5):
        shape(x, [(-152 + k * 20, -378 + k * 36), (-96 + k * 18, -366 + k * 40, 1), (-124 + k * 20, -330 + k * 36)], '#4a2c1e', sh=5, rim=3, lw=3.8)
    x.c.drawCircle(-206, -326, 9, P(x.L.ink)); ink(x, [(-278, -290), (-262, -282), (-246, -284)], 4)
    shape(x, [(-52, -206), (44, -204), (54, -140), (-62, -140)], '#9a2a30', sh=10, rim=5, lw=4.4, inner=lambda cc, p: ink(x, [(-58, -154), (0, -158), (52, -154)], 7, c=x.L.base('#e8c060')))


def s19(c, t, d):
    hx, hy, hr = drift(t, .45, 19); z = 1.0 + .055 * t
    L0 = Light('#7a80b0', '#34325e', '#c0d0ff', '#0c0c1a', (-.5, -.8))
    floor_bg(c, 'floor19', z, hx, hy, hr, L0)
    L = Light('#d4cce0', '#4c447c', '#d8e4ff', '#16101c', (-.55, -.8))
    c.save(); cam(c, 1., hx, hy, z, hr)
    shadow(c, 760, 800, 330, 52, .6); shadow(c, 1330, 790, 270, 80, .5)
    rock = 5.5 * math.exp(-t * 1.5) * math.sin(t * 6.4)
    def crown(x):
        pts = [(1330 + 208 * math.cos(TAU * k / 18), 760 + 108 * math.sin(TAU * k / 18)) for k in range(19)]
        for w, cl in ((22, x.L.ink), (13, x.L.base('#46703a'))):
            x.c.drawPath(path(spl(pts[:-1], True, 6)), stroke(cl, w))
        for k in range(18):
            a = TAU * (k + .5) / 18; px, py = 1330 + 214 * math.cos(a), 760 + 112 * math.sin(a)
            shape(x, [(px, py, 1), (px + 26, py - 24), (px + 62, py - 14, 1), (px + 30, py + 6)], '#5a8a46', sh=5, rim=3, lw=2.8)
        for k in range(11):
            a = TAU * k / 11 + .2
            flower(x, 1330 + 206 * math.cos(a), 760 + 106 * math.sin(a), 44 + 10 * _hh(k), ('#f0ece8', '#e8809a', '#b890e0')[k % 3], k * 1.3)
    inked(c, L, crown, 3.4, 6)
    s = layer(lambda cc: (cc.concat(c.getTotalMatrix()), cc.translate(750, 760), cc.rotate(rock, 0, 70), cc.scale(1.12, 1.12), both(cc, L, horse, 9, 4.6)))
    c.save(); c.resetMatrix(); c.drawImage(s, 0, 0)
    for fn, bl, a in grade('#c8d8ff', '#1c1050', .6, 900, 600, 1000, .8): on(c, s, fn, bl, a)
    edge(c, s, -5, -4, '#d0e0ff', .55); c.restore()
    for k in range(5):
        px, py = 1000 + k * 120 + 40 * _hh(k), 880 + 60 * _hh(k + 5) - 30 * (k % 2)
        inked(c, L, lambda x: shape(x, [(px, py, 1), (px + 18, py - 14), (px + 46, py - 4), (px + 24, py + 10)], '#e8809a', sh=4, rim=2, lw=2.6), 2.6, 4)
    shaft(c, 340, -300, 1020, 720, 60, 340, '#b0c4ff', .22, 54)
    c.restore()
    c.drawRect(skia.Rect(0, 0, W, H), radial(960, 600, 1150, '#000000', 0, '#07040f', .88))
    ash(c, t + 20, 30, 191, 34, -12, 4.2, '#d8e0f8', .75)
    if t > d - .3: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', .7 * sm((t - d + .3) / .3)))


# ------------------------------------------------------------------ s20 the curse
def s20(c, t, d):
    T = STARTS[19] + t; f = flick(t, 20)
    turn = sm((t - 1.5) / 2.9)
    hx, hy, hr = drift(t, .8 + 1.2 * turn, 20); qx, qy = shake(t, 4.2, 28, 4); hx += qx; hy += qy
    z = 1.0 + .018 * t + .05 * kf(t, (4.15, 0), (4.35, 1, back))
    bg(c, ['#060a12', '#102830', '#2a3c46', '#141018'])
    c.save(); cam(c, .3, hx, hy, z * 1.05, hr)
    putbig(c, cached('or_bg', lambda: big(lambda cc: temple_inside(cc, Light('#4a7a8a', '#1c2c4c', '#8ae8d8', '#050c14', (.3, -1)), 960, 500), 5, .5)))
    glow(c, 1230, 480, 680, '#d8d4cc', .12 + .22 * turn)
    c.restore()
    point = kf(t, (.2, 0), (.62, 1, back))
    LO = Light('#b0e0d8', '#2c3462', '#8af0da', '#07121a', (.7, -.7))
    c.save(); cam(c, .85, hx, hy, z, hr)
    ohand = (lerp(200, 360, point), lerp(150, -120, point))
    c.save(); c.translate(400, 640 + 8 * math.sin(t * 1.9)); c.scale(-.98, .98)
    person(c, LO, lambda x: oracle(x, t, o=.5 * abs(math.sin(t * 8.5)) * (t < 1.8), glowe=1., hand=(-ohand[0], ohand[1]), tilt=-6 * point, nod=-.15), grade('#8af0e0', '#241860', .6, 400, 450, 800, .8), rimc='#8af0da', rimd=(6, -3), rima=.6, outer=8, lw=4.4)
    c.restore(); c.restore()
    src = (400 + .98 * ohand[0] + 90, 640 + .98 * ohand[1])
    skin('mix', turn)
    L = Light(mixc('#d8a898', '#e4e0e4', turn), '#4a3c74', mixc('#8af0da', '#f0ece4', turn), '#120c16', (-.8, -.5), 1., f)
    agony = kf(t, (1.2, 0), (2.0, 1), (4.1, 1), (4.7, .25))
    def hero(x):
        warrior(x, t, hl=(-260 - 80 * agony, 250 - 170 * agony), hr=(250 + 70 * agony, 260 - 180 * agony),
                head=dict(turn=-.35 + .2 * turn + .07 * math.sin(t * 23) * agony, nod=-.55 * agony + .3 * sm((t - 4.3) / .5), angry=.35 + .6 * agony, sad=.6 * (1 - agony * .5), lid=lerp(.9, .15, agony) + .8 * sm((t - 4.35) / .4),
                          o=.75 * agony, look=(-.5, 0)), wind=.5 + .9 * agony)
    c.save(); cam(c, 1., hx + 3 * agony * math.sin(t * 61), hy, z, hr)
    at(c, 1330, 730, 1.07, hero, L, grade('#a8f0e0', '#3a1c50', .7, 1300, 480, 900, .8), rimc=L.rim, rimd=(-7, -4), rima=.75)
    flow = sm((t - .6) / .6) * (1 - .6 * sm((t - 4.4) / .6))
    if flow > 0:
        for i in range(190):
            u = (t * (.55 + .4 * _hh(i)) + _hh(i + 7)) % 1
            tx, ty = 1330 + (_hh(i + 31) - .5) * 460, 330 + _hh(i + 47) * 700
            px = lerp(src[0], tx, sm(u)) + math.sin(u * 7 + i) * 90 * (1 - u); py = lerp(src[1], ty, u) - math.sin(math.pi * u) * (250 * (_hh(i + 3) - .35)) + math.cos(u * 9 + i) * 50 * (1 - u)
            r = (4 + 11 * _hh(i + 11)) * math.sin(math.pi * clamp(u * .92 + .04))
            c.save(); c.translate(px, py); c.rotate(t * 200 + i * 40); c.drawPath(path([(-r, -r * .3), (r * .2, -r * .7), (r, r * .2), (-r * .1, r * .6)]), P(('#ece8e0', '#b8b0b4', '#6a626c')[i % 3], .95 * flow)); c.restore()
        glow(c, src[0], src[1], 170, '#d8fff4', .8 * flow)
        smoke(c, 1330, 1240, t * 1.7, 201, 12, 640, 92, ('#4a444e', '#8a828a', '#d8d2cc'), 40, .55 * flow * (1 - .5 * sm((t - 4.2) / .5)))
    c.restore()
    ash(c, t * 1.5, int(30 + 90 * turn), 202, 110, -90, 5)
    flash(c, t, 4.2, '#e8e4dc', .65, .4)


# ------------------------------------------------------------------ s21 the ghost
def s21(c, t, d):
    skin('ash'); f = flick(t, 21); hx, hy, hr = drift(t, .7, 21); qx, qy = shake(t, .22, 40, 5); hx += qx; hy += qy
    z = kf(t, (0, 1.3), (.22, 1.0, sm), (d, 1.08, lambda u: u))
    bg(c, ['#0c0814', '#2a0e1c', '#9a2a18', '#ff8a2a'], 0, H, [0, .4, .82, 1])
    c.save(); cam(c, .25, hx, hy, z, hr)
    glow(c, 960, 520, 820, '#ff7a28', .55)
    smoke(c, 250, 1000, t, 211, 14, 950, 140, a=.9); smoke(c, 1700, 1000, t + 3, 212, 14, 950, 140, drift=-160, a=.9)
    fires(c, t, (60, 400, 760, 1180, 1540, 1900), 1200, 400, 620, 8, 213)
    c.restore()
    L = Light(mixc('#d4c4cc', '#f0dcd4', f), '#48386e', '#ff9a38', '#120810', (-.8, -.45), 1., f)
    pose = kf(t, (0, 0), (.3, 1, back))
    br = math.sin(t * 3.1)
    hl = (lerp(-170, -385, pose), lerp(60, 190 + 7 * br, pose)); hr_ = (lerp(170, 385, pose), lerp(60, 190 + 7 * br, pose))
    def hero(x):
        for s, h in ((-1, hl), (1, hr_)):
            chain_links(x, [h, (s * 430, 400 + 14 * math.sin(t * 2.4 + s)), (s * 300, 520), (s * 150, 400), (s * 90, 230)], 13)
        warrior(x, t, hl=hl, hr=hr_, bl=lerp(-1.6, 2.05, pose), br=lerp(-1.5, 1.09, pose), head=dict(turn=0., nod=.22, angry=1., lid=.92, look=(0, -.15), hot=kf(t, (.5, 0), (.9, .55)), frown=.35), hot=.75, wind=1.05, bs=.95)
    c.save(); cam(c, 1., hx, hy, z, hr)
    at(c, 960, 690, 1.04, hero, L, grade('#a0a8ff', '#ff7a28', .75, 960, 500, 1050, .72), rimc='#ffa040', rimd=(-8, -3), rima=.85)
    for h, s in ((hl, -1), (hr_, 1)):
        flame(c, 960 + 1.04 * (h[0] + s * 130), 690 + 1.04 * (h[1] + 220), 90, 190, t * 1.8 + s, 215 + s, a=.55 * pose)
    c.restore()
    ash(c, t, 90, 216, 90, 90, 5.5); embers(c, t, 50, 217, speed=260, wind=90, size=4.5)
    flash(c, t, .22, '#ffe0c0', .6, .25)


# ------------------------------------------------------------------ s22 the cliff
def cliff(cc):
    L = Light('#8a5a6a', '#3a2450', '#ffa050', '#12060e', (.8, -.6))
    x = Ctx(cc, L, lw=5)
    def strata(c_, p):
        for k in range(9):
            y = 850 + k * 50
            ink(x, [(-300, y + 10), (150, y - 6 + 12 * (k % 2)), (480, y + 14), (760 - k * 40, y - 4)], 6, a=.65)
            ink(x, [(560 - k * 55, y), (585 - k * 55, y + 34), (562 - k * 52, y + 58)], 6, a=.8)
    shape(x, [(-320, 880), (-40, 836, 1), (260, 852), (520, 824, 1), (700, 832), (860, 806, 1), (872, 848, 1), (746, 890), (700, 976, 1), (586, 1004), (560, 1090, 1), (430, 1150), (420, 1300), (-320, 1300)], '#6a3a48', sh=34, rim=16, lw=6, n=3, inner=strata)
    rs = random.Random(22)
    for i in range(16):
        a = rs.uniform(-200, 760); r = rs.uniform(10, 30)
        shape(x, [(a - r, 852), (a - r * .4, 852 - r * .8), (a + r * .6, 852 - r * .65), (a + r, 852)], '#7a4a52', sh=r * .3, rim=r * .2, lw=3)


def s22(c, t, d):
    skin('ash'); f = flick(t, 22); hx, hy, hr = drift(t, .5, 22); qx, qy = shake(t, 1.38, 16, 5); T = STARTS[21] + t; th = TITLE - STARTS[21]
    q2x, q2y = shake(t, th, 30, 5); hx += qx + q2x; hy += qy + q2y
    z = kf(t, (0, 1.16), (th, 1.0, sm), (d, 1.04))
    c.save(); cam(c, .08, hx, hy, z, hr)
    bg(c, ['#1a1038', '#5a2058', '#c8443c', '#ff9a40', '#ffd878'], -100, 900, [0, .3, .62, .85, 1])
    c.restore()
    c.save(); cam(c, .16, hx, hy, z, hr); c.translate(t * 16, 0)
    putbig(c, cached('c22', lambda: big(lambda cc: [cloud(cc, a, b, s, '#6a2a58', '#ff8a4a', '#3a163c', i + 9) for i, (a, b, s) in enumerate(((150, 160, 1.2), (700, 330, .9), (1830, 110, 1.4), (-200, 420, 1.), (1960, 480, 1.1)))]))); c.restore()
    provoke = kf(t, (1.2, 0), (1.5, 1, back))
    c.save(); cam(c, .28, hx, hy, z, hr)
    glow(c, 1390, 420, 700, '#ff5a24', .4 + .2 * provoke)
    at(c, 1390, 440 + 7 * math.sin(t * 1.4), .98, lambda x: ares(x, t, o=.12 * provoke, eyes=.7 + .6 * provoke, angry=.8 + .3 * provoke),
       Light('#b8666a', '#5a2860', '#ffb040', '#3a1028', (-.7, -.5), 1.), [(full(linear(0, 300, 0, 930, [('#ff8a48', 0), ('#e8603c', .55), ('#ffb060', 1.)], [0, .62, 1])), skia.BlendMode.kSrcOver, .9)], rimc='#ffc060', rimd=(-8, -3), rima=.7)
    c.restore()
    def far(cc):
        x = Ctx(cc, Light('#a85a62', '#5a2c60', '#ffb060', '#3a1430', (-.7, -.6)), lw=3)
        rs = random.Random(22)
        for j, (y, cl) in enumerate(((820, '#8a3a58'), (900, '#5a2450'), (990, '#34163c'))):
            pts = [(-OX, H + OY, 1)] + [(-OX + i * 150 + rs.uniform(-40, 40), y - rs.uniform(0, 110) - (0 if j else 30 * (i % 2)), i % 2) for i in range(18)] + [(W + OX, H + OY, 1)]
            shape(x, pts, cl, sh=14, rim=7, lw=3, n=3)
    c.save(); cam(c, .45, hx, hy, z, hr); putbig(c, cached('far22', lambda: big(far, 1.5)))
    for i in range(3): smoke(c, 800 + i * 520, 1120, t * .7 + i, 221 + i, 10, 330, 95, ('#4a1c48', '#8a3a58', '#e8784a'), 130, .65, .07)
    c.restore()
    raise_ = kf(t, (1.05, 0), (1.18, -.1), (1.4, 1, back))
    c.save(); cam(c, 1., hx, hy, z, hr)
    putbig(c, cached('cliff', lambda: big(cliff)))
    LH = Light('#a8869c', '#3a2858', '#ffb050', '#0e0610', (.85, -.5), 1., f)
    ha = (lerp(70, 150, raise_), lerp(-230, -450, raise_))
    at(c, 520, 836, .88, lambda x: warrior_side(x, t, hip=(0, -258), lean=2 + 3 * raise_, nod=2 - 9 * raise_, fa=(96, 0), fb=(-84, 0), ha=ha, hb=(-96, -222), ba=lerp(1.25, -.75, raise_), bb=1.95,
                                                 head=dict(angry=.8 + .35 * raise_, lid=.95, o=.3 * mouth(T, 'b21', 0.)), wind=1.15, hot=.3 + .7 * raise_, bs=.74),
       LH, [(full(linear(0, 0, 1100, 0, [('#201450', .85), ('#201450', .45), ('#ffb050', .8)], [0, .38, .62])), skia.BlendMode.kSoftLight, .9)], rimc='#ffb858', rimd=(7, -4), rima=.9)
    star(c, 520 + .88 * (ha[0] + 220 * math.cos(-.75)), 836 + .88 * (ha[1] + 220 * math.sin(-.75)), (t - 1.38) / .5, 170)
    c.restore()
    embers(c, t, 40, 222, speed=70, wind=-240, size=3.4)
    ash(c, t, 50, 223, 60, -150, 4)
    u = T - TITLE
    if u >= 0:
        k = clamp(u / .25)
        c.drawRect(skia.Rect(0, 0, W, H), P('#12040e', .18 * k))
        c.drawRect(skia.Rect(0, 640, W, H), linear(0, 640, 0, H, [('#0a0208', 0.), ('#0a0208', .75 * k), ('#0a0208', .8 * k)]))
        card(c, 'THE GHOST OF', u, 850, 96, '#f4ece0')
        card(c, 'SPARTA', u - .12, 1015, 170, '#e8321e')
        w = 640 * sm((u - .28) / .4)
        if w > 1: c.drawRect(skia.Rect(960 - w, 1040, 960 + w, 1047), P('#f4ece0', .9))
    flash(c, t, th, '#ffd0a0', .8, .3)
    if t > d - .45: c.drawRect(skia.Rect(0, 0, W, H), P('#000000', sm((t - (d - .45)) / .43)))


SHOTS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]
LOOK = {'s03': (.35, .5), 's16': (.4, .55), 's17': (.45, .68), 's18': (.4, .7), 's19': (.4, .65)}


def frame(T):
    i = max(k for k, s in enumerate(STARTS) if s <= T + 1e-6)
    d = (STARTS[i + 1] if i + 1 < len(STARTS) else END) - STARTS[i]
    s = surf(); c = s.getCanvas(); c.clear(skia.ColorBLACK)
    skin('ash')
    fn = SHOTS[i]
    fn(c, T - STARTS[i], d)
    bloom, vig = LOOK.get(fn.__name__, (.5, .6))
    F.finish(c, s, T, bloom, vig, .045)
    return s


def save(s, p, q=95):
    tmp = p + '.tmp'
    s.makeImageSnapshot().save(tmp, skia.kJPEG, q)
    os.replace(tmp, p)


NF = int(round(END * FPS))

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        picks = [2.45, 1.2, 1.1, 1.05, .8, 2.3, 2.4, 2.1, 2.2, 2.35, .9, 1.4, 1.5, 1.8, 1.55, .6, 2.62, 1.0, .9, 3.3, 1.2, 3.1]
        want = [int(a) for a in sys.argv[3:]] or list(range(1, 23))
        W_, H_, cols = 480, 270, 4
        sheet = surf(W_ * cols, H_ * ((len(want) + cols - 1) // cols)); sc = sheet.getCanvas(); sc.clear(skia.ColorBLACK)
        for n, k in enumerate(want):
            fs = frame(STARTS[k - 1] + picks[k - 1]); save(fs, os.path.join(out, 's%02d.jpg' % k), 92)
            x, y = W_ * (n % cols), H_ * (n // cols)
            sc.drawImageRect(fs.makeImageSnapshot(), skia.Rect.MakeXYWH(x, y, W_, H_), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
            sc.drawString('s%02d' % k, x + 6, y + 20, skia.Font(skia.Typeface('Arial'), 20), P('#ffff00'))
            print(k, flush=True)
        save(sheet, os.path.join(out, 'sheet.jpg'), 88)
    elif mode == 'part':
        i, n = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(FR, exist_ok=True)
        # interleaved blocks of 30 frames so heavy shots are shared out
        for k in range(NF):
            if (k // 30) % n != i: continue
            p = os.path.join(FR, 'f%05d.jpg' % k)
            if not os.path.exists(p): save(frame(k / FPS), p)
        print('done', i, flush=True)
    else:
        print(NF, 'frames')
