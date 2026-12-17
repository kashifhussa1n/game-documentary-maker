"""'AGE 0' split thumbnails (17 Dec 2026): a code-drawn angry baby in a crib on the left, the grown character on the right.
Shared by channel_art/thumb_age0.py (Kratos) and projects/rdr2_arthur/thumb_age0.py (Arthur).
Sizing (user, 17 Dec: the first baby was "too huge"): head about 1/3 of the frame height, centred in the left panel,
crib rail near the bottom, plenty of room visible around him. Use BABY_S / BABY_X / BABY_Y unless there is a reason not to."""
import math
import skia
from ink2d import shape, ink, tone, P, stroke, Light
from film import person
import cast
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BABY_X, BABY_Y, BABY_S = 450, 600, 1.0      # head-space origin on the 1920x1080 frame; head centre ends up at (450, 570), ~350 px across
SEAM = ((1010, 0), (880, 1080))             # slanted split: top x, bottom x
FULL = lambda x: x.mode == 'full'
WOOD, WOOD_D = '#b8783e', '#7a4a24'


def ellp(cx, cy, rx, ry, n=20):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def at(c, X, Y, s, draw, L, lights=(), rimc='#fff0c0', rima=.5):
    c.save(); c.translate(X, Y); c.scale(s, s)
    person(c, L, draw, lights, rimc=rimc, rimd=(6, -3), rima=rima)
    c.restore()


def baby(x, t, skin='#f2c29c', hair='#2a1a14', onesie='#b3221f', trim='#e8b04a', tuft='curl', hat=None, wood=WOOD):
    """head space: skull centre (0, -30), radius ~178; crib rail at y 268-336, slats below.
    tuft: 'curl' (one comma of hair) | 'mop' (a messy brown fringe). hat: None or a colour (a small cowboy hat, tilted)."""
    L = x.L
    body = [(-150, 120), (-60, 150), (0, 158, 1), (60, 150), (150, 120), (210, 200), (230, 330), (-230, 330), (-210, 200)]
    def bin_(cc, p):
        ink(x, [(-60, 150), (0, 196), (60, 150)], 9, c=L.base(trim), a=.9)
        tone(x, [(-230, 330), (-200, 220), (-120, 200), (-150, 330)], L.shade(onesie), .5)
    shape(x, body, onesie, sh=18, rim=8, lw=5, inner=bin_)
    for sg in (-1, 1):
        shape(x, [(sg * 150, 170), (sg * 205, 210), (sg * 200, 300), (sg * 150, 320), (sg * 120, 250)], onesie, sh=10, rim=6, lw=4.6)
    x.c.save(); x.c.translate(0, -30)
    for sg in (-1, 1):   # ears
        shape(x, [(sg * 160, -10), (sg * 196, -26), (sg * 210, 14), (sg * 192, 52), (sg * 158, 50)], skin, sh=6, lw=4.4,
              inner=lambda cc, p, sg=sg: ink(x, [(sg * 182, -6), (sg * 194, 16), (sg * 180, 36)], 3.2, a=.5))
    hd = [(math.cos(a) * (178 + 16 * max(0., math.sin(a)) ** 2), math.sin(a) * (168 if math.sin(a) < 0 else 176)) for a in [2 * math.pi * i / 28 for i in range(28)]]
    shape(x, hd, skin, sh=16, rim=8, lw=5.4)
    if FULL(x):
        for sg in (-1, 1): tone(x, ellp(sg * 108, 92, 40, 24), L.base('#ff6a5a'), .5)          # blush
        for sg in (-1, 1):                                                                        # eyes, angry lids
            ex, ey = sg * 64, 34
            E = [(ex + 42 * math.cos(a), ey + 48 * math.sin(a)) for a in [2 * math.pi * i / 24 for i in range(24)]]
            E = [(p[0], max(p[1], ey - 30 + sg * (p[0] - ex) * .42)) for p in E]
            shape(x, E, '#ffffff', sh=0, lw=5.4)
            pth = skia.Path(); pth.addPoly([skia.Point(*p) for p in E], True)
            x.c.save(); x.c.clipPath(pth, skia.ClipOp.kIntersect, True)
            x.c.drawCircle(ex - sg * 4, ey + 12, 31, P(L.base('#6a4226'))); x.c.drawCircle(ex - sg * 4, ey + 12, 31, stroke('#2a1a10', 4))
            x.c.drawCircle(ex - sg * 4, ey + 14, 16, P('#1a0e08'))
            x.c.drawCircle(ex - sg * 4 - 10, ey + 2, 8, P('#ffffff')); x.c.drawCircle(ex - sg * 4 + 10, ey + 24, 4, P('#ffffff', .9))
            x.c.restore()
            ink(x, [(ex - 44, ey - 30 + sg * (-44) * .42 - 2), (ex + 44, ey - 30 + sg * 44 * .42 - 2)], 7)
            shape(x, [(ex - sg * 14, ey - 44), (ex + sg * 50, ey - 88), (ex + sg * 58, ey - 72), (ex - sg * 10, ey - 30)], hair, sh=0, lw=4)
        ink(x, [(-10, 96), (0, 104), (12, 96)], 4.4, a=.7)
        ink(x, [(-30, 142), (-12, 128), (0, 126), (12, 128), (30, 142)], 6)
    if tuft == 'curl':
        shape(x, [(-6, -164), (6, -200), (32, -214), (54, -200), (44, -184), (28, -194), (14, -184), (10, -166)], hair, sh=4, rim=3, lw=3.6)
    elif tuft == 'mop':   # a messy fringe of baby hair over the top of the head
        mop = [(-150, -80), (-160, -130), (-110, -180), (-40, -200), (40, -200), (110, -180), (160, -130), (150, -80),
               (124, -112), (104, -90), (80, -124), (52, -98), (22, -130), (-8, -100), (-40, -128), (-70, -98), (-100, -124), (-124, -92)]
        shape(x, mop, hair, sh=8, rim=5, lw=4.2)
    if hat:
        x.c.save(); x.c.rotate(-8)
        shape(x, [(-96, -150), (-84, -250), (-40, -272), (0, -256, 1), (40, -272), (84, -250), (96, -150)], hat, sh=10, rim=5, lw=4.6,
              inner=lambda cc, p: ink(x, [(-92, -176), (92, -176)], 12, c=L.shade('#2a1a10'), a=.9))      # crown + band
        shape(x, [(-210, -150), (-150, -172), (0, -178), (150, -172), (210, -150), (226, -128), (150, -136), (0, -140), (-150, -136), (-226, -128)], hat, sh=8, rim=5, lw=4.6)
        x.c.restore()
    x.c.restore()
    # the crib: top rail across the chest, slats down from it
    for i in range(-3, 4):
        sx_ = i * 92
        shape(x, [(sx_ - 15, 330, 1), (sx_ + 15, 330, 1), (sx_ + 15, 700, 1), (sx_ - 15, 700, 1)], wood, sh=8, rim=4, lw=4.4)
    shape(x, [(-400, 268, 1), (400, 268, 1), (400, 336, 1), (-400, 336, 1)], wood, sh=12, rim=6, lw=5,
          inner=lambda cc, p: [ink(x, [(-360 + 140 * k, 290), (-300 + 140 * k, 294)], 3, c=L.shade(WOOD_D), a=.6) for k in range(6)])
    for sg in (-1, 1): cast.fist(x, sg * 168, 292, 0., 1.05, skin=skin)


def anger_mark(c, X, Y, r=40):
    """the red 'popping vein' mark: four short arcs, each bowing toward the centre"""
    for paint_ in (stroke('#ffffff', 26 * r / 56), stroke('#d8231c', 13 * r / 56)):
        for k in range(4):
            a = math.radians(45 + 90 * k); cx_, cy_ = X + r * math.cos(a), Y + r * math.sin(a); q = r * .5
            p = skia.Path(); p.addArc(skia.Rect(cx_ - q, cy_ - q, cx_ + q, cy_ + q), math.degrees(a) + 180 - 70, 140)
            c.drawPath(p, paint_)


# ------------------------------------------------------------------ compose in PIL
def label(d, xy, txt, f, fill, sw=16, anchor='la', shadow=10):
    x, y = xy
    d.text((x + shadow * .6, y + shadow), txt, font=f, fill='#120a08', anchor=anchor, stroke_width=sw, stroke_fill='#120a08')
    d.text((x, y), txt, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='#1a0e0a')


def compose(L_, R_, font, title, cols=('#ffffff', '#ff9a2a'), title_x=1450):
    """title = (small top line or '', big line)"""
    W_, H_ = L_.size
    m = Image.new('L', (W_, H_), 0)
    (tx, _), (bx, _) = SEAM
    ImageDraw.Draw(m).polygon([(0, 0), (tx, 0), (bx, H_), (0, H_)], fill=255)
    im = Image.composite(L_, R_, m)
    d = ImageDraw.Draw(im)
    d.line([(tx, -10), (bx, H_ + 10)], fill='#1a0e0a', width=26); d.line([(tx, -10), (bx, H_ + 10)], fill='#fffaf0', width=12)
    label(d, (70, 40), 'AGE 0', ImageFont.truetype(font, 140), '#ffffff')
    if title[0]:
        label(d, (title_x, 30), title[0], ImageFont.truetype(font, 96), cols[0], anchor='ma', sw=14)
        label(d, (title_x, 120), title[1], ImageFont.truetype(font, 150), cols[1], anchor='ma')
    else:
        label(d, (title_x, 40), title[1], ImageFont.truetype(font, 150), cols[1], anchor='ma')
    im = ImageEnhance.Contrast(im).enhance(1.06); im = ImageEnhance.Color(im).enhance(1.12)
    return im.resize((1280, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 50, 2))


def sheet(ims, path):
    n = len(ims); sw = 640
    sh = Image.new('RGB', (n * (sw + 20) + 20, 560), (24, 24, 24))
    for i, im in enumerate(ims):
        sh.paste(im.resize((sw, 360), Image.LANCZOS), (20 + i * (sw + 20), 10))
        sh.paste(im.resize((246, 138), Image.LANCZOS), (20 + i * (sw + 20), 390))
    sh.save(path, quality=88)
