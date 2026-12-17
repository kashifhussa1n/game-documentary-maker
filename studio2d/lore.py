"""Close-up character kit in a graphic-novel style (real proportions, 3/4 view, angular shaded faces, detailed costume).
Original drawings, no game assets. Draw into a Ctx x (both(): 'outer' silhouette pass, then 'full').
bust(x, P) draws a chest-up figure turned 3/4 toward the viewer's right, head frame: crown ~-205, chin ~170.
P is a dict of looks; ARTHUR is the first one."""
import math
from ink2d import *

def _g(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def ell(cx, cy, rx, ry, a0, a1, n=24, rot=0.):
    cr, sr = math.cos(rot), math.sin(rot)
    out = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        px, py = math.cos(a) * rx, math.sin(a) * ry
        out.append((cx + px * cr - py * sr, cy + px * sr + py * cr))
    return out


def eye(x, cx, cy, w, h, iris='#6f8aa0', look=0., lid=1., far=False, squint=0.):
    """almond eye with a heavy upper lid. w = width, h = open height"""
    L = x.L
    h = h * lid * (1 - .35 * squint)
    sx = -1 if far else 1          # inner corner toward the nose (nose is at +x)
    ic, oc = (cx + w / 2, cy + 2), (cx - w / 2, cy - 1)       # inner (nose side) / outer corners
    pts = [(oc[0], oc[1], 1), (cx - w * .22, cy - h), (cx + w * .18, cy - h * 1.05), (ic[0], ic[1], 1), (cx + w * .1, cy + h * .45), (cx - w * .22, cy + h * .4)]
    ir = w * .27
    ix, iy = cx + look * w * .18 + w * .04, cy - h * .12

    def inside(cc, p):
        cc.drawCircle(ix, iy, ir, P(L.base(iris)))
        cc.drawCircle(ix, iy, ir, stroke(L.ink, 2.4))
        cc.drawCircle(ix, iy, ir * .45, P('#0c0608'))
        cc.drawCircle(ix - ir * .35, iy - ir * .35, ir * .22, P('#ffffff', .9))
        tone(x, [(cx - w, cy - h * 1.3), (cx + w, cy - h * 1.3), (cx + w, cy - h * .2), (cx - w, cy - h * .35)], L.shade('#e8ddd0'), .55)   # lid shadow
    shape(x, pts, '#ece4d6', sh=0, rim=0, lw=2.4, inner=inside, n=5)
    ink(x, [(oc[0] - 3, oc[1] + 2), (cx - w * .25, cy - h * 1.05), (cx + w * .2, cy - h * 1.1), (ic[0] + 2, ic[1])], 6.5, t0=.6, t1=.2)   # upper lid
    ink(x, [(cx - w * .3, cy - h - 13), (cx + w * .15, cy - h - 15), (ic[0] + 4, cy - h * .6 - 8)], 3, a=.55)            # crease
    ink(x, [(cx - w * .3, cy + h * .55 + 2), (cx + w * .25, cy + h * .55 + 3)], 2.6, a=.5)                                   # lower lid
    ink(x, [(cx - w * .25, cy + h * .55 + 14), (cx + w * .2, cy + h * .55 + 16)], 2.4, a=.3)                                 # tired bag


def bust(x, t, Q):
    c, L = x.c, x.L
    full = x.mode == 'full'
    br = breathe(260, t, .01, .3)
    skin, hair, beard = Q['skin'], Q['hair'], Q.get('beardc', Q['hair'])
    D = L.shade(skin)
    # ------------------------------------------------ body
    sh_l, sh_r = (-330, 270), (250, 262)
    shape(x, [(-62, 200), (-150, 236), sh_l, (-390, 360), (-410, 640), (330, 640), (318, 360), sh_r, (170, 232), (90, 206)], Q['shirt'], f=br, sh=18, rim=8, lw=5,
          inner=lambda cc, p: (tone(x, [(-410, 300), (-200, 280), (-160, 640), (-420, 640)], L.shade(Q['shirt']), .45, f=br),
                               [ink(x, q, 3.2, f=br, a=.45) for q in ([(-300, 330), (-280, 420), (-300, 520)], [(-360, 420), (-340, 500)], [(250, 330), (270, 430)])]))
    if Q.get('vest'):
        v = Q['vest']
        shape(x, [(-110, 246), (-230, 276), (-262, 380), (-280, 640), (-60, 640), (-50, 420), (-20, 330)], v, f=br, sh=16, rim=7, lw=5,
              inner=lambda cc, p: (ink(x, [(-250, 300), (-120, 380), (-80, 520)], 3, f=br, a=.4), ink(x, [(-200, 600), (-90, 600)], 3, f=br, a=.4),
                                   tone(x, [(-280, 330), (-200, 300), (-180, 640), (-280, 640)], L.shade(v), .4, f=br)))
        shape(x, [(150, 240), (200, 262), (226, 370), (236, 640), (70, 640), (66, 420), (60, 330)], v, f=br, sh=12, rim=8, lw=5,
              inner=lambda cc, p: ink(x, [(240, 330), (110, 420), (100, 560)], 3, f=br, a=.4))
        for k in range(4):
            if full: c.drawCircle(*br(46, 400 + k * 58), 7, P(L.base('#c8a860')))
    # collar + neck
    shape(x, [(-84, 110), (-92, 246), (70, 262), (110, 236), (100, 120)], skin, f=br, sh=10, rim=4, lw=5,
          inner=lambda cc, p: tone(x, [(-64, 120), (90, 130), (80, 196), (0, 210), (-64, 196)], D, .55, f=br))   # jaw shadow on the neck
    if Q.get('bandana'):
        b = Q['bandana']
        shape(x, [(-80, 222), (20, 246), (110, 226), (104, 262), (60, 300), (30, 352, 1), (-10, 298), (-84, 262)], b, f=br, sh=8, rim=5, lw=4.6,
              inner=lambda cc, p: (ink(x, [(-60, 250), (10, 280), (30, 340)], 2.6, f=br, a=.4), ink(x, [(80, 250), (40, 290)], 2.6, f=br, a=.4)))
    for s, pts in ((-1, [(-80, 222), (-170, 240, 1), (-110, 300, 1), (-30, 262)]), (1, [(104, 216), (180, 236, 1), (130, 286, 1), (64, 258)])):
        shape(x, pts, mixc(Q['shirt'], '#ffffff', .12), f=br, sh=6, rim=4, lw=4.4)
    if Q.get('strap'):   # satchel strap across the chest, near shoulder to far hip
        s0, s1 = (-250, 266), (290, 640)
        shape(x, limb_pts([s0, _g(s0, s1, .5), s1], [52, 52, 52]), Q['strap'], raw=True, f=br, sh=6, rim=5, lw=4.6,
              inner=lambda cc, p: [ink(x, [_g(s0, s1, .02 + k * .08), _g(s0, s1, .06 + k * .08)], 2, f=br, a=.45) for k in range(12)])
        bx, by = br(*_g(s0, s1, .62))
        shape(x, [(bx - 26, by - 30), (bx + 30, by - 26), (bx + 26, by + 32), (bx - 30, by + 28)], '#b8964e', sh=4, rim=4, lw=4,
              inner=lambda cc, p: tone(x, [(bx - 12, by - 14), (bx + 14, by - 12), (bx + 12, by + 16), (bx - 14, by + 14)], L.shade(Q['strap']), .9))
    # ------------------------------------------------ head (3/4, nose toward +x)
    hb = [(-40, -206), (-122, -176), (-160, -110), (-170, -30), (-162, 50), (-140, 108, 1), (-80, 152), (0, 178), (50, 176, 1), (92, 150),
          (114, 104), (124, 50), (130, 6), (120, -36), (126, -84), (110, -150), (60, -196)]
    if Q.get('back_hair'):
        shape(x, [(-110, -150), (-176, -110), (-196, -20), (-184, 70), (-150, 112), (-120, 70), (-128, -40)], hair, sh=10, rim=6, lw=5)
    # ear (near side)
    shape(x, [(-126, -16), (-150, -40), (-172, -20), (-170, 30), (-150, 66), (-120, 70)], skin, sh=6, rim=4, lw=4.6,
          inner=lambda cc, p: (ink(x, [(-140, -20), (-158, 0), (-152, 40), (-134, 52)], 3, a=.6), tone(x, [(-150, -10), (-140, 40), (-130, 30), (-136, -4)], D, .6)))

    def face_in(cc, p):
        tone(x, [(-170, -120), (-40, -130), (-30, -60), (-80, 10), (-60, 100), (-20, 170), (-140, 120), (-175, 20)], D, .42)   # shadow side
        tone(x, [(-40, -40), (30, -60), (40, -20), (10, 0), (-30, -4)], D, .35)                                              # eye socket near
        tone(x, [(70, -50), (120, -50), (116, -10), (80, -6)], D, .3)                                                         # eye socket far
        tone(x, [(30, 10), (60, 60), (40, 80), (10, 40)], D, .3)                                                              # under cheekbone
        tone(x, [(-160, -210), (140, -210), (140, -98), (60, -86), (-40, -92), (-160, -100)], L.shade(skin), .55)            # hat shadow
        tone(x, [(-40, 150), (70, 140), (60, 180), (-40, 180)], D, .35)
        if Q.get('stubble'):
            tone(x, [(-128, 60), (-100, 130), (-40, 166), (20, 180), (70, 168), (104, 132), (118, 88), (96, 90), (60, 120), (10, 126), (-40, 100), (-90, 50)],
                 L.base(mixc(beard, skin, .35)), .55)
    shape(x, hb, skin, sh=16, rim=9, lw=5.4, inner=face_in, n=6)
    if full:
        # cheekbone / jaw planes
        ink(x, [(118, -30), (104, 0), (110, 30)], 3, a=.35)
        ink(x, [(-60, 40), (-40, 70)], 3, a=.3)
        # brows: heavy and low
        bc = mixc(hair, '#000000', .25)
        shape(x, [(-66, -64), (-30, -74), (14, -70), (40, -56), (32, -48), (-10, -58), (-60, -52)], bc, sh=0, rim=0, lw=3.4)
        shape(x, [(68, -66), (96, -70), (122, -60), (118, -52), (96, -58), (72, -54)], bc, sh=0, rim=0, lw=3.4)
        eye(x, -12, -26, 58, 12, Q['iris'], look=.35, squint=Q.get('squint', .3))
        eye(x, 96, -27, 36, 11, Q['iris'], look=.35, far=True, squint=Q.get('squint', .3))
        # nose: long bridge, a bump, the tip sticking out past the far cheek
        tone(x, [(50, -40), (62, 10), (66, 50), (50, 66), (34, 40)], D, .45)                 # shadow side of the nose
        ink(x, [(66, -36), (78, 6), (96, 40), (108, 58), (100, 70), (86, 72)], 4.4, t0=.1, t1=.5)   # bridge and tip
        ink(x, [(56, 60), (64, 70), (80, 72)], 4, t0=.4, t1=.3)                                  # nostril wing
        tone(x, [(58, 74), (100, 72), (96, 84), (60, 86)], D, .4)                                # shadow under the nose
        ink(x, [(30, 70), (50, 76), (60, 70)], 3.4, a=.5)          # nasolabial shadow edge
        # mouth
        if not Q.get('beard'):
            ink(x, [(6, 112), (40, 114), (70, 110), (92, 106)], 5, t0=.3, t1=.2)
            tone(x, [(20, 124), (80, 120), (70, 136), (30, 138)], D, .4)
        if Q.get('beard'):
            bpts = [(-150, 20), (-156, 70), (-138, 118, 1), (-84, 162), (-30, 184), (8, 198, 1), (50, 186), (92, 158), (116, 110), (128, 60), (118, 70), (104, 96),
                    (96, 90), (60, 96), (20, 100), (-10, 96), (-50, 76), (-100, 40), (-130, 10)]
            shape(x, bpts, beard, sh=8, rim=5, lw=3.6, n=5,
                  inner=lambda cc, p: ([ink(x, [(-130 + k * 22, 60 + k * 4), (-124 + k * 24, 110 + k * 4), (-110 + k * 26, 150 + k * 4)], 2.4, a=.35) for k in range(11)],
                                       tone(x, [(-156, 30), (-60, 90), (-50, 190), (-150, 120)], L.shade(beard), .45),
                                       tone(x, [(-10, 120), (90, 116), (80, 150), (0, 150)], L.lit(beard), .25)))
            ink(x, [(6, 112), (40, 116), (70, 112), (92, 106)], 5, t0=.3, t1=.2)                  # mouth over the beard
            tone(x, [(24, 120), (78, 118), (70, 130), (32, 132)], L.base('#a0604a'), .7)           # lower lip
        if Q.get('moustache'):
            shape(x, [(-4, 100), (10, 86), (40, 84), (66, 82), (92, 92), (104, 110, 1), (86, 104), (60, 100), (36, 104), (10, 108)], beard, sh=4, rim=4, lw=4, n=5,
                  inner=lambda cc, p: [ink(x, [(10 + k * 14, 88), (6 + k * 14, 104)], 2.4, a=.4) for k in range(6)])
        if Q.get('scars'):
            for (a_, b_, d_) in (((84, -10), (96, 40), (100, 90)), ((60, 10), (70, 60), (74, 110))):
                ink(x, [a_, b_, d_], 6, c=L.base('#a04a3a'), a=.9, t0=.25, t1=.1)
    # sideburn + hair under the hat
    shape(x, [(-120, -130), (-166, -96), (-176, -40), (-150, -36), (-134, 10), (-118, 20), (-112, -40), (-96, -100)], hair, sh=8, rim=5, lw=4.4,
          inner=lambda cc, p: [ink(x, [(-150 + k * 10, -100), (-140 + k * 10, -40)], 2.4, a=.45) for k in range(4)])
    if Q.get('hat'):
        hat34(x, Q['hat'], Q.get('band', '#2a1a10'))
    else:
        shape(x, [(-170, -60), (-176, -150), (-110, -214), (0, -232), (90, -214), (130, -160), (128, -96), (90, -130), (20, -150), (-60, -140), (-130, -100)], hair, sh=10, rim=7, lw=5)


def hat34(x, colr, band):
    """flat-brimmed hat seen from slightly above, turned 3/4"""
    L = x.L
    rot = -.07
    brim = ell(-6, -140, 290, 66, 0, 2 * math.pi, 40, rot)
    shape(x, brim, colr, sh=10, rim=7, lw=5, raw=True, inner=lambda cc, p: tone(x, ell(-6, -136, 270, 54, .2, math.pi - .2, 20, rot), L.shade(colr), .35, raw=True))
    crown = [(-140, -150), (-140, -206), (-122, -250, 1), (-60, -262), (0, -250), (66, -264), (118, -250, 1), (134, -206), (132, -154)]
    shape(x, crown, colr, sh=14, rim=8, lw=5, n=5,
          inner=lambda cc, p: (tone(x, [(-160, -200), (150, -206), (150, -154), (-160, -150)], L.base(band), .95),
                               tone(x, [(-160, -270), (-60, -270), (-80, -150), (-160, -150)], L.shade(colr), .35),
                               ink(x, [(0, -250), (6, -226), (2, -206)], 3, a=.5)))
    front = ell(-6, -140, 290, 66, .02, math.pi - .02, 24, rot)
    shape(x, front + [(-150, -150), (140, -158)], colr, sh=6, rim=7, lw=5, raw=True)


ARTHUR = dict(skin='#dba882', hair='#6a4a2e', beardc='#7a5838', shirt='#5a6c82', vest='#5c3c26', strap='#7a5232', bandana='#2a3448',
              iris='#7a98b0', beard=True, moustache=True, stubble=False, back_hair=False, hat='#4e3626', band='#24160e', squint=.35)
