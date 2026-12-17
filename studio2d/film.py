"""Style test 2: 'The night the village burned'. 60 fps, 1920x1080.  python film.py stills 1,5,.. | python film.py render"""
import sys, os, math
from sets import *

FPS = 60
CUTS = [0., 4.2, 8.4, 12.2, 14.0, 18.0]
END = CUTS[-1]
_C = {}


def cached(k, fn):
    if k not in _C:
        _C[k] = fn()
    return _C[k]


def flick(t, s=0): return .82 + .12 * noise(t * 5.2, 3 + s) + .06 * noise(t * 13, 9 + s)
def drift(t, a=1., s=0): return 7 * a * noise(t * .9, 21 + s), 5 * a * noise(t * 1.1, 33 + s), .22 * a * noise(t * .8, 44 + s)


def cam(c, d, x=0., y=0., z=1., rot=0.):
    """parallax camera; d = how strongly this layer follows"""
    c.translate(W / 2, H / 2); c.rotate(rot); k = 1 + (z - 1) * d; c.scale(k, k); c.translate(-W / 2 - x * d, -H / 2 - y * d)


def person(c, L, draw, lights=(), outer=9., lw=4.2, rimc=None, rimd=(5, -2), rima=.5):
    """draw a character on its own layer, then light it as a whole"""
    s = surf(); cc = s.getCanvas(); cc.clear(0); cc.setMatrix(c.getTotalMatrix())
    both(cc, L, draw, outer, lw); im = s.makeImageSnapshot()
    c.save(); c.resetMatrix(); c.drawImage(im, 0, 0)
    for fn, bl, a in lights:
        on(c, im, fn, bl, a)
    if rimc:
        edge(c, im, rimd[0], rimd[1], rimc, rima)
    c.restore(); return im


def full(p): return lambda c: c.drawRect(skia.Rect(0, 0, W, H), p)


# ================================================================== SHOT 1: wide, village burning
def shot1(c, t):
    f = flick(t); T = t
    z = kf(t, (0, 1.0), (4.2, 1.13), ease=lambda u: u); hx, hy, hr = drift(t, .8)
    boom = t - 2.35
    if boom > 0:
        k = math.exp(-boom * 3.6); hx += 26 * k * math.sin(boom * 62); hy += 22 * k * math.sin(boom * 71 + 1); hr += .5 * k * math.sin(boom * 55)
    X, Y = hx + kf(t, (0, -60), (4.2, 40)), hy + kf(t, (0, 24), (4.2, -8))
    LF = Light('#f0c2a2', '#5a3f72', '#ffb04e', '#150b18', (.1, -1), .9, f)
    # sky
    c.save(); cam(c, .12, X, Y, z, hr); putbig(c, cached('s1sky', lambda: big(lambda cc: sky_night(cc, 660))))
    c.drawCircle(1480, 150, 64, P('#ffe9c8')); c.drawCircle(1456, 138, 58, P('#3a1c4a')); glow(c, 1490, 152, 220, '#ffd9a0', .25); c.restore()
    c.save(); cam(c, .18, X, Y, z, hr); c.translate(t * 10, 0)
    putbig(c, cached('s1cl', lambda: big(lambda cc: [cloud(cc, a, b, s, '#4a2450', '#e0653f', '#2a1438', i) for i, (a, b, s) in enumerate(((140, 190, 1.), (620, 110, .7), (1100, 250, 1.2), (1700, 120, 1.), (2050, 330, 1.1), (-120, 360, 1.1)))])))
    c.restore()
    # far hills and citadel
    def far(cc):
        x = Ctx(cc, Light('#a85a5a', '#6a4a7a', '#ffb060', '#2a1226', (.1, -1)), lw=3)
        for seed, (yy, cl) in enumerate(((600, '#7a3a58'), (650, '#5a2a4c'))):
            rs = random.Random(seed + 4); pts = [(-OX, 900)] + [(-OX + i * 170, yy - 120 * abs(math.sin(i * .9 + seed)) - rs.uniform(0, 50)) for i in range(16)] + [(W + OX, 900)]
            cc.drawPath(path(spl(pts, True, 8)), P(cl))
        crag(x, [(600, 820), (650, 640, 1), (700, 600), (720, 500, 1), (770, 440, 1), (1190, 436, 1), (1240, 520, 1), (1290, 590), (1330, 660, 1), (1400, 820)], '#8a4660', 3)
        for i in range(9): column(x, 800 + i * 45, 440, 24, 128, '#e8b48a', 3)
        shape(x, [(760, 300, 1), (1200, 300, 1), (1200, 268, 1), (980, 196, 1), (760, 268, 1)], '#e8b48a', sh=7, rim=5, lw=3.4, n=2); meander(x, 770, 276, 420, 18, '#5a2430')
        shape(x, [(745, 458, 1), (745, 438, 1), (1215, 438, 1), (1215, 458, 1)], '#e8b48a', sh=4, rim=3, lw=3.4, n=2)
        for a_, b_, s_ in ((610, 700, .5), (1330, 690, .55), (500, 720, .45), (1450, 715, .5)): hut(x, a_, b_, 190 * s_ * 1.4, 110 * s_ * 1.4, int(a_), fire=True)
    c.save(); cam(c, .3, X, Y, z, hr); putbig(c, cached('s1far', lambda: big(far)))
    for i, (a, b) in enumerate(((850, 262), (1100, 250), (980, 440), (610, 640), (1330, 630), (500, 680), (1450, 670))): flame(c, a, b, 74, 120, T * 1.0 + i, 40 + i, lean=.3)
    for i, (a, b) in enumerate(((960, 230), (560, 600), (1390, 600))): smoke(c, a, b, T, 70 + i, 12, 420, 50, ('#2c1530', '#43203c', '#6a3040'), 150)
    c.restore()
    c.drawRect(skia.Rect(0, 0, W, H), linear(0, 480, 0, 760, [('#ff7a3a', 0.), ('#ff7a3a', .34 * f), ('#ff7a3a', .05)], [0, .55, 1]))
    # ground
    def gr(cc): x = Ctx(cc, Light('#c98a74', '#5e4274', '#ffb04e', '#1a0c1c', (.1, -1)), lw=4); ground(cc, x, 800); cart(x, 420, 1010, .95); debris(x, 1480, 985, 1.1, 4); debris(x, 130, 960, 1., 5)
    c.save(); cam(c, .75, X, Y, z, hr); putbig(c, cached('s1gr', lambda: big(gr)))
    for i, a in enumerate((260, 1620, 900)): g = radial(a, 830, 560, '#ff8a3a', .34 * flick(t, i)); g.setBlendMode(skia.BlendMode.kPlus); c.save(); c.translate(0, 560); c.scale(1, .33); c.drawCircle(a, 830, 560, g); c.restore()
    for i, (a, b) in enumerate(((1450, 965), (1540, 972), (120, 940))): flame(c, a, b, 100, 130, T * 1.2 + i, 20 + i, lean=.25)
    c.restore()
    # mid houses
    def mid(cc):
        x = Ctx(cc, Light('#c98a74', '#5e4274', '#ffb04e', '#1a0c1c', (.2, -1)), lw=4)
        hut34(x, 560, 800, 170, 130, -1, 3); hut34(x, 1370, 800, 180, 135, 1, 4)
        hut34(x, 300, 880, 330, 250, -1, 1); hut34(x, 1640, 890, 350, 262, 1, 2)
        for a, b, s_ in ((700, 850, .55), (740, 858, .5), (1200, 852, .6), (395, 905, .8), (1560, 915, .85)): amphora(x, a, b, s_, '#a8562f', (a % 7) * 3 - 9)
    c.save(); cam(c, .55, X, Y, z, hr)
    for i, (a, b, r) in enumerate(((330, 560, 96), (1640, 540, 110), (610, 620, 56), (1330, 620, 60))): smoke(c, a, b, T, i, 18, 680, r, ('#24102a', '#4a2138', '#c0522f'), 220)
    putbig(c, cached('s1mid', lambda: big(mid)))
    for i, (a, b, w, h) in enumerate(((150, 560, 170, 240), (330, 560, 200, 300), (1560, 560, 190, 290), (1800, 560, 220, 320), (640, 660, 100, 150), (480, 680, 90, 140), (1300, 660, 110, 160), (1460, 680, 100, 150))):
        flame(c, a, b, w, h * (1 + (.7 * math.exp(-boom * 1.2) if boom > 0 and i in (2, 3) else 0)), T * 1.1 + i * 3, i, lean=.22)
        glow(c, a, b - h * .4, h * 1.4, '#ff6a1f', .17 * f)
    if boom > 0:                                               # roof blows out: sparks
        for i in range(60):
            a = -math.pi / 2 + (_h2(i) - .5) * 2.4; v = 260 + 700 * _h2(i + 99); tt = boom
            px, py = 1680 + math.cos(a) * v * tt, 540 + math.sin(a) * v * tt + 420 * tt * tt; al = clamp(1.5 - tt)
            c.drawLine(px, py, px - math.cos(a) * 22, py - math.sin(a) * 22 - 16 * tt, stroke('#ffc35a', 4, al))
        k = clamp(boom / .5)
        glow(c, 1680, 540, 900, '#ffb04a', .75 * (1 - k))
    c.restore()
    # hero, long shadow first
    c.save(); cam(c, .95, X, Y, z, hr)
    c.save(); c.translate(960, 985); c.skew(-.15, 0); c.drawPath(path(spl([(-110, 0), (110, 0), (190, 150), (-190, 150)], True, 6)), skia.Paint(Color=col('#0c0410', .55), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); c.restore()
    c.translate(960, 1000 + 2 * math.sin(t * 2)); c.scale(1.12, 1.12)
    Lh = Light('#8a6a78', '#4a3866', '#ffa94a', '#120914', (.0, 1), .95, f)
    person(c, Lh, lambda x: warrior_back(x, t, .75, hot=.75 + .25 * f), [(full(linear(0, 420, 0, 1010, [('#ff9a4a', .0), ('#12061a', .75)])), skia.BlendMode.kMultiply, .55)], rimc='#ff9a3e', rimd=(0, 6), rima=.75 * f)
    c.restore()
    embers(c, t, 70, 1, speed=190, wind=130, size=2.6)
    # blurred foreground
    def fg(cc):
        x = Ctx(cc, Light('#3a2430', '#3a2850', '#ff9a4a', '#0c0610', (.6, -.6)), outer=10)
        column(x, -70, 1330, 170, 1500, '#6a4a4a'); debris(x, 1780, 1120, 2.4, 8)
        for i in range(40): a = 1300 + i * 24; tone(x, [(a, 1120, 1), (a + 16, 1120, 1), (a + 30 * math.sin(i * 3), 960 - 70 * _h2(i), 1)], '#140a18', n=3)
    c.save(); cam(c, 1.7, X, Y, z, hr); putbig(c, cached('s1fg', lambda: big(fg, 13, .5))); c.restore()
    embers(c, t, 14, 8, speed=330, wind=260, size=7, a=.8)
    c.drawRect(skia.Rect(0, 0, W, H), linear(0, 0, 0, H, [('#2a1050', .25), ('#ff7a2a', 0.), ('#1a0620', .3)]))


def _h2(n):
    from ink2d import _h
    return _h(n * 17 + 3)


# ---------------------------------------------------------------- shared close background (temple court, out of focus)
def court(c, t, X, Y, z, hr, blur=9, key='a', dx=0):
    c.save(); cam(c, .15, X, Y, z, hr); putbig(c, cached('sky' + key, lambda: big(lambda cc: (sky_night(cc, 760), [cloud(cc, a, b, s, '#4a2450', '#e0653f', '#2a1438', i) for i, (a, b, s) in enumerate(((200, 260, 1.2), (900, 160, 1.), (1600, 300, 1.4)))]), blur * .5, .5))); c.restore()
    c.save(); cam(c, .35, X, Y, z, hr); s = layer(lambda cc: (cc.scale(.5, .5), [smoke(cc, a + dx, 620, t, 10 + i, 14, 700, 130, ('#24102a', '#5a2838', '#c05a30'), 200) for i, a in enumerate((300, 1150, 1750))], [flame(cc, a + dx, 760, w, h, t * 1.1 + i, 60 + i, lean=.2) for i, (a, w, h) in enumerate(((240, 260, 420), (620, 200, 300), (1180, 240, 400), (1600, 280, 460), (1880, 200, 340)))]), W // 2, H // 2, 1., 4); put(c, s, 0, 0, .5); c.restore()
    def arch(cc):
        x = Ctx(cc, Light('#a06a68', '#4c3a6c', '#ffb04e', '#1a0c1c', (-.6, -.7)), lw=5)
        for i, a in enumerate((-160, 250, 720, 1320, 1800, 2200)): column(x, a, 980, 130, 900, '#c0a08a', 6, 1 if i == 2 else 0, i)
        shape(x, [(-OX, 80, 1), (-OX, -60, 1), (520, -60, 1), (560, 80, 1)], '#b0907c', sh=14, rim=8, lw=6, n=2)
        meander(x, -250, -30, 780, 60, '#5a2430')
        shape(x, [(1180, 80, 1), (1150, -60, 1), (W + OX, -60, 1), (W + OX, 80, 1)], '#b0907c', sh=14, rim=8, lw=6, n=2)
        meander(x, 1200, -30, 900, 60, '#5a2430')
        ground(cc, x, 960)
    c.save(); cam(c, .6, X, Y, z, hr); putbig(c, cached('arch' + key, lambda: big(arch, blur, .5)))
    for i, a in enumerate((240, 1180, 1620)): glow(c, a + dx, 620, 560, '#ff7a2a', .09 * flick(t, i))
    c.restore()


# ================================================================== SHOT 2: the face
def shot2(c, t):
    f = flick(t); z = kf(t, (0, 1.0), (4.2, 1.16), ease=lambda u: u); hx, hy, hr = drift(t, .9, 2)
    X, Y = hx + kf(t, (0, 40), (4.2, -20)), hy
    court(c, t, X, Y, z, hr, 4.5, 'b')
    for i in range(3): shaft(c, 300 + i * 210, -60, 700 + i * 260, 1150, 30, 130, '#ff9a4a', .13 * flick(t, i))
    # acting: head bowed and grieving -> lifts -> rage
    nod = kf(t, (0, 1.5), (.5, 1.6), (1.3, -.1, back), (4.2, -.2)); ang = kf(t, (0, .05), (1.5, .1), (2.5, 1.0, sm5)); sad = kf(t, (0, 1.), (1.5, .85), (2.4, 0., sm5))
    lid = kf(t, (0, .18), (1.0, .18), (1.35, .95, back), (2.2, .95), (2.28, .05), (2.42, 1.05, back), (3.2, .82))
    if 3.45 < t < 3.6: lid *= abs(t - 3.525) / .075
    turn = kf(t, (0, .1), (1.3, .1), (2.0, .42), (3.0, .34)) + .03 * noise(t * .8, 5)
    look = (kf(t, (0, .1), (1.4, .1), (1.55, .7), (2.2, .7), (2.35, .15)), kf(t, (0, .6), (1.3, .5), (1.5, 0)))
    o = kf(t, (2.9, 0), (3.0, .32), (3.12, .1), (3.24, .42), (3.4, .12), (3.55, .3), (3.75, 0)); hot = kf(t, (2.4, 0), (3.6, .85))
    sob = 5 * math.sin(t * 9) * kf(t, (0, 1), (1.2, 0)); shake = 3.2 * math.sin(t * 47) * kf(t, (2.5, 0), (3.2, 1))
    L = Light(mixc('#e9b59a', '#ffcaa2', f), '#574a86', '#ffb45a', '#170c17', (-.82, -.45), .95, f)
    c.save(); cam(c, 1., X, Y, z, hr); c.translate(900, 800 + sob); c.scale(1.66, 1.66)
    person(c, L, lambda x: warrior(x, t, hl=(-240, 330), hr=(240, 330), wind=.6, hot=hot, lean=.03 * math.sin(t), hx=shake, hy=nod * 13 + 3 * math.sin(t * 2.4), tilt=kf(t, (0, 5), (1.3, -1.5, back), (2.5, -4), (4.2, -2)) + shake * .1,
                                   head=dict(turn=turn, nod=nod, angry=ang, sad=sad, lid=lid, look=look, o=o, hot=hot)),
           [(full(linear(0, 0, W, 0, [('#ffb060', .95 * f), ('#ff9a50', .1), ('#241a5a', .85)], [0, .42, 1.])), skia.BlendMode.kSoftLight, .9),
            (full(linear(0, 300, 0, 1080, [('#000000', 0.), ('#0e0618', .85)])), skia.BlendMode.kMultiply, .8)],
           rimc='#5a8aff', rimd=(-7, 2), rima=.42, outer=8, lw=3.6)
    c.restore()
    s = layer(lambda cc: (cc.scale(.5, .5), flame(cc, 1780, 1200, 520, 620, t * 1.1, 91, lean=-.15), flame(cc, 60, 1230, 420, 480, t, 92, lean=.2)), W // 2, H // 2, 1., 12); put(c, s, 0, 0, .5, .92)
    embers(c, t, 46, 4, speed=220, wind=120, size=3.2); embers(c, t, 9, 14, speed=420, wind=260, size=8, a=.75)
    glow(c, 60, 700, 900, '#ff7a2a', .16 * f)


# ================================================================== SHOT 3: the frightened guard (over the hero's shoulder)
SYL = [(.25, .5), (.38, .1), (.5, .7), (.66, .15), (1.15, .6), (1.3, .2), (1.42, .8), (1.6, .25), (1.74, .7), (1.95, .1), (2.35, .95), (2.5, .5), (2.62, .9), (2.8, .35), (2.95, .8), (3.15, .5), (3.3, 0.)]


def shot3(c, t):
    f = flick(t, 4); z = kf(t, (0, 1.06), (3.8, 1.14), ease=lambda u: u); hx, hy, hr = drift(t, 1.1, 5)
    X, Y = hx + kf(t, (0, -20), (3.8, 30)), hy + kf(t, (2.2, 0), (2.5, -14, back), (3.0, 0))
    court(c, t, X, Y, z, hr, 4, 'c', -120)
    for i in range(3): shaft(c, 1500 - i * 180, -60, 900 - i * 200, 1150, 30, 140, '#ffa452', .12 * flick(t, i + 3))
    o = kf(t, (0, 0.), *SYL)
    fear = kf(t, (0, .5), (1.0, .6), (2.3, .8), (2.45, 1.5, back)); pt = sm(kf(t, (1.0, 0), (1.35, 1, back), (2.15, 1), (2.4, 0)))
    trem = 2.6 * math.sin(t * 42) * (.4 + .6 * clamp(fear - .4)); hop = -26 * math.sin(math.pi * clamp((t - 2.32) / .3))
    hd = (lerp(-150, -326, pt) + 8 * noise(t * 3, 3), lerp(90, -34, pt) + 14 * math.sin(t * 9) * o)
    if t > 2.35: hd = (-168 + trem * 2, 150 + trem)
    L = Light(mixc('#e6b496', '#ffc99c', f), '#5a4a84', '#ffb45a', '#170c17', (.7, -.6), .95, f)
    c.save(); cam(c, .95, X, Y, z, hr); c.translate(1180 + trem, 690 + hop); c.scale(1.5, 1.5)
    person(c, L, lambda x: soldier(x, t, turn=kf(t, (0, -.65), (1.05, -.65), (1.3, -.1), (2.1, -.1), (2.35, -.75, back)) + .04 * noise(t * 2, 2), lid=0.05 if (.82 < t < .9 or 1.9 < t < 1.97) else 1., o=o, fear=fear, look=(kf(t, (0, -.5), (1.05, -.5), (1.2, .6), (2.1, .6), (2.3, -.6)), .1), nod=.5 * math.sin(t * 7) * o, tilt=4 * math.sin(t * 5.3) * o + 2 * noise(t, 8), hx=trem, hy=6 * math.sin(t * 11) * o, hand=hd, wind=-.5, point=pt > .4),
           [(full(linear(0, 0, W, 0, [('#2a2260', .75), ('#ff9a50', .1), ('#ffb060', .95 * f)], [0, .5, 1.])), skia.BlendMode.kSoftLight, .85),
            (full(linear(0, 400, 0, 1080, [('#000000', 0.), ('#0e0618', .8)])), skia.BlendMode.kMultiply, .7)], rimc='#6a90ff', rimd=(6, 2), rima=.35, outer=8, lw=3.7)
    c.restore()
    embers(c, t, 40, 24, speed=200, wind=-110, size=3)
    # hero's head and shoulder, huge and out of focus
    turnb = kf(t, (2.5, 0), (3.1, 1))
    def ots(cc):
        cc.scale(.5, .5); cam(cc, 1.35, X, Y, z, hr); cc.translate(400 - turnb * 16, 1120 + 5 * math.sin(t * 2)); cc.scale(2.5, 2.5)
        both(cc, Light('#8a6f7c', '#463a66', '#ffb050', '#100812', (.8, -.4), .95, f), lambda x: warrior_back(x, t, -.4, blades=False), 7, 3)
    s = layer(lambda cc: (cc.translate(0, 330), ots(cc)), W // 2, H // 2 + 10, 1., 0)
    s2 = layer(lambda cc: cc.drawImage(s, 0, 0), W // 2, H // 2 + 10, 1., 8); put(c, s2, 0, -10, .5)
    # subtitle, hand-lettered feel
    for a, b, txt in ((.2, 1.0, 'Captain... the houses...'), (1.1, 2.2, 'that one over there...'), (2.3, 3.7, 'THAT ONE IS YOURS.')):
        if a <= t < b: subtitle(c, txt, t - a)
    embers(c, t, 8, 34, speed=400, wind=-240, size=8, a=.7)


def subtitle(c, s, u):
    f = skia.Font(skia.Typeface('Trebuchet MS', skia.FontStyle.Bold()), 46); w = f.measureText(s); k = back(clamp(u / .18)); y = 1000
    c.save(); c.translate(W / 2, y); c.scale(.8 + .2 * k, .8 + .2 * k); c.translate(-w / 2, 0)
    c.drawString(s, 0, 0, f, stroke('#120914', 12, clamp(u / .1))); c.drawString(s, 0, 0, f, P('#fff3dc', clamp(u / .1))); c.restore()


# ================================================================== SHOT 4: the eyes
def shot4(c, t):
    f = flick(t, 6); pun = kf(t, (.55, 0), (.72, 1, back)); z = 1 + .05 * t + .2 * pun; hx, hy, hr = drift(t, 1., 8)
    sh = 7 * kf(t, (.6, 0), (.75, 1), (1.8, .6)); hx += sh * math.sin(t * 61); hy += sh * math.sin(t * 73)
    c.drawRect(skia.Rect(0, 0, W, H), linear(0, 0, 0, H, ['#2a0f24', '#7a2020', '#ff7a2a']))
    s = layer(lambda cc: (cc.scale(.5, .5), [flame(cc, a, 1180, 420, 900, t * 1.3 + i, 80 + i) for i, a in enumerate((150, 700, 1250, 1800))]), W // 2, H // 2, 1., 12); put(c, s, 0, 0, .5)
    L = Light(mixc('#e0a488', '#ffc092', f), '#4e3f7c', '#ffb45a', '#150a14', (-.8, -.5), 1., f)
    c.save(); cam(c, 1., hx, hy, z, hr - 3); c.translate(940, 590); c.scale(4.2, 4.2)
    person(c, L, lambda x: warrior_head(x, t, turn=.12, nod=0., angry=kf(t, (0, .7), (.7, 1.12, back)), lid=kf(t, (0, .5), (.5, .5), (.56, .1), (.72, 1.22, back)), look=(.05 + .05 * math.sin(t * 40) * pun, 0), hot=kf(t, (.6, 0), (.9, 1)), wind=.5),
           [(full(linear(0, 0, W, 0, [('#ffb060', .95 * f), ('#ff9a50', .15), ('#1a1450', .9)], [0, .45, 1.])), skia.BlendMode.kSoftLight, .95),
            (full(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(960, 600), 1000, [col('#000000', 0), col('#120618', .9)], [.35, 1]))), skia.BlendMode.kMultiply, .9)], rimc=None, outer=4, lw=2.6)
    c.restore()
    if pun > 0:
        x = Ctx(c, Light(ink='#ffd08a')); k = kf(t, (.6, 1), (1.3, .25))
        for i in range(46):                          # speed lines
            a = math.tau * (i + .6 * _h2(i + int(t * 24) * 7)) / 46; r0 = 760 + 260 * _h2(i + int(t * 24)); ca, sa = math.cos(a), math.sin(a) * .62
            ink(x, [(960 + ca * r0, 560 + sa * r0), (960 + ca * 1250, 560 + sa * 1250), (960 + ca * 1800, 560 + sa * 1800)], 15, t1=1., a=.5 * k, n=2)
    embers(c, t, 22, 54, speed=520, wind=120, size=6)
    if .55 < t < .72: c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=col('#fff0d0', .5 * (1 - (t - .55) / .17)), BlendMode=skia.BlendMode.kPlus))


# ================================================================== SHOT 5: rage
def shot5(c, t):
    f = flick(t, 7); hit = t - 1.05; r = clamp(hit / .25); z = kf(t, (0, 1.12), (.95, 1.2), (1.12, .98, back), (4., 1.06)); hx, hy, hr = drift(t, 1.2, 11)
    if hit > 0:
        k = math.exp(-hit * 1.5); hx += 20 * k * math.sin(hit * 66); hy += 18 * k * math.sin(hit * 79); hr += .8 * k * math.sin(hit * 51)
    court(c, t, hx, hy, z, hr - 1.5, 4, 'd')
    er = spring(hit, 1.6, 4.) if hit > 0 else 0
    if hit > 0:                                      # wall of fire bursts up behind him
        c.save(); cam(c, .7, hx, hy, z, hr)
        s = layer(lambda cc: (cc.scale(.5, .5), [flame(cc, a, 1120, 400, (560 + 150 * _h2(i)) * er, t * 1.5 + i, 110 + i) for i, a in enumerate((80, 430, 800, 1150, 1500, 1850))]), W // 2, H // 2, 1., 2.5); put(c, s, 0, 0, .5)
        glow(c, 960, 640, 1300, '#ff8a2a', .42 * f * clamp(hit * 5)); c.restore()
    g = sm5(t / .9)                                   # gather, then throw the arms wide
    hl = (lerp(-210, 60, g), lerp(240, 150, g)); hr_ = (lerp(230, -40, g), lerp(260, 210, g)); bl, br = lerp(1.9, -.5, g), lerp(1.2, -2.65, g)
    if hit > 0:
        q = spring(hit, 2.1, 4.5); hl = (lerp(60, -405, q), lerp(150, -150, q)); hr_ = (lerp(-40, 405, q), lerp(210, -160, q)); bl, br = lerp(-.5, -2.15, q), lerp(-2.65, -1.0, q)
        hl = (hl[0] + 3 * math.sin(t * 60), hl[1] + 3 * math.sin(t * 53)); hr_ = (hr_[0] + 3 * math.sin(t * 57), hr_[1] + 3 * math.sin(t * 64))
    o = kf(t, (.95, .0), (1.12, 1.5, back), (2.9, 1.3), (3.3, .5)) + (.06 * math.sin(t * 38) if 1.1 < t < 3 else 0)
    L = Light(mixc('#d99a86', '#f7bd92', f), '#4c3f7a', '#ffb24e', '#140a14', (.05, .95) if hit > 0 else (-.8, -.4), 1., f)
    c.save(); cam(c, 1., hx, hy, z, hr); c.translate(960, 720 - 14 * r + 8 * (1 - r) * g); c.scale(1.24, 1.24)
    person(c, L, lambda x: warrior(x, t, hl=hl, hr=hr_, bl=bl, br=br, bs=.86, wind=lerp(.4, 1.1, r) * (1 + .2 * math.sin(t * 7)), hot=kf(t, (0, .25), (1.0, .4), (1.2, 1.)), hy=kf(t, (0, 0), (.9, 18), (1.15, -22, back), (4, -14)), hx=2.5 * math.sin(t * 50) * r, tilt=kf(t, (0, 0), (.9, 6), (1.2, -5, back)),
                                   head=dict(turn=kf(t, (0, .25), (.9, .5), (1.15, .0, back)), nod=kf(t, (0, 0), (.9, 1.3), (1.15, -1.5, back)), angry=1.1, lid=kf(t, (0, .7), (1.1, 1.1, back)), o=o, wide=1.12, hot=kf(t, (0, .5), (1.2, 1.)), look=(.05, 0))),
           [(full(radial(960, 1100, 1200, '#ff8a3a', .95 * f, '#2a1a66', .7)), skia.BlendMode.kSoftLight, .9),
            (full(linear(0, 520, 0, 1080, [('#000000', 0.), ('#0e0618', .75)])), skia.BlendMode.kMultiply, .65)], rimc='#ff9a3a', rimd=(0, 7), rima=.6 * clamp(hit * 4) * f, outer=8.5, lw=3.9)
    c.restore()
    if 0 < hit < .5:                                  # shock ring + impact lines
        k = hit / .5; p = stroke('#fff0c0', 46 * (1 - k), .7 * (1 - k)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)); c.drawOval(skia.Rect.MakeXYWH(960 - 1300 * k, 640 - 700 * k, 2600 * k, 1400 * k), p)
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=col('#ffd9a0', .26 * clamp(1 - hit / .14)), BlendMode=skia.BlendMode.kPlus))
    embers(c, t, 60, 64, speed=lerp(180, 520, r), wind=90, size=3.4); embers(c, t, 12, 74, speed=lerp(260, 700, r), wind=160, size=8, a=.8)
    s = layer(lambda cc: (cc.scale(.5, .5), flame(cc, 120, 1230, 460, lerp(260, 520, r), t * 1.2, 131, lean=.1), flame(cc, 1830, 1230, 480, lerp(260, 540, r), t * 1.2, 132, lean=-.1)), W // 2, H // 2, 1., 11); put(c, s, 0, 0, .5, .9)
    if t > 3.5: c.drawRect(skia.Rect(0, 0, W, H), P('#0a0410', sm((t - 3.5) / .45)))


SHOTS = [shot1, shot2, shot3, shot4, shot5]


def frame(t):
    s = surf(); c = s.getCanvas(); c.clear(col('#0a0410'))
    i = max(k for k in range(len(SHOTS)) if t >= CUTS[k] - 1e-6)
    SHOTS[i](c, t - CUTS[i])
    finish(c, s, t, bloom=.55, vig=.6, grain=.026)
    return s.makeImageSnapshot()


if __name__ == '__main__':
    import time
    if sys.argv[1] == 'stills':
        os.makedirs('stills', exist_ok=True)
        for v in sys.argv[2].split(','):
            t0 = time.time(); frame(float(v)).save(f'stills/s{float(v):06.2f}.png'); print(v, round(time.time() - t0, 2))
    elif sys.argv[1] == 'part':                      # worker: raw RGBA frames k, k+n, ... to png-less jpeg
        k, n, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(out, exist_ok=True)
        N = int(END * FPS); todo = [i for i in range(N) if not os.path.exists(f'{out}/f{i:05d}.jpg')] if len(sys.argv) < 6 else range(*map(int, sys.argv[5].split(',')))
        for i in list(todo)[k::n]:
            p = f'{out}/f{i:05d}.jpg'
            if os.path.exists(p) and os.path.getsize(p) > 1000: continue
            frame(i / FPS).save(p, skia.kJPEG, 96)
