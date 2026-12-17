import re
s = open('cast.py', encoding='utf8').read()
if 'class SKN' not in s:
    head, body = s.split("HAIR, HAIR_L", 1)
    body = "HAIR, HAIR_L" + body
    body = body.replace("ASH_D", "SKN.d")
    body = re.sub(r"\bASH\b", "SKN.c", body)
    body = body.replace("skin=SKN.c, f=None):\n    c = x.c", "skin=None, f=None):\n    c = x.c; skin = skin or SKN.c")
    s = head + "\n\nclass SKN:\n    c, d = ASH, ASH_D\n\n\nTAN, TAN_D = '#d79a70', '#a96c4c'\n" + body
    s = s.replace("            ink(x, fp([(ex - s * 30, -54 - 12 * fear), (ex, -58 - 2 * fear), (ex + s * 34, -44 + 4 * fear)], 46), 11, t0=.4)\n", "")
    k = "    shape(x, hm, '#c48a3e', f=hmf, sh=14, rim=8, lw=5, inner=hin)\n"
    assert k in s
    s = s.replace(k, k + "    for s in (-1, 1):\n        ink(x, fp([(s * 14, -50 - 14 * fear), (s * 44, -58 - 3 * fear), (s * 78, -44 + 6 * fear)], 46), 13, t0=.4, c=L.base(hair))\n")
    a = s.index("    if point:\n        c.save(); c.translate(*hand)"); b = s.index("    shape(x, [(s0[0] - 60, s0[1] + 34)")
    s = s[:a] + "    from cast2 import hand_\n    if point: hand_(x, hand[0], hand[1], a, .62, (.0, 1., 1., 1.), 1., skin, flip=-1)\n    else: fist(x, hand[0], hand[1], a, .86, skin)\n" + s[b:]
    open('cast.py', 'w', encoding='utf8').write(s)
f = open('film.py', encoding='utf8').read()
f = f.replace("def hand(t, a=1., s=0):", "def drift(t, a=1., s=0):").replace("= hand(t", "= drift(t")
open('film.py', 'w', encoding='utf8').write(f)
