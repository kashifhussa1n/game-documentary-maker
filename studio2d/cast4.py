"""New-style looks built like arthur3 (16 Dec, user: "make them like Arthur"): lore2 face and clothes + chunky layered hair
with one cast-weight outline, several tones, shadow and rim.

JOHN2: John's face (lore2.JOHN), Arthur's traced hair/beard/hat made darker and resized (longer hair, shorter beard, flatter hat),
       his three healed scars drawn on top of the beard.        draw: arthur3.draw(x, t, JOHN2)
MARY2: redrawn Mary Linton: slimmer oval face, almond eyes with lashes, fine arched brows, full rose lips, soft blush,
       side-parted dark hair with a fringe swept across the forehead and locks framing the face.   draw: cast4.mary(x, t, MARY2)
The locked lore2 presets are not changed (lore2.JOHN and lore2.MARY stay as they were).
"""
import skia
import lore2, arthur3
from ink2d import P, stroke, inv_fill, mixc, path, limb_pts, ink

JOHN2 = dict(lore2.JOHN, beard=False, beard_messy=False, moustache=None, stubble=0., locks=None, top=None, hat=None, hat_shadow=True,
             scars=None, scars_top='john', scars_c='#d89a84', hair='#231912', beardc='#1d140e', hair_hi=.14,
             hat_c='#2a2724', band='#171310', concho=False, beard_v='full',
             xf={'hair': (1.06, 1.25, 0, -150), 'beard': (1.0, .95, 0, 50), 'hat': (.9, .82, 0, -122)})


# ------------------------------------------------------------------ layered hair (Mary)
def hair_group(x, pieces, dark, lw=4.2, sh=8, rim=6):
    """pieces: [(outline pts, colour, strands)] drawn in order inside their union; one outline round the union"""
    c, L = x.c, x.L
    paths = [path(p) for p, _, _ in pieces]
    U = paths[0]
    for p in paths[1:]: U = skia.Op(U, p, skia.PathOp.kUnion_PathOp)
    if x.mode == 'outer':
        c.drawPath(U, stroke(L.ink, x.outer * 2)); return U
    c.save(); c.clipPath(U, skia.ClipOp.kIntersect, True)
    c.drawPath(U, P(L.base(dark)))
    for p, (pts, col, strands) in zip(paths, pieces):
        c.drawPath(p, P(L.base(col)))
        for s_, a_ in strands:     # strand lines along the lock (dark) and a sheen streak (light)
            ink(x, s_, 2.2 if a_ < 0 else 5, c=L.base(dark) if a_ < 0 else L.lit(col), a=abs(a_), t0=.3, t1=.4)
        c.drawPath(p, stroke(L.base(mixc(dark, '#000000', .3)), 1.8))   # thin dark gap between locks
    if sh: inv_fill(c, U, P(L.shadec, 1., BlendMode=skia.BlendMode.kMultiply), L.d[0] * sh, L.d[1] * sh)
    if rim: inv_fill(c, U, P(L.rim, L.rim_a * L.flick, BlendMode=skia.BlendMode.kScreen), -L.d[0] * rim, -L.d[1] * rim)
    c.restore()
    c.drawPath(U, stroke(L.ink, lw))
    s = skia.Path(U); s.offset(-L.d[0] * lw * .34, -L.d[1] * lw * .34); c.drawPath(s, stroke(L.ink, lw * .8))
    return U


def _lock(spine, widths, col, sheen=0., lines=2):
    pts = limb_pts(spine, widths)
    st = []
    for k in range(lines):   # strand lines offset across the lock
        o = (k - (lines - 1) / 2) * 9
        st.append(([(p[0] + o * .6, p[1] - o * .3) for p in spine[1:-1]] + [spine[-1]], -.4))
    if sheen: st.append(([spine[1], spine[2]], sheen))
    return (pts, col, st)


def mary_hair_back(x, Q):
    h = Q['hair']; dk = mixc(h, '#000000', .4)
    tips = []
    for i in range(9):   # ragged ends just above the shoulders
        xx = 160 - i * 40; tips.append((xx, 214 if i % 2 == 0 else 182, 1 if i % 2 == 0 else None))
    tips = [t_[:3] if t_[2] else t_[:2] for t_ in tips]
    back = [(0, -262), (96, -252), (150, -212), (172, -130), (178, -30), (174, 80), (164, 170)] + tips + \
           [(-164, 170), (-174, 80), (-178, -30), (-172, -130), (-150, -212), (-96, -252)]
    q = lore2.dev(back, None, True, 6) if hasattr(lore2, 'dev') else back
    hair_group(x, [(q, mixc(h, '#000000', .18), [([(s * 170, -40), (s * 178, 100), (s * 170, 220)], -.35) for s in (-1, 1)])], dk, sh=12, rim=5)


def mary_hair_front(x, Q):
    """fanned locks with pointed tips and strong light/dark between them (like Arthur's traced hair): a side part, a fringe swept
    across the forehead and down the right side, a shorter fall down the left; the innermost locks overlap the edges of the face"""
    h = Q['hair']; dk = mixc(h, '#000000', .45); hi = mixc(h, '#ffffff', .3); lt = mixc(h, '#ffffff', .12); md = mixc(h, '#000000', .18)
    pc = Q.get('part', -46)
    crown = [(-150, -140), (-144, -206), (-92, -250), (0, -262), (92, -250), (144, -206), (150, -100), (112, -140), (40, -178), (0, -188), (-60, -186), (-112, -172)]
    pieces = [(lore2.dev(crown, None, True, 6), md, [([(pc, -262), (pc - 40, -236), (pc - 90, -212)], -.4), ([(pc, -262), (pc + 60, -244), (pc + 130, -206)], -.4)])]
    cyc = (md, lt, h, hi, md, lt, h)
    # left fall: outer locks first, the innermost (over the cheek edge) last
    for j in range(6):
        k = 5 - j; ln = (0, 26, -12, 18, -4, 30)[k]
        sp = [(pc - 6 * k, -248 + 4 * k), (-92 - 10 * k, -212 + 8 * k), (-120 - 8 * k, -150 + 10 * k), (-128 - 8 * k, -40 + 10 * k), (-124 - 8 * k, 96 + 18 * k + ln)]
        pieces.append(_lock(sp, [24, 36, 40, 36, 3], cyc[k], .4 if k in (1, 4) else .15))
    # the swoop: top lock first (outermost at the side), lower locks lie closer to the face
    for k in range(7):
        ln = (0, -24, 14, -8, 22, 6, 34)[k]
        sp = [(pc + 6 * k, -248 + 6 * k), (pc + 36 + 10 * k, -192 + 12 * k), (54 + 10 * k, -148 + 14 * k), (138 - 4 * k, -112 + 18 * k),
              (158 - 6 * k, -10 + 22 * k), (152 - 4 * k, 110 + 24 * k + ln)]
        pieces.append(_lock(sp, [28, 42, 46, 42, 34, 3], cyc[k], .45 if k in (1, 3, 5) else .15))
    hair_group(x, pieces, dk)


def mary(x, t, Q):
    mary_hair_back(x, Q)
    lore2.front(x, t, Q)
    mary_hair_front(x, Q)


MARY2 = dict(lore2.MARY, top=None, locks=None, hair='#4a3426', browc='#2a1c14', iris='#5a3a22',
             face_pts=[(0, -216), (70, -210), (116, -180), (134, -124), (138, -56), (134, 0), (126, 50), (112, 100), (94, 146), (64, 182), (28, 198), (0, 201)],   # Hosea's face shape (user, 16 Dec)
             eye_w=62, eye_h=15, eye_x=56, eye_y=-26, lid=.5, socket=.3, hollow=.12, cheek=.25, blush=.26,
             brow_t=5, brow_arch=12, brow_ang=-6, brow_y=-8, brow_x=(20, 104),
             nose='small', nose_s=.9, lips='#b04c56', mouth_w=30, lip_full=1.25, smirk_s=.2, mole=(-52, 46), part=-46)
