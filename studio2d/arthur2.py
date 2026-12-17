"""Arthur Morgan built from the user's own reference parts (ChatGPT sheet, projects/rdr2_arthur/reference/user_inspo/), traced into
smooth vector layers by trace.py (projects/rdr2_arthur/trace_parts.py -> arthur_parts.json) and assembled to match the user's
portrait reference. Eyes are drawn in code on top so he can blink and look.

Units: portrait-reference pixels, origin = the point between the eyes. draw(c, X, Y, s): s=1 is the reference portrait size
(eyes 175 px apart).
"""
import os, skia
import traced
from ink2d import P, stroke

JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'projects', 'rdr2_arthur', 'arthur_parts.json')
EYE_C = (675.7, 443.7)          # between the eyes in the portrait reference

# part -> (sx, sy, sheet anchor (x, y), portrait anchor (x, y)); fitted against the portrait reference
FIT = {
    'head': (1.479, 1.479, (183.8, 201.5), (675.7, 443.7)),       # eye centres
    'body': (1.70, 1.70, (492., 509.), (672., 806.)),               # collar top centre
    'hair': (1.537, 1.537, (587.5, 420.), (673., 728.)),            # bottom centre of the hair
    'beard': (1.68, 1.68, (912.5, 446.), (676., 858.)),             # chin point
    'hat': (1.979, 1.32, (1272.5, 322.), (667., 318.)),             # brim bottom centre
}
ORDER = ('head', 'body', 'hair', 'beard', 'hat')
RECOLOR = {'body': {6: '#1b1918'},             # the neckerchief traced as dark brown -> near black
           'hair': {2: '#5a3a22', 3: '#4a2e1a'}}   # warmer, lighter hair like the portrait reference


def place(c, name):
    sx, sy, (ax, ay), (bx, by) = FIT[name]
    c.translate(bx - EYE_C[0], by - EYE_C[1]); c.scale(sx, sy); c.translate(-ax, -ay)


def eyes(c, lid=1., look=(0., 0.)):
    """code-drawn eyes over the traced ones (portrait coords about the eye centre): open lid=1, closed lid=0"""
    for ex in (588.1 - EYE_C[0], 763.4 - EYE_C[0]):
        ey = 0.
        if lid < .98:   # a skin lid coming down over the eye, with the lash line
            h = 24 * (1 - lid)
            lidp = skia.Path(); lidp.addRoundRect(skia.Rect(ex - 42, ey - 20, ex + 42, ey - 20 + h + 2), 8, 8)
            c.drawPath(lidp, P('#e19f71'))
            c.drawPath(skia.Path().moveTo(ex - 40, ey - 18 + h).quadTo(ex, ey - 22 + h, ex + 40, ey - 18 + h), stroke('#1b120d', 5))


def draw(c, X, Y, s=1., lid=1., look=(0., 0.), parts=ORDER, **_):
    d = traced.load(JSON)
    c.save(); c.translate(X, Y); c.scale(s, s)
    for name in parts:
        c.save(); place(c, name); traced.draw_part(c, d[name], RECOLOR.get(name)); c.restore()
        if name == 'head': eyes(c, lid, look)
        if name == 'hat':   # the brass concho on the band (too small to trace cleanly)
            cx, cy = 527.5 - EYE_C[0], 221 - EYE_C[1]
            c.drawRoundRect(skia.Rect(440 - EYE_C[0], 206 - EYE_C[1], 506 - EYE_C[0], 234 - EYE_C[1]), 6, 6, P('#7e5133'))   # clean the band under it
            r = skia.Rect(cx - 26, cy - 19, cx + 26, cy + 19)
            c.drawOval(r, P('#d9a462')); c.drawOval(r, stroke('#1b120d', 4.5)); c.drawCircle(cx - 8, cy - 6, 6, P('#f4dca6'))
    c.restore()
