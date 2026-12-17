"""Arthur v3 (16 Dec): Arthur in the cast's style (lore2.front), keeping the shapes the user liked from arthur2.

- face, eyes, brows, nose, mouth, ears, neck and clothes come from lore2.front (same line weights, soft face shading,
  scene lighting as every other character); the face outline is taken from arthur2's traced head (face_pts below);
- hair, full beard and hat are arthur2's traced shapes, redrawn in the cast's finish: colours through the scene light,
  the black traced ink turned into a dark tone, one cast-weight outline round each part, the cast's shadow and rim;
- the hat's missing piece (a white highlight the tracer dropped at the left brim tip) is patched;
- beard: 'none' (clean), 'stubble' (soft darker skin tone), 'short' (darker, fuller tone), 'full' (the traced beard).
  The short versions are tone only: no hair lines.

Use like lore2.front: draw(x, t, Q) inside person(...); Q = ARTHUR3 (or dict(ARTHUR3, beard_v='stubble', ...)).
lore2 units: eyes at x = +-58, y = -28 (arthur2 portrait: eyes 175 px apart, so K = 0.6617).
The approved presets in lore2.py are not touched (lore2 only gained the opt-in key hat_shadow).
"""
import os, skia
import traced, lore2
from ink2d import P, stroke, inv_fill, mixc, path, dev, tone

JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'projects', 'rdr2_arthur', 'arthur_parts.json')
EYE_C = (675.7, 443.7)
K = 116. / 175.3                      # portrait px -> lore2 units
FIT = {                               # from arthur2.FIT (sx, sy, sheet anchor, portrait anchor)
    'head': (1.479, 1.479, (183.8, 201.5), (675.7, 443.7)),
    'hair': (1.537, 1.537, (587.5, 420.), (673., 728.)),
    'beard': (1.68, 1.68, (912.5, 446.), (676., 858.)),
    'hat': (1.979, 1.32, (1272.5, 322.), (667., 318.)),
}


def _mat(name):
    sx, sy, (ax, ay), (bx, by) = FIT[name]
    m = skia.Matrix.Translate(0, -28)
    m.preScale(K, K); m.preTranslate(bx - EYE_C[0], by - EYE_C[1]); m.preScale(sx, sy); m.preTranslate(-ax, -ay)
    return m


def _pt(px, py):
    """portrait px -> lore2 units"""
    return ((px - EYE_C[0]) * K, (py - EYE_C[1]) * K - 28)


_parts = {}


def part(name):
    """traced part in lore2 units: list of (path, colour) lightest first, plus the silhouette (union of all layers)"""
    if name not in _parts:
        d = traced.load(JSON)[name]; m = _mat(name); layers = []; sil = None
        for L in d['layers']:
            p = skia.Path(L['path']); p.transform(m); layers.append((p, L['color']))
            sil = p if sil is None else skia.Op(sil, p, skia.PathOp.kUnion_PathOp)
        sil.setFillType(skia.PathFillType.kWinding)
        _parts[name] = (layers, sil)
    return _parts[name]


def _poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p


# hat: the brim's left tip lost a white highlight in tracing (a notch); fill it back in (portrait px)
HAT_PATCH = [_pt(*q) for q in ((150, 183), (205, 186), (262, 192), (262, 214), (200, 214), (160, 200))]


def traced_part(x, name, cols, lw=4.6, sh=9, rim=6, patch=None, ink_a=.55):
    """one traced part in the cast's finish. cols: {layer index: colour} replacing traced colours (skin, hair...);
    the last (darkest) layer is the traced ink: drawn as a dark tone of the part instead of black"""
    c, L = x.c, x.L
    layers, sil = part(name)
    if patch:
        sil = skia.Op(sil, _poly(patch), skia.PathOp.kUnion_PathOp)
    if x.mode == 'outer':
        c.drawPath(sil, stroke(L.ink, x.outer * 2)); return sil
    n = len(layers)
    base_dark = cols.get(n - 2, layers[n - 2][1])
    c.save(); c.clipPath(sil, skia.ClipOp.kIntersect, True)
    c.drawPath(sil, P(L.base(base_dark)))
    if patch:   # the patch takes the colour of the brim round it
        c.drawPath(_poly(patch), P(L.base(cols.get('patch', base_dark))))
    for i, (p, col) in enumerate(layers):
        if i == n - 1:   # traced ink -> dark tone of the part
            c.drawPath(p, P(L.base(mixc(base_dark, '#000000', .5)), ink_a))
        else:
            c.drawPath(p, P(L.base(cols.get(i, col))))
    if sh: inv_fill(c, sil, P(L.shadec, 1., BlendMode=skia.BlendMode.kMultiply), L.d[0] * sh, L.d[1] * sh)
    if rim: inv_fill(c, sil, P(L.rim, L.rim_a * L.flick, BlendMode=skia.BlendMode.kScreen), -L.d[0] * rim, -L.d[1] * rim)
    c.restore()
    c.drawPath(sil, stroke(L.ink, lw))
    s = skia.Path(sil); s.offset(-L.d[0] * lw * .34, -L.d[1] * lw * .34)
    c.drawPath(s, stroke(L.ink, lw * .8))
    return sil


# face outline (right half, top centre -> chin): width at brow and cheeks measured from arthur2's traced head (lore2 units);
# the traced head has no jaw (the beard hid it), so the strong square jaw and chin are drawn here
FACE_PTS = [(0, -214), (74, -206), (118, -176), (132, -118), (136, -50), (134, 8), (130, 60), (122, 110), (104, 154),
            (70, 188), (32, 204), (0, 207)]


def _beard_zone(Q, more=0.):
    """where the beard grows, in lore2 face units: sideburns, jaw, chin, the cheek below a line from the ear to the mouth
    corner, and the upper lip (the lips themselves are left out). more=1 grows it a little higher and lower."""
    R = [(150, -14), (150, 60), (138, 120), (110, 170), (66, 206 + 8 * more), (0, 222 + 12 * more)]
    I = [(0, 90), (22, 86), (44, 90), (56, 102), (74, 94 - 6 * more), (100, 64 - 8 * more), (120, 34 - 10 * more), (128, -14)]
    # right jaw down to the chin, up the left jaw, left inner edge to the lip, right inner edge back up
    return R + [(-a, b) for a, b in reversed(R[:-1])] + [(-a, b) for a, b in reversed(I)] + I[1:]


def _shade_beard(x, Q, a, more):
    """soft darker skin tone where the beard grows; no hair lines"""
    c, L = x.c, x.L
    if x.mode == 'outer' or a <= 0: return
    face = path(dev(lore2.sym(Q.get('face_pts', FACE_PTS)), None, True, 6))
    neck = _poly([(-70, 150), (70, 150), (74, 300), (-74, 300)])
    clip = skia.Op(face, neck, skia.PathOp.kUnion_PathOp)
    zone = _poly(_beard_zone(Q, more))
    lips = skia.Path(); lips.addOval(skia.Rect(-42, 106, 42, 138))
    zone = skia.Op(zone, lips, skia.PathOp.kDifference_PathOp)
    tint = mixc(Q['skin'], Q.get('beardc', Q['hair']), .55)
    c.save(); c.clipPath(clip, skia.ClipOp.kIntersect, True)
    pa = P(L.base(tint), a, BlendMode=skia.BlendMode.kMultiply)
    pa.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5 + 2 * more))
    c.drawPath(zone, pa)
    c.restore()


BEARD_V = {'none': (0., 0.), 'stubble': (.46, 0.), 'short': (.8, 1.)}


def _xf(c, Q, name):
    """per-look resize of a traced part: Q['xf'][name] = (sx, sy, ax, ay), scaled about (ax, ay) in lore2 units"""
    v = Q.get('xf', {}).get(name)
    if v:
        sx, sy, ax, ay = v
        c.translate(ax, ay); c.scale(sx, sy); c.translate(-ax, -ay)


SCARS = {'john': (((-112, -20), (-96, 16), (-76, 58)), ((-100, 0), (-84, 40), (-64, 84)), ((-86, 20), (-70, 56), (-52, 100)))}


def _scars(x, Q):
    """pale healed scars on the cheek, drawn under the hair and beard"""
    from ink2d import ink
    if x.mode == 'outer': return
    L = x.L; sc = Q.get('scars_c', '#e0a090')
    for a_, b_, d_ in SCARS[Q['scars_top']]:
        ink(x, [a_, b_, d_], 8, c=L.base(sc), a=.95, t0=.25, t1=.1)
        ink(x, [(a_[0] + 3, a_[1] + 3), (b_[0] + 3, b_[1] + 3)], 1.8, c=L.lit(sc), a=.5)
        ink(x, [(a_[0] - 4, a_[1] + 2), (b_[0] - 4, b_[1] + 2), (d_[0] - 4, d_[1] + 2)], 1.8, c=L.shade(sc), a=.45, t0=.3, t1=.2)


def draw(x, t, Q):
    """Arthur (or another look built the same way, e.g. cast4.JOHN2), chest up, lore2 units (head centre at 0,0)"""
    c = x.c
    skin = Q['skin']; hair = Q['hair']
    bv = Q.get('beard_v', 'full')
    lore2.front(x, t, Q)                               # face, eyes, ears, neck, clothes (no hair, hat or beard in Q)
    if bv in BEARD_V:
        _shade_beard(x, Q, *BEARD_V[bv])
    if Q.get('scars_top'): _scars(x, Q)               # on the skin, under the hair and beard (user, 16 Dec)
    c.save(); _xf(c, Q, 'hair')
    traced_part(x, 'hair', {0: skin, 1: mixc(hair, '#ffffff', Q.get('hair_hi', .18)), 2: hair, 3: mixc(hair, '#000000', .2)}, lw=4.2, sh=8, rim=6)
    c.restore()
    if bv == 'full':
        bc = Q.get('beardc', hair)
        c.save(); _xf(c, Q, 'beard')
        traced_part(x, 'beard', {0: skin, 1: bc, 2: mixc(bc, '#000000', .25)}, lw=4.2, sh=6, rim=4)
        c.restore()
    hc = Q['hat_c']
    c.save(); _xf(c, Q, 'hat')
    traced_part(x, 'hat', {0: Q['band'], 1: hc, 2: mixc(hc, '#000000', .3), 3: mixc(hc, '#000000', .45), 'patch': hc},
                lw=4.8, sh=10, rim=7, patch=HAT_PATCH)
    if x.mode != 'outer':
        L = x.L
        x0, y0 = _pt(436, 204); x1, y1 = _pt(510, 236)   # clean the traced concho off the band first
        c.drawRoundRect(skia.Rect(x0, y0, x1, y1), 4, 4, P(L.base(Q['band'])))
        if Q.get('concho', True):   # brass concho on the band
            cx, cy = _pt(527.5, 221)
            r = skia.Rect(cx - 17, cy - 12.5, cx + 17, cy + 12.5)
            c.drawOval(r, P(L.base('#d9a462'))); c.drawOval(r, stroke(L.ink, 3.)); c.drawCircle(cx - 5, cy - 4, 4, P(L.lit('#f4dca6')))
    c.restore()


ARTHUR3 = dict(lore2.ARTHUR, face_pts=FACE_PTS, beard=False, beard_messy=False, moustache=None, stubble=0., locks=None, top=None,
               hat=None, hat_shadow=True, chin_cleft=False,
               skin='#d8a074', hair='#5a3a22', beardc='#4a2e1a', shirt='#6d84b0', bandana='#1b1918',
               hat_c='#4a382e', band='#7e5133', beard_v='full',
               xf={'hat': (.8, .8, 0, -122)})   # user (16 Dec): hat was too big for his face
