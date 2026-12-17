"""v2 mortal cast of GoW Part 1 + Cronos carrying the mountain-temple, in the same toon bodies as gods.py.
Feet at (0,0). Everything is drawn in code."""
from gods import *
from gods import _beard, _g
import cast3


def _fire_crown(x, t, r=170, y0=-40, n=15, top=1.):
    """flames rising off a head (Ares's hair), in head coordinates"""
    if not FULL(x): return
    for i in range(n):
        a = math.pi + math.pi * i / (n - 1); bx, by = math.cos(a) * r, y0 + math.sin(a) * r * .9
        for cc_, sw, sl in (('#c9341a', 1., 1.), ('#ff6a1f', .74, .82), ('#ffb02e', .48, .6), ('#fff0a6', .25, .38)):
            x.c.save(); x.c.translate(bx, by); x.c.rotate(math.degrees(a) + 90)
            x.c.drawPath(path(spl(tongue(0, 20, 100 * sw, (190 + 60 * noise(t * 2 + i, i)) * sl * top, t * .9, i * 1.7), True, 4)), P(cc_)); x.c.restore()


# ------------------------------------------------------------------------------ Kratos and Deimos
def kratos_head(x, t, **k):
    h = dict(turn=0., angry=.6, lid=.9); h.update(k); cast.warrior_head(x, t, **h)


def kratos(x, t, hl=(-200, -470), hr=(200, -470), blades=True, hot=.25, head=dict()):
    """Greek-era Kratos (ash skin, red stripe, goatee via cast.BEARD), toon full body to stand with the gods"""
    SK = cast.SKN.c
    def stripe(x, where):
        if where != 'torso' or not FULL(x): return
        j = lambda k: 6 * math.sin(k * 2.3) + 3 * math.sin(k * 4.7)
        a = [(46 + j(i), -846 + i * 34) for i in range(12)]; b = [(92 + j(i + 3) + (12 if 1 < i < 4 else 0), -846 + i * 34) for i in range(12)]
        tone(x, a + b[::-1], x.L.base(cast.PAINT)); tone(x, [(p_[0] + 30, p_[1]) for p_ in a] + b[::-1], x.L.shade(cast.PAINT), .6)
    def skirt(x):
        sf = sway(0, -400, 10, t, 1.3, .01, 1.3, 120, seed=4, wind=.3)
        for a, cc_ in ((-124, cast.LEATHER), (-74, '#7d2418'), (-24, cast.LEATHER_D), (26, '#7d2418'), (76, cast.LEATHER)):
            shape(x, [(a, -540), (a + 56, -540), (a + 60, -330), (a + 28, -296, 1), (a - 4, -330)], cc_, f=sf, sh=12, rim=5, lw=4.6,
                  inner=lambda cc, p, a=a: ink(x, [(a + 28, -500), (a + 29, -420), (a + 28, -340)], 4, f=sf, a=.7))
    def drape(x):
        shape(x, [(-150, -820), (-104, -840), (40, -640), (130, -520), (110, -500), (16, -620)], cast.LEATHER, sh=9, rim=5, lw=4.6)
        shape(x, [(-130, -560, 1), (130, -560, 1), (134, -514, 1), (-134, -514, 1)], cast.GOLD_D, sh=6, rim=4, lw=4.4, n=2)
        bx, by = 0, -540
        shape(x, [(bx - 36, by - 26), (bx, by - 36), (bx + 36, by - 26), (bx + 30, by + 16), (bx, by + 38), (bx - 30, by + 16)], cast.GOLD, sh=8, rim=5, lw=4.4,
              inner=lambda cc, p: (ink(x, [(bx - 22, by - 14), (bx - 3, by - 3)], 7), ink(x, [(bx + 22, by - 14), (bx + 3, by - 3)], 7), ink(x, [(bx, by - 30), (bx, by + 4)], 5)))
        x.c.save(); x.c.translate(-40, -700); x.c.rotate(52)
        shape(x, [(30 * math.cos(a), 30 * math.sin(a)) for a in [math.tau * k / 10 for k in range(10)]], cast.GOLD, sh=8, rim=4, lw=4.4); x.c.restore()
    def pauldron(x):
        sx, sy = -150, -770
        for w, yy in ((64, 56), (76, 26), (86, -4)):
            x.c.save(); x.c.translate(sx - 6, sy + yy); x.c.rotate(-8)
            shape(x, [(-w, 16), (-w * .92, -30), (-w * .4, -54), (w * .3, -54), (w * .86, -32), (w * .9, 8), (w * .4, 22), (-w * .4, 26)], cast.GOLD, sh=12, rim=7, lw=4.8,
                  inner=lambda cc, p, w=w: ink(x, [(-w * .9, 6), (-w * .3, 14), (w * .4, 10), (w * .85, -4)], 4.4)); x.c.restore()
    def blade_(side):
        def h(x, Hd, ang):
            if blades: cast.blade(x, Hd[0], Hd[1], ang + side * .5, .62, hot)
        return h
    male(x, t, SK, hl, hr, hold_l=blade_(1), hold_r=blade_(-1), skirt=skirt, drape=drape, extra=stripe, bracer=cast.LEATHER, armlet=None, strap=cast.LEATHER,
         head=lambda x: kratos_head(x, t, **head), top=pauldron, shins=3)


def deimos(x, t, hl=(-210, -480), hr=(210, -480), look=(0., 0.), angry=.5, sad=.3, chained=True):
    """Kratos's brother grown up, a prisoner: tan skin, red birthmark, short beard, chains"""
    SK = '#c8946a'
    def head(x):
        simple_head(x, t, skin=SK, hair='#1e1612', style='bald', fem=False, eye='#5a4030', look=look, angry=angry, sad=sad, mark=1.)
        _beard(x, t, '#2a1c16', 141, .5)
    def marks(x, where):
        if where != 'torso' or not FULL(x): return
        tone(x, [(60, -830), (130, -810), (150, -740), (110, -700), (70, -720), (50, -780)], x.L.base('#b8241c'), .8)
        for a_, b_, r_ in ((150, -690, 10), (124, -672, 7), (40, -760, 8)): x.c.drawCircle(a_, b_, r_, P(x.L.base('#b8241c'), .8))
    def skirt(x):
        rf = sway(0, -300, 10, t, 1.1, .008, 1.25, 260, seed=142, wind=.5)
        q = [(-120, -540), (120, -540), (134, -420), (120, -330, 1), (70, -360), (30, -310, 1), (-20, -360), (-80, -320, 1), (-134, -370)]
        shape(x, q, '#6a5a4a', f=rf, sh=16, rim=7, lw=5, inner=lambda cc, p: [ink(x, [(-90 + k * 44, -520), (-96 + k * 46, -350)], 4, f=rf, a=.5) for k in range(5)])
        shape(x, [(-124, -556, 1), (124, -556, 1), (128, -516, 1), (-128, -516, 1)], '#3a2a22', sh=5, rim=3, lw=4.2, n=2)
    def ch(x, Hd, ang):
        if chained: chain_links(x, [(Hd[0], Hd[1] + 10), (Hd[0] * 1.2, Hd[1] + 200), (Hd[0] * 1.5, Hd[1] + 420)], 13)
    male(x, t, SK, hl, hr, hold_l=ch, hold_r=ch, skirt=skirt, extra=marks, bracer=IRON, armlet=None, strap='#4a3020', head=head, shins=2)


def kid2(x, t, who='kratos', hl=(-120, -240), hr=(120, -240), look=(0., 0.), angry=None, sad=None, smile=0., sword=False, dress=None, wind=.4):
    """big-headed toon child with clear arms and hands. who: kratos | deimos | calliope | boy"""
    c, L = x.c, x.L
    SK = '#e3ad84' if who == 'calliope' else '#d9a27a'   # no ash yet as children
    tun = dress or {'kratos': '#a82a22', 'deimos': '#7a3a24', 'calliope': '#e0a040'}.get(who, '#8a6a4a')
    br = breathe(-300, t, .012, .45); rf = chain(sway(0, -250, 6, t, 1.1, .006, 1.2, 200, seed=150, wind=wind), br)
    girl = who == 'calliope'
    for s in (-1, 1):
        shape(x, limb_pts([(s * 30, -200), (s * 32, -110), (s * 34, -30)], [48, 42, 38]), SK, raw=True, sh=8, rim=5, lw=4.4)
        sandal_foot(x, s, SK, '#5a3a24', .62)
    hem = -60 if girl else -150
    q = [(-74, -380), (74, -380), (96, -280), (112 if girl else 104, hem, 1), (0, hem + 10), (-112 if girl else -104, hem, 1), (-96, -280)]
    shape(x, q, tun, f=rf, sh=14, rim=7, lw=4.6, inner=lambda cc, p: (tone(x, [(-74, -380), (-24, -370), (-50, hem), (-104, hem)], L.shade(tun), .5, f=rf),
                                                                     [ink(x, [(-40 + k * 26, -260), (-48 + k * 32, hem + 6)], 4, f=rf, a=.5) for k in range(4)]))
    key_band(x, -100, 100, hem - 26, 22, '#e8c070' if girl else '#c8a060', f=rf)
    shape(x, [(-80, -290, 1), (80, -290, 1), (80, -266, 1), (-80, -266, 1)], '#5a3a24', f=rf, sh=4, lw=4, n=2)
    shape(x, [(-26, -372), (-22, -420), (22, -420), (26, -372)], SK, f=rf, sh=6, lw=4.2)
    hs = 1.0; hp = rf(0, -410 - 150 * hs)
    c.save(); c.translate(*hp); c.scale(hs, hs)
    if who == 'kratos': simple_head(x, t, skin=SK, hair='#2a1a12', style='bald', kid=True, fem=False, eye='#c87a2a', look=look, angry=1.0 if angry is None else angry, smile=smile)
    elif who == 'deimos': simple_head(x, t, skin=SK, hair='#1e1612', style='kid_m', kid=True, fem=False, eye='#5a4030', look=look, sad=.25 if sad is None else sad, mark=1., smile=smile)
    elif girl: simple_head(x, t, skin=SK, hair='#4a2a18', style='braids', kid=True, eye='#6a4a2a', look=look, smile=smile or .6)
    else: simple_head(x, t, skin=SK, hair='#5a3a20', style='kid_m', kid=True, fem=False, eye='#5a4a3a', look=look, sad=.4 if sad is None else sad)
    c.restore()
    def arm(s, Hd):
        S = rf(s * 72, -366)
        e = max((ik(S, Hd, 92, 86, 1), ik(S, Hd, 92, 86, -1)), key=lambda q: s * q[0] + .3 * q[1])
        shape(x, limb_pts([S, _g(S, e, .5), e], [42, 40, 36]), SK, raw=True, sh=8, rim=5, lw=4.4)
        shape(x, limb_pts([S, _g(S, e, .25), _g(S, e, .45)], [56, 52, 46]), tun, raw=True, sh=6, rim=4, lw=4.2)
        shape(x, limb_pts([e, _g(e, Hd, .5), Hd], [36, 34, 30]), SK, raw=True, sh=8, rim=5, lw=4.4)
        ang = math.atan2(Hd[1] - e[1], Hd[0] - e[0]); fist(x, Hd[0], Hd[1], ang, .5, SK)
        return ang
    arm(-1, hl); ang = arm(1, hr)
    if sword:
        c.save(); c.translate(*hr); c.rotate(math.degrees(ang - 1.3))
        shape(x, [(10, -12), (190, -14), (210, 0, 1), (190, 14), (10, 12)], '#a8784a', sh=6, rim=4, lw=4, inner=lambda cc, p: ink(x, [(20, 0), (180, 0)], 3, a=.5))
        shape(x, [(0, -28), (14, -28), (14, 28), (0, 28)], '#6a4a2e', sh=4, lw=4); c.restore()


# ------------------------------------------------------------------------------ gods and spirits of Part 1
def ares_v2(x, t, hl=(-210, -470), hr=(210, -480), eyes=1., angry=.9):
    SK = '#8e4a34'
    def head(x):
        _fire_crown(x, t, 180, -30, 15)
        simple_head(x, t, skin=SK, hair='#3a1a14', style='bald', fem=False, eye='#ffd070', angry=angry, eyes_glow=.8 * eyes, glow_c='#ff9a2a')
        if FULL(x):   # burning beard
            for i in range(9):
                bx = -110 + i * 27.5; by = 90 + 40 * math.sin(math.pi * i / 8)
                for cc_, sw, sl in (('#c9341a', 1., 1.), ('#ff6a1f', .72, .8), ('#ffb02e', .45, .55)):
                    x.c.save(); x.c.translate(bx, by); x.c.rotate(180 - (i - 4) * 5)
                    x.c.drawPath(path(spl(tongue(0, 14, 58 * sw, (170 + 40 * noise(t * 2.4 + i * 3, i + 40)) * sl, t, i * 2.1), True, 4)), P(cc_)); x.c.restore()
    def skirt(x):
        sf = sway(0, -400, 10, t, 1.3, .01, 1.3, 120, seed=161, wind=.3)
        for a in (-130, -80, -30, 20, 70):
            shape(x, [(a, -540), (a + 60, -540), (a + 62, -320), (a + 30, -290, 1), (a - 2, -320)], '#2a1a1a', f=sf, sh=12, rim=5, lw=4.6)
        shape(x, [(-134, -560, 1), (134, -560, 1), (138, -514, 1), (-138, -514, 1)], '#5a1a14', sh=6, rim=4, lw=4.4, n=2)
    def drape(x):
        for s in (-1, 1): shape(x, [(s * -150, -820), (s * -110, -836), (s * 60, -600), (s * 120, -540), (s * 90, -530), (s * 20, -600)], '#2a1a1a', sh=8, rim=4, lw=4.4)
        gem(x, 0, -660, 16, '#ff7a1a')
    def spikes(x):
        for s in (-1, 1):
            shape(x, [(s * 90, -790), (s * 150, -830), (s * 220, -800), (s * 236, -740), (s * 170, -720), (s * 110, -740)], '#3a2a2a', sh=10, rim=6, lw=4.6)
            for k in range(3):
                bx, by = s * (120 + k * 42), -810 + k * 10
                shape(x, [(bx - 16, by + 10), (bx + s * (20 + k * 10), by - 90 + k * 14, 1), (bx + 18, by + 12)], '#8a7a6a', sh=6, rim=4, lw=4, n=3)
    male(x, t, SK, hl, hr, skirt=skirt, drape=drape, bracer='#3a2a2a', armlet=None, strap='#2a1a1a', head=head, top=spikes, shins=3)


def oracle_v2(x, t, glowe=1.):
    def head(x):
        simple_head(x, t, skin='#c9b59a', hair='#2a4a52', style='hood', eye='#bff4ff', eyes_glow=.8 * glowe, glow_c='#9af0ff', sad=.2, age=.6)
    def staff(x, Hd, ang):
        hx, hy = Hd
        shape(x, [(hx - 8, hy + 420, 1), (hx - 8, hy - 260, 1), (hx + 8, hy - 260, 1), (hx + 8, hy + 420, 1)], '#4a3a2a', sh=4, lw=4, n=2)
        if FULL(x): glow(x.c, hx, hy - 300, 160, '#7af0d8', .6 * glowe)
        shape(x, [(hx - 40, hy - 300), (hx, hy - 340), (hx + 40, hy - 300), (hx, hy - 260)], '#bff4e8', sh=4, rim=4, lw=4,
              inner=lambda cc, p: (cc.drawCircle(hx, hy - 300, 12, P(x.L.ink)), cc.drawCircle(hx, hy - 300, 7, P('#2a8a8a'))))
    goddess(x, t, '#24424a', '#c9b59a', head, trim='#6a9a9a', over='#3a5a62', over_trim='#8ac0c0', veil='#1e3a42', hr=(150, -600), hold_r=staff,
            hl=(-150, -520), belt='#6a9a9a', neck_c='#8ac0c0')


def lysandra_v2(x, t, hl=(-150, -520), hr=(150, -520), smile=.4, sad=0., look=(0., 0.)):
    goddess(x, t, '#b05a3a', '#d9a27a', lambda x: simple_head(x, t, skin='#d9a27a', hair='#3a2216', style='bun', eye='#5a3a1a', smile=smile, sad=sad, look=look),
            trim='#e8c070', over='#c8784a', over_trim='#f0d090', hl=hl, hr=hr, belt='#e8c070', armlet=None)


def fury_v2(x, t, eyes=1.):
    """Alecto: bat-winged Fury, grey-violet skin, glowing red eyes"""
    def wings(x):
        for s in (-1, 1):
            wf = sway(s * 60, -760, 24, t, 1.6, .01, 1.2, 200, seed=170 + s, wind=.6)
            pts = [(s * 60, -760), (s * 240, -960), (s * 460, -1040, 1), (s * 430, -860), (s * 500, -780, 1), (s * 380, -720), (s * 430, -600, 1), (s * 300, -620), (s * 300, -500, 1), (s * 180, -600), (s * 90, -640)]
            shape(x, pts, '#3a2440', f=wf, sh=16, rim=8, lw=4.8, n=4, inner=lambda cc, p, s=s, wf=wf: [ink(x, [(s * 80, -740), (s * (260 + 50 * k), -900 + 100 * k), (s * (440 + 10 * k), -1000 + 120 * k)], 4, f=wf, a=.6) for k in range(3)])
    def head(x):
        simple_head(x, t, skin='#8a7a9a', hair='#2a1a2a', style='wild', eye='#ff3a2a', angry=1., eyes_glow=.8 * eyes, glow_c='#ff3a2a', o=.3)
        for k in range(5):
            shape(x, [(-80 + k * 40 - 12, -170), (-80 + k * 40, -250 - (20 if k == 2 else 0), 1), (-80 + k * 40 + 12, -170)], '#5a4a5a', sh=4, rim=3, lw=3.6, n=2)
    goddess(x, t, '#2a1a2e', '#8a7a9a', head, trim='#7a3a5a', over='#4a2440', over_trim='#9a4a6a', back=wings, belt='#5a2a3a', armlet='#5a4a5a', neck_c='#7a3a5a',
            hl=(-170, -620), hr=(170, -620), open_l=True, open_r=True)


def orkos_v2(x, t, sad=.4):
    def head(x):
        simple_head(x, t, skin='#b8b0a8', hair='#1a1a20', style='hood', fem=False, eye='#8ad0ff', sad=sad, eyes_glow=.3, glow_c='#8ad0ff')
    goddess(x, t, '#2a2a30', '#b8b0a8', head, trim='#5a5a6a', over='#3a3a44', over_trim='#7a7a8a', veil='#1a1a20', belt='#5a5a6a', armlet=IRON, neck_c=False,
            hl=(-150, -540), hr=(150, -540), hold_l=lambda x, Hd, a: chain_links(x, [(Hd[0], Hd[1]), (Hd[0] - 60, Hd[1] + 200), (Hd[0] - 80, Hd[1] + 420)], 12))


def gravedigger_v2(x, t, smile=.6):
    def head(x):
        simple_head(x, t, skin='#d8a888', hair='#3a3028', style='hood', fem=False, eye='#5a4a3a', smile=smile, age=1., beard='white')
    goddess(x, t, '#5a4a38', '#d8a888', head, trim='#6a5a44', over='#6a5a44', over_trim='#8a7a5a', veil='#3a3028', belt='#3a2a1a', armlet=None, neck_c=False,
            hr=(150, -560), hold_r=lambda x, Hd, a: cast3.shovel(x, Hd, a, 640))


# ------------------------------------------------------------------------------ soldiers and enemies
def soldier_v2(x, t, look=(0., 0.), fear=0., shield=True):
    SK = '#d89b6c'
    def back(x):
        cf = sway(0, -700, 18, t, 1.0, .005, 1.25, 300, seed=181, wind=.6)
        shape(x, [(-160, -820), (160, -820), (230, -500), (250, -150, 1), (0, -170), (-250, -150, 1), (-230, -500)], cast.CLOAK, f=cf, sh=22, rim=9, lw=5,
              inner=lambda cc, p: [ink(x, [(-170 + k * 70, -780), (-190 + k * 76, -450), (-220 + k * 88, -170)], 4, f=cf, a=.45) for k in range(6)])
    def head(x):
        simple_head(x, t, skin=SK, hair='#4a2c1c', style='bald', fem=False, eye='#5a3a1a', look=look, angry=.5 - fear, sad=fear)
        def hi(cc, p):
            if FULL(x): tone(x, [(-120, -120), (0, -214), (120, -120), (60, -170), (-60, -170)], x.L.lit('#b07a3a'), .5)
        shape(x, [(-130, 40, 1), (-136, -110), (-96, -190), (0, -216), (96, -190), (136, -110), (130, 40, 1), (100, 20), (96, -50), (60, -80), (-60, -80), (-96, -50), (-100, 20)], '#b07a3a', sh=12, rim=8, lw=5, inner=hi)
        shape(x, [(-20, -206), (-60, -300), (0, -340), (90, -320), (150, -250, 1), (70, -250), (30, -210)], '#a8201a', sh=10, rim=6, lw=4.4,
              inner=lambda cc, p: [ink(x, [(-40 + k * 22, -296), (-10 + k * 24, -250), (10 + k * 12, -214)], 3.4, a=.6) for k in range(5)])
    def spear(x, Hd, ang):
        hx, hy = Hd
        shape(x, [(hx - 7, hy + 360, 1), (hx - 7, hy - 460, 1), (hx + 7, hy - 460, 1), (hx + 7, hy + 360, 1)], '#6a4a2e', sh=4, lw=4, n=2)
        shape(x, [(hx - 22, hy - 460), (hx, hy - 580, 1), (hx + 22, hy - 460), (hx, hy - 444)], '#cfd4de', sh=6, rim=5, lw=4.4)
    def shield_(x):
        if not shield: return
        cx_, cy_ = -150, -470
        q = [(cx_ + 170 * math.cos(a), cy_ + 170 * math.sin(a)) for a in [math.tau * k / 24 for k in range(24)]]
        def si(cc, p):
            if not FULL(x): return
            cc.drawCircle(cx_, cy_, 146, stroke(x.L.ink, 4)); cc.drawCircle(cx_, cy_, 146, stroke(x.L.base('#d9a842'), 12, .9))
            shape(x, [(cx_ - 70, cy_ + 70, 1), (cx_, cy_ - 90, 1), (cx_ + 70, cy_ + 70, 1), (cx_ + 44, cy_ + 70, 1), (cx_, cy_ - 30, 1), (cx_ - 44, cy_ + 70, 1)], '#a8201a', sh=0, lw=4, n=1)
            tone(x, [(cx_ - 170, cy_), (cx_ - 110, cy_ - 130), (cx_ - 40, cy_ - 166), (cx_ - 90, cy_ - 70)], x.L.lit('#b07a3a'), .4)
        shape(x, q, '#b07a3a', sh=16, rim=8, lw=5, inner=si)
    male(x, t, SK, (-170, -520), (220, -640), hold_r=spear, back=back, bracer='#5d3824', armlet=None, strap='#5d3824', head=head, top=shield_, shins=3,
         skirt=lambda x: shape(x, [(-124, -540), (124, -540), (134, -360), (0, -340), (-134, -360)], '#a8201a', sh=14, rim=6, lw=5))


def barbarian_king(x, t, angry=.9, o=0.):
    SK = '#c08a62'
    def back(x):
        cf = sway(0, -700, 14, t, 1.0, .005, 1.25, 300, seed=191, wind=.5)
        pts = [(-190, -840), (190, -840), (250, -500), (270, -180)]
        for k in range(9): pts.append((250 - k * 62, -150 + 30 * (k % 2), k % 2))
        pts += [(-270, -180), (-250, -500)]
        shape(x, pts, '#5a4030', f=cf, sh=22, rim=9, lw=5, n=4)
    def head(x):
        simple_head(x, t, skin=SK, hair='#2a1a10', style='bald', fem=False, eye='#c8a030', angry=angry, o=o)
        _beard(x, t, '#3a2414', 192, 1.1, curls=True, o=o)
        shape(x, [(-130, -50), (-134, -130), (-90, -200), (0, -220), (90, -200), (134, -130), (130, -50), (100, -80), (0, -100), (-100, -80)], '#6a6060', sh=12, rim=6, lw=5,
              inner=lambda cc, p: [cc.drawCircle(-90 + k * 45, -90, 7, P(x.L.lit('#8a8a90'))) for k in range(5)] if FULL(x) else None)
        for s in (-1, 1): shape(x, [(s * 120, -120), (s * 210, -170), (s * 270, -280, 1), (s * 200, -220), (s * 130, -170)], '#e8dcc0', sh=8, rim=5, lw=4.4)
    def axe(x, Hd, ang):
        hx, hy = Hd
        shape(x, [(hx - 9, hy + 300, 1), (hx - 9, hy - 330, 1), (hx + 9, hy - 330, 1), (hx + 9, hy + 300, 1)], '#5a3a22', sh=4, lw=4, n=2)
        shape(x, [(hx + 6, hy - 320), (hx + 150, hy - 400), (hx + 190, hy - 260, 1), (hx + 160, hy - 140), (hx + 6, hy - 220)], '#8f8d9c', sh=10, rim=7, lw=4.6,
              inner=lambda cc, p: ink(x, [(hx + 180, hy - 380), (hx + 196, hy - 260), (hx + 170, hy - 150)], 4, c='#e8eef8', a=.8))
    def fur(x):
        fc = []
        for k in range(15): fc += [(-180 + k * 26, -790 - 12 * math.sin(math.pi * k / 14), 1), (-167 + k * 26, -820 - 12 * math.sin(math.pi * k / 14))]
        fc += [(200, -840), (100, -880), (-100, -880), (-200, -840)]
        shape(x, fc, '#6d4a33', sh=12, rim=6, lw=4.6)
    male(x, t, SK, (-210, -480), (230, -620), hold_r=axe, back=back, drape=fur, bracer='#5d3824', armlet=GLD_D, strap='#5d3824', head=head, shins=3,
         skirt=lambda x: shape(x, [(-130, -540), (130, -540), (140, -330), (0, -310), (-140, -330)], '#5a4030', sh=14, rim=6, lw=5))


# ------------------------------------------------------------------------------ Cronos crawling with the mountain-temple on his back
def mountain_temple(x, t, base_y=-860, glow_=1.):
    """rock mountain carrying Pandora's temple in tiers; base spans x -480..520 at base_y"""
    c, L = x.c, x.L; RK, RKD = '#8a7a66', '#5e5244'
    by = base_y
    for sx, h, w in ((-430, 300, 60), (-360, 220, 50), (460, 320, 64), (390, 240, 50)):   # side spires
        shape(x, [(sx - w, by + 10), (sx - w * .4, by - h * .6), (sx, by - h, 1), (sx + w * .5, by - h * .55), (sx + w, by + 10)], RKD, sh=12, rim=6, lw=4.6, n=4,
              inner=lambda cc, p, sx=sx, h=h: ink(x, [(sx - 10, by - h * .8), (sx - 4, by - h * .4), (sx + 10, by - 20)], 3, a=.5))
    m = [(-470, by), (-430, by - 140), (-370, by - 200), (-310, by - 340), (-230, by - 400), (-170, by - 560), (-90, by - 640), (0, by - 860, 1), (70, by - 660),
         (150, by - 580), (210, by - 420), (310, by - 340), (370, by - 200), (450, by - 120), (510, by)]
    def mi(cc, p):
        if not FULL(x): return
        for k in range(7):
            yy = by - 60 - k * 110; w = 470 - k * 62
            ink(x, [(-w, yy), (-w * .5, yy - 14), (0, yy + 6), (w * .5, yy - 10), (w, yy + 4)], 3, a=.35)
        tone(x, [(0, by - 860), (70, by - 660), (150, by - 580), (210, by - 420), (310, by - 340), (370, by - 200), (450, by - 120), (510, by), (120, by), (60, by - 400)], L.shade(RK), .6)
        tone(x, [(0, by - 860), (-90, by - 640), (-170, by - 560), (-120, by - 500), (-40, by - 600)], L.lit(RK), .35)
    shape(x, m, RK, sh=26, rim=12, lw=6, n=4, inner=mi)
    def temple(cx, y0, w, h, cols, roof=True, dome=False, door=True):
        shape(x, [(cx - w / 2 - 14, y0, 1), (cx + w / 2 + 14, y0, 1), (cx + w / 2 + 14, y0 - 22, 1), (cx - w / 2 - 14, y0 - 22, 1)], '#b8a88e', sh=0, rim=4, lw=4, n=2)
        shape(x, [(cx - w / 2, y0 - 22, 1), (cx + w / 2, y0 - 22, 1), (cx + w / 2, y0 - 22 - h, 1), (cx - w / 2, y0 - 22 - h, 1)], '#3a2e28', sh=0, lw=4, n=2)
        if door:
            dw = w * .16
            shape(x, [(cx - dw, y0 - 22, 1), (cx + dw, y0 - 22, 1), (cx + dw, y0 - 22 - h * .7, 1), (cx, y0 - 22 - h * .86, 1), (cx - dw, y0 - 22 - h * .7, 1)], '#1a1210', sh=0, lw=4, n=2)
            if FULL(x): glow(c, cx, y0 - 22 - h * .35, w * .5, '#ffb050', .5 * glow_)
        for k in range(cols):
            px = cx - w / 2 + 8 + k * (w - 16) / (cols - 1)
            shape(x, [(px - 9, y0 - 22, 1), (px + 9, y0 - 22, 1), (px + 9, y0 - 22 - h, 1), (px - 9, y0 - 22 - h, 1)], '#d0c0a4', sh=0, rim=3, lw=3.4, n=2)
        shape(x, [(cx - w / 2 - 16, y0 - 22 - h, 1), (cx + w / 2 + 16, y0 - 22 - h, 1), (cx + w / 2 + 16, y0 - 46 - h, 1), (cx - w / 2 - 16, y0 - 46 - h, 1)], '#c8b898', sh=0, rim=4, lw=4, n=2)
        if roof:
            shape(x, [(cx - w / 2 - 20, y0 - 46 - h, 1), (cx + w / 2 + 20, y0 - 46 - h, 1), (cx, y0 - 46 - h - w * .22, 1)], '#b8a88e', sh=0, rim=4, lw=4, n=1,
                  inner=lambda cc, p: ink(x, [(cx - w * .3, y0 - 54 - h), (cx, y0 - 46 - h - w * .16), (cx + w * .3, y0 - 54 - h)], 2.6, a=.5))
        if dome:
            shape(x, [(cx - w * .3, y0 - 46 - h, 1), (cx - w * .3, y0 - 60 - h), (cx - w * .2, y0 - 46 - h - w * .3), (cx, y0 - 46 - h - w * .4), (cx + w * .2, y0 - 46 - h - w * .3), (cx + w * .3, y0 - 60 - h), (cx + w * .3, y0 - 46 - h, 1)],
                  '#c8a060', sh=8, rim=5, lw=4)
            shape(x, [(cx - 4, y0 - 40 - h - w * .4, 1), (cx - 4, y0 - 100 - h - w * .4, 1), (cx + 4, y0 - 100 - h - w * .4, 1), (cx + 4, y0 - 40 - h - w * .4, 1)], '#8a6a3a', sh=0, lw=3, n=2)
    if FULL(x):   # stairs climbing the mountain
        for q in (((-40, by - 10), (-120, by - 140), (-60, by - 230), (-140, by - 320)), ((60, by - 380), (0, by - 470), (70, by - 560))):
            ink(x, q, 14, c=L.base('#b8a88e')); ink(x, q, 3, a=.5)
    for lx, ly, lw_ in ((-260, by - 190, 140), (200, by - 220, 150), (-60, by - 360, 150), (60, by - 570, 100), (-330, by - 40, 120), (330, by - 60, 120)):   # rock ledges + shrubs
        shape(x, [(lx - lw_, ly), (lx + lw_, ly), (lx + lw_ * .8, ly + 26), (lx - lw_ * .9, ly + 22)], '#6e6252', sh=6, rim=5, lw=4, n=3)
        for k in range(3):
            sx_ = lx - lw_ * .7 + k * lw_ * .6
            shape(x, [(sx_ - 22, ly + 2), (sx_ - 16, ly - 24), (sx_, ly - 34), (sx_ + 18, ly - 22), (sx_ + 24, ly + 2)], '#4a5a2e', sh=4, rim=4, lw=3.4, n=3)
    temple(-10, by - 10, 360, 120, 9, roof=True)                    # the great gate (Pandora's temple)
    temple(-200, by - 220, 150, 70, 5, roof=True, door=False)
    temple(190, by - 250, 170, 80, 5, roof=False, dome=True, door=False)
    temple(-30, by - 390, 200, 90, 6, roof=True)
    temple(40, by - 600, 110, 60, 4, roof=False, dome=True, door=False)
    if FULL(x):   # torches by the gate
        for tx in (-230, 210):
            shape(x, [(tx - 5, by - 10, 1), (tx + 5, by - 10, 1), (tx + 5, by - 90, 1), (tx - 5, by - 90, 1)], '#3a2a1a', sh=0, lw=3, n=2)
            glow(c, tx, by - 110, 70, '#ffa040', .7 * glow_); flame(c, tx, by - 90, 26, 50, t, int(tx) % 5, n=3)
    if FULL(x):   # lit windows
        for wx, wy in ((-300, by - 150), (300, by - 160), (-120, by - 300), (140, by - 330), (-60, by - 520), (110, by - 480), (260, by - 80), (-380, by - 60)):
            c.drawRect(skia.Rect(wx - 7, wy - 12, wx + 7, wy + 12), P(L.ink)); c.drawRect(skia.Rect(wx - 4, wy - 9, wx + 4, wy + 9), P('#ffc060', .9 * glow_))


def cronos_crawl(x, t, step=0., eyes=1., glow_=1.):
    """the Titan on hands and knees, in profile facing left, the mountain-temple chained to his back. Ground y=0, ~1900 wide, peak ~-1720"""
    c, L = x.c, x.L; ST = '#a8967e'; STF = mixc(ST, '#000000', .28)
    sw = math.sin(step * math.tau) * 40
    # far limbs
    shape(x, limb_pts([(-340, -560), (-440 + sw * .5, -300), (-450 - sw, -30)], [200, 170, 140]), STF, raw=True, sh=12, rim=6, lw=5)
    fist(x, -450 - sw, -40, math.pi / 2, 2.4, STF)
    shape(x, limb_pts([(430, -560), (330 - sw * .4, -60), (300, -40)], [230, 180, 150]), STF, raw=True, sh=12, rim=6, lw=5)
    shape(x, limb_pts([(300, -60), (480, -50), (660, -30)], [150, 120, 90]), STF, raw=True, sh=10, rim=5, lw=5)
    # torso (a barrel)
    tp = [(-540, -620), (-400, -740), (-100, -790), (200, -780), (440, -720), (570, -600), (550, -470), (430, -410), (100, -390), (-200, -400), (-420, -440), (-550, -520)]
    def ti(cc, p):
        if not FULL(x): return
        for k in range(5): ink(x, [(-300 + k * 110, -460), (-280 + k * 110, -540), (-300 + k * 110, -600)], 5, a=.5)
        ink(x, [(-420, -600), (-200, -660), (100, -660), (380, -620)], 5, a=.5)
        tone(x, [(-550, -520), (-420, -440), (-200, -400), (100, -390), (430, -410), (550, -470), (400, -500), (0, -480), (-400, -500)], L.shade(ST), .7)
        for q in (((-300, -700), (-260, -640), (-280, -580)), ((200, -720), (240, -650)), ((0, -560), (30, -500))):
            ink(x, q, 4, c='#ff9a3a', a=.5)
    shape(x, tp, ST, sh=30, rim=12, lw=6, inner=ti)
    for a_, b_ in (((-300, -800), (-260, -400)), ((40, -820), (60, -390)), ((330, -800), (300, -420))):   # chains binding the bowl
        chain_links(x, [a_, ((a_[0] + b_[0]) / 2 - 30, (a_[1] + b_[1]) / 2), b_], 20)
    # a ragged slab of rock lashed to his back (not a smooth dish)
    rb = [(-500, -880, 1)]
    for k in range(12):
        px = -470 + k * 85; rb.append((px, -760 + 30 * math.sin(k * 1.7) + (40 if k % 3 == 1 else 0), k % 2))
    rb += [(540, -880, 1), (460, -910), (300, -890, 1), (120, -916), (-60, -894, 1), (-240, -914), (-400, -892, 1)]
    def rbi(cc, p):
        if not FULL(x): return
        for k in range(9): ink(x, [(-430 + k * 110, -890), (-410 + k * 110 + 20 * (k % 2), -820), (-424 + k * 110, -780)], 4, a=.45)
        tone(x, [(-500, -830), (540, -830), (540, -760), (-470, -760)], L.shade('#6e6252'), .5)
    shape(x, rb, '#6e6252', sh=20, rim=10, lw=6, n=3, inner=rbi)
    for bx_, bw_ in ((-430, 70), (-250, 50), (380, 80), (480, 50)):   # loose boulders on the rim
        shape(x, [(bx_ - bw_, -890), (bx_ - bw_ * .6, -890 - bw_ * .8), (bx_ + bw_ * .3, -890 - bw_), (bx_ + bw_, -890 - bw_ * .4), (bx_ + bw_ * .8, -886)], '#7e7060', sh=8, rim=6, lw=4.6, n=3)
    c.save(); c.translate(20, -890); c.scale(.82, .82); c.translate(0, 860)
    mountain_temple(x, t, -860, glow_)
    c.restore()
    # near leg (kneeling) + near arm (planted)
    shape(x, limb_pts([(400, -540), (300 + sw * .4, -60), (270, -40)], [260, 220, 170]), ST, raw=True, sh=14, rim=8, lw=5.4,
          inner=lambda cc, p: ink(x, [(420, -480), (360, -300), (320, -120)], 5, a=.5))
    shape(x, limb_pts([(270, -60), (460, -50), (640, -30)], [170, 130, 96]), ST, raw=True, sh=12, rim=6, lw=5.4)
    shape(x, [(620, -70), (760, -60), (800, -20), (780, 6), (620, 6)], ST, sh=8, rim=5, lw=5)
    shape(x, limb_pts([(-420, -560), (-560 - sw * .5, -300), (-600 + sw, -40)], [230, 190, 160]), ST, raw=True, sh=14, rim=8, lw=5.4,
          inner=lambda cc, p: ink(x, [(-450, -520), (-520, -400), (-540, -300)], 5, a=.5))
    fist(x, -600 + sw, -50, math.pi / 2, 2.8, ST)
    for wx_ in (-600 + sw, -450 - sw):
        shape(x, limb_pts([(wx_, -214), (wx_, -196), (wx_, -178)], [150, 150, 148]), IRON, raw=True, sh=8, rim=5, lw=5)
        chain_links(x, [(wx_ + 60, -190), (wx_ + 200, -60), (wx_ + 320, 0)], 18)
    # head, hanging low and forward
    shape(x, limb_pts([(-480, -600), (-600, -560), (-680, -520)], [230, 210, 190]), ST, raw=True, sh=12, rim=6, lw=5.4)
    shape(x, [(-640, -660), (-610, -470), (-640, -440), (-700, -430)], IRON, sh=8, rim=5, lw=5)   # collar
    def hi(cc, p):
        if not FULL(x): return
        tone(x, [(-900, -560), (-820, -600), (-760, -560), (-800, -500), (-880, -500)], L.shade(ST), .8)
        for k in range(3): ink(x, [(-820 + k * 30, -700 + k * 6), (-770 + k * 30, -716 + k * 6)], 4, a=.5)
    hd = [(-700, -700), (-800, -740), (-880, -700), (-920, -620), (-930, -560, 1), (-910, -540), (-930, -500), (-950, -470, 1), (-910, -450), (-900, -420), (-820, -400), (-720, -430), (-660, -520)]
    shape(x, hd, ST, sh=18, rim=10, lw=6, inner=hi)
    shape(x, [(-760, -560), (-730, -600), (-700, -580), (-700, -520), (-740, -510)], ST, sh=6, rim=4, lw=4.4)   # ear
    if FULL(x):
        glow(c, -870, -540, 120, '#ffb040', .7 * eyes); c.drawOval(skia.Rect(-900, -556, -846, -528), P('#ffd070', eyes))
        ink(x, [(-930, -580), (-880, -590), (-830, -574)], 14, c=L.base('#6e6252'))
    bf = sway(-860, -420, 14, t, .8, .004, 1.2, 300, seed=201, wind=.4)
    shape(x, [(-910, -450), (-940, -300), (-900, -140), (-860, -20, 1), (-820, -120), (-760, -60, 1), (-740, -220), (-700, -380), (-760, -420)], '#6e6252', f=bf, sh=16, rim=8, lw=5,
          inner=lambda cc, p: [ink(x, [(-900 + k * 30, -420), (-910 + k * 34, -260), (-880 + k * 30, -100)], 4, f=bf, a=.5) for k in range(5)] if FULL(x) else None)
