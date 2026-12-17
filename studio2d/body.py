"""Full bodies for the lore2 cast (16 Dec 2026, user: "build me bodies").
The approved head and chest (lore2.front, arthur3.draw, cast4.mary) are unchanged; with Q['full'] = True lore2.front also draws
  - the shirt / vest / coat tapered down to the waist (BOT = 900) instead of the chest-high bust cut (640),
  - trousers and boots (or a long skirt: Q['skirt']), a trouser belt and a gun belt with holster and revolver (Q['gunbelt']),
  - real arms (upper arm, elbow, forearm, hand) posed per side with Q['arms'] = (viewer-left, viewer-right).
Units are lore2 units: head centre (0, 0), chin y 200, waist 900, knees ~1700, soles ~2440 (about 6.6 heads with the hat).
Arm pose = a name from POSES or (shoulder deg, elbow deg, grip 0..1): shoulder 0 = straight down, + = out from the body;
elbow + = forearm turns up/inward. Viewer-left (s = -1) is the character's right side, where the holster hangs.
"""
import math
from ink2d import *

BOT = 900            # bottom of the shirt/vest in full mode (tucked in at the belt)
HIP = 930            # top of the trousers
SOLE = 2380

POSES = {
    'hang':    (6, 8, .3),
    'relaxed': (10, 18, .35),
    'hip':     (30, 73, .9),       # fist on the hip, elbow out
    'holster': (14, 30, .3),        # hand over the gun grip
    'draw':    (24, 60, 1.),
    'raise':   (40, -130, 0.),        # forearm up, open hand (oath, "hold on")
    'point':   (58, -22, 2.),        # arm out and a little bent, index finger pointing (grip 2)
    'fist':    (12, 70, 1.),        # bent, fist at the belly
    'cross':   (8, 103, .8),       # forearm across the belly
    'wave':    (70, -110, 0.),       # hand up beside the head
}


def taper(br, k=.86):
    """narrow the torso from the chest (y 480) to the waist (y 900): a man's V instead of the bust's box"""
    def f(x, y):
        u = min(max((y - 480) / 420, 0.), 1.); u = u * u * (3 - 2 * u)
        return br(x * (1 + (k - 1) * u), y)
    return f


def _rot(p, o, a):
    ca, sa = math.cos(a), math.sin(a)
    return (o[0] + (p[0] - o[0]) * ca - (p[1] - o[1]) * sa, o[1] + (p[0] - o[0]) * sa + (p[1] - o[1]) * ca)


def _pose(p):
    return POSES[p] if isinstance(p, str) else p


# ------------------------------------------------------------------------------------------------ legs
def legs(x, t, Q):
    """legs scaled by Q['leg_s'] about the hip line (children: about .55)"""
    ls = Q.get('leg_s', 1.)
    if ls == 1.:
        return _legs(x, t, Q)
    c = x.c; c.save(); c.translate(0, HIP); c.scale(1, ls); c.translate(0, -HIP)
    _legs(x, t, Q); c.restore()


def sole_y(Q):
    """where the soles land in head units (head centre 0), after leg_s and lore2's body_y / body_h transform"""
    ls = Q.get('leg_s', 1.); bh = Q.get('body_h', 1.)
    y = HIP + ((KNEE_Y + 120 if Q.get('kneel') else SOLE) - HIP) * ls
    return 250 + Q.get('body_y', 0) + (y - 250) * bh


def _legs(x, t, Q):
    """trousers and boots (drawn behind the torso), or a long skirt"""
    L = x.L
    if Q.get('skirt'):
        return skirt(x, t, Q)
    pc = Q.get('pants', '#3c3834'); bc = Q.get('boots', '#3a2616')
    st = Q.get('stance', 1.)
    dk = L.shade(pc)
    if Q.get('kneel'):
        return kneel(x, t, Q, pc, bc, dk)
    shape(x, [(-236, HIP - 10), (236, HIP - 10), (226, 1150), (0, 1210), (-226, 1150)], pc, sh=12, rim=6, lw=5.2,      # seat, behind the legs
          inner=lambda cc, p: tone(x, [(-240, HIP), (-60, HIP), (-80, 1300), (-240, 1300)], dk, .35))
    ph = Q.get('step'); amp = Q.get('step_a', 1.)
    lifts = {s: (max(0., math.sin(ph + (0 if s < 0 else math.pi))) * 150 * amp if ph is not None else 0.) for s in (-1, 1)}
    for s in (-1, 1):
        hx = s * 118; kx = s * (138 + 30 * (st - 1)); ax = s * (148 + 70 * (st - 1)); lf = lifts[s]
        spine = [(hx, HIP + 20), (s * 128, 1260), (kx + s * lf * .25, 1660 - lf * .55), (s * 144, 1900 - lf), (ax, 2130 - lf)]
        pts = limb_pts(spine, [236, 210, 152, 150, 120])

        def pin(cc, p, s=s, kx=kx, ax=ax):
            tone(x, [(s * 10, HIP), (s * 80, HIP), (s * 90, 2300), (s * 10, 2300)], dk, .55 if s < 0 else .4)    # inner leg shade
            tone(x, [(s * 190, HIP + 40), (s * 250, HIP + 40), (s * 230, 2300), (s * 200, 2300)], L.lit(pc), .18)   # outer catch-light
            ink(x, [(s * 226, HIP + 40), (s * 226, 1260), (kx + s * 74, 1660), (ax + s * 58, 2130)], 2.4, a=.35)     # side seam
            for k, yy in enumerate((1610, 1648, 1690)):                                                            # knee creases
                ink(x, [(kx - s * 44, yy), (kx, yy + 12 + 4 * k), (kx + s * 40, yy + 2)], 2.4, a=.4)
            ink(x, [(s * 30, 1120), (s * 90, 1200), (s * 100, 1280)], 2.4, a=.3)                                   # crotch pull fold
            for k in range(3):                                                                                     # bunching over the boot
                ink(x, [(ax - s * 54, 2000 + k * 32), (ax, 2014 + k * 32), (ax + s * 50, 2002 + k * 32)], 2.2, a=.35)
        shape(x, pts, pc, raw=True, sh=16, rim=8, lw=5.2, inner=pin)
    ink(x, [(0, HIP + 30), (0, 1190)], 2.6, a=.45)                                                                 # fly seam
    for s in (-1, 1):
        x.c.save(); x.c.translate(0, -lifts[s]); boot(x, s, s * (148 + 70 * (st - 1)), bc); x.c.restore()


def kneel(x, t, Q, pc, bc, dk):
    """kneeling, sat back on the heels, seen from the front: short foreshortened thighs ending in round knees on the ground
    (KNEE_Y = 1340, ground about 1390 in lore2 units), boot soles showing behind the hips"""
    L = x.L
    for s in (-1, 1):   # boot heels and soles tucked under, peeking out beside the seat
        shape(x, [(s * 190, 1180), (s * 300, 1170), (s * 316, 1260), (s * 200, 1280)], bc, sh=6, rim=4, lw=4.6,
              inner=lambda cc, p, s=s: tone(x, [(s * 180, 1240), (s * 330, 1240), (s * 330, 1290), (s * 180, 1290)], mixc(bc, '#000000', .5), .8))
    shape(x, [(-236, HIP - 10), (236, HIP - 10), (246, 1200), (0, 1240), (-246, 1200)], pc, sh=12, rim=6, lw=5.2,
          inner=lambda cc, p: tone(x, [(-260, HIP), (-60, HIP), (-80, 1300), (-260, 1300)], dk, .35))
    for s in (-1, 1):
        pts = limb_pts([(s * 116, HIP + 40), (s * 136, 1180), (s * 150, KNEE_Y)], [236, 250, 236])

        def pin(cc, p, s=s):
            tone(x, [(s * 10, HIP), (s * 70, HIP), (s * 80, 1400), (s * 10, 1400)], dk, .55 if s < 0 else .4)
            tone(x, [(s * 70, KNEE_Y - 110), (s * 230, KNEE_Y - 110), (s * 230, KNEE_Y + 120), (s * 70, KNEE_Y + 120)], L.lit(pc), .16)   # knee cap catches light
            for k in range(3):                                                                        # pull folds toward the knee
                ink(x, [(s * (40 + k * 50), 1040 + k * 20), (s * (110 + k * 30), 1200), (s * (140 + k * 10), 1290)], 2.4, a=.35)
            ink(x, [(s * 80, KNEE_Y - 30), (s * 150, KNEE_Y - 50), (s * 220, KNEE_Y - 26)], 2.4, a=.4)
        shape(x, pts, pc, raw=True, sh=16, rim=8, lw=5.2, inner=pin)


KNEE_Y = 1340


def boot(x, s, ax, bc):
    """riding boot from the front: a shaft under the trouser hem, a slim foot turned a little outward, a heel and sole"""
    L = x.L; dk = L.shade(bc); lt = L.lit(bc)
    y0, y1 = 2110, 2290
    shape(x, [(ax - 74, y0), (ax + 74, y0), (ax + 78, y1), (ax - 78, y1)], bc, sh=10, rim=6, lw=5,
          inner=lambda cc, p: (tone(x, [(ax - s * 90, y0), (ax - s * 26, y0), (ax - s * 26, y1 + 10), (ax - s * 90, y1 + 10)], dk, .5),
                               ink(x, [(ax + s * 34, y0 + 30), (ax + s * 26, y1 - 10)], 2.2, c=lt, a=.35)))
    toe = ax + s * 30
    foot = [(ax - 80, y1 - 10), (ax + 80, y1 - 10), (toe + s * 70, y1 + 30), (toe + s * 74, SOLE - 20), (toe + s * 40, SOLE),
            (ax - s * 84, SOLE), (ax - s * 88, y1 + 30)]
    shape(x, foot, bc, sh=10, rim=6, lw=5,
          inner=lambda cc, p: (tone(x, [(ax - 200, SOLE - 30), (ax + 200, SOLE - 30), (ax + 200, SOLE + 20), (ax - 200, SOLE + 20)], dk, .6),
                               ink(x, [(ax - s * 30, y1 + 12), (toe, y1 + 8), (toe + s * 50, y1 + 34)], 2.4, c=lt, a=.45)))
    shape(x, [(ax - s * 84, SOLE - 10), (toe + s * 56, SOLE - 10), (toe + s * 46, SOLE + 8), (ax - s * 84, SOLE + 8)],
          mixc(bc, '#000000', .5), sh=0, rim=0, lw=4)                                                              # sole + heel


def skirt(x, t, Q):
    L = x.L; kc = Q['skirt']; dk = L.shade(kc); lt = L.lit(kc)
    sway = 10 * math.sin(t * 1.3)
    hem = SOLE - 70
    pts = [(-230, HIP - 30), (230, HIP - 30), (300, 1400), (380 + sway, 2000), (420 + sway, hem), (0, hem + 22), (-420 + sway, hem), (-380 + sway, 2000), (-300, 1400)]

    def kin(cc, p):
        tone(x, [(-440, HIP), (-120, HIP), (-160, hem + 40), (-440, hem + 40)], dk, .45)
        for k in range(-3, 4):                                                       # long folds from the waist
            x0 = k * 60; x1 = k * 120 + sway * .6
            ink(x, [(x0, HIP + 60), (k * 90, 1600), (x1, hem)], 2.6, a=.4)
            if k: tone(x, [(x1 - 12, 1700), (x1 + 12, 1700), (x1 + 6, hem), (x1 - 24, hem)], dk, .25)
        ink(x, [(-420 + sway, hem - 40), (420 + sway, hem - 40)], 2.4, c=lt, a=.4)
    shape(x, pts, kc, sh=16, rim=8, lw=5.2, inner=kin)
    for s in (-1, 1):   # boot toes under the hem
        bc = Q.get('boots', '#2a1c14')
        shape(x, [(s * 60, hem), (s * 200, hem), (s * 236, SOLE - 20), (s * 200, SOLE), (s * 50, SOLE)], bc, sh=6, rim=4, lw=4.6)


# ------------------------------------------------------------------------------------------------ belts
def belt(x, br, Q):
    """trouser belt at the waist, then the gun belt slung lower on the right hip with holster and revolver"""
    L = x.L; full = x.mode == 'full'
    if Q.get('skirt'):
        sc = Q.get('sash', mixc(Q['skirt'], '#000000', .3))
        shape(x, [(-230, BOT - 36), (230, BOT - 36), (234, BOT + 14), (-234, BOT + 14)], sc, sh=6, rim=4, lw=4.6)
        return
    bc = Q.get('belt_c', '#2e1e14')
    shape(x, [(-240, BOT - 30), (240, BOT - 30), (242, BOT + 20), (-242, BOT + 20)], bc, sh=6, rim=4, lw=4.6,
          inner=lambda cc, p: ink(x, [(-240, BOT - 22), (240, BOT - 22)], 1.8, c=L.lit(bc), a=.35))
    shape(x, [(-34, BOT - 38), (34, BOT - 38), (34, BOT + 28), (-34, BOT + 28)], '#b89a5a', sh=4, rim=3, lw=3.6,
          inner=lambda cc, p: tone(x, [(-20, BOT - 24), (20, BOT - 24), (20, BOT + 14), (-20, BOT + 14)], bc, 1.))
    g = Q.get('gunbelt')
    if not g:
        return
    gd = L.shade(g)
    band = [(-262, BOT + 10), (-120, BOT + 46), (0, BOT + 62), (130, BOT + 48), (262, BOT + 20), (262, BOT + 80), (130, BOT + 108),
            (0, BOT + 122), (-120, BOT + 106), (-262, BOT + 70)]

    def gin(cc, p):
        ink(x, [(-262, BOT + 18), (-120, BOT + 54), (0, BOT + 70), (130, BOT + 56), (262, BOT + 28)], 2, c=L.lit(g), a=.35)
        if full:
            for k in range(-9, 10):                                                     # cartridge loops with brass tips
                u = k / 10; xx = 240 * u; yy = BOT + 66 - 50 * u * u
                cc.drawRect(skia.Rect(xx - 7, yy - 4, xx + 7, yy + 32), P(L.base('#c8a050')))
                ink(x, [(xx - 9, yy + 8), (xx + 9, yy + 8)], 2.4, c=gd, a=.8)
    shape(x, band, g, sh=6, rim=4, lw=4.6, inner=gin)
    # holster on the character's right hip (viewer left) with the revolver grip out of the top
    hx = -250
    grip = [(hx - 26, BOT + 20), (hx + 8, BOT - 10), (hx + 40, BOT - 2), (hx + 34, BOT + 60), (hx - 18, BOT + 70)]
    shape(x, grip, Q.get('grip_c', '#d8ccb0'), sh=6, rim=4, lw=4.2,
          inner=lambda cc, p: (ink(x, [(hx - 6, BOT + 8), (hx + 20, BOT + 4)], 2, a=.4), ink(x, [(hx - 10, BOT + 30), (hx + 22, BOT + 26)], 2, a=.4)))
    shape(x, [(hx - 44, BOT + 50), (hx + 50, BOT + 50), (hx + 44, BOT + 300), (hx + 10, BOT + 330), (hx - 30, BOT + 300)], g, sh=10, rim=5, lw=4.8,
          inner=lambda cc, p: (tone(x, [(hx - 50, BOT + 50), (hx - 8, BOT + 50), (hx - 8, BOT + 340), (hx - 50, BOT + 340)], gd, .5),
                               ink(x, [(hx - 30, BOT + 70), (hx - 24, BOT + 290)], 2, c=L.lit(g), a=.4),
                               ink(x, [(hx + 34, BOT + 70), (hx + 30, BOT + 290)], 2, c=L.lit(g), a=.3)))
    shape(x, [(hx - 50, BOT + 40), (hx + 56, BOT + 40), (hx + 54, BOT + 76), (hx - 48, BOT + 76)], mixc(g, '#000000', .2), sh=4, rim=3, lw=4)   # strap
    ink(x, [(hx + 4, BOT + 330), (hx + 8, BOT + 420)], 4, c=L.base(gd), a=.9)                                                   # tie-down thong


# ------------------------------------------------------------------------------------------------ arms and hands
def reach(s, X, Y, grip=.5, out=1., k=1.):
    """two-bone IK: shoulder/elbow angles that put the wrist at (X, Y) (lore2 units), elbow bent outward"""
    Sx, Sy = s * 262, 330; l1, l2 = 400. * k, 370. * k
    dx, dy = X - Sx, Y - Sy; d = min(max(math.hypot(dx, dy), abs(l1 - l2) + 1), .9 * (l1 + l2))   # 17 Dec: never a dead-straight arm (review: 'robot arms'); keeps ~50 deg elbow bend
    th = math.atan2(dx, dy)
    al = math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)) * min(out, 1.)
    # 17 Dec (user: "arm joints are insane"): of the two IK solutions take the one a real arm uses: elbow DOWN and OUT
    # (never the chicken-wing elbow above the hand, never an elbow folded inward across the chest)
    best = None
    for sg in (1, -1):
        a1_ = th + sg * al
        Ex_, Ey_ = Sx + math.sin(a1_) * l1, Sy + math.cos(a1_) * l1
        sc = Ey_ + .3 * s * Ex_
        if best is None or sc > best[0]: best = (sc, a1_, Ex_, Ey_)
    _, a1, Ex, Ey = best
    a2 = math.atan2(X - Ex, Y - Ey)
    return (math.degrees(a1) * s, math.degrees(a1 - a2) * s, grip)


def arm_joints(s, pose, k=1.):
    if not isinstance(pose, str) and pose[0] == 'at':      # ('at', X, Y[, grip[, out]]): put the wrist there
        pose = reach(s, *pose[1:], k=k)
    a_sh, a_el, grip = _pose(pose)
    S = (s * 262, 330)
    a1 = math.radians(a_sh) * s
    E = (S[0] + math.sin(a1) * 400 * k, S[1] + math.cos(a1) * 400 * k)
    a2 = a1 - math.radians(a_el) * s
    Wr = (E[0] + math.sin(a2) * 370 * k, E[1] + math.cos(a2) * 370 * k)
    return S, E, Wr, a2, grip


def arms(x, br, Q, t=0.):
    poses = Q.get('arms', ('hang', 'hang'))
    for s, pose in ((-1, poses[0]), (1, poses[1])):
        arm(x, br, Q, s, pose)


def arm(x, br, Q, s, pose):
    L = x.L
    sl = Q.get('coat', Q['shirt']); skin = Q.get('glove', Q['skin']); rolled = Q.get('rolled')
    S, E, Wr, a2, grip = arm_joints(s, pose, Q.get('arm_s', 1.))
    # sleeve spine: shoulder cap a little inside the shoulder, then elbow, then wrist (or the rolled cuff below the elbow)
    cuff = _g(E, Wr, .28) if rolled else _g(E, Wr, .9)
    if rolled:
        fa = limb_pts([cuff, _g(cuff, Wr, .5), Wr], [88, 82, 70])
        shape(x, fa, skin, raw=True, sh=8, rim=5, lw=4.8,
              inner=lambda cc, p: (ink(x, [_g(cuff, Wr, .2), _g(cuff, Wr, .7)], 2.2, a=.3),
                                   [ink(x, [_g(cuff, Wr, .3 + .12 * k), (_g(cuff, Wr, .3 + .12 * k)[0] + 10, _g(cuff, Wr, .3 + .12 * k)[1] + 6)], 1.8, a=.3) for k in range(4)]))
    hand(x, Wr, a2, s, skin, grip, Q, Q.get('blood', (0, 0))[0 if s < 0 else 1])
    top = (s * 232, 340)                                    # deltoid starts under the shoulder line of the shirt
    ua = (E[0] - S[0], E[1] - S[1]); ul = math.hypot(*ua) or 1
    up_ = max(0., -ua[1] / ul)                                 # 0 hanging .. 1 straight up
    top = (s * lerp(232, 250, up_), 340 - 40 * up_)
    pts = limb_pts([top, (S[0] + ua[0] / ul * 90, S[1] + ua[1] / ul * 90), E, cuff], [116, 120, 102, 96 if rolled else 90])

    def sin(cc, p):
        tone(x, [(E[0] - s * 200, S[1]), (E[0] - s * 30, S[1]), (cuff[0] - s * 20, cuff[1] + 40), (cuff[0] - s * 200, cuff[1] + 40)], L.shade(sl), .45)
        ink(x, [(S[0] + s * 50, S[1] + 40), _g(E, S, .3), E], 2.2, a=.3)
        for k in range(3):                                                    # elbow creases
            e0 = _g(S, E, .86 + .06 * k)
            ink(x, [(e0[0] - 40, e0[1] - 4), (e0[0], e0[1] + 10), (e0[0] + 40, e0[1])], 2.4, a=.4)
        if Q.get('stripes') and not Q.get('coat'):
            for k in range(-4, 5):
                ink(x, [(S[0] + k * 22, S[1]), (cuff[0] + k * 18, cuff[1])], 2, c=L.base(mixc(sl, '#1a1a2a', .35)), a=.4)
    shape(x, pts, sl, raw=True, sh=14, rim=8, lw=5.2, inner=sin)
    # cuff band
    d = (Wr[0] - E[0], Wr[1] - E[1]); l = math.hypot(*d) or 1; nx, ny = -d[1] / l, d[0] / l
    w = 52 if rolled else 47
    cb = [(cuff[0] + nx * w - d[0] / l * 26, cuff[1] + ny * w - d[1] / l * 26), (cuff[0] - nx * w - d[0] / l * 26, cuff[1] - ny * w - d[1] / l * 26),
          (cuff[0] - nx * w + d[0] / l * 16, cuff[1] - ny * w + d[1] / l * 16), (cuff[0] + nx * w + d[0] / l * 16, cuff[1] + ny * w + d[1] / l * 16)]
    shape(x, cb, mixc(sl, '#ffffff', .1) if rolled else sl, raw=True, sh=5, rim=4, lw=4.4)


def _g(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def hand(x, Wr, a2, s, skin, grip, Q, blood=0.):
    """a cartoon hand seen from the front along the forearm: grip 0 = open mitten with finger lines, 1 = fist with knuckles,
    2 = fist with the index finger pointing along the forearm"""
    L = x.L; dk = L.shade(skin)
    pointing = grip > 1.5; grip = min(grip, 1.)
    ang = -a2            # rotate 'down' onto the forearm direction

    def R(p): return _rot((Wr[0] + p[0], Wr[1] + p[1]), Wr, ang) + tuple(p[2:])
    hs = Q.get('hand_s', 1.15)       # 17 Dec: hands a little bigger, they read small in medium shots
    ln = lerp(176, 118, grip) * hs; w = 50 * hs
    if grip < .5:
        tips = []
        for k in range(4):   # four finger tips, the middle two longest
            fx = w - 12 - k * 25.3; fl = ln - (14 if k in (0, 3) else 0)
            tips += [(fx, fl + 4)] + ([(fx - 12.6, fl - 20, 1)] if k < 3 else [])
        m = [(-w, -6), (w, -6), (w + 6, 60), (w + 2, ln - 50)] + tips + [(-w - 2, ln - 50), (-w - 4, 60)]
    else:
        m = [(-w, -6), (w, -6), (w + 10, 50), (w + 10, ln - 26), (w - 6, ln), (-w + 6, ln), (-w - 10, ln - 26), (-w - 10, 50)]

    def hin(cc, p):
        tone(x, [R((-s * 70, -10)), R((-s * 16, -10)), R((-s * 16, ln + 10)), R((-s * 70, ln + 10))], dk, .45)
        if grip < .5:
            for k in (-1, 0, 1):
                ink(x, [R((k * 26, ln * .52)), R((k * 27, ln - 6))], 2.2, a=.45)
        else:
            for k in range(4):
                ink(x, [R((-w + 6 + k * 25, ln - 40)), R((-w + 18 + k * 25, ln - 32))], 2.2, a=.45)
            ink(x, [R((-w + 2, ln - 50)), R((w - 2, ln - 50))], 2.2, a=.35)
            if blood:   # split, bloody knuckles
                tone(x, [R((-w - 12, ln - 34)), R((w + 12, ln - 34)), R((w + 12, ln + 12)), R((-w - 12, ln + 12))], '#8a1810', .75 * blood)
                for k in range(4):
                    ink(x, [R((-w + 10 + k * 25, ln - 18)), R((-w + 16 + k * 25, ln - 4))], 2.4, c='#5a0a08', a=.8 * blood)
    if pointing:   # index finger straight out past the knuckles
        fx = -s * (w - 18)
        shape(x, [R(p) for p in limb_pts([(fx, ln - 40), (fx - s * 2, ln + 40), (fx - s * 4, ln + 104)], [34, 31, 28])], skin, raw=True, sh=4, rim=3, lw=3.8,
              inner=lambda cc, p: ink(x, [R((fx - 12, ln + 40)), R((fx + 12, ln + 42))], 2, a=.4))
    shape(x, [R(p) for p in m], skin, sh=8, rim=4, lw=4.4, inner=hin, n=4)
    if grip < .5:   # open hand: thumb along the inner side, a little apart
        th = [(-s * (w - 4), 22), (-s * (w + 24), 60), (-s * (w + 20), 118)]
        shape(x, [R(p) for p in limb_pts(th, [40, 34, 28])], skin, raw=True, sh=4, rim=3, lw=3.8)
    else:           # fist: thumb folded across the front of the fingers
        th = [(-s * (w + 2), 30), (-s * 20, ln - 56), (s * 18, ln - 60)]
        shape(x, [R(p) for p in limb_pts(th, [44, 38, 32])], skin, raw=True, sh=4, rim=3, lw=3.8,
              inner=lambda cc, p: ink(x, [R((s * 6, ln - 70)), R((s * 16, ln - 52))], 2, a=.4))
