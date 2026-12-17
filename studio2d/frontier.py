"""Frontier props and sets for the RDR2 video (original drawings in the channel's ink-and-cel style; no game assets).
Props draw into a Ctx x (x.c, x.L, x.mode) in local coordinates and are placed and lit with common.thing() / person().
Sets draw straight onto a canvas (often cached and blurred). Particles take the time t so they move every frame."""
import math, random
import skia
from ink2d import *
from ink2d import stroke, inv_fill
from film import cam, cached

# ------------------------------------------------------------------------------------- general helpers
def fg(c, V, depth, draw, blur=9, a=1.):
    """foreground layer at depth > 1, blurred"""
    im = layer(lambda cc: (cc.save(), cam(cc, depth, *V), draw(cc), cc.restore()), scale=.5, blur=blur)
    put(c, im, 0, 0, .5, a)


def sky(c, cols, stops=None, y0=0, y1=1080):
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), linear(0, y0, 0, y1, [(q, 1.) for q in cols], stops or [i / (len(cols) - 1) for i in range(len(cols))]))


def ridge_pts(seed, y0, amp, x0=-900, x1=3300, step=(60, 160), sharp=.5):
    rs = random.Random(seed); pts = [(x0, 1600, 1)]; x = x0
    while x < x1:
        y = y0 - abs(math.sin(x / 420 + seed)) * amp - rs.uniform(0, amp * sharp)
        pts.append((x, y, 1) if rs.random() < .3 else (x, y)); x += rs.uniform(*step)
    pts.append((x1, 1600, 1)); return pts


def mountains(c, V, depth, seed, y0, amp, colr, shade, rimc='#ffb070', ink_='#0c0810', fog=None, snow=None, d=(.7, -.6), key=None):
    """one inked mountain range at a parallax depth (cached big layer), optional snow caps and a fog band"""
    def draw(cc):
        x = Ctx(cc, Light(colr, shade, rimc, ink_, d), lw=4)
        pts = ridge_pts(seed, y0, amp)
        def inner(c_, p):
            for q in pts[1:-1:3]:
                ink(x, [(q[0] - 20, q[1] + 30), (q[0] + 6, q[1] + 110), (q[0] + 30, q[1] + 190)], 4, a=.3)
            if snow:
                for i in range(1, len(pts) - 1):
                    q = pts[i]
                    if q[1] < pts[i - 1][1] and q[1] < pts[i + 1][1] and q[1] < y0 - amp * .45:
                        qx, qy = q[0], q[1]
                        tone(x, [(qx - 110, qy + 120), (qx - 30, qy + 26), (qx, qy - 2), (qx + 40, qy + 30), (qx + 100, qy + 110), (qx + 50, qy + 84), (qx + 20, qy + 110), (qx - 20, qy + 80), (qx - 60, qy + 118)], snow, .9)
        shape(x, pts, colr, sh=36, rim=8, lw=4, n=3, inner=inner)
        if fog: cc.drawRect(skia.Rect(-900, y0 - 30, 3300, y0 + 220), linear(0, y0 - 30, 0, y0 + 220, [(fog, 0.), (fog, .6)]))
    im = cached(key or 'mt%d%d%s' % (seed, y0, colr), lambda: layer(lambda cc: (cc.translate(900, 0), draw(cc)), w=W + 1800))
    c.save(); cam(c, depth, *V); c.drawImage(im, -900, 0, skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()


def pine(x, X, Y, s=1., colr='#2a3a30', snow=None, seed=0):
    rs = random.Random(seed)
    shape(x, [(X - 6 * s, Y), (X + 6 * s, Y), (X + 5 * s, Y - 60 * s), (X - 5 * s, Y - 60 * s)], '#3a2a20', sh=2, rim=1, lw=2.4)
    for k in range(5):
        u = k / 5; w = (120 - 90 * u) * s; yb = Y - (40 + 260 * u) * s; yt = yb - (120 - 30 * u) * s
        pts = [(X - w, yb), (X - w * .55, yb - 14 * s), (X - w * .7, yb - 10 * s), (X, yt, 1), (X + w * .7, yb - 10 * s), (X + w * .55, yb - 14 * s), (X + w, yb)]
        shape(x, pts, colr, sh=8, rim=4, lw=3, n=4,
              inner=lambda cc, p, w=w, yb=yb: tone(x, [(X - w, yb), (X - w * .2, yb - 60 * s), (X + w * .1, yb + 4)], x.L.shade(colr), .4))
        if snow:
            tone(x, [(X - w * .9, yb - 6 * s), (X - w * .3, yb - 40 * s - rs.uniform(0, 10) * s), (X, yt + 20 * s), (X + w * .4, yb - 36 * s), (X + w * .85, yb - 8 * s), (X + w * .5, yb - 20 * s), (X - w * .4, yb - 18 * s)], snow, .95)


def motes(c, t, n=40, seed=0, col_='#ffd8a0', area=(0, 0, 1920, 1080), a=.6, size=(1.5, 4.), wind=(8, -6)):
    rs = random.Random(seed); x0, y0, x1, y1 = area
    for i in range(n):
        px = x0 + (rs.uniform(0, x1 - x0) + wind[0] * t + 18 * math.sin(t * .7 + i)) % (x1 - x0)
        py = y0 + (rs.uniform(0, y1 - y0) + wind[1] * t + 12 * math.sin(t * .9 + i * 2)) % (y1 - y0)
        r = rs.uniform(*size); tw = .5 + .5 * math.sin(t * rs.uniform(1.5, 4) + i)
        c.drawCircle(px, py, r, P(col_, a * (.4 + .6 * tw)))


def snowfall(c, t, n=160, seed=0, speed=90, wind=30, size=(1.5, 5.), a=.85, col_='#eef2ff', area=(0, 0, 1920, 1080)):
    rs = random.Random(seed); x0, y0, x1, y1 = area
    for i in range(n):
        sp = speed * rs.uniform(.6, 1.4); r = rs.uniform(*size)
        px = x0 + (rs.uniform(0, x1 - x0) + wind * t + 20 * math.sin(t * 1.3 + i)) % (x1 - x0)
        py = y0 + (rs.uniform(0, y1 - y0) + sp * t) % (y1 - y0)
        c.drawCircle(px, py, r, P(col_, a * rs.uniform(.5, 1.)))


def steam(c, x, y, t, a=.5, col_='#dfe6f0', n=7, rise=160, seed=0, drift=-120):
    """breath / steam puffs: soft circles that rise, grow and fade"""
    rs = random.Random(seed)
    for i in range(n):
        u = ((t * .55 + i / n) % 1.)
        px = x + drift * u + 20 * math.sin(t * 2 + i); py = y - rise * u
        r = 20 + 90 * u
        c.drawCircle(px, py, r, radial(px, py, r, col_, a * math.sin(math.pi * u) * .6))


def moths(c, t, X, Y, n=3, seed=0, col_='#e8dcc0'):
    rs = random.Random(seed)
    for i in range(n):
        r = rs.uniform(40, 110); sp = rs.uniform(1.4, 2.6) * (1 if i % 2 else -1); ph = rs.uniform(0, 6)
        px = X + r * math.cos(t * sp + ph) + 10 * math.sin(t * 9 + i); py = Y + r * .5 * math.sin(t * sp * 1.3 + ph)
        fl = abs(math.sin(t * 38 + i * 2))
        c.save(); c.translate(px, py)
        for s in (-1, 1): c.drawOval(skia.Rect(s * 2 - (6 if s < 0 else 0) * 1, -3 * fl - 1, s * 2 + (6 if s > 0 else 0), 3 * fl + 1), P(col_, .85))
        c.drawCircle(0, 0, 2, P('#4a3a2a')); c.restore()


def birds(c, t, n=5, y=220, seed=0, col_='#1a0c14', x0=-100, span=2200, speed=60, s=1.):
    rs = random.Random(seed)
    for i in range(n):
        px = x0 + (rs.uniform(0, span) + speed * t * rs.uniform(.8, 1.2)) % span; py = y + rs.uniform(-60, 60) + 8 * math.sin(t * 2 + i)
        f = math.sin(t * 9 + i * 1.7) * 10 * s
        c.drawPath(path(spl([(px - 16 * s, py - f), (px - 6 * s, py - 2), (px, py + 2 * s), (px + 6 * s, py - 2), (px + 16 * s, py - f)], False, 4), False), stroke(col_, 3 * s))


def dark_pool(c, x, y, r, a=.93, col_='#050307', inner=.18):
    """darkness everywhere except a pool of light at (x, y) radius r"""
    c.drawRect(skia.Rect(-500, -500, W + 500, H + 500), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
        skia.Point(x, y), max(r, 1), [col(col_, 0), col(col_, 0), col(col_, a * .55), col(col_, a)], [0., inner, .6, 1.])))


def whip(c, im, u, dx=1.):
    """whip-pan smear: im drawn with a strong horizontal blur and offset (u 0..1..0)"""
    b = 60 * u; o = -dx * 300 * u; p = skia.Paint(ImageFilter=skia.ImageFilters.Blur(b, 1.))
    c.save(); c.translate(W / 2, H / 2); c.scale(1.06, 1.06); c.translate(-W / 2, -H / 2)
    for k in (-1, 0, 1): c.drawImage(im, o + k * W, 0, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()


# ------------------------------------------------------------------------------------- journal page + handwriting
def journal_page(c, t, seed=0, tint='#e8dcc0'):
    def draw(cc):
        rs = random.Random(seed + 40)
        cc.drawRect(skia.Rect(0, 0, W, H), linear(0, 0, W, H, [(tint, 1.), (mixc(tint, '#c8b088', .4), 1.)]))
        for k in range(900):
            x0, y0 = rs.uniform(0, W), rs.uniform(0, H); l = rs.uniform(6, 30); a = rs.uniform(0, 6.3)
            cc.drawLine(x0, y0, x0 + l * math.cos(a), y0 + l * math.sin(a), stroke('#8a7050', .8, rs.uniform(.04, .12)))
        for y in range(160, 1060, 58): cc.drawLine(120, y, 1800, y, stroke('#7a8aa8', 1.6, .22))
        cc.drawLine(220, 0, 220, H, stroke('#b04a40', 1.6, .2))
        for k in range(3):
            X, Y, r = rs.uniform(300, 1700), rs.uniform(200, 900), rs.uniform(60, 130)
            cc.drawCircle(X, Y, r, stroke('#8a6034', rs.uniform(5, 12), .08)); cc.drawCircle(X, Y, r * .95, P('#9a7040', .04))
        cc.drawRect(skia.Rect(0, 0, 90, H), linear(0, 0, 90, 0, [('#3a2414', .55), ('#3a2414', 0.)]))
        cc.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), W * .62, [col('#000000', 0), col('#000000', 0), col('#3a2210', .55)], [0, .6, 1.])))
    im = cached('journal%d%s' % (seed % 7, tint), lambda: layer(draw))
    c.save(); c.translate(W / 2, H / 2); c.scale(1.02 + .004 * math.sin(t * .8), 1.02 + .004 * math.sin(t * .8)); c.rotate(.15 * math.sin(t * .3)); c.translate(-W / 2, -H / 2)
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()


def ink_text(c, txt, x, y, size, u, seed=0, color='#2a1a14', fname='Segoe Script'):
    """handwriting revealed left to right (u 0..1) with a soft ink bleed; centred on x"""
    if u <= 0: return
    f = skia.Font(skia.Typeface(fname, skia.FontStyle.Bold()), size); w = f.measureText(txt)
    x0 = x - w / 2; rv = x0 - 40 + (w + 80) * clamp(u)
    jx = jy = 0.
    c.saveLayer(None, None)
    c.drawString(txt, x0 + jx, y + jy, f, skia.Paint(AntiAlias=True, Color=col(color, .35), ImageFilter=skia.ImageFilters.Blur(3, 3)))
    c.drawString(txt, x0 + jx, y + jy, f, P(color, .95))
    c.drawRect(skia.Rect(rv - 60, y - size * 1.6, x0 + w + 400, y + size), skia.Paint(BlendMode=skia.BlendMode.kDstOut, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(rv - 60, 0), skia.Point(rv, 0)], [col('#000000', 0), col('#000000', 1)])))
    c.restore()


# ------------------------------------------------------------------------------------- desk props
def lantern(x, glass_a=1.):
    """hurricane lantern, base at (0,0), about 420 tall; the flame sits at (0,-170) (draw it with lantern_flame)"""
    L = x.L; brass, dk = '#8a6a34', '#3a2c1c'
    shape(x, [(-110, 0), (110, 0), (100, -40), (-100, -40)], brass, sh=6, rim=4, lw=4)                     # fuel tank
    shape(x, [(-96, -40), (96, -40), (80, -80), (-80, -80)], mixc(brass, '#000000', .2), sh=6, rim=3, lw=3.6)
    shape(x, [(-34, -80), (34, -80), (30, -110), (-30, -110)], dk, sh=3, rim=2, lw=3)                       # burner
    if x.mode == 'full':
        g = [(-70, -110), (-92, -170), (-84, -250), (-48, -290), (48, -290), (84, -250), (92, -170), (70, -110)]
        x.c.drawPath(path(dev(g, None, True, 6)), P('#fff0d0', .16 * glass_a))
        ink(x, [(-60, -130), (-76, -190), (-66, -250)], 6, c='#ffffff', a=.45 * glass_a, t0=.3, t1=.3)       # glass shine
        ink(x, g + [g[0]], 3, a=.6)
    for s in (-1, 1):                                                                                        # wire guards
        ink(x, [(s * 100, -40), (s * 108, -180), (s * 90, -300)], 5, c=dk)
    shape(x, [(-80, -296), (80, -296), (60, -330), (-60, -330)], brass, sh=5, rim=3, lw=3.6)                # cap
    shape(x, [(-36, -330), (36, -330), (26, -370), (-26, -370)], mixc(brass, '#000000', .25), sh=4, rim=3, lw=3.4)
    ink(x, [(-70, -350), (-60, -430), (0, -460), (60, -430), (70, -350)], 6, c=dk)                           # bail handle


def lantern_flame(c, X, Y, s, t, I=1.):
    if I <= 0: return
    glow(c, X, Y, 420 * s * I, '#ffb050', .55 * I)
    flame(c, X, Y + 30 * s, 26 * s * I, 70 * s * I, t, 3, n=3, a=min(1., I))
    glow(c, X, Y, 80 * s, '#fff0c0', .6 * I)


NAMES = [('T. Downes', '$10.00'), ('H. Mortimer', '$3.50'), ('A. Sloane', '$22.00'), ('J. Calloway', '$8.25'), ('R. Pruitt', '$15.00'),
         ('W. Kane', '$4.75'), ('E. Lucas', '$30.00'), ('B. Hale', '$6.00'), ('S. Marsh', '$12.50'), ('C. Abbott', '$9.00'), ('M. Fenn', '$18.00')]


def ledger(c, ticks=(), tick_u=1., L=None):
    """open account book on the canvas: pages ~1000x700 centred on (0,0); ticks = row indexes struck off"""
    rs = random.Random(3)
    pg = '#e4d6b4'; pg2 = '#d8c8a2'
    c.drawRect(skia.Rect(-530, -370, 530, 370), P('#3a2014'))                                               # cover edge
    for s, cc_ in ((-1, pg), (1, pg2)):
        p = path([(0, -352), (s * 500, -345), (s * 512, 352), (0, 360)])
        c.drawPath(p, P(cc_))
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        for k in range(14): c.drawLine(s * 20, -300 + k * 48, s * 500, -300 + k * 48, stroke('#7a8aa8', 1.4, .35))
        c.drawLine(s * 360 if s > 0 else -140, -340, s * 360 if s > 0 else -140, 350, stroke('#a04a3a', 1.6, .35))
        c.drawRect(skia.Rect(-40, -360, 40, 360), linear(-40, 0, 40, 0, [('#5a3a1a', 0.), ('#5a3a1a', .35), ('#5a3a1a', 0.)]))
        c.restore()
        c.drawPath(p, stroke('#2a1810', 3))
    fn = skia.Font(skia.Typeface('Segoe Script', skia.FontStyle.Bold()), 27); fs = skia.Font(skia.Typeface('Segoe Script'), 24)
    c.drawString('Accounts', -380, -318, fn, P('#2a1a14', .85))
    for i, (n, amt) in enumerate(NAMES[:7]):
        y = -262 + i * 48 + 30
        c.drawString(n, -470, y, fs, P('#2a1a24', .85)); c.drawString(amt, -126, y, fs, P('#2a1a24', .85))
    for i, (n, amt) in enumerate(NAMES[7:] + NAMES[:3]):
        y = -262 + i * 48 + 30
        c.drawString(n, 40, y, fs, P('#2a1a24', .85)); c.drawString(amt, 376, y, fs, P('#2a1a24', .85))
    for i in ticks:
        u = tick_u if i == ticks[-1] else 1.
        y = -262 + i * 48 + 22
        if u > 0: c.drawLine(-476, y, -476 + 470 * clamp(u), y + 2, stroke('#3a1a1a', 3.4, .85))


def glove(x, t, pencil=False, curl=0., colr='#6a4a30'):
    """gloved right hand from above, index finger pointing up (-y), wrist cuff at the bottom (0, 300)"""
    L = x.L; dk = mixc(colr, '#000000', .35)
    shape(x, [(-120, 380), (-104, 230), (104, 230), (130, 380)], mixc(colr, '#000000', .15), sh=10, rim=5, lw=4.2,       # gauntlet cuff
          inner=lambda cc, p: [ink(x, [(-100 + k * 50, 250), (-104 + k * 52, 370)], 2.2, a=.3) for k in range(5)])
    for k, (a_, b_) in enumerate(((10, -20), (46, -10), (78, 8))):                                               # curled fingers (knuckles)
        shape(x, [(a_ - 4, b_ + 40), (a_ - 6, b_ - 6), (a_ + 14, b_ - 26), (a_ + 36, b_ - 8), (a_ + 34, b_ + 40)], colr, sh=6, rim=4, lw=3.6)
    shape(x, [(-96, 240), (-110, 120), (-92, 30), (-40, -10), (60, -20), (104, 20), (110, 120), (96, 240)], colr, sh=12, rim=6, lw=4.4,
          inner=lambda cc, p: (tone(x, [(30, -40), (130, -40), (130, 260), (40, 260)], L.shade(colr), .5),
                               ink(x, [(-60, 60), (-20, 120), (40, 140)], 2.4, a=.3), ink(x, [(-80, 200), (0, 214), (80, 200)], 2.2, a=.35)))
    tip = (-56 + 10 * curl, -230 + 120 * curl)
    shape(x, limb_pts([(-44, 30), (-52, -90 + 50 * curl), tip], [52, 46, 40]), colr, raw=True, sh=8, rim=5, lw=4.2,
          inner=lambda cc, p: (ink(x, [(-70, -40), (-40, -46)], 2.2, a=.35), ink(x, [(-72, -130 + 60 * curl), (-42, -134 + 60 * curl)], 2.2, a=.35),
                               ink(x, [(-30, 0), (-34, -150 + 60 * curl)], 2, c=dk, a=.4)))
    shape(x, limb_pts([(-100, 160), (-128, 70), (-104, 0)], [50, 44, 36]), colr, raw=True, sh=8, rim=4, lw=4)               # thumb
    if pencil:
        shape(x, [(-98, -10), (-84, -18), (-26, -330), (-40, -326)], '#c89a58', raw=True, sh=3, rim=2, lw=3)
        shape(x, [(-40, -326), (-26, -330), (-36, -370)], '#3a3030', raw=True, sh=0, rim=0, lw=2.6)


def coin(x, X, Y, r=34, flat=1., colr='#c8a050', spin=0.):
    """flat=1: lying flat (seen at an angle), 0: standing on its edge; spin = angle while standing (width |cos|)"""
    rx = lerp(max(3., r * abs(math.cos(spin))), r, flat); ry = lerp(r, r * .55, flat); cy = Y - (1 - flat) * r
    shape(x, ell_pts(X + (1 - flat) * 4, cy + 7 * flat, rx + (1 - flat) * 3, ry), mixc(colr, '#000000', .4), sh=0, rim=0, lw=3)
    shape(x, ell_pts(X, cy, rx, ry), colr, sh=3, rim=3, lw=3,
          inner=lambda cc, p: (cc.drawOval(skia.Rect(X - rx * .7, cy - ry * .7, X + rx * .7, cy + ry * .7), stroke(x.L.shade(colr), 2.2)),
                               ink(x, [(X - rx * .55, cy - ry * .35), (X - rx * .1, cy - ry * .62)], 3, c='#fff4c0', a=.7)))


def ell_pts(cx, cy, rx, ry, n=20): return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]


def bill(x, X, Y, ang=0., colr='#9aa88a'):
    c = x.c; c.save(); c.translate(X, Y); c.rotate(ang)
    shape(x, [(-120, -50), (-40, -62), (30, -44), (118, -56), (110, 10), (124, 54), (20, 46), (-60, 60), (-126, 44), (-112, -6)], colr, sh=6, rim=3, lw=3,
          inner=lambda cc, p: (cc.drawRect(skia.Rect(-90, -34, 90, 34), stroke(mixc(colr, '#203020', .5), 3)), cc.drawCircle(0, 0, 20, stroke(mixc(colr, '#203020', .5), 3)),
                               ink(x, [(-60, -60), (-50, 60)], 2, a=.3), ink(x, [(40, -50), (30, 50)], 2, a=.3)))
    c.restore()


def fist(x, blood=1., colr='#d8a07e', sleeve='#5a4a3a'):
    """bare right fist, knuckles to camera (four rolled fingers, thumb across), about 340 wide; red smear on the knuckles"""
    L = x.L; dk = L.shade(colr)
    shape(x, [(-130, 150), (130, 150), (150, 460), (-150, 460)], sleeve, sh=10, rim=4, lw=4.2)                                  # sleeve
    shape(x, [(-150, 0), (-140, -60), (140, -70), (160, 0), (150, 170), (-140, 180)], colr, sh=12, rim=5, lw=4.4,               # back of the fingers
          inner=lambda cc, p: tone(x, [(-160, 80), (160, 80), (160, 200), (-160, 200)], dk, .5))
    for k in range(4):                                                                                                        # rolled fingers
        X = -112 + k * 76
        shape(x, [(X - 36, -70), (X - 30, -120), (X, -136), (X + 30, -122), (X + 38, -70), (X + 36, 20), (X, 34), (X - 34, 20)], colr, sh=6, rim=4, lw=3.6,
              inner=lambda cc, p, X=X: (tone(x, [(X - 40, -10), (X + 40, -10), (X + 40, 40), (X - 40, 40)], dk, .45),
                                        ink(x, [(X - 22, -62), (X + 22, -64)], 2.4, a=.45), ink(x, [(X - 18, -20), (X + 18, -22)], 2, a=.3),
                                        tone(x, [(X - 26, -130), (X + 26, -132), (X + 30, -96), (X - 30, -96)], '#9a1a1a', .75 * blood * (k in (1, 2, 3)))))
    shape(x, limb_pts([(-170, 120), (-60, 70), (60, 60)], [90, 70, 56]), colr, raw=True, sh=8, rim=4, lw=4.2,                    # thumb across
          inner=lambda cc, p: (ink(x, [(20, 44), (24, 76)], 2.4, a=.4), tone(x, [(-200, 100), (80, 80), (80, 140), (-200, 160)], dk, .4)))
    tone(x, [(-40, -126), (150, -130), (130, -100), (-30, -98)], '#8a1414', .55 * blood)


# ------------------------------------------------------------------------------------- farm
def shack(x, X, Y, s=1., wall='#7a6650', roof='#4a3e36', door=True):
    """Downes-style farm shack with a porch, ground at Y"""
    L = x.L; rs = random.Random(4)
    def P_(a, b, h=0): return (X + a * s, Y + b * s, 1) if h else (X + a * s, Y + b * s)
    shape(x, [P_(-300, 0), P_(-300, -300), P_(0, -440, 1), P_(300, -300), P_(300, 0)], wall, sh=18, rim=6, lw=4,
          inner=lambda cc, p: ([ink(x, [P_(-300 + k * 30, -10), P_(-300 + k * 30 + rs.uniform(-3, 3), -300 - 140 * (1 - abs(k * 30 - 300) / 300))], 2, a=.35) for k in range(1, 20)],
                               tone(x, [P_(-300, -300), P_(300, -300), P_(300, -250), P_(-300, -250)], L.shade(wall), .6)))
    shape(x, [P_(-350, -290), P_(0, -470, 1), P_(350, -290), P_(320, -270), P_(0, -430), P_(-320, -270)], roof, sh=6, rim=4, lw=4)
    shape(x, [P_(-80, 0), P_(-80, -190), P_(80, -190), P_(80, 0)], '#2a1e18' if door else wall, sh=6, rim=3, lw=3.6)
    shape(x, [P_(140, -210), P_(250, -210), P_(250, -120), P_(140, -120)], '#1e1a1e', sh=0, rim=2, lw=3.4,
          inner=lambda cc, p: (ink(x, [P_(195, -210), P_(195, -120)], 3), ink(x, [P_(140, -165), P_(250, -165)], 3), ink(x, [P_(150, -200), P_(190, -180)], 4, c='#8a8a9a', a=.4)))
    shape(x, [P_(-370, -170), P_(370, -170), P_(380, -150), P_(-380, -150)], roof, sh=4, rim=3, lw=3)                     # porch roof
    for a in (-350, 350): shape(x, [P_(a - 8, 0), P_(a - 8, -160), P_(a + 8, -160), P_(a + 8, 0)], '#5a4634', sh=3, rim=2, lw=3)
    shape(x, [P_(180, -440), P_(240, -440), P_(240, -340), P_(180, -370)], '#6a5a50', sh=4, rim=3, lw=3)                  # stovepipe


def fence(x, X0, X1, Y, h=130, seed=0, colr='#6a5440', broken=(2, 5)):
    rs = random.Random(seed); n = int((X1 - X0) / 170) + 1
    for k in range(n):
        X = X0 + k * 170 + rs.uniform(-10, 10); lean = rs.uniform(-8, 8)
        shape(x, [(X - 9, Y), (X + 9, Y), (X + 9 + lean, Y - h), (X - 9 + lean, Y - h - 6)], colr, sh=4, rim=2, lw=3)
        if k < n - 1:
            for j, yy in enumerate((Y - h * .75, Y - h * .35)):
                if k in broken and j == 0:
                    shape(x, [(X + 6, yy), (X + 90, yy + 50), (X + 86, yy + 62), (X + 2, yy + 12)], colr, sh=3, rim=2, lw=2.8)
                else:
                    shape(x, [(X, yy - 6), (X + 172, yy - 6 + rs.uniform(-6, 6)), (X + 172, yy + 6), (X, yy + 6)], colr, sh=3, rim=2, lw=2.8)


def dead_corn(x, X0, X1, Y, n=30, seed=0, colr='#8a7a4a', t=0., h=(120, 220)):
    rs = random.Random(seed)
    for i in range(n):
        X = rs.uniform(X0, X1); hh = rs.uniform(*h); w = 6 * math.sin(t * 1.3 + i) + rs.uniform(-10, 10)
        ink(x, [(X, Y), (X + w * .4, Y - hh * .5), (X + w, Y - hh)], 4.5, c=colr, t0=.6, t1=.1)
        for k in range(3):
            yy = Y - hh * (.3 + .2 * k); sx = 1 if (i + k) % 2 else -1
            ink(x, [(X + w * .3, yy), (X + sx * 30 + w * .4, yy + 10), (X + sx * 50 + w * .5, yy + 40)], 3, c=mixc(colr, '#5a4a2a', .3), t0=.4)


def washing_line(x, A, B, t, cloths=(('#c8b89a', .25), ('#8a6a5a', .5), ('#d8ccb0', .74)), wind=1.):
    L = x.L
    def at_(u): return (lerp(A[0], B[0], u), lerp(A[1], B[1], u) + 36 * math.sin(math.pi * u))
    ink(x, [at_(k / 10) for k in range(11)], 2.4, a=.8)
    for k, (cc_, u) in enumerate(cloths):
        px, py = at_(u); sw = (16 * math.sin(t * 2.2 + k * 1.3) + 10 * math.sin(t * 3.7 + k)) * wind
        shape(x, [(px - 40, py), (px + 40, py), (px + 46 + sw, py + 110), (px - 34 + sw, py + 104)], cc_, sh=6, rim=3, lw=3)


def pump(x, X, Y, s=1., colr='#4a4a50'):
    shape(x, [(X - 16 * s, Y), (X + 16 * s, Y), (X + 14 * s, Y - 150 * s), (X - 14 * s, Y - 150 * s)], colr, sh=4, rim=3, lw=3)
    shape(x, [(X - 14 * s, Y - 120 * s), (X - 60 * s, Y - 100 * s), (X - 60 * s, Y - 90 * s), (X - 14 * s, Y - 104 * s)], colr, sh=2, rim=2, lw=2.8)
    ink(x, [(X + 10 * s, Y - 150 * s), (X + 70 * s, Y - 190 * s)], 6 * s, c=colr)


def barrel(x, X, Y, s=1., colr='#6a4a30'):
    shape(x, [(X - 50 * s, Y), (X - 58 * s, Y - 70 * s), (X - 50 * s, Y - 140 * s), (X + 50 * s, Y - 140 * s), (X + 58 * s, Y - 70 * s), (X + 50 * s, Y)], colr, sh=8, rim=4, lw=3.4,
          inner=lambda cc, p: [ink(x, [(X - 60 * s, Y - k * s), (X + 60 * s, Y - k * s)], 4, c='#2a2a2a', a=.6) for k in (20, 120)])


def wheel(x, X, Y, r=90, colr='#5a4430', ang=0.):
    ink(x, [(X + r * math.cos(k * math.pi / 12), Y + r * math.sin(k * math.pi / 12)) for k in range(25)], 14, c=colr, t0=1, t1=1)
    for k in range(8):
        a = ang + k * math.pi / 4; ink(x, [(X, Y), (X + (r - 8) * math.cos(a), Y + (r - 8) * math.sin(a))], 6, c=colr, t0=1, t1=1)
    shape(x, ell_pts(X, Y, 18, 18, 10), colr, sh=0, rim=2, lw=3)


def ground(c, y0, cols=('#6a5240', '#3a2a20'), seed=0, patch=('#4a3628', '#8a6a4a'), n=40, x0=-600, x1=2600):
    c.drawRect(skia.Rect(x0, y0, x1, 1800), linear(0, y0, 0, 1300, [(cols[0], 1.), (cols[1], 1.)]))
    rs = random.Random(seed)
    for i in range(n):
        X, Y = rs.uniform(x0, x1), rs.uniform(y0 + 10, 1250); w = rs.uniform(30, 160) * (.5 + (Y - y0) / 500)
        c.drawOval(skia.Rect(X - w, Y - w * .12, X + w, Y + w * .12), P(patch[i % 2], rs.uniform(.25, .5)))
    for i in range(n * 2):
        X, Y = rs.uniform(x0, x1), rs.uniform(y0 + 10, 1250); hh = rs.uniform(8, 30) * (.5 + (Y - y0) / 400)
        c.drawLine(X, Y, X + rs.uniform(-6, 6), Y - hh, stroke('#5a5a34', 2.4, .5))


# ------------------------------------------------------------------------------------- horses and riders
def horse_eye_close(x, t, bl=0., colr='#5a3424', mane='#1e140e', strap='#2a1a12'):
    """close-up of a horse's head in profile facing left, filling a 1920x1080 frame: eye at (1060, 380), nostril at (230, 790)"""
    L = x.L; c = x.c; dk = mixc(colr, '#000000', .45); ear = math.sin(t * 1.1) * 8
    shape(x, [(1500, 120), (1600, -40), (2300, 0), (2300, 1300), (1500, 1300), (1560, 900)], colr, sh=30, rim=8, lw=5,          # neck
          inner=lambda cc, p: tone(x, [(1500, 700), (2300, 600), (2300, 1300), (1500, 1300)], L.shade(colr), .5))
    shape(x, [(1600, -60), (2300, -60), (2300, 420), (2120, 300), (1960, 160), (1780, 60), (1640, 20)], mane, sh=10, rim=8, lw=4.4,
          inner=lambda cc, p: [ink(x, [(1660 + k * 64, -40), (1700 + k * 70 + 20 * math.sin(t * 1.6 + k), 100 + k * 26), (1740 + k * 72 + 30 * math.sin(t * 1.6 + k), 260 + k * 24)], 4, c=L.lit(mane), a=.35) for k in range(10)])
    shape(x, [(1330 + ear, -60), (1400 + ear, -210, 1), (1490, -40), (1450, 60)], colr, sh=8, rim=6, lw=4.4,                   # ear
          inner=lambda cc, p: tone(x, [(1360 + ear, -40), (1400 + ear, -170), (1440, -40)], dk, .6))
    head = [(1520, 40), (1380, 70), (1180, 160), (900, 320), (620, 480), (380, 620), (200, 700), (110, 800), (120, 940), (220, 1030), (360, 1070),
            (560, 1040), (760, 990), (960, 960), (1160, 1010), (1380, 1060), (1560, 980), (1640, 760), (1640, 400)]
    def head_in(cc, p):
        tone(x, [(0, 900), (900, 860), (1700, 1000), (1700, 1300), (0, 1300)], L.shade(colr), .55)
        tone(x, [(600, 470), (1150, 170), (1400, 120), (1300, 260), (900, 420), (500, 600)], L.lit(colr), .3)
        cc.drawCircle(1200, 760, 250, stroke(dk, 6, .45)); tone(x, ell_pts(1150, 690, 170, 120, 16), L.lit(colr), .18)          # cheek muscle
        ink(x, [(700, 520), (560, 640), (420, 720)], 4, a=.3); ink(x, [(860, 600), (700, 760), (600, 880)], 3, a=.25)
        shape(x, [(180, 760), (250, 730), (300, 790), (270, 840), (220, 820)], '#140a08', sh=0, rim=0, lw=3)                      # nostril
        ink(x, [(150, 950), (260, 985), (390, 990)], 4, a=.7)                                                                       # mouth line
        tone(x, ell_pts(200, 880, 120, 90, 14), mixc(colr, '#2a1a14', .5), .5)                                                     # dark muzzle
    shape(x, head, colr, sh=34, rim=10, lw=5.2, inner=head_in)
    for pts_ in ([(300, 600), (360, 760), (430, 1050)], [(1420, 80), (1300, 400), (1160, 700), (980, 900), (430, 1000)]):        # bridle
        ink(x, pts_, 26, c=strap, t0=1, t1=1)
        ink(x, pts_, 6, c=L.lit(strap), a=.35, t0=1, t1=1)
    shape(x, ell_pts(430, 1000, 34, 34, 12), '#b8963c', sh=0, rim=4, lw=4, inner=lambda cc, p: cc.drawCircle(430, 1000, 18, P(colr)))
    ex, ey = 1060, 380
    shape(x, ell_pts(ex, ey + 4, 120, 86, 24), dk, sh=0, rim=0, lw=4)                                                           # socket
    op = 1 - bl
    def eye_in(cc, p):
        cc.drawOval(skia.Rect(ex - 90, ey - 58, ex + 90, ey + 58), P('#140a08'))
        cc.drawOval(skia.Rect(ex - 74, ey - 44, ex + 74, ey + 44), P('#2a1610'))
        cc.drawOval(skia.Rect(ex - 50, ey - 34, ex + 16, ey - 10), P('#ffe0b0', .4))
        cc.drawCircle(ex - 34, ey - 24, 9, P('#ffffff', .95)); cc.drawCircle(ex + 26, ey + 16, 4, P('#ffffff', .5))
        cc.drawRect(skia.Rect(ex - 120, ey - 80, ex + 120, ey - 80 + 150 * bl), P(colr))
    shape(x, [(ex - 98, ey + 6), (ex - 56, ey - 52 * max(op, .05)), (ex + 50, ey - 56 * max(op, .05)), (ex + 102, ey - 4), (ex + 50, ey + 48 * max(op, .05)), (ex - 50, ey + 46 * max(op, .05))],
          '#1a0e0a', sh=0, rim=0, lw=4.4, inner=eye_in)
    lid_y = lerp(ey - 58, ey + 26, bl)
    ink(x, [(ex - 104, ey + 4), (ex - 56, lid_y - 4), (ex + 50, lid_y - 7), (ex + 104, ey - 6)], 6, t0=.3, t1=.3)
    for k in range(9):
        u = k / 8; bx = lerp(ex - 74, ex + 90, u); by = lid_y - 5 - 14 * math.sin(math.pi * u)
        ink(x, [(bx, by), (bx + 15, by - 22 - 6 * math.sin(math.pi * u)), (bx + 28, by - 25)], 3, t0=.5)
    ink(x, [(ex - 100, ey - 74), (ex - 16, ey - 108), (ex + 92, ey - 92)], 4, a=.45)


def rider_back(x, t, gait=0., colr='#5a3424', coat='#4a3a2c', hat='#3a2e26', mane='#1e140e', step=0.):
    """horse and rider seen from behind, ground at (0,0), about 900 tall. step = gait phase (radians)"""
    L = x.L; c = x.c
    bob = 10 * abs(math.sin(step)) * gait
    for s, ph in ((-1, 0.), (1, math.pi)):                                                                       # hind legs
        u = math.sin(step + ph) * gait
        top = (s * 90, -330); knee = (s * 100, -170 + 20 * u); hoof = (s * 96 + 6 * u, -10 + 30 * max(0, u))
        shape(x, limb_pts([top, knee, hoof], [90, 52, 44]), colr, raw=True, sh=8, rim=4, lw=4)
        shape(x, [(hoof[0] - 30, hoof[1] - 16), (hoof[0] + 30, hoof[1] - 16), (hoof[0] + 32, hoof[1] + 10), (hoof[0] - 32, hoof[1] + 10)], '#1e1612', sh=2, rim=2, lw=3)
    c.save(); c.translate(0, -bob)
    shape(x, [(-210, -330), (-230, -460), (-170, -590), (-40, -620), (0, -600), (40, -620), (170, -590), (230, -460), (210, -330), (120, -280), (0, -300), (-120, -280)],
          colr, sh=18, rim=8, lw=4.6, inner=lambda cc, p: (tone(x, [(-240, -420), (240, -420), (240, -260), (-240, -260)], L.shade(colr), .5),
                                                         ink(x, [(0, -600), (0, -420)], 3, a=.4), ink(x, [(-150, -560), (-120, -470)], 3, c=L.lit(colr), a=.4)))
    sw = 30 * math.sin(t * 2.6) + 14 * math.sin(t * 4.1)
    shape(x, [(-30, -580), (30, -580), (40 + sw * .5, -420), (30 + sw, -250), (0 + sw, -220), (-30 + sw, -250), (-40 + sw * .5, -420)], mane, sh=6, rim=4, lw=3.6,   # tail
          inner=lambda cc, p: [ink(x, [(-14 + k * 10, -560), (-10 + k * 10 + sw * .6, -380), (-10 + k * 8 + sw, -250)], 2.2, c=L.lit(mane), a=.4) for k in range(4)])
    for s in (-1, 1):                                                                                            # saddle bags
        shape(x, [(s * 170, -700), (s * 250, -690), (s * 256, -560), (s * 170, -560)], '#4a3020', sh=6, rim=3, lw=3.6)
    shape(x, [(-150, -700), (150, -700), (130, -640), (-130, -640)], '#3a2618', sh=4, rim=3, lw=3.6)               # saddle
    for s in (-1, 1):                                                                                            # rider legs hanging
        shape(x, [(s * 120, -700), (s * 190, -690), (s * 200, -520), (s * 150, -500)], '#4a4038', sh=5, rim=3, lw=3.6)
    shape(x, [(-130, -700), (-150, -820), (-140, -930), (-90, -980), (90, -980), (140, -930), (150, -820), (130, -700)], coat, sh=14, rim=8, lw=4.4,
          inner=lambda cc, p: (ink(x, [(0, -970), (0, -720)], 3, a=.4), tone(x, [(-160, -1000), (-40, -1000), (-60, -700), (-160, -700)], L.shade(coat), .45),
                               ink(x, [(-100, -880), (-60, -800)], 2.4, a=.3), ink(x, [(100, -880), (70, -790)], 2.4, a=.3)))
    for s in (-1, 1):
        shape(x, limb_pts([(s * 120, -950), (s * 166, -850), (s * 120, -760)], [60, 50, 40]), coat, raw=True, sh=6, rim=4, lw=4)
    shape(x, [(-46, -980), (46, -980), (40, -1030), (-40, -1030)], '#c8a080', sh=3, rim=2, lw=3)                 # neck
    shape(x, ell_pts(0, -1060, 64, 56, 16), '#6a4a30', sh=6, rim=4, lw=3.8)                                      # hair back of head
    shape(x, ell_pts(0, -1090, 150, 26, 20), hat, sh=6, rim=5, lw=4)                                             # hat brim
    shape(x, [(-64, -1090), (-60, -1170), (-20, -1184), (0, -1170), (20, -1184), (60, -1170), (64, -1090)], hat, sh=8, rim=5, lw=4,
          inner=lambda cc, p: tone(x, [(-70, -1110), (70, -1110), (70, -1090), (-70, -1090)], '#1a1410', .8))
    c.restore()


def hat_side(x, colr='#3a2e26', band='#1a1410'):
    """cowboy hat, 3/4 view, about 300 wide, centred at (0,0)"""
    L = x.L
    shape(x, [(-160, 20), (-120, -8), (-40, -18), (60, -14), (150, -24), (170, 0), (120, 30), (0, 44), (-120, 40)], colr, sh=8, rim=5, lw=4,
          inner=lambda cc, p: tone(x, [(-170, 20), (170, 20), (170, 50), (-170, 50)], L.shade(colr), .5))
    shape(x, [(-80, -10), (-84, -90), (-40, -120), (0, -100), (40, -124), (84, -92), (80, -8)], colr, sh=10, rim=5, lw=4,
          inner=lambda cc, p: (tone(x, [(20, -130), (100, -130), (100, 0), (20, 0)], L.shade(colr), .4), ink(x, [(0, -100), (2, -60)], 3, a=.45),
                               tone(x, [(-90, -36), (90, -36), (90, -10), (-90, -10)], band, .9)))


def hand_side(x, colr='#d8a07e', grip=1., glove_=None, sleeve='#4a4038'):
    """hand from the side, back of the hand to camera, reaching right; thumb over and fingers under an edge at (0,0); wrist near (-230, 30)"""
    L = x.L; cc_ = glove_ or colr; dk = L.shade(cc_)
    shape(x, [(-560, -40), (-250, -70), (-226, 120), (-560, 150)], sleeve, sh=10, rim=5, lw=4.2,
          inner=lambda cc, p: (ink(x, [(-280, -60), (-262, 116)], 3, a=.4), tone(x, [(-560, 70), (-230, 60), (-230, 150), (-560, 150)], L.shade(sleeve), .5)))
    for k in range(3):                                                                    # lower fingers curled under the edge
        y = 22 + k * 30; g = grip
        shape(x, limb_pts([(-40, y - 6), (16 - 10 * (1 - g), y + 4), (lerp(30, -6, g), y + 30)], [34, 30, 26]), cc_, raw=True, sh=4, rim=3, lw=3.4)
    shape(x, [(-250, -50), (-180, -76), (-80, -70), (-20, -42), (6, 2), (-6, 70), (-60, 100), (-160, 104), (-238, 96)], cc_, sh=10, rim=5, lw=4.2,
          inner=lambda cc, p: (tone(x, [(-250, 50), (10, 40), (10, 110), (-250, 110)], dk, .45),
                               ink(x, [(-70, -60), (-40, -10), (-44, 60)], 2.4, a=.35), [ink(x, [(-200 + k * 40, -40), (-120 + k * 30, -20)], 2, a=.25) for k in range(3)]))
    shape(x, limb_pts([(-30, -26), (30, -10 + 20 * (1 - grip)), (lerp(46, 20, grip), 26)], [38, 32, 28]), cc_, raw=True, sh=5, rim=3, lw=3.6,     # index finger
          inner=lambda cc, p: ink(x, [(14, -14), (24, 2)], 2, a=.35))
    shape(x, limb_pts([(-170, -40), (-90, -86), (-10, -66)], [52, 42, 34]), cc_, raw=True, sh=6, rim=4, lw=3.8,                                 # thumb on top
          inner=lambda cc, p: ink(x, [(-40, -84), (-30, -64)], 2.2, a=.4))


# ------------------------------------------------------------------------------------- snow cabin, candle, baby
def cabin(x, X, Y, s=1., lit=1., wall='#5a4030', snow='#e8eef6'):
    L = x.L
    def P_(a, b, h=0): return (X + a * s, Y + b * s, 1) if h else (X + a * s, Y + b * s)
    shape(x, [P_(-260, 0), P_(-260, -220), P_(260, -220), P_(260, 0)], wall, sh=14, rim=4, lw=4,
          inner=lambda cc, p: [ink(x, [P_(-260, -20 - k * 40), P_(260, -24 - k * 40)], 3, c='#1e140e', a=.6) for k in range(6)])
    shape(x, [P_(-310, -200), P_(0, -380, 1), P_(310, -200), P_(280, -190), P_(-280, -190)], snow, sh=10, rim=6, lw=4,
          inner=lambda cc, p: tone(x, [P_(-310, -230), P_(0, -380), P_(0, -190), P_(-310, -190)], L.shade(snow), .35))
    shape(x, [P_(130, -340), P_(190, -340), P_(190, -250), P_(130, -290)], '#5a5050', sh=4, rim=3, lw=3)
    shape(x, [P_(-170, -160), P_(-60, -160), P_(-60, -70), P_(-170, -70)], mixc('#3a2a20', '#ffc070', lit), sh=0, rim=0, lw=3.4,
          inner=lambda cc, p: (ink(x, [P_(-115, -160), P_(-115, -70)], 3), ink(x, [P_(-170, -115), P_(-60, -115)], 3)))
    shape(x, [P_(40, 0), P_(40, -150), P_(140, -150), P_(140, 0)], '#2a1e16', sh=4, rim=2, lw=3.4)
    shape(x, [P_(-300, 4), P_(-200, -18), P_(0, -10), P_(200, -20), P_(300, 4), P_(320, 30), P_(-320, 30)], snow, sh=4, rim=3, lw=3)


def candle(x, h=160, colr='#e8dcc0'):
    """candle in a tin holder, base at (0,0); wick top at (0, -h-30)"""
    shape(x, ell_pts(0, -6, 90, 22, 18), '#8a7a6a', sh=4, rim=3, lw=3.4)
    shape(x, [(-80, -6), (80, -6), (76, 10), (-76, 10)], '#6a5a4a', sh=2, rim=2, lw=3)
    shape(x, [(-28, -10), (28, -10), (28, -h), (14, -h - 8), (-10, -h - 4), (-28, -h)], colr, sh=8, rim=5, lw=3.6,
          inner=lambda cc, p: (tone(x, [(4, -h - 10), (30, -h - 10), (30, 0), (4, 0)], x.L.shade(colr), .4), ink(x, [(-20, -h), (-18, -h + 60)], 4, c=colr, a=.7)))
    ink(x, [(0, -h - 4), (2, -h - 26)], 3.4, c='#1a1010')


def candle_flame(c, X, Y, t, s=1., lean=0., I=1.):
    glow(c, X, Y, 520 * s, '#ffa040', .5 * I)
    flame(c, X, Y + 30 * s, 22 * s, 64 * s, t, 5, n=3, lean=lean, a=I)
    glow(c, X, Y - 10 * s, 70 * s, '#fff0c0', .55 * I)


def crib(x, X0, X1, Y, colr='#7a5a3a', h=300):
    shape(x, [(X0, Y - h), (X1, Y - h), (X1, Y - h + 26), (X0, Y - h + 26)], colr, sh=4, rim=3, lw=3.6)
    shape(x, [(X0, Y - 30), (X1, Y - 30), (X1, Y), (X0, Y)], colr, sh=4, rim=3, lw=3.6)
    n = int((X1 - X0) / 60)
    for k in range(n + 1):
        a = X0 + k * (X1 - X0) / n
        shape(x, [(a - 9, Y - h + 20), (a + 9, Y - h + 20), (a + 9, Y - 26), (a - 9, Y - 26)], colr, sh=3, rim=2, lw=3)


def bundle(x, t, colr='#e0d4bc', skin='#f0c4a8', sleep=1.):
    """swaddled baby, face at (0,-60), about 260 tall, lying diagonally"""
    L = x.L; br = breathe(-20, t * 1.6, .02)
    shape(x, [(-150, 40), (-120, -90), (-40, -150), (60, -150), (130, -90), (150, 20), (120, 110), (20, 150), (-100, 130)], colr, f=br, sh=12, rim=6, lw=4,
          inner=lambda cc, p: (tone(x, [(-160, 40), (160, 0), (160, 160), (-160, 160)], L.shade(colr), .45),
                               ink(x, [(-130, 60), (0, 20), (130, -20)], 3, f=br, a=.4), ink(x, [(-100, 110), (40, 70), (140, 40)], 3, f=br, a=.35)))
    shape(x, ell_pts(-6, -60, 64, 58, 18), skin, sh=8, rim=4, lw=3.6,
          inner=lambda cc, p: (tone(x, [(-30, -10), (60, -10), (60, 10), (-30, 10)], L.shade(skin), .3), tone(x, ell_pts(-40, -40, 14, 9, 10), '#e88a80', .35), tone(x, ell_pts(28, -40, 14, 9, 10), '#e88a80', .35)))
    for s in (-1, 1): ink(x, [(s * 26 - 18, -66), (s * 26 - 6, -60 + 2 * sleep), (s * 26 + 6, -66)], 3, t0=.3, t1=.3)
    ink(x, [(-14, -34), (-6, -31), (2, -34)], 2.6, a=.8)
    shape(x, [(-80, -70), (-60, -130), (0, -150), (60, -130), (78, -76), (40, -110), (-40, -112)], '#c8bca4', sh=4, rim=3, lw=3.4)    # cap


def baby_hand(x, grip=0., skin='#f0c4a8'):
    """a newborn's hand (wrist at (-150, 40)) closing round an adult finger lying along y=0 from the right; grip 0..1"""
    L = x.L
    shape(x, [(-300, 40), (-160, 10), (-140, 140), (-300, 160)], '#e0d4bc', sh=6, rim=3, lw=3.4,
          inner=lambda cc, p: ink(x, [(-180, 20), (-170, 130)], 2.4, a=.4))
    shape(x, [(-170, 20), (-120, -16), (-56, -24), (-24, 8), (-30, 60), (-80, 96), (-150, 100)], skin, sh=8, rim=4, lw=3.2,
          inner=lambda cc, p: (tone(x, [(-170, 60), (-20, 50), (-20, 110), (-170, 110)], L.shade(skin), .35), ink(x, [(-120, 40), (-90, 54)], 2, a=.3)))
    for k in range(4):
        bx = -112 + k * 27; g = clamp(grip * 1.25 - k * .08)
        tip = (lerp(bx - 4, bx + 10, g), lerp(-62, 2, g)); mid = (lerp(bx - 2, bx + 16, g), lerp(-44, -40, g))
        shape(x, limb_pts([(bx, -14), mid, tip], [34, 31, 28]), skin, raw=True, sh=2, rim=2, lw=2.4)
    shape(x, limb_pts([(-150, 50), (-110, 40 - 14 * grip), (-74, 18 + 10 * grip)], [30, 26, 22]), skin, raw=True, sh=4, rim=2, lw=2.6)


def adult_finger(x, colr='#e6b898', length=380):
    """an adult index finger lying along y=0, tip at (-80, 0), running into the back of a hand on the right"""
    L = x.L
    shape(x, [(length - 40, -110), (length + 500, -150), (length + 520, 200), (length - 20, 150), (length - 60, 40)], colr, sh=12, rim=5, lw=4,
          inner=lambda cc, p: tone(x, [(length - 60, 60), (length + 600, 60), (length + 600, 220), (length - 60, 220)], L.shade(colr), .45))
    shape(x, [(-60, -30), (length, -44), (length + 20, 46), (-60, 36), (-86, 4)], colr, sh=8, rim=4, lw=3.8,
          inner=lambda cc, p: (tone(x, [(-90, 16), (length + 20, 22), (length + 20, 56), (-90, 56)], L.shade(colr), .4),
                               [ink(x, [(a_, -32), (a_ + 6, -6), (a_ + 2, 18)], 2.2, a=.35) for a_ in (110, 130, 270, 290)]))
    shape(x, [(-76, -18), (-20, -24), (-14, 14), (-70, 18)], mixc(colr, '#ffffff', .3), sh=0, rim=0, lw=2.4)
