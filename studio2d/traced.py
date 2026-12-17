"""draw vector layers made by trace.py (even-odd fills, lightest first)"""
import json, os, skia
_cache = {}


def load(path):
    if path not in _cache:
        d = json.load(open(path))
        for part in d.values():
            for L in part['layers']:
                p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
                for lp in L['loops']:
                    p.moveTo(*lp[0])
                    for q in lp[1:]: p.lineTo(*q)
                    p.close()
                L['path'] = p
                h = L['color'].lstrip('#'); L['c4'] = skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
        _cache[path] = d
    return _cache[path]


def draw_part(c, part, recolor=None, skip=()):
    """draw one traced part in its sheet coordinates. recolor: {index: '#hex'} to change a layer's colour; skip: layer indexes"""
    for i, L in enumerate(part['layers']):
        if i in skip: continue
        col = L['c4']
        if recolor and i in recolor:
            h = recolor[i].lstrip('#'); col = skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
        c.drawPath(L['path'], skia.Paint(AntiAlias=True, Color=col))
