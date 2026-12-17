"""Front-view close-up kit (graphic-novel look: thick outlines, flat colour + one shadow tone, symmetric faces).
Original drawings, no game assets. front(x, t, Q) draws a chest-up figure facing the camera.
Head frame: hat top ~-280, crown ~-215, eyes y -30, chin ~195; shoulders y ~290; bottom 640.
Looks: ARTHUR, DUTCH (dicts of colours + feature switches)."""
import math
from ink2d import *


def _g(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def sym(right):
    """right half listed from top centre down to bottom centre -> full closed outline (left half mirrored)"""
    left = [(-p[0],) + tuple(p[1:]) for p in reversed(right)]
    return list(right) + left[1:-1]


def mir(pts): return [(-p[0],) + tuple(p[1:]) for p in pts]


def feye(x, cx, cy, w, h, s, iris, look=0., lid=.6, brow_dn=0.):
    """front eye. s=+1 viewer-right eye (inner corner at -x), s=-1 viewer-left eye. lid<1 = heavy, half-closed lid"""
    L = x.L
    oc, ic = (cx + s * w / 2, cy - 3), (cx - s * w / 2, cy + 2)
    top = cy - h                                  # open height
    lidy = cy - h + 2 * h * (1 - lid) * .5         # where the upper lid edge sits
    pts = [(oc[0], oc[1], 1), (cx + s * w * .18, top), (cx - s * w * .22, top + 1), (ic[0], ic[1], 1), (cx - s * w * .12, cy + h * .55), (cx + s * w * .22, cy + h * .5)]
    ir = h * 1.05
    ix, iy = cx + look * w * .2, cy + h * .05

    def inside(cc, p):
        cc.drawCircle(ix, iy, ir, P(L.base(iris)))
        cc.drawCircle(ix, iy, ir, stroke(L.ink, 2.2))
        cc.drawCircle(ix, iy, ir * .42, P('#0c0608'))
        cc.drawCircle(ix + ir * .35, iy - ir * .3, ir * .2, P('#ffffff', .95))
        tone(x, [(cx - w, top - 10), (cx + w, top - 10), (cx + w, lidy + 2), (cx - w, lidy + 2)], L.shade('#e6d8c8'), .95)   # the lid covers the top
        tone(x, [(cx - w, lidy), (cx + w, lidy), (cx + w, lidy + h * .45), (cx - w, lidy + h * .45)], L.shade('#e6d8c8'), .35)
    shape(x, pts, '#efe6d8', sh=0, rim=0, lw=2.2, inner=inside, n=5)
    ink(x, [(oc[0] + s * 3, oc[1] + 2), (cx + s * w * .2, lidy - 1), (cx - s * w * .2, lidy), (ic[0] - s * 2, ic[1])], 6, t0=.25, t1=.55)   # heavy upper lid
    ink(x, [(cx + s * w * .38, top - 9 + brow_dn), (cx, top - 13 + brow_dn), (cx - s * w * .34, top - 6 + brow_dn)], 2.6, a=.5)           # crease
    ink(x, [(cx + s * w * .3, cy + h * .62), (cx - s * w * .25, cy + h * .66)], 2.4, a=.45)                                                 # lower lid
    ink(x, [(cx + s * w * .26, cy + h * .62 + 13), (cx - s * w * .18, cy + h * .66 + 15)], 2.2, a=.28)                                    # bag


def _hat(x, Q):
    L = x.L
    colr, band = Q['hat'], Q.get('band', '#22140c')
    kind = Q.get('hat_kind', 'gambler')
    if kind == 'bowler':
        crown = [(-118, -146), (-122, -200), (-104, -250), (-56, -278), (0, -284), (56, -278), (104, -250), (122, -200), (118, -146)]
        shape(x, crown, colr, sh=14, rim=8, lw=5.4, n=6,
              inner=lambda cc, p: (tone(x, [(-140, -190), (140, -190), (140, -150), (-140, -150)], L.base(band), .95),
                                   tone(x, [(-140, -290), (-50, -290), (-70, -150), (-140, -150)], L.shade(colr), .45),
                                   ink(x, [(30, -262), (70, -246), (96, -214)], 6, c=L.lit(colr), a=.4)))
        shape(x, [(-190, -172, 1), (-160, -156), (-80, -160), (0, -162), (80, -160), (160, -156), (190, -172, 1), (184, -142), (120, -130), (0, -126), (-120, -130), (-184, -142)],
              colr, sh=8, rim=8, lw=5.2, n=5, inner=lambda cc, p: tone(x, [(-200, -150), (200, -150), (200, -110), (-200, -110)], L.shade(colr), .5))
        return
    if kind == 'straw':
        crown = [(-122, -150), (-120, -220), (-108, -248, 1), (0, -254), (108, -248, 1), (120, -220), (122, -150)]
        wv = L.base(mixc(colr, '#5a4020', .5))
        shape(x, crown, colr, sh=12, rim=8, lw=5, n=4,
              inner=lambda cc, p: ([ink(x, [(-130, -240 + k * 12), (130, -240 + k * 12)], 1.6, c=wv, a=.4) for k in range(8)],
                                   tone(x, [(-140, -186), (140, -186), (140, -154), (-140, -154)], L.base(band), .95),
                                   tone(x, [(-140, -260), (-60, -260), (-70, -150), (-140, -150)], L.shade(colr), .4)))
        shape(x, [(-310, -132, 1), (-210, -158), (0, -166), (210, -158), (310, -132, 1), (262, -112), (0, -100), (-262, -112)], colr, sh=8, rim=8, lw=5, n=5,
              inner=lambda cc, p: ([ink(x, [(k * 30, -160), (k * 38, -104)], 1.6, c=wv, a=.35) for k in range(-10, 11)],
                                   tone(x, [(-320, -130), (320, -130), (320, -96), (-320, -96)], L.shade(colr), .45)))
        return
    if kind == 'wide':       # rounded crown, flat wide brim, a feather
        if Q.get('feather', True):
            shape(x, [(-130, -150), (-120, -250, 1), (-112, -330), (-126, -380, 1), (-104, -330), (-100, -250)], '#1a1418', sh=4, rim=4, lw=3)
        crown = [(-126, -150), (-124, -218), (-100, -266), (-34, -282), (0, -270), (34, -282), (100, -266), (124, -218), (126, -150)]
        shape(x, crown, colr, sh=14, rim=8, lw=5.4, n=5,
              inner=lambda cc, p: (tone(x, [(-140, -186), (140, -186), (140, -152), (-140, -152)], L.base(band), .9),
                                   tone(x, [(-140, -290), (-60, -290), (-80, -150), (-140, -150)], L.shade(colr), .45)))
        shape(x, [(-330, -150, 1), (-220, -158), (0, -164), (220, -158), (330, -150, 1), (290, -124), (0, -108), (-290, -124)], colr, sh=8, rim=8, lw=5.4, n=5,
              inner=lambda cc, p: tone(x, [(-340, -140), (340, -140), (340, -100), (-340, -100)], L.shade(colr), .5))
        return
    crown = [(-128, -150), (-126, -214), (-114, -262, 1), (-64, -274), (-26, -262), (0, -250), (26, -262), (64, -274), (114, -262, 1), (126, -214), (128, -150)]

    def crown_in(cc, p):
        tone(x, [(-140, -186), (140, -186), (140, -150), (-140, -150)], L.base(band), .95)                    # band
        for k in range(14):                                                                                   # rope twist
            ink(x, [(-124 + k * 18, -184), (-112 + k * 18, -154)], 2, c=L.base('#8a6a44'), a=.7)
        tone(x, [(-140, -280), (-70, -280), (-84, -150), (-140, -150)], L.shade(colr), .45)
        ink(x, [(0, -250), (-4, -226), (0, -200)], 3, a=.5)                                                  # the crown's front pinch
        ink(x, [(-40, -262), (-44, -230)], 2.4, a=.3); ink(x, [(40, -262), (44, -230)], 2.4, a=.3)
    shape(x, crown, colr, sh=14, rim=8, lw=5.4, n=5, inner=crown_in)
    if x.mode == 'full':     # small silver concho on the band
        shape(x, ell_pts(-86, -169, 11, 11), '#c8c0b0', sh=0, rim=3, lw=2.6, raw=True)
    brim = [(-326, -160, 1), (-250, -150), (-130, -158), (0, -162), (130, -158), (250, -150), (326, -160, 1),
            (300, -128), (200, -112), (80, -104), (0, -102), (-80, -104), (-200, -112), (-300, -128)]
    shape(x, brim, colr, sh=8, rim=8, lw=5.4, n=5,
          inner=lambda cc, p: (tone(x, [(-330, -140), (330, -140), (330, -90), (-330, -90)], L.shade(colr), .55),
                               ink(x, [(-250, -146), (0, -156), (250, -146)], 2.2, c=L.base(mixc(colr, '#ffffff', .25)), a=.5)))


def ell_pts(cx, cy, rx, ry, n=20):
    return [(cx + math.cos(2 * math.pi * i / n) * rx, cy + math.sin(2 * math.pi * i / n) * ry) for i in range(n)]


def lock(x, root, tip, w, bend, colr, hi=.45, f=None):
    """one tapered lock of hair: root -> tip, bent sideways by `bend`, with a shine stroke"""
    L = x.L
    mid = ((root[0] + tip[0]) / 2 + bend, (root[1] + tip[1]) / 2)
    kw = {'f': f} if f else {}
    shape(x, limb_pts([root, mid, tip], [w, w * .72, 2]), colr, raw=True, sh=4, rim=3, lw=3, **kw)
    if hi and x.mode == 'full':
        ink(x, [_g(root, mid, .35), mid, _g(mid, tip, .45)], 2.2, c=L.lit(colr), a=hi, t0=.3, t1=.6, **kw)


def wave_lock(x, root, bottom, w, amp, colr, s, phase=0., hi=.4, drift=0.):
    """a long wavy lock of hair: S-curves from root down to `bottom`, tapering to a point, with a shine on each wave"""
    L = x.L
    n = 9; spine = []
    for k in range(n):
        t = k / (n - 1); yy = root[1] + (bottom - root[1]) * t
        spine.append((root[0] + s * (drift * t + amp * math.sin(t * 5.2 + phase) * min(1, t * 3)), yy))
    widths = [w * (1 - .75 * (k / (n - 1)) ** 1.6) for k in range(n)]; widths[-1] = 2
    shape(x, limb_pts(spine, widths), colr, raw=True, sh=4, rim=3, lw=2.6, outer=False)
    if x.mode == 'full':
        ink(x, [(px + s * w * .15, py) for px, py in spine[1:-1]], 2, c=L.base(mixc(colr, '#000000', .4)), a=.5)
        for k in range(1, n - 2, 2):
            ink(x, [spine[k], _g(spine[k], spine[k + 1], .6)], 3, c=L.lit(colr), a=hi, t0=.3, t1=.3)


def _neckwear(x, br, Q, colr):
    L = x.L
    bs = Q.get('band_s', 1.)
    sp = Q.get('tail_spread', 1.)
    D = L.shade(colr)
    # band round the neck, over the collar
    shape(x, [(-98, 224), (-46, 254), (0, 262), (46, 254), (98, 224), (106, 262), (54, 292), (0, 300), (-54, 292), (-106, 262)], colr, f=br, sh=8, rim=5, lw=4.6,
          inner=lambda cc, p: (ink(x, [(-80, 250), (-30, 276), (0, 282)], 2.2, f=br, a=.4), ink(x, [(80, 250), (30, 276)], 2.2, f=br, a=.4),
                               tone(x, [(-110, 220), (-20, 250), (-20, 300), (-110, 270)], D, .4, f=br)))
    # two tails hanging over the chest
    for s, w_ in ((-1, 1.), (1, .9)):
        tail = [(s * 6, 296), (s * (34 + 30 * sp) * bs, 330), (s * (40 + 46 * sp) * bs, 410 * bs - 60 * (bs - 1), 1), (s * (10 + 14 * sp), 372 * bs - 40 * (bs - 1)), (s * 2, 320)]
        shape(x, tail, colr, f=br, sh=8, rim=5, lw=4.4,
              inner=lambda cc, p, s=s: (ink(x, [(s * 14, 312), (s * (30 + 30 * sp), 380)], 2.2, f=br, a=.4), tone(x, [(s * 0, 290), (s * 30, 300), (s * 14, 420), (s * -10, 420)], D, .35, f=br)))
    # the knot
    shape(x, ell_pts(0, 292, 34 * bs, 26 * bs), colr, f=br, sh=4, rim=4, lw=4.2, raw=True,
          inner=lambda cc, p: (ink(x, [(-18, 280), (-4, 300), (14, 284)], 2.4, f=br, a=.5), ink(x, [(-24, 298), (-10, 312)], 2, f=br, a=.35),
                               tone(x, [(-40, 292), (40, 292), (40, 330), (-40, 330)], D, .45, f=br)))


def pat(x, cc, br, Q, a, b, coat=False):
    """fabric patterns: polka dots (shirt), plaid (coat or shirt)"""
    L = x.L
    x0, x1 = sorted((a[0], b[0])); y0, y1 = a[1], b[1]
    if Q.get('dots') and not coat:
        dc = P(L.base(Q['dots']))
        for i in range(int((y1 - y0) / 22) + 1):
            for j in range(int((x1 - x0) / 22) + 1):
                cc.drawCircle(*br(x0 + j * 22 + (i % 2) * 11, y0 + i * 22), 3.6, dc)
    pl = Q.get('plaid') if coat else Q.get('shirt_plaid')
    if pl:
        pc = L.base(pl)
        for k in range(int((x1 - x0) / 26) + 1):
            ink(x, [(x0 + k * 26, y0), (x0 + k * 26 + 10, y1)], 3 if k % 3 == 0 else 1.6, c=pc, f=br, a=.5)
        for k in range(int((y1 - y0) / 26) + 1):
            ink(x, [(x0, y0 + k * 26), (x1, y0 + k * 26)], 3 if k % 3 == 0 else 1.6, c=pc, f=br, a=.45)


def _arm(x, br, Q, s):
    """sleeve (and forearm when rolled) hanging beside the torso, viewer side s"""
    L = x.L
    shirt, skin = Q.get('coat', Q['shirt']), Q['skin']
    rolled = Q.get('rolled')
    bot = 520 if rolled else 640
    sl = [(s * 228, 284), (s * 312, 288), (s * 382, 346), (s * 408, 440), (s * 414, bot), (s * 268, bot), (s * 262, 440), (s * 250, 360)]
    if rolled:   # forearm under the rolled cuff
        shape(x, [(s * 286, 540), (s * 392, 540), (s * 398, 600), (s * 392, 660), (s * 290, 660), (s * 284, 600)], skin, f=br, sh=8, rim=5, lw=4.6,
              inner=lambda cc, p: (tone(x, [(s * 270, 540), (s * 300, 540), (s * 300, 660), (s * 270, 660)], L.shade(skin), .45, f=br),
                                   ink(x, [(s * 340, 560), (s * 330, 610), (s * 334, 650)], 2.4, f=br, a=.35),
                                   [ink(x, [(s * (296 + k * 18), 572 + k * 6), (s * (304 + k * 18), 584 + k * 6)], 1.8, f=br, a=.3) for k in range(4)]))

    def sin(cc, p):
        pat(x, cc, br, Q, (s * 230, 290), (s * 420, bot), coat=bool(Q.get('coat')))
        if Q.get('stripes') and not Q.get('coat'):
            for k in range(-2, 13):
                ink(x, [(s * (244 + k * 15), 290), (s * (266 + k * 15), bot)], 2.2, c=L.base(mixc(shirt, '#1a1a2a', .35)), f=br, a=.55)
        tone(x, [(s * 250, 290), (s * 300, 300), (s * 290, bot), (s * 250, bot)], L.shade(shirt), .5 if s < 0 else .3, f=br)   # inner side of the arm
        tone(x, [(s * 300, 290), (s * 380, 340), (s * 360, 360), (s * 300, 320)], L.lit(shirt), .25, f=br)                    # shoulder catch-light
        # folds: shoulder seam, elbow creases, a pull fold at the armpit
        ink(x, [(s * 240, 294), (s * 258, 350), (s * 264, 420)], 3, f=br, a=.5)
        for k, (yy, ln) in enumerate(((430, 50), (462, 64), (496, 44))):
            ink(x, [(s * 300, yy), (s * (300 + ln * .5), yy + 10), (s * (300 + ln), yy + 4)], 2.6, f=br, a=.45)
        ink(x, [(s * 272, 380), (s * 300, 400), (s * 316, 440)], 2.4, f=br, a=.35)
    shape(x, sl, shirt, f=br, sh=14, rim=8, lw=5.2, inner=sin)
    if rolled:   # rolled cuff band
        shape(x, [(s * 262, 506), (s * 414, 500), (s * 420, 548), (s * 270, 560)], mixc(shirt, '#ffffff', .12), f=br, sh=6, rim=5, lw=4.6,
              inner=lambda cc, p: (ink(x, [(s * 268, 530), (s * 386, 524)], 2.4, f=br, a=.5), tone(x, [(s * 262, 530), (s * 390, 524), (s * 390, 560), (s * 262, 560)], L.shade(shirt), .3, f=br)))
    elif Q.get('cuffs', True):
        pass


def _body(x, br, Q):
    L = x.L
    c = x.c
    BOT = 640
    if Q.get('full'):   # 16 Dec: full bodies (studio2d/body.py); torso tapered down to the waist
        import body as _bd
        br = _bd.taper(br); BOT = _bd.BOT
    full = x.mode == 'full'
    shirt = Q['shirt']
    torso = [(-80, 214), (-170, 250), (-262, 294), (-282, 380), (-272, BOT), (272, BOT), (282, 380), (262, 294), (170, 250), (80, 214)]

    def shirt_in(cc, p):
        pat(x, cc, br, Q, (-300, 240), (300, BOT))
        if Q.get('stripes'):
            for k in range(-14, 15):
                ink(x, [(k * 20, 250), (k * 20.5, BOT)], 2.2, c=L.base(mixc(shirt, '#1a1a2a', .35)), f=br, a=.55)
        ink(x, [(-10, 250), (-12, BOT)], 2.4, f=br, a=.4); ink(x, [(10, 250), (12, BOT)], 2.4, f=br, a=.4)   # button placket
        if Q.get('pintuck'):     # pleated bib front
            for k in range(1, 7):
                for sg in (-1, 1): ink(x, [(sg * k * 16, 262), (sg * k * 16.5, 470)], 1.8, c=L.shade(shirt), f=br, a=.5)
            ink(x, [(-112, 262), (-114, 476), (114, 476), (112, 262)], 2, f=br, a=.35)
        if Q.get('undershirt'):  # a V of the white undershirt at the neck
            tone(x, [(-60, 240), (60, 240), (0, 380)], Q['undershirt'], 1., f=br)
            ink(x, [(-60, 240), (0, 380), (60, 240)], 2.6, f=br, a=.6)
        if Q.get('trim'):        # embroidered bands down the front, from the collar to the waist
            tc_ = Q['trim']
            for sg in (-1, 1):
                band = [(sg * 64, 236), (sg * 92, 240), (sg * 40, BOT), (sg * 14, BOT)]
                tone(x, band, tc_, 1., f=br)
                for k in range(16):
                    yy = 250 + k * 25; xa = sg * (66 - (yy - 240) * .12); xb = sg * (90 - (yy - 240) * .125)
                    ink(x, [(xa, yy), (xb, yy + 12), (xa, yy + 24)], 1.4, c=L.shade(tc_), f=br, a=.6)
                ink(x, band[:1] + band[3:], 1.6, f=br, a=.5); ink(x, band[1:3], 1.6, f=br, a=.5)
        if Q.get('belt'):
            bc_ = Q['belt']
            tone(x, [(-290, 586), (290, 586), (290, 628), (-290, 628)], bc_, 1., f=br)
            for xx in (-200, -150, 150, 200): cc.drawCircle(*br(xx, 607), 4, P(L.shade(bc_)))
            ink(x, [(-290, 586), (290, 586)], 2.4, f=br, a=.6); ink(x, [(-290, 628), (290, 628)], 2.4, f=br, a=.6)
    shape(x, torso, shirt, f=br, sh=18, rim=9, lw=5.4, inner=shirt_in)
    if full and Q.get('belt'):
        shape(x, [(-34, 578), (34, 578), (34, 636), (-34, 636)], '#c8b070', f=br, sh=2, rim=2, lw=3,
              inner=lambda cc, p: tone(x, [(-22, 590), (22, 590), (22, 624), (-22, 624)], Q['belt'], 1., f=br))
    if full:
        for yy in (330, 392):
            c.drawCircle(*br(0, yy), 6, P(L.base('#e8e0d0'))); c.drawCircle(*br(0, yy), 6, stroke(L.ink, 1.8))
    if Q.get('tie'):
        tc = Q['tie']
        shape(x, [(-16, 262), (16, 262), (26, 300), (34, 470), (0, 508, 1), (-34, 470), (-26, 300)], tc, f=br, sh=6, rim=4, lw=4,
              inner=lambda cc, p: (tone(x, [(-40, 260), (0, 260), (0, 520), (-40, 520)], L.shade(tc), .45, f=br), ink(x, [(-6, 300), (-10, 460)], 2, f=br, a=.3)))
    if Q.get('overalls'):
        oc = Q['overalls']
        shape(x, [(-176, 460), (176, 460), (190, BOT), (-190, BOT)], oc, f=br, sh=10, rim=6, lw=5,
              inner=lambda cc, p: (tone(x, [(-200, 460), (-80, 460), (-80, BOT), (-200, BOT)], L.shade(oc), .4, f=br),
                                   [ink(x, [(-150 + k * 30, 470), (-156 + k * 31, BOT)], 1.6, c=L.base(mixc(oc, '#ffffff', .3)), f=br, a=.3) for k in range(11)],
                                   shape(x, [(-70, 500), (70, 500), (66, 580), (-66, 580)], oc, sh=0, rim=2, lw=3, f=br)))
        if full:
            for s in (-1, 1):
                c.drawCircle(*br(s * 150, 482), 9, P(L.base('#c8a860'))); c.drawCircle(*br(s * 150, 482), 9, stroke(L.ink, 2))
    v = Q.get('vest')
    if v:
        for s in (-1, 1):
            pan = [(s * 88, 246), (s * 176, 262), (s * 262, 298), (s * 280, 380), (s * 272, BOT), (s * 26, BOT), (s * 22, 470), (s * 40, 360)]

            def vin(cc, p, s=s):
                tone(x, [(s * 290, 290), (s * 200, 300), (s * 190, BOT), (s * 290, BOT)], L.shade(v), .3 if s > 0 else .45, f=br)
                tone(x, [(s * 40, 360), (s * 90, 260), (s * 120, 270), (s * 70, 400)], L.lit(v), .18, f=br)              # lapel catch-light
                if Q.get('vest_stripes'):
                    for k in range(-1, 12):
                        ink(x, [(s * (30 + k * 22), 250), (s * (30 + k * 22), BOT)], 1.8, c=L.base(Q['vest_stripes']), f=br, a=.6)
                if Q.get('vest_diamonds'):
                    for i in range(-2, 16):
                        for j in range(9):
                            X0, Y0 = s * (40 + j * 30), 270 + i * 26 + (j % 2) * 13
                            ink(x, [(X0, Y0 - 9), (X0 + 9, Y0), (X0, Y0 + 9), (X0 - 9, Y0), (X0, Y0 - 9)], 1.6, c=L.base(mixc(v, '#a09080', .35)), f=br, a=.45)
                ink(x, [(s * 250, 300), (s * 150, 420), (s * 130, BOT)], 3, f=br, a=.35)              # side seam
                ink(x, [(s * 60, 380), (s * 120, 400), (s * 160, 392)], 2.2, f=br, a=.3)             # chest fold
                ink(x, [(s * 50, 560), (s * 120, 590)], 2.2, f=br, a=.3)                              # belly fold
                if Q.get('stitch'):
                    for k in range(20):
                        u = k / 20
                        ink(x, [_g((s * 50, 340), (s * 36, 630), u), _g((s * 50, 340), (s * 36, 630), u + .025)], 2, c=L.base('#d8b880'), f=br, a=.6)
                        ink(x, [_g((s * 96, 262), (s * 52, 346), u), _g((s * 96, 262), (s * 52, 346), u + .025)], 2, c=L.base('#d8b880'), f=br, a=.6)
            shape(x, pan, v, f=br, sh=14, rim=8, lw=5.2, inner=vin)
            # welt pocket
            shape(x, [(s * 120, 470), (s * 210, 466), (s * 212, 484), (s * 122, 488)], mixc(v, '#000000', .25), f=br, sh=0, rim=3, lw=3.2)
        if Q.get('pencil'):
            shape(x, [(150, 420), (160, 418), (164, 470), (152, 472)], '#e8c040', f=br, sh=0, rim=3, lw=2.8)
            shape(x, [(150, 420), (160, 418), (155, 400, 1)], '#e8c8a0', f=br, sh=0, rim=2, lw=2.4)
        if full:
            for k in range(4):
                c.drawCircle(*br(40, 420 + k * 56), 7.5, P(L.base(Q.get('buttons', '#c8a860'))))
                c.drawCircle(*br(40, 420 + k * 56), 7.5, stroke(L.ink, 2))
        if Q.get('chain'):
            ink(x, [(46, 476), (110, 512), (196, 480)], 3.4, c=L.base('#e0c060'), f=br, a=.95)
            if full: c.drawCircle(*br(196, 478), 8, P(L.base('#e0c060'))); c.drawCircle(*br(196, 478), 8, stroke(L.ink, 2))
    co = Q.get('coat')
    if co:
        ox = Q.get('coat_open', 130)
        for s in (-1, 1):
            pan = [(s * 82, 232), (s * 180, 254), (s * 266, 296), (s * 290, 380), (s * 284, BOT), (s * ox, BOT), (s * max(ox - 10, 0), 470), (s * max(ox - 40, 0), 330), (s * 72, 290)]

            def cin(cc, p, s=s):
                pat(x, cc, br, Q, (s * 300, 230), (0, BOT), coat=True)
                tone(x, [(s * 300, 290), (s * 210, 300), (s * 200, BOT), (s * 300, BOT)], L.shade(co), .3 if s > 0 else .45, f=br)
                ink(x, [(s * 252, 300), (s * 190, 440), (s * 180, BOT)], 3, f=br, a=.3)
                ink(x, [(s * (ox + 40), 520), (s * (ox + 120), 524)], 3, f=br, a=.45)            # pocket flap
            shape(x, pan, co, f=br, sh=14, rim=8, lw=5.2, inner=cin)
            lc = Q.get('coat_collar', mixc(co, '#000000', .2))
            if Q.get('fur'):
                lap = [(s * 70, 222), (s * 176, 238), (s * 214, 330, 1), (s * (ox + 36), 470), (s * (ox - 4), 490), (s * max(ox - 40, 0), 330), (s * 66, 290)]
                shape(x, lap, Q['fur'], f=br, sh=10, rim=6, lw=4.4, n=3,
                      inner=lambda cc, p, s=s: [ink(x, [(s * (90 + (k * 37) % 110), 250 + k * 14), (s * (98 + (k * 37) % 110), 262 + k * 14)], 2, c=L.shade(Q['fur']), f=br, a=.5) for k in range(16)])
            else:
                lap = [(s * 76, 226), (s * 146, 244), (s * 170, 300, 1), (s * (ox + 14), 420), (s * max(ox - 8, 0), 470), (s * max(ox - 40, 0), 330), (s * 70, 290)]
                shape(x, lap, lc, f=br, sh=8, rim=5, lw=4.4, inner=lambda cc, p, s=s: ink(x, [(s * 150, 250), (s * 120, 330)], 2.2, f=br, a=.3))
            if full:
                bxs = [s * (ox + 22)] if not Q.get('double') else [s * 46, s * 120]
                for bx_ in (bxs if (s > 0 or Q.get('double')) else []):
                    for k in range(3):
                        c.drawCircle(*br(bx_, 470 + k * 60), 9, P(L.base(Q.get('coat_buttons', '#6a5040')))); c.drawCircle(*br(bx_, 470 + k * 60), 9, stroke(L.ink, 2))
        if Q.get('badge'):
            shape(x, [(170, 380), (220, 380), (224, 420), (196, 446, 1), (166, 420)], '#c8c0a8', f=br, sh=4, rim=4, lw=3.4,
                  inner=lambda cc, p: (ink(x, [(178, 396), (212, 396)], 2, f=br, a=.5), ink(x, [(180, 412), (208, 412)], 2, f=br, a=.4)))
    if Q.get('suspenders'):
        for s in (-1, 1):
            shape(x, limb_pts([(s * 150, 252), (s * 146, 360), (s * 140, 470)], [30, 30, 30]), Q['suspenders'], raw=True, f=br, sh=4, rim=4, lw=3.6)
    for s in (-1, 1) if not Q.get('full') else ():
        _arm(x, br, Q, s)
    sw = Q.get('shawl')
    if sw:
        for s in (-1, 1):
            sp = [(s * 60, 236), (s * 200, 258), (s * 330, 298), (s * 424, 380), (s * 436, 520), (s * 330, 504), (s * 220, 456), (s * 130, 390), (s * 74, 300)]

            def shin(cc, p, s=s):
                pc = L.base(Q.get('shawl_pat', '#e0b060'))
                for i in range(0, 12):
                    for j in range(0, 14):
                        X0, Y0 = s * (60 + j * 28 + (i % 2) * 14), 240 + i * 26
                        ink(x, [(X0, Y0 - 8), (X0 + 8, Y0), (X0, Y0 + 8), (X0 - 8, Y0), (X0, Y0 - 8)], 2, c=pc, f=br, a=.55)
                tone(x, [(s * 60, 236), (s * 200, 258), (s * 140, 400), (s * 60, 300)], L.shade(sw), .35, f=br)
            shape(x, sp, sw, f=br, sh=10, rim=6, lw=4.8, inner=shin)
            if full:
                for k in range(18):   # fringe along the lower edge
                    u = k / 17
                    if u < .5: p0 = _g((s * 436, 520), (s * 330, 504), u * 2)
                    else: p0 = _g((s * 330, 504), (s * 130, 390), (u - .5) * 2)
                    ink(x, [p0, (p0[0] + s * 4, p0[1] + 44)], 3, c=L.base(Q.get('shawl_pat', '#e0b060')), f=br, a=.85)
    # neck
    nw = Q.get('neck_w', 1.)
    shape(x, [(-70 * nw, 110), (-80 * nw, 252), (80 * nw, 252), (70 * nw, 110)], Q['skin'], f=br, sh=10, rim=4, lw=5,
          inner=lambda cc, p: (tone(x, [(-80, 110), (80, 110), (80, 196), (0, 214), (-80, 196)], L.shade(Q['skin']), .6, f=br),
                               ink(x, [(-30, 200), (-24, 240)], 2.4, f=br, a=.3), ink(x, [(30, 200), (24, 240)], 2.4, f=br, a=.3)))
    col = Q.get('collar', 'points')
    cc_ = Q.get('collar_c', mixc(shirt, '#ffffff', .1))
    if col == 'points':
        for s in (-1, 1):
            shape(x, [(s * 74, 220), (s * 160, 244, 1), (s * 108, 308, 1), (s * 30, 262)], cc_, f=br, sh=6, rim=4, lw=4.4,
                  inner=lambda cc, p, s=s: ink(x, [(s * 80, 236), (s * 140, 252)], 2, f=br, a=.35))
    elif col == 'wing':      # high stiff white collar
        shape(x, [(-78, 190), (78, 190), (86, 250), (34, 266, 1), (0, 252), (-34, 266, 1), (-86, 250)], cc_, f=br, sh=6, rim=4, lw=4.2)
    elif col == 'band':      # collarless band with one button
        shape(x, [(-82, 212), (82, 212), (90, 248), (0, 262), (-90, 248)], cc_, f=br, sh=6, rim=4, lw=4.2,
              inner=lambda cc, p: ink(x, [(-80, 230), (80, 230)], 2, f=br, a=.3))
        if full: c.drawCircle(*br(0, 244), 8, P(L.base('#b89060'))); c.drawCircle(*br(0, 244), 8, stroke(L.ink, 2))
    elif col == 'lace':      # high collar with a lace ruffle
        shape(x, [(-80, 180), (80, 180), (88, 250), (0, 262), (-88, 250)], cc_, f=br, sh=6, rim=4, lw=4.2,
              inner=lambda cc, p: ink(x, [(-80, 214), (80, 214)], 2, f=br, a=.3))
        for k in range(12):
            if full: c.drawCircle(*br(-77 + k * 14, 182), 8, P(L.base('#f4f0e8'))); c.drawCircle(*br(-77 + k * 14, 182), 8, stroke(L.ink, 1.6))
    if Q.get('tie') and full:
        shape(x, [(-18, 256), (18, 256), (14, 282), (-14, 282)], Q['tie'], f=br, sh=0, rim=3, lw=3.4)
    if Q.get('scarf'):
        scf = Q['scarf']
        for k, (y0, w0) in enumerate(((300, 138), (250, 128))):
            shape(x, [(-w0, y0 - 70), (w0, y0 - 70), (w0 + 14, y0 - 20), (w0 - 20, y0 + 10), (0, y0 + 22), (-w0 + 20, y0 + 10), (-w0 - 14, y0 - 20)], scf, f=br, sh=8, rim=6, lw=4.6,
                  inner=lambda cc, p, y0=y0, w0=w0: ([ink(x, [(-w0 + j * 20, y0 - 66), (-w0 + 4 + j * 20, y0 + 16)], 2, c=L.shade(scf), f=br, a=.4) for j in range(15)],
                                                    tone(x, [(-w0 - 20, y0 - 70), (-20, y0 - 70), (-20, y0 + 30), (-w0 - 20, y0 + 30)], L.shade(scf), .35, f=br)))
        shape(x, [(30, 300), (96, 300), (110, 430), (100, 530, 1), (74, 460), (44, 330)], scf, f=br, sh=8, rim=6, lw=4.6,
              inner=lambda cc, p: [ink(x, [(40 + j * 12, 320), (60 + j * 9, 520)], 2, c=L.shade(scf), f=br, a=.4) for j in range(6)])
        for j in range(6):
            ink(x, [(74 + j * 5, 500 + j * 4), (72 + j * 5, 540 + j * 4)], 3, c=L.base(scf), f=br)
    if Q.get('necklace') and full:
        cols = ['#3aa8a0', '#8a5a30', '#e8dcc0', '#3aa8a0', '#a83a2a']
        for k in range(17):
            a_ = math.pi * (.08 + .84 * k / 16)
            px, py = math.cos(a_) * -90, 236 + math.sin(a_) * 150
            c.drawCircle(*br(px, py), 7, P(L.base(cols[k % 5]))); c.drawCircle(*br(px, py), 7, stroke(L.ink, 1.6))
    if Q.get('locket') and full:   # thin gold chain in a V with an oval pendant
        gc = L.base(Q.get('locket_c', '#d8b04a'))
        for sg in (-1, 1): ink(x, [(sg * 74, 232), (sg * 40, 300), (sg * 8, 344)], 2.2, c=gc, f=br, a=.9)
        shape(x, ell_pts(0, 362, 14, 19), Q.get('locket_c', '#d8b04a'), f=br, sh=3, rim=3, lw=3.2, raw=True,
              inner=lambda cc, p: c.drawCircle(*br(-4, 356), 5, P(L.lit('#fff0c0'), .7)))
    if Q.get('brooch'):            # oval stone in a gold setting at the throat
        shape(x, ell_pts(0, 286, 30, 40), '#c8a040', f=br, sh=4, rim=4, lw=4, raw=True)
        shape(x, ell_pts(0, 286, 19, 28), Q['brooch'], f=br, sh=6, rim=3, lw=2.6, raw=True,
              inner=lambda cc, p: c.drawCircle(*br(-6, 276), 6, P(L.lit('#ffd0d0'), .6)))
    if Q.get('bowtie'):            # a big floppy bow at the collar, two loops, a knot, two short tails
        bc = Q['bowtie']; D_ = L.shade(bc)
        for sg in (-1, 1):
            shape(x, [(0, 244), (sg * 60, 214), (sg * 128, 222), (sg * 136, 262, 1), (sg * 110, 296), (sg * 50, 282)], bc, f=br, sh=8, rim=5, lw=4.4,
                  inner=lambda cc, p, sg=sg: (ink(x, [(sg * 24, 250), (sg * 96, 240)], 2.2, f=br, a=.4), tone(x, [(sg * 20, 260), (sg * 136, 262), (sg * 110, 300), (sg * 30, 290)], D_, .4, f=br)))
            shape(x, [(sg * 10, 268), (sg * 54, 300), (sg * 78, 372, 1), (sg * 40, 350), (sg * 4, 286)], bc, f=br, sh=8, rim=5, lw=4.2,
                  inner=lambda cc, p, sg=sg: tone(x, [(sg * 0, 270), (sg * 60, 300), (sg * 70, 380), (sg * 10, 380)], D_, .35, f=br))
        shape(x, ell_pts(0, 256, 22, 26), bc, f=br, sh=4, rim=4, lw=4.2, raw=True, inner=lambda cc, p: tone(x, [(-30, 256), (30, 256), (30, 290), (-30, 290)], D_, .45, f=br))
    if Q.get('bandana'):
        _neckwear(x, br, Q, Q['bandana'])
    st = Q.get('strap')
    if st:   # satchel strap across the chest
        s0, s1 = (-290, 290), (300, BOT)
        shape(x, limb_pts([s0, _g(s0, s1, .5), s1], [54, 54, 54]), st, raw=True, f=br, sh=6, rim=5, lw=4.6,
              inner=lambda cc, p: ([ink(x, [_g(s0, s1, .02 + k * .07), _g(s0, s1, .05 + k * .07)], 2, c=L.base('#d8b880'), f=br, a=.6) for k in range(14)],
                                   tone(x, [(-300, 300), (300, 650), (300, 700), (-300, 340)], L.shade(st), .3, f=br)))
        bx, by = br(*_g(s0, s1, .5))
        shape(x, [(bx - 28, by - 30), (bx + 30, by - 26), (bx + 26, by + 32), (bx - 30, by + 28)], '#c09a50', sh=4, rim=4, lw=4,
              inner=lambda cc, p: tone(x, [(bx - 13, by - 14), (bx + 14, by - 12), (bx + 12, by + 16), (bx - 14, by + 14)], L.shade(st), .95))


def shaggy_pts(s, sc=1., drop=0., seed=3):
    """outline of a shaggy layered side of hair: straight from under the brim, the outer edge and the ends broken into many short
    ragged tips that flick outward (lower ones curl up a little)"""
    import random as _r
    r_ = _r.Random(seed); P = [(s * 110, -154), (s * 150 * sc, -152)]
    n = 4
    for k in range(n):                       # outer edge, top to bottom: notch, then a chunky tip flicking out
        u = k / (n - 1); y = -96 + u * (130 + drop); bx = (156 + 16 * u) * sc
        P.append((s * bx, y))
        P.append((s * (bx + r_.uniform(22, 30) + 10 * u), y + (20 - 34 * u * u) + r_.uniform(-4, 4), 1))
    yb = 66 + drop
    for k in range(4):                       # the ends along the bottom, outer -> inner: tips pointing down and out
        u = k / 3; xx = (178 - 50 * u) * sc
        P.append((s * (xx - 12), yb - 12 + 6 * u))
        P.append((s * (xx - 2 + r_.uniform(0, 8)), yb + r_.uniform(20, 32) - 12 * u, 1))
    P += [(s * 126 * sc, 20 + drop * .5), (s * 122, -50), (s * 112, -120)]
    return P


def hair_union(x, mass, locks, colr, s, seed=1):
    """one shaggy side of hair as ONE shape with one outline: a straight mass plus tapered locks (root, tip, width, bend) merged,
    then strand lines, shading, shadow and rim inside, outlined once (no stacked outlines)"""
    c, L = x.c, x.L
    U = shape(x, mass, colr, sh=0, rim=0, n=4, line=False)
    for (rx, ry), (tx, ty), w_, bd in locks:
        root, tip = (s * rx, ry), (s * tx, ty); mid = ((root[0] + tip[0]) / 2 + s * bd, (root[1] + tip[1]) / 2)
        pp = shape(x, limb_pts([root, mid, tip], [w_, w_ * .7, 2]), colr, raw=True, sh=0, rim=0, line=False)
        U = skia.Op(U, pp, skia.PathOp.kUnion_PathOp)
    if x.mode == 'outer': return
    import random as _r
    r_ = _r.Random(seed); dk = L.base(mixc(colr, '#000000', .45)); lt = L.lit(mixc(colr, '#ffffff', .2))
    c.save(); c.clipPath(U, skia.ClipOp.kIntersect, True)
    for k in range(16):                                    # long strands running down, bending out at the ends
        x0 = 108 + k * 5 + r_.uniform(-3, 3); y0 = -150 + r_.uniform(0, 30)
        ink(x, [(s * x0, y0), (s * (x0 + 6), 0), (s * (x0 + 18 + k * 1.5), 90 + r_.uniform(0, 30))], 2.2, c=dk if k % 3 else lt, a=.5 if k % 3 else .35)
    for (rx, ry), (tx, ty), w_, bd in locks:               # a dark crease and a light edge along each lock
        ink(x, [(s * rx, ry), (s * ((rx + tx) / 2 + bd), (ry + ty) / 2), (s * tx, ty)], 2.4, c=dk, a=.55, t0=.2, t1=.6)
    ink(x, [(s * 136, -140), (s * 146, -60), (s * 150, 0)], 5, c=lt, a=.35, t0=.4, t1=.6)    # shine
    inv_fill(c, U, P(L.shadec, 1., BlendMode=skia.BlendMode.kMultiply), L.d[0] * 8, L.d[1] * 8)
    inv_fill(c, U, P(L.rim, L.rim_a * L.flick, BlendMode=skia.BlendMode.kScreen), -L.d[0] * 5, -L.d[1] * 5)
    c.restore()
    c.drawPath(U, stroke(L.ink, 4.2))


def hair_mass(x, pts, colr, strands, shine=None):
    """a solid clump of hair (pointed tips marked as corners) with strand lines and a shine stroke"""
    L = x.L
    def inn(cc, p):
        for a_, b_ in strands:
            ink(x, [a_, b_], 2.2, c=L.base(mixc(colr, '#000000', .35)), a=.55, t0=.2, t1=.5)
        tone(x, [(min(q[0] for q in pts), min(q[1] for q in pts)), (max(q[0] for q in pts), min(q[1] for q in pts)),
                 (max(q[0] for q in pts), max(q[1] for q in pts)), (min(q[0] for q in pts), max(q[1] for q in pts))], L.shade(colr), .0)
    shape(x, pts, colr, sh=8, rim=5, lw=4.4, n=4, inner=inn)
    if shine and x.mode == 'full':
        ink(x, shine, 4.5, c=L.lit(colr), a=.45, t0=.4, t1=.6)


def clump_arc(cx, cy, rx, ry, a0, a1, n, amp, seed=1, lean=0.):
    import random as _r
    r = _r.Random(seed); pts = []
    for k in range(n + 1):
        a = a0 + (a1 - a0) * k / n
        if k % 2:   # tip of a clump, pushed out and leaning along the arc
            m = 1 + amp * r.uniform(.6, 1.2); a += lean
            pts.append((cx + rx * m * math.cos(a), cy + ry * m * math.sin(a), 1))
        else:
            pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    return pts


def _hair_back(x, Q):
    hair = Q['hair']; dk = mixc(hair, '#000000', .25)
    kind = Q.get('locks')
    top = Q.get('top')
    if Q.get('bun'):
        for sg, r_ in ((-1, .62),):
            cx_, cy_ = sg * 150, -40
            hair_mass(x, [(cx_ + r_ * 60 * math.cos(a), cy_ + r_ * 56 * math.sin(a), 1 if k % 3 == 0 else None)[:3 if k % 3 == 0 else 2] for k, a in enumerate([i_ * math.pi / 6 for i_ in range(12)])],
                      dk, [((cx_ - 30 * r_, cy_ - 30 * r_), (cx_ + 30 * r_, cy_ + 30 * r_)), ((cx_ + 30 * r_, cy_ - 30 * r_), (cx_ - 20 * r_, cy_ + 34 * r_))], [(cx_ - 20, cy_ - 34 * r_)])
    if top == 'updo':             # messy bun showing above the crown
        hair_mass(x, [(-120, -200), (-80, -282), (-20, -306, 1), (30, -290), (80, -302, 1), (124, -250), (146, -196), (0, -200)], dk,
                  [((-60, -280), (-30, -210)), ((40, -290), (30, -210))], [(-60, -276), (0, -292)])
    for s in (-1, 1):
        if kind == 'long':        # long hair falling over the shoulders
            hl = Q.get('hair_len', 1.)
            if Q.get('wavy'):
                hair_mass(x, [(s * 70, -250), (s * 160, -206), (s * 190, -100), (s * 196, 40), (s * 200, 260 * hl), (s * 120, 260 * hl), (s * 110, -60)], dk, [])
                for k in range(5):
                    wave_lock(x, (s * (100 + k * 24), -190 + k * 12), (250 + k * 14 - (k % 2) * 30) * hl, 44, 26, dk, s, phase=k * 1.3, hi=.25, drift=20 + k * 6)
                continue
            hair_mass(x, [(px, py * hl if py > 0 else py, *rest) for (px, py, *rest) in
                          [(s * 70, -250), (s * 170, -206), (s * 212, -100), (s * 226, 40), (s * 250, 180), (s * 262, 310, 1), (s * 230, 268), (s * 222, 330, 1), (s * 196, 280),
                           (s * 184, 340, 1), (s * 160, 270), (s * 150, 318, 1), (s * 140, 160), (s * 124, 40), (s * 108, -60)]], dk,
                      [((s * (150 + k * 14), -150), (s * (160 + k * 16), 280)) for k in range(4)], [(s * 176, -120), (s * 190, 0), (s * 196, 120)])
            if Q.get('wavy'):   # loose waves running down the hair
                for n_ in range(5):
                    x0 = s * (150 + n_ * 20)
                    pts_ = [(x0 + s * 12 * math.sin(yy / 34 + n_), yy) for yy in range(-140, int(300 * hl), 12)]
                    ink(x, pts_, 3, c=x.L.base(mixc(hair, '#000000', .45)), a=.6)
                    ink(x, [(px + s * 6, py) for px, py in pts_[::2]], 2.4, c=x.L.lit(hair), a=.35)
        elif kind == 'kid':
            hair_mass(x, [(s * 116, -150), (s * 168, -110), (s * 178, -20), (s * 172, 40, 1), (s * 152, 10), (s * 142, 40, 1), (s * 128, -20)], dk,
                      [((s * 150, -120), (s * 160, 20))])
    for s in (-1, 1):
        if kind == 'arthur':      # dark spiky locks fanning out behind the ears and down to the neck (Born-in-Lore look)
            hair_union(x, [(s * 110, -154), (s * 160, -150), (s * 172, -80), (s * 178, 20), (s * 176, 70), (s * 130, 74), (s * 120, -40), (s * 112, -120)],
                       [((168, 30), (214, 70), 34, 8), ((160, 50), (192, 114), 34, 8), ((140, 56), (150, 118), 30, 4)], dk, s, 7)
        elif kind == 'john':      # swept back behind the ears, heavy at the nape, ragged ends flicking out on the shoulders
            hair_mass(x, [(s * 104, -156), (s * 162, -146), (s * 180, -90), (s * 184, -10), (s * 186, 70), (s * 198, 130, 1), (s * 176, 100), (s * 178, 148, 1), (s * 160, 108),
                          (s * 154, 140, 1), (s * 142, 80), (s * 134, 20), (s * 126, -40), (s * 112, -90)], dk,
                      [((s * (150 + k * 12), -130), (s * (168 + k * 12), 130 + k * 10)) for k in range(4)], [(s * 182, -110), (s * 196, -20), (s * 200, 60)])
        elif kind == 'dutch':     # longer hair at the nape flicking out at the collar
            hair_mass(x, [(s * 118, -150), (s * 160, -126), (s * 170, -50), (s * 172, 6), (s * 196, 34, 1), (s * 170, 30), (s * 182, 62, 1), (s * 152, 44), (s * 132, 10)], dk,
                      [((s * (146 + k * 8), -110), (s * (158 + k * 10), 30)) for k in range(3)], [(s * 158, -110), (s * 166, -40)])


def _hair_front(x, Q):
    hair = Q['hair']
    kind = Q.get('locks')
    for s in (-1, 1):
        if kind == 'long' and Q.get('wavy'):
            y0 = -150 if Q.get('hat') else -196
            for k, (rx, bot, w_, dr) in enumerate([(96, 120, 30, 6), (110, 230, 34, 26), (126, 170, 30, 36), (140, 300, 32, 50), (156, 250, 28, 64)]):
                wave_lock(x, (s * rx, y0 + 8), bot, w_ * .8, 22, hair, s, phase=k * 1.7 + (s > 0) * .8, drift=dr)
            continue
        if kind == 'long':        # separate ragged strands framing the face, past the jaw
            y0 = -150 if Q.get('hat') else -196
            for rx, tx, ty, w_, bd in [(96, 120, 60, 18, 10), (112, 142, 190, 22, 14), (130, 160, 120, 20, 8), (146, 176, 230, 18, 12), (104, 150, 10, 14, 18)]:
                lock(x, (s * rx, y0 + 10), (s * tx, ty), w_, s * bd, hair, hi=.35)
            if Q.get('wavy'):
                for n_ in range(3):
                    x0 = s * (112 + n_ * 18)
                    ink(x, [(x0 + s * 10 * math.sin(yy / 30 + n_ * 2), yy) for yy in range(y0 + 30, 200, 10)], 2.6, c=x.L.base(mixc(hair, '#000000', .45)), a=.6)
        elif kind == 'john':      # a heavy lock from under the brim over the temple and the top of the ear
            hair_mass(x, [(s * 108, -150), (s * 146, -146), (s * 158, -100), (s * 156, -56), (s * 148, -20, 1), (s * 138, -50), (s * 126, -84), (s * 114, -116)], hair,
                      [((s * 130, -140), (s * 148, -20)), ((s * 146, -140), (s * 160, -40))], [(s * 140, -130), (s * 152, -70)])
        elif kind == 'short_sides':
            hair_mass(x, [(s * 114, -150), (s * 148, -142), (s * 152, -80), (s * 142, -36, 1), (s * 128, -70), (s * 118, -110)], hair,
                      [((s * 130, -146), (s * 138, -60))])
        elif kind == 'tucked':    # pulled back over the tops of the ears
            hair_mass(x, [(s * 104, -170), (s * 150, -150), (s * 168, -70), (s * 160, -10), (s * 140, -30), (s * 128, -90)], hair,
                      [((s * 130, -160), (s * 150, -40))], [(s * 140, -150), (s * 156, -80)])
        elif kind == 'loose':     # loose strands by each cheek
            lock(x, (s * 112, -170), (s * 132, -10), 18, s * 10, hair, hi=.4)
            lock(x, (s * 126, -160), (s * 156, -60), 16, s * 14, hair, hi=.3)
            lock(x, (s * 96, -176), (s * 112, -100), 12, s * 6, hair, hi=.3)
        if kind == 'arthur':      # pointed locks from under the brim: over the temple, flicking out past the ear and at the jaw
            # straight from under the brim, then shaggy layered ends breaking out of the edge and the bottom (the outer ones curl up)
            hair_union(x, [(s * 108, -154), (s * 150, -152), (s * 158, -90), (s * 162, -10), (s * 164, 48), (s * 134, 52), (s * 128, 0), (s * 122, -70), (s * 112, -130)],
                       [((146, -80), (184, -44), 34, -8), ((150, -30), (194, 8), 36, -10), ((154, 16), (204, 40), 38, -12),
                        ((156, 34), (188, 86), 36, 6), ((144, 40), (160, 96), 34, 6), ((132, 36), (136, 86), 28, 2)], hair, s, 3 if s < 0 else 9)
        elif kind == 'dutch':     # sideburn
            shape(x, [(s * 124, -120), (s * 144, -110), (s * 142, 8), (s * 128, 18)], hair, sh=0, rim=3, lw=3.6)
    if kind == 'arthur':          # a few strands on the forehead under the brim
        hair_mass(x, [(-70, -152), (70, -152), (62, -120, 1), (40, -136), (20, -112, 1), (0, -134), (-26, -110, 1), (-42, -134), (-64, -116, 1)], hair,
                  [((-40, -150), (-30, -118)), ((16, -150), (20, -118))])


def front(x, t, Q):
    c, L = x.c, x.L
    full = x.mode == 'full'
    br = breathe(260, t, .008, .28)
    skin, hair = Q['skin'], Q['hair']
    beard = Q.get('beardc', hair)
    D = L.shade(skin)
    fw = Q.get('face_w', 1.)
    bw, bh = Q.get('body_w', 1.), Q.get('body_h', 1.)
    c.save(); c.translate(0, 250 + Q.get('body_y', 0)); c.scale(bw, bh); c.translate(0, -250)
    if Q.get('full'):
        import body as _bd
        _bd.legs(x, t, Q)
    _body(x, br, Q)
    if Q.get('full'):
        _bd.belt(x, br, Q); _bd.arms(x, br, Q, t)
    c.restore()
    hab = Q.get('habit')
    WH = '#d6d4ce'
    if hab:   # veil over the shoulders, white frame round the face, white bib
        shape(x, sym([(0, -310), (140, -290), (226, -200), (256, -60), (268, 120), (300, 400), (312, 660), (190, 660), (170, 300), (150, 100), (0, 100)]), hab, f=br, sh=14, rim=8, lw=5.2,
              inner=lambda cc, p: ([ink(x, [(s * 200, -100), (s * 240, 200), (s * 270, 600)], 3, f=br, a=.35) for s in (-1, 1)], tone(x, [(-320, -300), (-160, -300), (-200, 660), (-320, 660)], L.shade(hab), .4, f=br)))
        shape(x, sym([(0, 150), (100, 156), (180, 250), (206, 340), (170, 410), (0, 436)]), WH, f=br, sh=10, rim=6, lw=4.6,
              inner=lambda cc, p: ([ink(x, [(s * 80, 200), (s * 120, 300), (s * 130, 420)], 2.4, f=br, a=.3) for s in (-1, 1)], tone(x, [(-250, 140), (-60, 140), (-80, 500), (-250, 500)], L.shade(WH), .35, f=br)))
        shape(x, sym([(0, -232), (118, -216), (160, -140), (166, -20), (160, 96), (138, 160), (90, 200), (0, 214)]), WH, sh=8, rim=5, lw=4.6,
              inner=lambda cc, p: tone(x, [(-200, -250), (-120, -250), (-120, 240), (-200, 240)], L.shade(WH), .35))
    # ---------------------------------------------------------------- hair behind the head
    if not hab: _hair_back(x, Q)
    # ears
    es = Q.get('ear_s', 1.)
    for s in (-1, 1) if not hab else ():
        s_ = s * fw
        shape(x, [(s_ * 128, -34 * es), (s_ * (150 + 18 * (es - 1)), -50 * es), (s_ * (164 + 40 * (es - 1)), -24 * es), (s_ * (160 + 40 * (es - 1)), 26 * es), (s_ * (146 + 20 * (es - 1)), 58 * es), (s_ * 126, 56 * es)], skin, sh=6, rim=4, lw=4.6,
              inner=lambda cc, p, s=s: (ink(x, [(s * 146, -26), (s * 154, 4), (s * 146, 40)], 2.8, a=.55), tone(x, [(s * 150, -30), (s * 156, 20), (s * 140, 40), (s * 138, -20)], D, .5)))
    # ---------------------------------------------------------------- face
    jw = Q.get('jaw', 1.)            # jaw width factor
    fl = Q.get('face_len', 1.)       # chin drop factor
    ft = 'kid' if Q.get('kid') else ('fem' if Q.get('fem') else 'male')
    if ft == 'fem':      # softer, rounder, shorter chin
        face = sym([(0, -214), (76 * fw, -208), (124 * fw, -176), (142 * fw, -118), (146 * fw, -50), (142 * fw, 12), (128 * jw * fw, 66), (108 * jw * fw, 112 * fl),
                    (78 * jw * fw, 150 * fl), (44 * fw, 174 * fl), (18, 184 * fl), (0, 186 * fl)])
    elif ft == 'kid':    # round
        face = sym([(0, -220), (86 * fw, -212), (136 * fw, -176), (154 * fw, -110), (158 * fw, -40), (152 * fw, 22), (136 * fw, 76), (108 * fw, 122 * fl), (72 * fw, 152 * fl),
                    (36, 168 * fl), (0, 174 * fl)])
    else:
      face = sym([(0, -214), (72 * fw, -206), (120 * fw, -174), (138 * fw, -118), (142 * fw, -50), (140 * fw, 8), (134 * jw * fw, 64), (124 * jw * fw, 110 * fl), (100 * jw * fw, 152 * fl),
                  (62 * fw * (jw + 1) / 2, 182 * fl), (28, 194 * fl), (0, 196 * fl)])

    if Q.get('face_pts'):
        face = sym(Q['face_pts'])
    soft = bool(Q.get('fem') or Q.get('kid'))
    so = .4 if soft else 1.

    def face_in(cc, p):
        tone(x, [(-150, -130), (-104, -130), (-84, -50), (-98, 30), (-76, 110), (-40, 200), (-130, 150), (-150, 40)], D, .38)   # shadow side (light from right)
        for s in (-1, 1):
            tone(x, [(s * 20, -50), (s * 96, -54), (s * 100, -18), (s * 56, -8), (s * 20, -14)], D, (.3 if s > 0 else .42) * Q.get('socket', so))  # eye sockets
            tone(x, [(s * 76, 20), (s * 120, 10), (s * 116, 54), (s * 84, 64)], D, (.1 if s > 0 else .18) * Q.get('cheek', 1.) * (.3 if (Q.get('fem') or Q.get('kid')) else 1.))                # under cheekbone
        tone(x, [(-160, -230), (160, -230), (160, -92), (60, -82), (-60, -82), (-160, -92)], D, .5 if (Q.get('hat') or Q.get('hat_shadow')) else 0.)     # hat shadow
        tone(x, [(-30, 136), (30, 136), (22, 160), (-22, 160)], D, .3 * so)                                                 # under the lower lip
        if Q.get('stubble'):
            tone(x, [(-136, 30), (-120, 120), (-70, 176), (0, 198), (70, 176), (120, 120), (136, 30), (110, 60), (60, 92), (0, 98), (-60, 92), (-110, 60)],
                 L.base(mixc(beard, skin, .3)), Q['stubble'])
        if Q.get('freckles') and full:
            r_ = __import__('random').Random(7)
            for k in range(46):
                px, py = r_.uniform(-110, 110), r_.uniform(-10, 60)
                if abs(px) < 20 and py > 40: continue
                cc.drawCircle(px, py, r_.uniform(1.6, 3.2), P(L.base(mixc(skin, '#8a4a2a', .5)), .55))
        od = Q.get('old', 0.)
        if od:
            for k in range(3): ink(x, [(-70 + k * 4, -110 - k * 12), (0, -116 - k * 12), (70 - k * 4, -110 - k * 12)], 2, a=.3 * od)
            for s in (-1, 1):
                for k in range(3): ink(x, [(s * 104, -30 + k * 10), (s * (124 + k * 4), -40 + k * 14)], 2, a=.4 * od)   # crow's feet
                ink(x, [(s * 40, -4), (s * 66, 4), (s * 92, -4)], 2.2, a=.4 * od)                                       # bags
                ink(x, [(s * 104, 120 * fl), (s * 90, 160 * fl)], 2.4, a=.35 * od)                                         # jowls
        if Q.get('pockmarks') and full:
            r_ = __import__('random').Random(11)
            for k in range(26):
                cc.drawCircle(r_.uniform(50, 120), r_.uniform(-10, 90), r_.uniform(1.5, 3), P(L.shade(skin), .6))
        if Q.get('hollow'):          # hollow cheeks under sharp cheekbones
            hv = Q['hollow']
            for s in (-1, 1):
                tone(x, [(s * 70, 34), (s * 128, 20), (s * 124, 96), (s * 96, 130), (s * 74, 84)], D, (.3 if s > 0 else .45) * hv)
                ink(x, [(s * 118, 10), (s * 96, 50), (s * 92, 96)], 2.4, a=.4 * hv)
        if Q.get('blush'):           # soft pink on the cheekbones (women)
            for s in (-1, 1): tone(x, ell_pts(s * 82, 36, 44, 24, 14), L.base('#e07a78'), .28 * Q['blush'])
        if Q.get('ruddy'):           # weathered red flush: nose tip and the cheeks
            rd = L.base('#c8483a')
            tone(x, [(-24, 40), (24, 40), (30, 80), (0, 92), (-30, 80)], rd, .35 * Q['ruddy'])
            for s in (-1, 1): tone(x, ell_pts(s * 86, 40, 40, 26, 12), rd, .22 * Q['ruddy'])
        if Q.get('crease'):          # frown lines between the brows
            for s in (-1, 1): ink(x, [(s * 10, -78), (s * 14, -44)], 2.6, a=.5 * Q['crease'])
            ink(x, [(-40, -130), (40, -130)], 2.2, a=.3 * Q['crease'])
        if Q.get('lines'):           # age lines
            for s in (-1, 1):
                ink(x, [(s * 44, 56), (s * 60, 92), (s * 62, 118)], 2.4, a=.35)
            ink(x, [(-50, -96), (50, -96)], 2, a=.2)
    shape(x, face, skin, sh=16, rim=9, lw=5.6, inner=face_in, n=6)
    if full:
        # cheekbone and jaw planes
        ink(x, [(122, -10), (112, 30)], 3, a=.3); ink(x, [(-122, -10), (-112, 30)], 3, a=.4)
        # brows (low, heavy, slightly angled down toward the nose = stern)
        bc = Q.get('browc', mixc(hair, '#000000', .3))
        ang = Q.get('brow_ang', 8)
        for s in (-1, 1):
            if soft or 'brow_t' in Q:
                bi, bo = Q.get('brow_x', (16, 112)); y0 = -66 + Q.get('brow_y', 0)
                ar, th = Q.get('brow_arch', 7 if soft else 3), Q.get('brow_t', 8 if soft else 12)
                shape(x, [(s * bi, y0 + ang - th * .4), (s * (bi + 30), y0 - ar + ang * .5 - th * .6), (s * (bo - 28), y0 - ar - th * .5), (s * bo, y0 + 4 - th * .15),
                          (s * (bo - 4), y0 + 4 + th * .2), (s * (bo - 28), y0 - ar + th * .45), (s * (bi + 30), y0 - ar * .3 + ang * .5 + th * .5), (s * (bi + 2), y0 + ang + th * .6)],
                      bc, sh=0, rim=0, lw=2.6)
            else:
                shape(x, [(s * 14, -60 + ang), (s * 40, -68 + ang * .5), (s * 78, -74), (s * 110, -68), (s * 106, -58), (s * 76, -60), (s * 40, -54 + ang * .5), (s * 18, -48 + ang)], bc, sh=0, rim=0, lw=3.2)
            if Q.get('brow_bushy'):
                for k in range(9):
                    bx0 = s * (18 + k * 11); by0 = -60 + ang * (1 - k / 9) - 6
                    ink(x, [(bx0, by0 + 6), (bx0 + s * 10, by0 - 10 - (k % 3) * 4)], 3, c=L.base(bc), a=.9)
            ew, eh = Q.get('eye_w', 64), Q.get('eye_h', 13)
            ex_, ey_ = Q.get('eye_x', 58) * fw, Q.get('eye_y', -28)
            feye(x, s * ex_, ey_, ew, eh, s, Q['iris'], look=Q.get('look', 0.), lid=Q.get('lid', .55))
            if Q.get('fem'):   # lashes at the outer corner
                ox_, oy_ = s * (ex_ + ew / 2), ey_ - 3
                for k in range(3):
                    ink(x, [(ox_ - s * k * 7, oy_ - eh + 4 + k * 3), (ox_ - s * k * 7 + s * 10, oy_ - eh - 6 + k * 3)], 2.4, t0=.6, t1=.1)
        ns = Q.get('nose_s', 1.)
        c.save(); c.translate(0, 20); c.scale(ns, ns); c.translate(0, -20)
        # nose: long straight bridge, a shadow plane on the dark side, defined tip and nostrils
        nk = Q.get('nose', 'small' if Q.get('fem') else ('button' if Q.get('kid') else 'long'))
        if nk == 'long':
            tone(x, [(-14, -40), (-4, -40), (-6, 40), (-28, 58), (-24, 30)], D, .5)
            ink(x, [(-12, -34), (-16, 6), (-22, 44)], 3.2, a=.55)
            ink(x, [(16, -30), (18, 10)], 2.4, a=.25)
            ink(x, [(-34, 56), (-26, 70), (-10, 74)], 4, t0=.3, t1=.3)
            ink(x, [(34, 56), (26, 70), (10, 74)], 4, t0=.3, t1=.3)
            ink(x, [(-8, 76), (0, 80), (8, 76)], 3, a=.6)
            tone(x, [(-30, 76), (30, 76), (26, 88), (-26, 88)], D, .45)
        elif nk == 'broad':      # wide nostrils, strong bridge
            tone(x, [(-16, -40), (-6, -40), (-8, 36), (-40, 60), (-30, 30)], D, .5)
            ink(x, [(-14, -34), (-18, 6), (-24, 40)], 3.2, a=.5)
            ink(x, [(-46, 50), (-40, 70), (-16, 76)], 4.4, t0=.3, t1=.3)
            ink(x, [(46, 50), (40, 70), (16, 76)], 4.4, t0=.3, t1=.3)
            ink(x, [(-12, 78), (0, 82), (12, 78)], 3, a=.6)
            tone(x, [(-40, 78), (40, 78), (34, 92), (-34, 92)], D, .45)
        elif nk == 'small':      # soft: a faint bridge on the dark side, a rounded tip, small nostrils
            tone(x, [(-10, 20), (-2, 20), (-4, 58), (-20, 64), (-16, 40)], D, .25)
            ink(x, [(-10, 0), (-14, 30), (-18, 52)], 2.4, a=.25)
            ink(x, [(-24, 58), (-18, 68), (-6, 70)], 3.2, t0=.3, t1=.3)
            ink(x, [(24, 58), (18, 68), (6, 70)], 3.2, t0=.3, t1=.3)
            ink(x, [(-6, 72), (0, 75), (6, 72)], 2.4, a=.5)
            tone(x, [(-20, 74), (20, 74), (16, 82), (-16, 82)], D, .25)
        else:                    # button (child)
            ink(x, [(-18, 58), (-12, 66), (-4, 66)], 3, t0=.3, t1=.3)
            ink(x, [(18, 58), (12, 66), (4, 66)], 3, t0=.3, t1=.3)
            tone(x, [(-16, 68), (16, 68), (12, 76), (-12, 76)], D, .22)
        if not soft or Q.get('smile', 0) > .3:
            ink(x, [(-42, 50), (-56, 86), (-52, 106)], 2.6, a=.35); ink(x, [(42, 50), (56, 86), (52, 106)], 2.6, a=.22)   # nasolabial
        c.restore()
        if Q.get('chin_cleft'):
            ink(x, [(0, 168 * fl), (0, 184 * fl)], 3, a=.45)
        # -------------------------------------------------------- beard / moustache / mouth
        if Q.get('beard'):
            bs_ = Q.get('beard_s', 1.)   # >1 = bushier: wider at the cheeks, longer at the chin
            R = [(136 * bs_, -40), (142 * bs_, 10), (136 * bs_, 64), (126 * jw * bs_, 112 * fl + 40 * (bs_ - 1)), (104 * jw * bs_, 154 * fl + 120 * (bs_ - 1)), (64 * bs_, 186 * fl + 190 * (bs_ - 1)), (30, 200 * fl + 220 * (bs_ - 1)), (0, 204 * fl + 230 * (bs_ - 1))]
            outer = [(-p[0], p[1]) for p in R] + list(reversed(R))[1:]
            inner_r = [(122, -40), (116, -4), (112, 24), (100, 50), (80, 72), (62, 92), (44, 102), (22, 110), (0, 112)]
            if Q.get('beard_messy'):   # full beard: only a small opening round the mouth, so the moustache joins it
                inner_r = [(124 * bs_, -40), (108, 10), (84, 60), (64, 104), (50, 130), (30, 142), (0, 146)]
            # outline: left top -> chin -> right top, then the inner edge right top -> centre -> left top
            pts = outer + inner_r + mir(list(reversed(inner_r))[1:])
            merged = []                # beard_messy: pieces drawn later as ONE shape with one outline (beard + tufts + moustache + chin tuft)
            if Q.get('beard_messy'):   # ragged tufts round the edge
                import random as _r
                r_ = _r.Random(5)
                seg = [(R[i], R[i + 1]) for i in range(len(R) - 1)]
                for sg in (-1, 1):
                    for k in range(22):
                        a_, b_ = seg[min(int(k / 22 * len(seg)), len(seg) - 1)]; u = (k / 22 * len(seg)) % 1
                        px, py = _g(a_, b_, u); px *= sg
                        ln = r_.uniform(10, 22); w_ = r_.uniform(34, 46)
                        root, tip = (px * .92, py - 20), (px * 1.04 + sg * r_.uniform(-6, 10), py + ln)
                        mid = ((root[0] + tip[0]) / 2 + sg * r_.uniform(-8, 8), (root[1] + tip[1]) / 2)
                        merged.append((limb_pts([root, mid, tip], [w_, w_ * .72, 2]), True, 7))
                merged.append((pts, False, 5))
            if not merged: shape(x, pts, beard, sh=8, rim=5, lw=2.2, n=5,
                  inner=lambda cc, p: ([ink(x, [(-130 + k * 26, 40 + abs(k - 5) * -4 + 40), (-126 + k * 25, 130 - abs(k - 5) * 6 + 30)], 2.2, a=.3) for k in range(11)],
                                       tone(x, [(-150, 0), (-70, 60), (-50, 220), (-150, 160)], L.shade(beard), .45)))
        mo = Q.get('moustache')
        if mo == 'arthur_thin':   # short moustache over the lip, no beard: one soft shape, a few hair strokes
            shape(x, [(-46, 106, 1), (-36, 94), (-14, 90), (0, 94), (14, 90), (36, 94), (46, 106, 1), (26, 101), (0, 102), (-26, 101)], beard, sh=3, rim=3, lw=3, n=4,
                  inner=lambda cc, p: [ink(x, [(-32 + k * 13, 94), (-35 + k * 13, 102)], 1.8, a=.35) for k in range(6)])
        elif mo == 'arthur':
            shape(x, [(-54, 108, 1), (-44, 92), (-16, 86), (0, 90), (16, 86), (44, 92), (54, 108, 1), (30, 102), (0, 104), (-30, 102)], beard, sh=4, rim=4, lw=3.6, n=4,
                  inner=lambda cc, p: [ink(x, [(-40 + k * 14, 92), (-44 + k * 14, 104)], 2.2, a=.4) for k in range(7)])
        elif mo == 'dutch':   # thick, wide, drooping past the mouth corners
            shape(x, [(-74, 134, 1), (-66, 104), (-44, 86), (-14, 80), (0, 86), (14, 80), (44, 86), (66, 104), (74, 134, 1), (58, 120), (34, 104), (0, 106), (-34, 104), (-58, 120)],
                  beard, sh=4, rim=4, lw=3.8, n=4,
                  inner=lambda cc, p: ([ink(x, [(-60 + k * 12, 92), (-62 + k * 12, 110)], 2, c=L.base('#6a6a7a'), a=.35) for k in range(11)],
                                       tone(x, [(-80, 80), (0, 80), (0, 140), (-80, 140)], L.shade(beard), .35)))
        # mouth (drawn over beard / under moustache edge)
        sm = Q.get('smirk', 0.)
        sl = Q.get('smile', 0.); fr = Q.get('frown', 0.)
        mw = Q.get('mouth_w', 38)
        if Q.get('lips'):
            lc_ = L.base(Q['lips'])
            ss_ = Q.get('smirk_s', 0.)
            tone(x, [(-mw + 2, 118 - sl * 12 + fr * 6 - ss_ * 4), (-16, 108), (0, 112), (16, 108 - ss_ * 2), (mw - 2, 120 - sl * 12 - sm * 8 + fr * 6 - ss_ * 10), (0, 121)], lc_, .75)
            lf = Q.get('lip_full', 1.)
            tone(x, [(-mw + 8, 122 - sl * 10), (mw - 8, 122 - sl * 10), (18, 122 + 14 * lf), (0, 122 + 17 * lf), (-18, 122 + 14 * lf)], lc_, .55)
            ink(x, [(-8, 128), (10, 128)], 3, c=L.lit(Q['lips']), a=.45)
        ss = Q.get('smirk_s', 0.)
        if ss:   # lopsided smile: the right corner pulled up and back, a crease beside it
            ink(x, [(-mw, 114 - ss * 2), (-16, 120), (0, 121), (16, 118), (mw, 110 - ss * 10)], 3.8, t0=.35, t1=.35)
            ink(x, [(mw + 4, 100 - ss * 8), (mw + 10, 110 - ss * 8), (mw + 6, 120 - ss * 6)], 2.2, a=.35)   # dimple at the raised corner
            ink(x, [(-mw - 4, 106), (-mw - 6, 116)], 2, a=.25)
        else:
            ink(x, [(-mw, 118 + 4 - sl * 14 + fr * 8), (-14, 116 - sl * 2), (0, 118), (14, 116 - sm * 4 - sl * 2), (mw, 118 - sm * 10 - sl * 14 + fr * 8)], 3.4 if Q.get('lips') else 4.6, t0=.3, t1=.3)
        o_ = Q.get('o', 0.)
        if o_ > .02:   # open mouth (talking, coughing): dark oval with a lip edge
            shape(x, ell_pts(0, 122 + 8 * o_, mw * (.42 + .3 * o_), 4 + 24 * o_, 16), '#2a1012', sh=0, rim=0, lw=3.2,
                  inner=lambda cc, p: tone(x, [(-mw, 136 + 20 * o_), (mw, 136 + 20 * o_), (mw, 160), (-mw, 160)], '#7a3a3a', .6))
        if not Q.get('lips'):
            tone(x, [(-24, 124), (24, 124), (18, 134), (-18, 134)], L.base(mixc(skin, '#9a4a3a', .45)), .55)   # lower lip
        if sl > .3:
            for s in (-1, 1): ink(x, [(s * (mw + 6), 96), (s * (mw + 14), 116 - sl * 8), (s * (mw + 8), 134)], 2.4, a=.4)
        if Q.get('soul_patch'):
            shape(x, [(-14, 138), (14, 138), (10, 166), (0, 176, 1), (-10, 166)], beard, sh=0, rim=3, lw=3)
        if Q.get('beard') and merged:   # one beard: fill every piece, then shade, texture and outline their union
            if mo == 'micah':
                merged.append(([(-84, 176, 1), (-82, 122), (-66, 94), (-34, 80), (0, 88), (34, 80), (66, 94), (82, 122), (84, 176, 1), (66, 150), (54, 128), (30, 122), (0, 124), (-30, 122), (-54, 128), (-66, 150)], False, 4))
                merged.append(([(-24, 140), (24, 140), (20, 180), (0, 196, 1), (-20, 180)], False, 4))
            U = None
            for pts_, raw_, n_ in merged:
                pp = shape(x, pts_, beard, raw=raw_, n=n_, sh=0, rim=0, line=False)
                U = pp if U is None else skia.Op(U, pp, skia.PathOp.kUnion_PathOp)
            if x.mode != 'outer' and U is not None:
                import random as _r
                r_ = _r.Random(5); dkb = L.base(mixc(beard, '#000000', .35)); ltb = L.lit(mixc(beard, '#ffffff', .25))
                c.save(); c.clipPath(U, skia.ClipOp.kIntersect, True)
                tone(x, [(-200, -60), (-60, 60), (-50, 400), (-200, 400)], L.shade(beard), .45)
                for k in range(80):
                    px = r_.uniform(-170, 170); py = r_.uniform(0, 330)
                    ink(x, [(px, py), (px + r_.uniform(-8, 8), py + 14), (px + r_.uniform(-10, 10), py + 28)], 2.4, c=dkb if k % 2 else ltb, a=.5)
                ink(x, [(-50, 92), (-10, 86)], 4, c=L.lit(beard), a=.4)            # shine on the moustache
                if mo == 'micah':   # moustache shown by light and shadow only (no outline): lit top, soft shadow under its edge
                    tone(x, [(-80, 120), (-64, 96), (-34, 84), (0, 92), (34, 84), (64, 96), (80, 120), (54, 116), (0, 112), (-54, 116)], ltb, .35)
                    ink(x, [(-84, 172), (-70, 146), (-50, 130), (-24, 126), (0, 128), (24, 126), (50, 130), (70, 146), (84, 172)], 6, c=dkb, a=.55, t0=.2, t1=.2)
                for k in range(12): ink(x, [(-70 + k * 12, 92 + abs(k - 6) * 2), (-74 + k * 12.5, 126 + abs(k - 6) * 3)], 2, c=dkb, a=.35)
                inv_fill(c, U, P(L.shadec, 1., BlendMode=skia.BlendMode.kMultiply), L.d[0] * 8, L.d[1] * 8)
                inv_fill(c, U, P(L.rim, L.rim_a * L.flick, BlendMode=skia.BlendMode.kScreen), -L.d[0] * 5, -L.d[1] * 5)
                c.restore()
                c.drawPath(U, stroke(L.ink, 4.2))
        elif mo == 'micah':     # heavy walrus moustache hiding the upper lip, ends hanging to the jaw; a tuft under the lip
            shape(x, [(-84, 176, 1), (-82, 122), (-66, 94), (-34, 80), (0, 88), (34, 80), (66, 94), (82, 122), (84, 176, 1), (66, 150), (54, 128), (30, 122), (0, 124), (-30, 122), (-54, 128), (-66, 150)],
                  beard, sh=4, rim=4, lw=3.8, n=4,
                  inner=lambda cc, p: ([ink(x, [(-70 + k * 10, 90 + abs(k - 7) * 2), (-76 + k * 11, 126 + abs(k - 7) * 3)], 2, c=L.base(mixc(beard, '#000000', .35)), a=.4) for k in range(15)],
                                       tone(x, [(-90, 80), (0, 80), (0, 180), (-90, 180)], L.shade(beard), .35),
                                       ink(x, [(-50, 92), (-10, 86)], 4, c=L.lit(beard), a=.4)))
            shape(x, [(-20, 140), (20, 140), (16, 176), (0, 190, 1), (-16, 176)], beard, sh=0, rim=3, lw=3)
        if Q.get('scars'):
            sc = Q.get('scars_c', '#a04a3a')
            sets = (((84, -6), (96, 40), (100, 86)), ((64, 14), (74, 60), (76, 104))) if Q['scars'] is True else \
                   (((-108, -16), (-94, 12), (-78, 44)), ((-98, 2), (-84, 30), (-68, 62)), ((-88, 20), (-74, 46), (-60, 78)))
            for (a_, b_, d_) in sets:
                ink(x, [a_, b_, d_], 10, c=L.base(sc), a=1., t0=.25, t1=.1)
                ink(x, [(a_[0] + 3, a_[1] + 2), (b_[0] + 3, b_[1] + 2)], 2, c=L.lit(sc), a=.5)
    # ---------------------------------------------------------------- hair in front / hat
    if hab:   # white band across the forehead and the veil over the top of the head
        shape(x, [(-150, -214), (150, -214), (156, -136), (0, -124), (-156, -136)], WH, sh=6, rim=5, lw=4.6,
              inner=lambda cc, p: tone(x, [(-160, -220), (-60, -220), (-60, -120), (-160, -120)], L.shade(WH), .3))
        shape(x, [(-206, -140), (-200, -232), (-132, -294), (0, -314), (132, -294), (200, -232), (206, -140), (160, -140), (156, -206), (0, -220), (-156, -206), (-160, -140)], hab, sh=10, rim=8, lw=5.2,
              inner=lambda cc, p: tone(x, [(-220, -320), (-80, -320), (-100, -140), (-220, -140)], L.shade(hab), .4))
    elif Q.get('hat'):
        _hair_front(x, Q)
        _hat(x, Q)
    elif Q.get('top') == 'center':      # centre parting, hair combed down both sides
        vol = 16 if Q.get('locks') == 'long' else 0
        top = clump_arc(0, -96, 154 + vol, 154 + vol, 2.74, 6.68, 13, .05 if vol else 0., 4) + [ (128, -112), (96, -162), (40, -184), (0, -178, 1), (-40, -184), (-96, -162), (-128, -112)]
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=5,
              inner=lambda cc, p: ([ink(x, [(s * (8 + k * 18), -236 + k * 4), (s * (30 + k * 20), -170 + k * 8)], 2.2, c=L.base(mixc(hair, '#000000', .4)), a=.5) for s in (-1, 1) for k in range(7)],
                                   tone(x, [(-160, -250), (-20, -250), (-30, -140), (-160, -60)], L.shade(hair), .35),
                                   ink(x, [(40, -232), (96, -206), (126, -150)], 6, c=L.lit(hair), a=.4, t0=.4, t1=.6)))
        ink(x, [(0, -180), (0, -246)], 3, c='#0c0a0a', a=.6)
        _hair_front(x, Q)
    elif Q.get('top') == 'abigail3':    # pulled back to a low bun; a deep side-swept fringe; loose wavy strands on the face
        dk = L.base(mixc(hair, '#000000', .45))
        top = clump_arc(0, -98, 156, 164, 2.74, 6.68, 15, .025, 9) + [
               (148, -40, 1), (138, -90), (124, -136), (96, -170), (50, -192), (-36, -206, 1), (-80, -190), (-112, -164), (-134, -120), (-144, -70)]
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=6,
              inner=lambda cc, p: ([ink(x, [(-36 + sg * k * 3, -210), (sg * (20 + k * 24), -258 + k * 6), (sg * (60 + k * 20), -200 + k * 14)], 2.2, c=dk, a=.5)
                                    for sg in (-1, 1) for k in range(6)],
                                   tone(x, [(-170, -280), (-40, -280), (-60, -140), (-170, -30)], L.shade(hair), .35),
                                   ink(x, [(0, -258), (70, -246), (124, -204)], 7, c=L.lit(hair), a=.4, t0=.4, t1=.6)))
        # deep swoop from the parting across the forehead, curling down past the right temple
        hair_mass(x, [(-40, -208), (30, -204), (98, -180), (142, -134), (160, -74), (158, -10), (146, 34, 1), (134, -20), (118, -54), (90, -70), (52, -78), (16, -96), (-14, -126), (-32, -164), (-42, -192)], hair,
                  [((-14, -196), (90, -74)), ((20, -198), (140, -20)), ((-24, -186), (20, -100)), ((60, -190), (150, -50)), ((-30, -170), (50, -84))], [(4, -192), (80, -164), (132, -100)])
        hair_mass(x, [(-40, -208), (-96, -192), (-136, -156), (-152, -100), (-150, -56, 1), (-136, -96), (-108, -144), (-66, -178)], hair, [((-60, -196), (-140, -90))], [(-80, -194)])
        # loose wavy strands falling over the face
        wave_lock(x, (124, -100), 70, 22, 9, hair, 1, phase=.4, hi=.35, drift=6)
        wave_lock(x, (-120, -150), 40, 22, 9, hair, -1, phase=2.2, hi=.35, drift=4)
        wave_lock(x, (-140, -110), 110, 18, 8, hair, -1, phase=.9, hi=.3, drift=2)
    elif Q.get('top') == 'abigail2':    # piled up on top, off-centre part, fringe swept down over both temples
        dk = L.base(mixc(hair, '#000000', .45))
        top = clump_arc(0, -100, 164, 174, 2.70, 6.72, 15, .04, 9) + [
               (150, -30, 1), (140, -80), (128, -130), (100, -170), (50, -192), (-14, -202, 1), (-60, -190), (-104, -166), (-130, -120), (-144, -70)]
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=6,
              inner=lambda cc, p: ([ink(x, [(-14 + sg * k * 4, -206), (sg * (30 + k * 22), -270 + k * 10), (sg * (60 + k * 18), -220 + k * 12)], 2.2, c=dk, a=.5)
                                    for sg in (-1, 1) for k in range(6)],
                                   tone(x, [(-180, -310), (-40, -310), (-60, -140), (-180, -20)], L.shade(hair), .35),
                                   ink(x, [(10, -290), (80, -276), (130, -230)], 7, c=L.lit(hair), a=.4, t0=.4, t1=.6)))
        # volume piled on top, a little to one side
        hair_mass(x, [(-90, -250), (-60, -292), (0, -312), (60, -300), (104, -262), (60, -250), (0, -256), (-50, -244)], hair,
                  [((-40, -290), (-20, -256)), ((30, -300), (40, -258))], [(-20, -298), (50, -290)])
        # the fringe: a big sweep to her left, a smaller one to her right, both ending at the temples
        hair_mass(x, [(-14, -204), (50, -198), (110, -172), (146, -124), (158, -64), (152, -20, 1), (134, -64), (112, -112), (74, -150), (24, -174), (-10, -186)], hair,
                  [((10, -196), (130, -80)), ((40, -190), (146, -50))], [(30, -194), (110, -150)])
        hair_mass(x, [(-14, -204), (-70, -196), (-124, -164), (-150, -110), (-156, -50), (-150, -14, 1), (-136, -70), (-114, -124), (-70, -164), (-24, -184)], hair,
                  [((-30, -196), (-140, -70))], [(-60, -192), (-130, -140)])
        lock(x, (128, -110), (144, 30), 12, 10, hair, hi=.3)
        lock(x, (-126, -110), (-140, 20), 12, -8, hair, hi=.3)
    elif Q.get('top') == 'sadie':       # dark, messy, side-parted; a heavy swoop across the forehead
        top = clump_arc(0, -100, 160, 170, 2.64, 6.78, 15, .07, 3, .05) + [
               (136, -80), (122, -130), (96, -150), (60, -150), (20, -162), (-30, -176), (-80, -170), (-114, -140), (-136, -90)]
        dk = L.base(mixc(hair, '#000000', .45))
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=5,
              inner=lambda cc, p: ([ink(x, [(-40 + k * 22, -262 + abs(k - 3) * 4), (-120 + k * 30, -150)], 2.2, c=dk, a=.5) for k in range(9)],
                                   tone(x, [(-170, -270), (-40, -270), (-60, -140), (-170, -20)], L.shade(hair), .35),
                                   ink(x, [(30, -256), (96, -236), (134, -190)], 7, c=L.lit(hair), a=.4, t0=.4, t1=.6)))
        # the swoop: from the part on her right, across the brow, ending past the left temple
        hair_mass(x, [(-60, -250), (10, -236), (80, -204), (124, -160), (148, -100), (142, -40, 1), (126, -96), (92, -140), (40, -168), (-20, -186), (-62, -196)],
                  hair, [((-30, -230), (110, -120)), ((0, -224), (130, -80))], [(10, -226), (90, -186)])
        lock(x, (-112, -170), (-132, -20), 18, -10, hair, hi=.35)
        lock(x, (-128, -150), (-150, -60), 14, -14, hair, hi=.3)
        lock(x, (130, -120), (140, 10), 14, 8, hair, hi=.3)
        for k in range(4):
            a0 = -2.6 + k * .5
            ink(x, [(170 * math.cos(a0), -110 + 168 * math.sin(a0)), (186 * math.cos(a0 + .12), -110 + 180 * math.sin(a0 + .12)), (184 * math.cos(a0 + .26), -110 + 174 * math.sin(a0 + .26))], 2, c=L.base(hair), a=.8)
    elif Q.get('top') == 'abigail':     # wavy, pinned back loosely, flyaways and soft waves at the temples
        top = clump_arc(0, -100, 168, 178, 2.62, 6.80, 17, .06, 5) + [
               (138, -70), (124, -120), (100, -158), (56, -178), (14, -186, 1), (-40, -178), (-96, -160), (-122, -124), (-138, -74)]
        dk = L.base(mixc(hair, '#000000', .45))
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=6,
              inner=lambda cc, p: ([ink(x, [(s * (14 + k * 22), -270 + k * 6), (s * (30 + k * 18), -220 + k * 6), (s * (40 + k * 22), -170 + k * 8)], 2.2, c=dk, a=.5)
                                    for s in (-1, 1) for k in range(6)],
                                   tone(x, [(-180, -280), (-40, -280), (-60, -140), (-180, -20)], L.shade(hair), .35),
                                   ink(x, [(50, -262), (112, -238), (150, -186)], 7, c=L.lit(hair), a=.4, t0=.4, t1=.6)))
        for s in (-1, 1):   # wavy pieces at the temples
            hair_mass(x, [(s * 100, -170), (s * 140, -150), (s * 156, -100), (s * 146, -60), (s * 158, -10), (s * 146, 20, 1), (s * 132, -30), (s * 140, -70), (s * 126, -110), (s * 108, -140)],
                      hair, [((s * 126, -160), (s * 144, -10))], [(s * 136, -140)])
            lock(x, (s * 96, -176), (s * 118, -60), 10, s * 14, hair, hi=.3)
        for k in range(6):   # flyaways lying along the outline
            a0 = -2.8 + k * .42
            ink(x, [(178 * math.cos(a0), -110 + 176 * math.sin(a0)), (196 * math.cos(a0 + .1), -110 + 190 * math.sin(a0 + .1)), (192 * math.cos(a0 + .24), -110 + 184 * math.sin(a0 + .24))], 2, c=L.base(hair), a=.8)
    elif Q.get('top') == 'edith':       # centre part, pulled back flat, a bun behind
        top = [(-140, -40, 1), (-150, -130), (-124, -204), (-60, -238), (0, -244), (60, -238), (124, -204), (150, -130), (140, -40, 1), (130, -100), (104, -156), (50, -186),
               (0, -192, 1), (-50, -186), (-104, -156), (-130, -100)]
        dk = L.base(mixc(hair, '#000000', .4))
        shape(x, top, hair, sh=12, rim=8, lw=5.2, n=5,
              inner=lambda cc, p: ([ink(x, [(s * 6, -240 + k * 2), (s * (40 + k * 16), -228 + k * 8), (s * (70 + k * 14), -150 + k * 10)], 2, c=dk, a=.5) for s in (-1, 1) for k in range(6)],
                                   tone(x, [(-160, -250), (-30, -250), (-40, -130), (-160, -40)], L.shade(hair), .3),
                                   ink(x, [(30, -232), (90, -212), (126, -160)], 6, c=L.lit(hair), a=.4, t0=.4, t1=.6)))

    elif Q.get('top') == 'jack':        # soft shaggy mop, fringe swept to one side, over the ears
        top = clump_arc(0, -100, 174, 186, 2.66, 6.76, 17, .09, 8, .06) + [
               (148, -60), (136, -100), (110, -112, 1), (100, -140), (60, -124, 1), (40, -150), (0, -130, 1), (-30, -156), (-70, -150, 1), (-100, -166), (-126, -140), (-142, -80)]
        dk = L.base(mixc(hair, '#000000', .45))
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=6,
              inner=lambda cc, p: ([ink(x, [(-130 + k * 30, -250 + abs(k - 4) * 4), (-60 + k * 26, -140)], 2.2, c=dk, a=.5) for k in range(9)],
                                   tone(x, [(-180, -290), (-50, -290), (-70, -120), (-180, -20)], L.shade(hair), .35),
                                   ink(x, [(0, -276), (80, -260), (140, -214)], 7, c=L.lit(hair), a=.45, t0=.4, t1=.6)))
        for s in (-1, 1):
            hair_mass(x, [(s * 140, -150), (s * 176, -110), (s * 180, -40), (s * 170, 10, 1), (s * 156, -30), (s * 150, 4, 1), (s * 140, -60)], hair, [((s * 158, -130), (s * 166, -10))])
        for rx, tx, ty, w_ in [(-130, -110, -96, 20), (-96, -52, -100, 28), (-50, 0, -92, 30), (-6, 54, -104, 28), (40, 102, -118, 24), (84, 138, -110, 18)]:
            lock(x, (rx, -210), (tx, ty), w_, 18, hair, hi=.35)
    elif Q.get('top') == 'updo':        # swept up and back with volume, side parting
        top = [(-148, -30, 1), (-160, -90), (-170, -150), (-156, -204), (-124, -246), (-70, -270), (-20, -284), (30, -280), (80, -272), (126, -248),
               (160, -204), (172, -146), (160, -90), (150, -30, 1), (138, -96), (126, -142), (90, -174), (30, -186), (-20, -178),
               (-60, -190, 1), (-100, -172), (-130, -132), (-142, -86)]
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=5,
              inner=lambda cc, p: ([ink(x, [(-130 + k * 26, -150 + abs(k - 5) * 6), (-100 + k * 20, -262 + abs(k - 5) * 4)], 2.2, c=L.base(mixc(hair, '#000000', .45)), a=.5) for k in range(11)],
                                   tone(x, [(-170, -270), (-40, -270), (-50, -150), (-170, -50)], L.shade(hair), .35),
                                   ink(x, [(20, -254), (90, -236), (132, -190)], 7, c=L.lit(hair), a=.4, t0=.4, t1=.6)))
        if Q.get('fringe'):          # a side-swept piece across the forehead
            hair_mass(x, [(-64, -192), (40, -190), (116, -150), (130, -96, 1), (96, -126), (40, -150), (-20, -164)], hair, [((-20, -186), (80, -140))], [(0, -186), (70, -160)])
        _hair_front(x, Q)
    elif Q.get('top') == 'kid':         # a mop with a ragged fringe
        top = [(-158, -30, 1), (-176, -90), (-190, -160, 1), (-160, -224), (-120, -276, 1), (-60, -284), (0, -306, 1), (50, -286), (110, -290, 1), (150, -240), (190, -170, 1),
               (176, -90), (164, -30, 1), (146, -70), (136, -112), (112, -90, 1), (98, -126), (70, -84, 1), (50, -124), (20, -80, 1), (-6, -122), (-34, -84, 1), (-56, -122),
               (-86, -88, 1), (-104, -126), (-128, -86, 1), (-144, -110)]
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=4,
              inner=lambda cc, p: ([ink(x, [(-130 + k * 26, -230 + abs(k - 5) * 3), (-140 + k * 28, -110)], 2.2, c=L.base(mixc(hair, '#000000', .45)), a=.5) for k in range(11)],
                                   tone(x, [(-170, -270), (-40, -270), (-50, -100), (-170, -40)], L.shade(hair), .35),
                                   ink(x, [(-10, -250), (70, -240), (126, -196)], 7, c=L.lit(hair), a=.45, t0=.4, t1=.6)))
        _hair_front(x, Q)
    elif Q.get('top') == 'curly':       # short tight curls, close to the head, a soft hairline
        dk = L.base(mixc(hair, '#000000', .4))
        top = clump_arc(0, -104, 150, 152, 2.96, 6.46, 26, .05, 5) + [(142, -96), (124, -138), (80, -166), (24, -174), (-24, -174), (-80, -166), (-124, -138), (-142, -96)]
        shape(x, top, hair, sh=10, rim=8, lw=5, n=6,
              inner=lambda cc, p: ([ink(x, [(cx_ - 7, cy_ + 3), (cx_, cy_ - 5), (cx_ + 7, cy_ + 3)], 2.4, c=dk, a=.55)
                                    for cx_, cy_ in [((k * 37) % 260 - 130, -246 + (k * 23) % 80) for k in range(26)]],
                                   tone(x, [(-160, -270), (-40, -270), (-60, -150), (-160, -90)], L.shade(hair), .35),
                                   ink(x, [(-60, -236), (10, -252), (70, -238)], 6, c=L.lit(hair), a=.3, t0=.4, t1=.6)))
    elif Q.get('slick'):
        # slicked-back hair with a side part (parted on the viewer's right)
        top = [(-138, -70), (-148, -150), (-112, -216), (-30, -244), (50, -242), (122, -212), (150, -150), (144, -70), (132, -112), (112, -152), (84, -170),
               (50, -178), (20, -170), (0, -158, 1), (-22, -170), (-62, -176), (-104, -162), (-126, -126)]
        shape(x, top, hair, sh=12, rim=8, lw=5.4, n=5,
              inner=lambda cc, p: ([ink(x, [(-110 + k * 22, -164 + abs(k - 5) * 2), (-96 + k * 21, -238 + abs(k - 5) * 5)], 2.4, c=L.base(mixc(hair, '#8a8aa0', .4)), a=.5) for k in range(11)],
                                   tone(x, [(-160, -250), (-30, -250), (-40, -130), (-160, -60)], L.shade(hair), .4),
                                   ink(x, [(-96, -196), (-40, -226), (24, -232)], 7, c=L.lit(hair), a=.45, t0=.4, t1=.6),
                                   ink(x, [(-118, -150), (-90, -186)], 5, c=L.lit(hair), a=.35),
                                   ink(x, [(64, -176), (56, -210), (40, -240)], 3, c=L.base('#2a2a34'), a=.7)))   # the parting
        _hair_front(x, Q)
    if Q.get('braid'):    # a plait from behind the ear over the shoulder: interlocking slanted lobes on a dark core, a ribbon, a loose tail
        hc = Q['hair']; dk = L.base(mixc(hc, '#000000', .45)); sx = -1 if Q['braid'] != 'r' else 1
        P0, P1, P2 = (sx * 150, -10), (sx * 222, 160), (sx * 206, 380)
        def bz(u): return ((1 - u) ** 2 * P0[0] + 2 * (1 - u) * u * P1[0] + u * u * P2[0], (1 - u) ** 2 * P0[1] + 2 * (1 - u) * u * P1[1] + u * u * P2[1])
        lock(x, P0, P2, 54, 30 * sx, mixc(hc, '#000000', .45), hi=0., f=br)        # dark core so no gaps show between lobes
        N = 10
        for k in range(N):
            u = (k + .5) / N; (cx_, cy_), (nx_, ny_) = bz(u), bz(min(1, u + .02))
            ang = math.atan2(ny_ - cy_, nx_ - cx_); side = 1 if k % 2 else -1
            a2 = ang + side * .62; ln, wd = 34 * (1 - .3 * u), 17 * (1 - .3 * u)
            ox, oy = cx_ - side * 9 * math.sin(ang), cy_ + side * 9 * math.cos(ang)
            pts = [(ox + ln * math.cos(t_) * math.cos(a2) - wd * math.sin(t_) * math.sin(a2), oy + ln * math.cos(t_) * math.sin(a2) + wd * math.sin(t_) * math.cos(a2))
                   for t_ in [q * math.pi / 8 for q in range(16)]]
            shape(x, pts, hc, f=br, sh=4, rim=3, lw=3, raw=True,
                  inner=lambda cc, p, ox=ox, oy=oy, a2=a2, ln=ln: ink(x, [(ox - ln * .6 * math.cos(a2), oy - ln * .6 * math.sin(a2) - 4), (ox + ln * .5 * math.cos(a2), oy + ln * .5 * math.sin(a2) - 4)], 3, c=L.lit(hc), f=br, a=.35))
        rx_, ry_ = bz(.97)
        shape(x, [(rx_ - 16, ry_ - 6), (rx_ + 16, ry_ - 6), (rx_ + 14, ry_ + 12), (rx_ - 14, ry_ + 12)], Q.get('ribbon', '#b8322a'), f=br, sh=3, rim=3, lw=3.2)
        lock(x, (rx_, ry_ + 10), (rx_ + sx * 8, ry_ + 64), 24, -6 * sx, hc, hi=.3, f=br)
    if Q.get('mole'):
        mx, my = Q['mole']; c.drawCircle(mx, my, 4.5, P(L.base('#3a2018'), .8))
    if Q.get('glasses'):  # small round wire spectacles
        gc = L.base(Q['glasses']); ex_, ey_ = Q.get('eye_x', 58) * Q.get('face_w', 1.), Q.get('eye_y', -28) + 2
        for sg in (-1, 1):
            c.drawCircle(sg * ex_, ey_, 48, P(L.lit('#e8f0f0'), .12))
            ink(x, ell_pts(sg * ex_, ey_, 48, 46, 24) + [(sg * ex_ + 48, ey_)], 4.2, c=gc, a=.95)
            ink(x, [(sg * (ex_ - 30), ey_ - 22), (sg * (ex_ - 18), ey_ - 30)], 3, c='#ffffff', a=.5)
            ink(x, [(sg * (ex_ + 48), ey_ - 4), (sg * 150, -40)], 3.4, c=gc, a=.9)
        ink(x, [(-ex_ + 48, ey_ - 4), (0, ey_ - 16), (ex_ - 48, ey_ - 4)], 3.6, c=gc, a=.95)


ARTHUR = dict(skin='#d09a70', hair='#4e321e', beardc='#3e2818', browc='#2e1e12', shirt='#6a7f9c', stripes=True, vest='#5e3e26', stitch=True,
              strap='#7a5230', bandana='#22283a', iris='#8eb0c8', beard=True, beard_messy=True, beard_s=.86, moustache='arthur', stubble=0., hat='#2e2420', band='#1a120c',
              locks='arthur', pencil=True, lid=.42, brow_ang=11, band_s=1.35, chin_cleft=True, lines=True, jaw=1.0, face_len=1.08, frown=.15,
              hollow=.5, socket=1.25, cheek=.2)
ARTHUR_BEARD = dict(ARTHUR, beard=True, moustache='arthur', stubble=0., skin='#dcaa84', hollow=0., socket=1., jaw=1.04, face_len=1.)   # old full-beard look

DUTCH = dict(skin='#c99470', hair='#16141c', beardc='#16141c', browc='#121016', shirt='#8a8c96', stripes=True, rolled=True, vest='#24222a', vest_diamonds=True,
             chain=True, buttons='#d0b060', bandana='#b8262a', iris='#6a5a38', moustache='dutch', soul_patch=True, slick=True, locks='dutch', band_s=1.1, tail_spread=1.6,
             lid=.62, brow_ang=-5, smirk=.6, cheek=.45, face_len=1.06, jaw=.94, lines=True, stubble=.18)

# ---- looks drawn from the user's game screenshots (projects/rdr2_arthur/reference/game/, reference only)
MILTON = dict(skin='#d89c84', hair='#c4c2ba', browc='#8a8478', iris='#7a8a92', hat='#2c2a2c', hat_kind='bowler', band='#b03a24', locks='short_sides',
              shirt='#e8ecee', collar='wing', collar_c='#f2f4f4', tie='#4a5c6e', vest='#8c3626', vest_stripes='#e8c0a8', buttons='#a0a0a0',
              coat='#5c5e62', coat_collar='#1a1a1c', coat_open=130, coat_buttons='#8a8a8a', badge=True,
              old=.9, pockmarks=True, lid=.6, brow_ang=6, frown=.6, face_len=1.06, jaw=.95, lines=True)
EDITH = dict(skin='#e8c0a8', hair='#6a5040', browc='#4a3426', iris='#6a5a48', top='edith', fem=True, shirt='#8c857c', dots='#eeeae2', stripes=False,
             collar='lace', collar_c='#e8e4dc', body_y=-22, neck_w=.64, body_w=.84,
             face_pts=[(0, -214), (72, -208), (118, -178), (134, -118), (138, -50), (132, 14), (120, 70), (102, 120), (76, 160), (44, 186), (14, 196), (0, 197)],
             nose='long', nose_s=.8,
             lips='#b87a6e', mouth_w=28, lip_full=.6, frown=.5, old=.3, lines=True, cheek=.9, lid=.6, brow_ang=-4, eye_w=60, eye_h=13)
THOMAS = dict(skin='#dcb49c', hair='#4a3424', beardc='#3e2c1e', browc='#3a2a1e', iris='#6a7a80', hat='#c8b078', hat_kind='straw', band='#5a4028', locks='short_sides',
              moustache='arthur', shirt='#dfe4e8', stripes=True, collar='band', collar_c='#dfe4e8', suspenders='#2a2420', overalls='#4c6c9c', old=.55, jaw=.96, face_len=1.02, lines=True, cheek=.5, lid=.62, brow_ang=-3)
RAINS = dict(skin='#9c6c4c', hair='#9c9c9a', browc='#6a625a', iris='#3a2a1a', hat='#2a2420', hat_kind='wide', band='#3c3632', locks='long',
             shirt='#3a3a40', collar='band', collar_c='#3a3a40', coat='#2a282c', coat_collar='#1e1c20', coat_open=120,
             old=1., frown=.3, face_len=1.1, jaw=.98, lines=True, nose_s=1.05, cheek=.5, nose='broad', mouth_w=40, face_pts=[(0, -214), (78, -208), (126, -176), (146, -118), (150, -50), (150, 10), (144, 66), (132, 116), (108, 160), (68, 190), (26, 202), (0, 204)], lid=.66, brow_ang=6)
CALDERON = dict(skin='#b48262', hair='#2a2a30', browc='#3a2a22', iris='#4a3020', habit='#2c2c32', shirt='#2c2c32', collar=None,
                old=.8, smile=1.1, fem=True, lips='#9a6050', mouth_w=38, face_w=.95, jaw=.9, face_len=.98, nose_s=.9, body_w=.92, nose='broad', face_pts=[(0, -214), (84, -208), (134, -178), (152, -118), (158, -50), (156, 14), (144, 72), (122, 122), (92, 160), (54, 182), (18, 192), (0, 193)], lid=.7, brow_ang=-6)
JACK = dict(skin='#efc6a6', hair='#6c4c32', browc='#5a3c26', iris='#6a4a2a', top='jack', kid=True, freckles=True,
            shirt='#e2e2da', collar=None, coat='#5a7092', coat_collar='#4c6282', coat_open=10, double=True, coat_buttons='#6a4a30', scarf='#7c3428',
            body_w=.7, body_h=1.25, body_y=-40, neck_w=.68,
            face_pts=[(0, -224), (94, -214), (144, -176), (162, -110), (166, -40), (160, 22), (144, 72), (118, 114), (84, 142), (44, 158), (0, 162)],
            nose='button',
            lips='#d0907e', mouth_w=24, lip_full=1., smile=.15, eye_w=74, eye_h=19, lid=.82, brow_ang=-3)
SADIE = dict(skin='#e2b690', hair='#94683e', browc='#6a4a2c', iris='#8a6a3a', fem=True, freckles=True,
             hat='#6e5436', hat_kind='wide', feather=False, band='#2a2018', locks='long',
             shirt='#e6e2d6', pintuck=True, collar='points', collar_c='#ece8dc', stripes=False, bandana='#2a8a7c', band_s=1.15, tail_spread=1.2,
             body_y=-30, neck_w=.66, body_w=.86,
             face_pts=[(0, -214), (78, -208), (126, -178), (144, -118), (148, -50), (146, 10), (136, 62), (120, 108), (94, 146), (58, 170), (20, 182), (0, 184)],
             nose='small', nose_s=1.05, lid=.6, brow_ang=-2, eye_w=60, eye_h=13,
             lips='#c07a68', mouth_w=32, lip_full=1.15, frown=.2, cheek=.8, wavy=True, hair_len=.9)
ABIGAIL = dict(skin='#e8bc9c', hair='#1e1618', browc='#1a1214', iris='#9cb2aa', top='abigail3', fem=True,
               shirt='#c49a80', collar=None, collar_c='#b88c72', stripes=False, undershirt='#ebe4d6', trim='#aaa476', belt='#5a3a24', buttons='#7a7a80',
               body_y=-30, neck_w=.64, body_w=.86,
               face_pts=[(0, -214), (78, -208), (126, -178), (144, -118), (148, -50), (146, 10), (136, 62), (120, 108), (94, 146), (58, 170), (20, 182), (0, 184)],
               nose='small', nose_s=1.05, brow_t=9, brow_arch=3, brow_ang=5, brow_y=6, lid=.44, eye_w=60, eye_h=13, eye_x=58,
               lips='#c47868', mouth_w=30, lip_full=1.15, smirk_s=.8, cheek=.35, socket=.75, bun=True)
# Abigail's second outfit (refs abigail_bun.jpg, abigail_fanart_style.jpg): same face and hair, brown plaid coat over a white ruffled blouse
ABIGAIL_COAT = {k: v for k, v in ABIGAIL.items() if k not in ('trim', 'belt', 'undershirt', 'buttons')}
ABIGAIL_COAT.update(shirt='#e8e4dc', collar='lace', collar_c='#e8e4dc', coat='#5a4a3c', plaid='#2a2018', coat_collar='#2a2420', coat_open=130)
# ---- second cast batch (14 Dec, user screenshots in reference/game/: john_and_jack_adult, hosea_*, micah_*, mary_*, eliza_braid, lenny_1, strauss_*, uncle_*)
# hand-tuned like the first batch: own face outline (face_pts), brows, eyes, nose, skin detail
JOHN = dict(skin='#c8977a', hair='#2e2219', beardc='#30241a', browc='#22180f', iris='#6a7a6a', hat='#24201e', hat_kind='wide', band='#141010', feather=False,
            locks='john', beard=True, beard_s=.92, moustache='arthur', stubble=.55, scars='john', scars_c='#e0a090',
            shirt='#5c6e94', collar='points', collar_c='#5c6e94', stripes=False, vest='#2a221e', stitch=True, strap='#5a3a24',
            bandana='#7e3a34', band_s=1.1, lid=.66, eye_h=12, eye_w=62, brow_ang=9, crease=.4, hollow=.6, lines=True, cheek=.8,
            face_pts=[(0, -214), (72, -208), (118, -178), (136, -120), (140, -52), (138, 6), (132, 60), (122, 110), (102, 156), (66, 192), (28, 206), (0, 209)])
HOSEA = dict(skin='#dcae90', hair='#bcb8ae', browc='#8a847a', iris='#6a7a86', slick=True, locks='tucked', shirt='#aebcd2', collar='points', collar_c='#c4cede',
             stripes=False, vest='#4a5e86', vest_stripes='#8a9cc0', buttons='#c0c0c8', chain=True, bandana='#8e3e1c', band_s=1.1, tail_spread=1.3,
             old=1., lines=True, hollow=.9, ruddy=.25, crease=.3, ear_s=1.08, nose='long', nose_s=1.1, smirk=.45, lid=.62,
             brow_t=8, brow_arch=4, brow_ang=-2, cheek=.6,
             face_pts=[(0, -216), (70, -210), (116, -180), (134, -124), (138, -56), (134, 0), (126, 50), (112, 100), (94, 146), (64, 182), (28, 198), (0, 201)])
MICAH = dict(skin='#e2ac8a', hair='#a88a5c', beardc='#a67e4c', browc='#8a6a42', iris='#8ab0b8', top='center', locks='long', hair_len=1.0,
             moustache='micah', stubble=.2, shirt='#9a2a24', collar='points', collar_c='#9a2a24', stripes=False, buttons='#e8e0d0',
             coat='#2a2624', coat_collar='#1c1a18', coat_open=120, lid=.74, eye_h=11, brow_ang=13, crease=.8, ruddy=.4, frown=.5,
             nose='broad', nose_s=1.05, lines=True, cheek=.8,
             face_pts=[(0, -208), (80, -204), (130, -172), (148, -114), (152, -46), (152, 14), (146, 70), (134, 118), (110, 158), (70, 186), (28, 196), (0, 198)])
MICAH_NOHAT = dict(MICAH)   # locked look before 16 Dec
MICAH = dict(MICAH, hat='#8a8070', hat_kind='wide', feather=False, band='#3e3228', band_s=1.1)   # user (16 Dec): a hat so the long strands blend in
MARY = dict(skin='#f0c8ae', hair='#2e221c', browc='#241812', iris='#6a4228', top='abigail2', locks='tucked', fem=True, mole=(-50, 44),
            shirt='#2e7a74', stripes=True, collar='band', collar_c='#2e7a74', brooch='#b02a3a', vest='#4a3426',
            body_y=-30, neck_w=.64, body_w=.86,
            face_pts=[(0, -214), (78, -208), (126, -178), (144, -118), (148, -50), (146, 10), (136, 62), (120, 108), (94, 146), (58, 170), (20, 182), (0, 184)],
            nose='small', nose_s=1.0, lips='#b8585a', mouth_w=29, lip_full=1.4, smirk_s=.3,
            eye_w=62, eye_h=13, eye_x=58, lid=.46, socket=.8, hollow=.35, blush=.3, cheek=.5,
            brow_t=7, brow_arch=8, brow_ang=-3, brow_y=-2)
ELIZA = dict(skin='#f0caae', hair='#5a4030', browc='#4a3424', iris='#6a90b0', top='abigail', fem=True, braid='l', ribbon='#c0302a', locket=True,
             shirt='#cfc4b4', dots='#8a7a6a', collar='points', collar_c='#cfc4b4', stripes=False, buttons='#6a5a4a',
             body_y=-30, neck_w=.66, body_w=.86,
             face_pts=[(0, -210), (80, -204), (126, -174), (144, -114), (148, -48), (144, 12), (134, 64), (116, 108), (92, 144), (60, 168), (24, 180), (0, 182)],
             nose='small', nose_s=.95, lips='#c8867a', mouth_w=27, lip_full=1.15, smile=.1, cheek=.7, blush=.3, socket=.6,
             eye_w=62, eye_h=13, eye_x=60, lid=.5, brow_t=6, brow_arch=6, brow_ang=-3)
LENNY = dict(skin='#7a4c34', hair='#16110e', browc='#120d0a', iris='#3a2416', top='curly', stubble=.4, beardc='#1a1310',
             shirt='#e6e2d8', rolled=True, collar='points', collar_c='#e6e2d8', stripes=False, vest='#5e6e88', vest_stripes='#8a98b0', buttons='#c8a060',
             bandana='#e07a26', band_s=1.15, tail_spread=1.4, lips='#5e3628', mouth_w=34, lip_full=1.05, nose='broad', nose_s=.95, lid=.56,
             brow_t=11, brow_arch=2, brow_ang=4, hollow=.4, cheek=.6, socket=.9, face_w=.94,
             face_pts=[(0, -216), (72, -210), (118, -182), (134, -124), (138, -56), (136, 4), (128, 58), (114, 106), (92, 148), (58, 180), (24, 194), (0, 197)])
STRAUSS = dict(skin='#e2b8a0', hair='#a8a49c', browc='#8a8478', iris='#5aa0a0', slick=True, locks='tucked', glasses='#8a7a5a', bowtie='#2a4e8e',
               shirt='#ecebe6', stripes=True, collar='points', collar_c='#ecebe6', vest='#6e5e3e', buttons='#4a3a2a',
               old=.9, lines=True, hollow=1., ear_s=1.3, crease=.6, nose='long', nose_s=1.15, frown=.6, lid=.45, brow_t=8, brow_arch=6, brow_ang=-8,
               lips='#b87a6e', mouth_w=30, lip_full=.7, cheek=.5,
               face_pts=[(0, -220), (70, -214), (114, -186), (132, -130), (136, -60), (132, -4), (122, 46), (108, 94), (88, 140), (60, 176), (26, 194), (0, 197)])
UNCLE = dict(skin='#dc967c', hair='#a8a49e', beardc='#a29e96', browc='#a09c94', iris='#8a7a5a', hat='#5a5240', hat_kind='wide', feather=False, band='#3e3628',
             locks='short_sides', beard=True, beard_s=1.1, beard_messy=True, moustache='micah', shirt='#a8563c', collar='band', collar_c='#a8563c', stripes=False,
             suspenders='#4a3626', old=1., lines=True, ruddy=1., brow_bushy=True, nose='broad', nose_s=1.22, cheek=.6, lid=.74, eye_h=11, brow_ang=-4, body_w=1.08,
             face_pts=[(0, -210), (84, -204), (136, -172), (154, -110), (160, -40), (160, 20), (154, 76), (140, 124), (112, 164), (70, 190), (28, 200), (0, 202)])

MOTHER = dict(skin='#e8c0a2', hair='#6a4a30', browc='#4a3220', iris='#5a7a8a', top='abigail2', locks='tucked', fem=True,
              shirt='#7a6c5e', stripes=False, collar='band', collar_c='#7a6c5e', vest='#4a3c34', body_y=-30, neck_w=.64, body_w=.86,
              face_pts=[(0, -214), (78, -208), (126, -178), (144, -118), (148, -50), (146, 10), (136, 62), (120, 108), (94, 146), (58, 170), (20, 182), (0, 184)],
              nose='small', nose_s=1.0, lips='#b07068', mouth_w=28, lip_full=1.2, smile=.25,
              eye_w=62, eye_h=13, eye_x=58, lid=.42, socket=1., hollow=.4, blush=.2, cheek=.5, brow_t=7, brow_arch=8, brow_ang=-5, brow_y=-2)
CHARLES = dict(skin='#7c5238', hair='#1c1816', beardc='#1c1816', browc='#141010', iris='#3a2416', top='center', locks='long', shirt='#6c809a', dots='#dde0e8',
               collar='band', collar_c='#6c809a', necklace=True, stubble=.28, jaw=1.04, face_len=1.04, lines=True, body_w=1.05, nose_s=1.08, nose='broad', lips='#6a4232', mouth_w=40, lip_full=1.3, face_pts=[(0, -214), (78, -208), (126, -176), (146, -118), (152, -50), (152, 10), (148, 64), (138, 112), (114, 156), (74, 186), (30, 198), (0, 200)], cheek=.6, hair_len=.62, lid=.58, brow_ang=6)
