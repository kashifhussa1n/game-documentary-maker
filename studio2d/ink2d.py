"""ink2d: a smooth 60 fps, hand-inked 2D cartoon engine on Skia (no AI images, all vector).

Every shape is a list of control points. Points pass through live deformers before they are inked, so
bodies, hair and cloth bend continuously. Each form gets: base colour, hard shadow, rim light, thick-thin
line. Whole characters are lit afterwards (colour light, gradients, silhouette rim)."""
import math, random
import os, skia

W, H = 1920, 1080


# ------------------------------------------------------------------ maths
def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def lerp(a, b, u): return a + (b - a) * u
def sm(u): u = clamp(u); return u * u * (3 - 2 * u)
def sm5(u): u = clamp(u); return u * u * u * (u * (u * 6 - 15) + 10)


def back(u, s=1.9):
    u = clamp(u) - 1
    return u * u * ((s + 1) * u + s) + 1


def spring(u, f=3.2, d=5.0):
    """0 -> 1 with overshoot and settle; u in seconds"""
    return 0. if u <= 0 else 1 - math.exp(-d * u) * math.cos(f * math.tau * u)


def kf(t, *keys, ease=sm):
    """keyframes ((t, v), (t, v, easefn)...)"""
    if t <= keys[0][0]:
        return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            e = b[2] if len(b) > 2 else ease
            u = e((t - a[0]) / max(1e-6, b[0] - a[0]))
            return lerp(a[1], b[1], u)
    return keys[-1][1]


def _h(n):
    n = (int(n) * 374761393 + 668265263) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65535.


def noise(x, seed=0):
    """smooth 1D value noise in -1..1"""
    i = math.floor(x); f = x - i; f = f * f * (3 - 2 * f)
    return lerp(_h(i + seed * 911), _h(i + 1 + seed * 911), f) * 2 - 1


def noise2(x, y, seed=0):
    ix, iy = math.floor(x), math.floor(y); fx, fy = x - ix, y - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    q = lambda a, b: _h(a * 7919 + b * 104729 + seed * 911)
    return lerp(lerp(q(ix, iy), q(ix + 1, iy), fx), lerp(q(ix, iy + 1), q(ix + 1, iy + 1), fx), fy) * 2 - 1


# ------------------------------------------------------------------ colour
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def col(c, a=1.):
    r, g, b = rgb(c) if isinstance(c, str) else c
    return skia.Color(int(clamp(r, 0, 255)), int(clamp(g, 0, 255)), int(clamp(b, 0, 255)), int(clamp(a) * 255))
def mixc(a, b, u):
    a, b = [rgb(x) if isinstance(x, str) else x for x in (a, b)]
    return tuple(lerp(p, q, u) for p, q in zip(a, b))
def mulc(a, b):
    a, b = [rgb(x) if isinstance(x, str) else x for x in (a, b)]
    return tuple(p * q / 255 for p, q in zip(a, b))


class Light:
    """scene light: tints every base colour, its shadow, its rim and the ink itself"""
    def __init__(s, key='#ffffff', shade='#8a7fa8', rim='#ffe0a0', ink='#1a1017', d=(-.6, -.8), rim_a=.9, flick=1.):
        s.key, s.shadec, s.rim, s.ink, s.rim_a, s.flick = key, shade, rim, ink, rim_a, flick
        n = math.hypot(*d); s.d = (d[0] / n, d[1] / n)
    def base(s, c): return mulc(c, s.key)
    def shade(s, c): return mulc(mulc(c, s.key), s.shadec)
    def lit(s, c): return mixc(mulc(c, s.key), s.rim, .62)


# ------------------------------------------------------------------ points -> paths
def spl(pts, closed=True, n=7):
    """Catmull-Rom. A point (x, y, 1) is a sharp corner."""
    m = len(pts); out = []
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p1, p2 = pts[i], pts[(i + 1) % m]
        p0 = pts[i - 1] if (closed or i > 0) else p1
        p3 = pts[(i + 2) % m] if (closed or i + 2 < m) else p2
        c1 = len(p1) > 2 and p1[2]; c2 = len(p2) > 2 and p2[2]
        t1 = (0, 0) if c1 else ((p2[0] - p0[0]) * .5, (p2[1] - p0[1]) * .5)
        t2 = (0, 0) if c2 else ((p3[0] - p1[0]) * .5, (p3[1] - p1[1]) * .5)
        if c1: t1 = ((p2[0] - p1[0]) * .7, (p2[1] - p1[1]) * .7)
        if c2: t2 = ((p2[0] - p1[0]) * .7, (p2[1] - p1[1]) * .7)
        for k in range(n):
            u = k / n; u2 = u * u; u3 = u2 * u
            a, b, c, d = 2 * u3 - 3 * u2 + 1, u3 - 2 * u2 + u, -2 * u3 + 3 * u2, u3 - u2
            out.append((a * p1[0] + b * t1[0] + c * p2[0] + d * t2[0], a * p1[1] + b * t1[1] + c * p2[1] + d * t2[1]))
    if not closed:
        out.append(tuple(pts[-1][:2]))
    return out


def path(q, closed=True):
    p = skia.Path(); p.moveTo(*q[0])
    for a in q[1:]:
        p.lineTo(*a)
    if closed:
        p.close()
    return p


BOIL = [0., 0]   # line boil: [amplitude in local units, seed]; a project sets it per frame (seed changes ~15x a second). 0 = off.


def dev(pts, f, closed=True, n=7):
    q = spl(pts, closed, n)
    if BOIL[0]:
        a_, s_ = BOIL
        q = [(p[0] + a_ * (math.sin(i * 12.9898 + s_ * 78.233) * 43758.5453 % 1 * 2 - 1), p[1] + a_ * (math.sin(i * 39.346 + s_ * 11.135) * 24634.6345 % 1 * 2 - 1)) for i, p in enumerate(q)]
    return [f(*a) for a in q] if f else q


# deformers -------------------------------------------------------------
def sway(ax, ay, amp, t, speed=1.7, k=.006, power=1.35, ref=200., seed=0, wind=0.):
    """hair/cloth: bends more the further a point is from its anchor, with a travelling lag"""
    def f(x, y):
        d = math.hypot(x - ax, y - ay); g = (d / ref) ** power
        w = math.sin(t * speed * math.tau * .5 - d * k * 2 + seed) * .7 + math.sin(t * speed * 2.1 - d * k * 3.1 + seed * 2.3) * .3
        return x + amp * g * (w + wind), y + amp * g * w * .22 - abs(wind) * amp * g * .12
    return f


def breathe(cy, t, a=.012, speed=.42, w=260.):
    def f(x, y):
        s = math.sin(t * speed * math.tau) * a; g = math.exp(-((y - cy) / w) ** 2)
        return x * (1 + s * g), y - s * g * 95
    return f


def chain(*fs):
    fs = [f for f in fs if f]
    def f(x, y):
        for g in fs:
            x, y = g(x, y)
        return x, y
    return f


# ------------------------------------------------------------------ inking
class Ctx:
    """canvas + light + pass. pass 'outer' draws only the fat silhouette; 'full' draws everything."""
    def __init__(s, c, L, outer=9., lw=4.2):
        s.c, s.L, s.mode, s.outer, s.lw = c, L, 'full', outer, lw


def P(c, a=1., **k): return skia.Paint(AntiAlias=True, Color=col(c, a), **k)
def stroke(c, w, a=1.): return skia.Paint(AntiAlias=True, Color=col(c, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def inv_fill(c, p, paint, dx=0., dy=0.):
    """fill everything (inside the current clip) outside path p shifted by (dx, dy). Same result as an inverse-filled
    path, but also correct on the GPU, where inverse fills inside a clip spill over the whole clip box."""
    q = skia.Path(p); q.offset(dx, dy)
    c.save(); c.clipPath(q, skia.ClipOp.kDifference, True); c.drawPaint(paint); c.restore()


def shape(x, pts, fill, f=None, lw=None, sh=10, rim=0, inner=None, closed=True, n=7, shd=None, rimd=None, raw=False, outer=True, grad=0., line=True):
    """one inked, cel-shaded form. sh/rim = shadow and rim width in px; inner(c) draws clipped details"""
    c, L = x.c, x.L
    q = ([f(*a) for a in pts] if f else pts) if raw else dev(pts, f, closed, n)
    p = path(q)
    lw = x.lw if lw is None else lw
    if x.mode == 'outer':
        if outer and line:
            c.drawPath(p, stroke(L.ink, x.outer * 2))
        return p
    c.drawPath(p, P(L.base(fill)))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    if grad:
        b = p.getBounds()
        c.drawRect(b, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, b.top()), skia.Point(0, b.bottom())], [col(L.base(fill), 0), col(L.shade(fill), grad)], [.25, 1.])))
    if inner:
        inner(c, p)
    if sh:
        d = shd or L.d
        inv_fill(c, p, P(L.shadec, 1., BlendMode=skia.BlendMode.kMultiply), d[0] * sh, d[1] * sh)
    if rim:
        d = rimd or (-L.d[0], -L.d[1])
        inv_fill(c, p, P(L.rim, L.rim_a * L.flick, BlendMode=skia.BlendMode.kScreen), d[0] * rim, d[1] * rim)
    c.restore()
    if line and lw:
        c.drawPath(p, stroke(L.ink, lw))
        s = skia.Path(p); s.offset(-L.d[0] * lw * .34, -L.d[1] * lw * .34)      # heavier on the shadow side
        c.drawPath(s, stroke(L.ink, lw * .8))
    return p


def ink(x, pts, w=5., f=None, c=None, a=1., t0=.0, t1=.0, n=8, canvas=None):
    """tapered pen line; t0/t1 = blunt ends (0 = needle point)"""
    if x.mode == 'outer':
        return
    q = dev(pts, f, False, n); m = len(q)
    if m < 2:
        return
    L_, R_ = [], []
    for i, (px, py) in enumerate(q):
        ax, ay = q[max(0, i - 1)]; bx, by = q[min(m - 1, i + 1)]
        dx, dy = bx - ax, by - ay; l = math.hypot(dx, dy) or 1
        u = i / (m - 1)
        g = math.sin(math.pi * clamp(u)) ** .55
        g = max(g, t0 if u < .5 else t1) * w * .5
        L_.append((px - dy / l * g, py + dx / l * g)); R_.append((px + dy / l * g, py - dx / l * g))
    (canvas or x.c).drawPath(path(L_ + R_[::-1]), P(c or x.L.ink, a))


def tone(x, pts, c, a=1., f=None, blend=None, n=7, raw=False, canvas=None):
    """flat unlined patch"""
    if x.mode == 'outer':
        return
    q = pts if raw else dev(pts, f, True, n)
    (canvas or x.c).drawPath(path(q), P(c, a, **({'BlendMode': blend} if blend else {})))


def limb_pts(spine, widths, n=8):
    """outline around a smooth spine; widths at each spine point"""
    q = spl(spine, False, n); m = len(q); k = len(widths) - 1
    A, B = [], []
    for i, (px, py) in enumerate(q):
        u = i / (m - 1) * k; j = min(int(u), k - 1); e = sm(u - j)
        w = lerp(widths[j], widths[j + 1], e) / 2
        ax, ay = q[max(0, i - 1)]; bx, by = q[min(m - 1, i + 1)]
        dx, dy = bx - ax, by - ay; l = math.hypot(dx, dy) or 1
        A.append((px - dy / l * w, py + dx / l * w)); B.append((px + dy / l * w, py - dx / l * w))
    def cap(p, q0, wd, s):
        dx, dy = p[0] - q0[0], p[1] - q0[1]; l = math.hypot(dx, dy) or 1; a0 = math.atan2(dy, dx)
        return [(p[0] + math.cos(a0 + s * th) * wd, p[1] + math.sin(a0 + s * th) * wd) for th in [math.pi / 2 * q / 6 for q in range(5, -6, -1)]]
    end = cap(q[-1], q[-2], widths[-1] / 2, 1); st = cap(q[0], q[1], widths[0] / 2, 1)
    return A + end + B[::-1] + st


def ik(a, b, l1, l2, s=1):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = clamp(math.hypot(dx, dy), 1, l1 + l2 - 1)
    k = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); th = math.atan2(dy, dx) + s * math.acos(clamp(k, -1, 1))
    return a[0] + math.cos(th) * l1, a[1] + math.sin(th) * l1


def lock(root, tip, w, bend=0., f=None):
    """a pointed hair/beard clump"""
    (ax, ay), (bx, by) = root, tip
    dx, dy = bx - ax, by - ay; l = math.hypot(dx, dy) or 1; nx, ny = -dy / l, dx / l
    mx, my = (ax + bx) / 2 + nx * bend, (ay + by) / 2 + ny * bend
    return [(ax + nx * w * .5, ay + ny * w * .5), (mx + nx * w * .42, my + ny * w * .42), (bx, by, 1), (mx - nx * w * .42, my - ny * w * .42), (ax - nx * w * .5, ay - ny * w * .5)]


# ------------------------------------------------------------------ layers & light passes
# GPU (default): every surface is an OpenGL render target on the RTX 4060 via a hidden glfw window, one per process.
# Set STUDIO2D_CPU=1 to force the old CPU rasteriser (fallback is automatic if OpenGL fails). ~33x faster per frame (10 Dec 2026).
# Never draw inverse-filled paths (kInverseWinding) inside a clip: on the GPU they fill the whole clip box. Use inv_fill().
_GPU = None


def gpu():
    global _GPU
    if _GPU is None:
        _GPU = False
        if os.environ.get('STUDIO2D_CPU') != '1':
            try:
                import glfw
                if glfw.init():
                    glfw.window_hint(glfw.VISIBLE, glfw.FALSE); glfw.window_hint(glfw.STENCIL_BITS, 8)
                    win = glfw.create_window(16, 16, 'studio2d', None, None); glfw.make_context_current(win)
                    ctx = skia.GrDirectContext.MakeGL()
                    if ctx is not None:
                        ctx.setResourceCacheLimit(int(os.environ.get('STUDIO2D_VRAM_MB', '384')) * 2 ** 20); _GPU = (ctx, win)
            except Exception as e:
                print('studio2d: GPU unavailable, using CPU:', e, flush=True)
    return _GPU[0] if _GPU else None


def surf(w=W, h=H):
    info = skia.ImageInfo.MakeN32Premul(w, h); ctx = gpu()
    if ctx is not None:
        s = skia.Surface.MakeRenderTarget(ctx, skia.Budgeted.kYes, info, 4)
        if s is not None: return s
    return skia.Surface.MakeRaster(info)


def layer(draw, w=W, h=H, scale=1., blur=0.):
    s = surf(int(w * scale), int(h * scale)); c = s.getCanvas(); c.clear(0); c.scale(scale, scale); draw(c)
    im = s.makeImageSnapshot()
    if blur:
        s2 = surf(int(w * scale), int(h * scale)); c2 = s2.getCanvas(); c2.clear(0)
        c2.drawImage(im, 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur * scale, blur * scale)))
        im = s2.makeImageSnapshot()
    return im


def put(c, im, x=0, y=0, scale=1., a=1., blend=None, filt=None):
    """draw an image scaled by 1/scale (for layers rendered smaller)"""
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    if blend: p.setBlendMode(blend)
    if filt: p.setColorFilter(filt)
    c.save(); c.translate(x, y); c.scale(1 / scale, 1 / scale)
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()


def on(c, im, draw, blend=skia.BlendMode.kSoftLight, a=1.):
    """paint light only where character image `im` is opaque"""
    c.saveLayer(None, skia.Paint(BlendMode=blend, Alphaf=a)); draw(c)
    c.drawImage(im, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.restore()


def edge(c, im, dx, dy, color, a=.9, soft=0.):
    """rim light along a whole silhouette"""
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kPlus, Alphaf=a))
    c.drawImage(im, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(color), skia.BlendMode.kSrcIn)))
    p = skia.Paint(BlendMode=skia.BlendMode.kDstOut)
    if soft: p.setImageFilter(skia.ImageFilters.Blur(soft, soft))
    c.drawImage(im, dx, dy, skia.SamplingOptions(), p); c.restore()


def radial(x, y, r, c0, a0=1., c1=None, a1=0., stops=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(c0, a0), col(c1 or c0, a1)], stops or [0., 1.]))
def linear(x0, y0, x1, y1, cs, stops=None):
    return skia.Paint(AntiAlias=True, Dither=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [col(*c) if isinstance(c, tuple) and len(c) == 2 else col(c) for c in cs], stops))


def glow(c, x, y, r, color, a=.6):
    p = radial(x, y, r, color, a); p.setBlendMode(skia.BlendMode.kPlus); c.drawCircle(x, y, r, p)


# ------------------------------------------------------------------ effects
FIRE = ('#c9341a', '#ff6a1f', '#ffb02e', '#fff0a6')


def tongue(x, y, w, h, t, ph, lean=0., tw=1.):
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


def embers(c, t, n, seed=0, area=(0, 0, W, H), speed=150, wind=60, size=3., color='#ffb347', a=1.):
    x0, y0, x1, y1 = area
    for i in range(n):
        r1, r2, r3 = _h(i * 3 + seed), _h(i * 5 + seed + 1), _h(i * 11 + seed + 2)
        sp = speed * (.5 + r3); Hh = y1 - y0 + 200
        y = y1 + 100 - (t * sp + r2 * Hh) % Hh
        xx = x0 + (r1 * (x1 - x0) + t * wind * (.5 + r2) + 38 * noise(t * 1.3 + i, i)) % (x1 - x0)
        tw = .55 + .45 * math.sin(t * 14 * (.5 + r1) + i * 3)
        s = size * (.5 + r3 * 1.3)
        ang = math.atan2(-sp, wind + 60 * noise(t * 1.3 + i + .3, i))
        dx, dy = math.cos(ang) * s * 2.4, math.sin(ang) * s * 2.4
        p = stroke(color, s, a * tw); c.drawLine(xx, y, xx - dx, y - dy, p)
        if s > size * 1.1:
            glow(c, xx, y, s * 6, color, .22 * tw * a)


def smoke(c, x, y, t, seed=0, n=16, rise=520, r=90, cols=('#2a1526', '#4a2233', '#8a3a35'), drift=160, a=1., speed=.11):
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


def shaft(c, x0, y0, x1, y1, w0, w1, color, a, blur=14):
    dx, dy = x1 - x0, y1 - y0; l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l
    p = path([(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1), (x0 - nx * w0, y0 - ny * w0)])
    pt = linear(x0, y0, x1, y1, [(color, a), (color, 0.)]); pt.setBlendMode(skia.BlendMode.kPlus); pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawPath(p, pt)


_grain = []


def finish(c, s, t, bloom=.5, vig=.62, grain=.05, thr=.0, shake=0.):
    """bloom, vignette and film grain over the finished frame"""
    im = s.makeImageSnapshot()
    if bloom:
        sm_ = surf(W // 4, H // 4); cc = sm_.getCanvas()
        m = skia.ColorFilters.Matrix([2.2, 0, 0, 0, -1.25, 0, 2.2, 0, 0, -1.25, 0, 0, 2.2, 0, -1.3, 0, 0, 0, 1, 0])
        cc.scale(.25, .25)
        cc.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(ColorFilter=m))
        b = sm_.makeImageSnapshot()
        c.save(); c.scale(4, 4)
        for sig, al in ((5, .7), (16, .6)):
            c.drawImage(b, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig, sig), BlendMode=skia.BlendMode.kPlus, Alphaf=bloom * al))
        c.restore()
    if vig:
        p = skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H * .48), W * .66, [col('#000000', 0), col('#000000', 0), col('#08030c', vig)], [0, .5, 1.]))
        c.drawRect(skia.Rect(0, 0, W, H), p)
    if grain:
        import numpy as np
        if not _grain:
            rs = np.random.RandomState(3)
            for _ in range(6):
                g = rs.randint(96, 160, (540, 960), np.uint8); a = np.dstack([g, g, g, np.full_like(g, 255)]).copy()
                im_ = skia.Image.fromarray(a, skia.kRGBA_8888_ColorType)
                _grain.append(im_.makeTextureImage(gpu()) if gpu() is not None else im_)
        c.save(); c.scale(2, 2)
        c.drawImage(_grain[int(t * 24) % 6], 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(BlendMode=skia.BlendMode.kOverlay, Alphaf=grain * 5)); c.restore()
