from cast2 import *
L = Light('#ffe9d6', '#6f5f92', '#ffcf85', '#1d1018', (-.75, -.5))
s = surf(); c = s.getCanvas(); c.clear(col('#7a8a8a'))
def at(X, Y, k, fn):
    c.save(); c.translate(X, Y); c.scale(k, k); both(c, L, fn); c.restore()
SKN.c, SKN.d = TAN, TAN_D
at(190, 560, .82, lambda x: warrior_side(x, 1., **walk_pose(.1), armor='young'))
SKN.c, SKN.d = ASH, ASH_D
at(560, 560, .82, lambda x: warrior_side(x, 1., hip=(10, -230), lean=24, fa=(130, 0), fb=(-150, 0), ha=(190, -330), hb=(-60, -200), ba=-.5, bb=2.6, head=dict(o=.9, hot=.6), hot=.6))
at(1010, 330, .62, lambda x: king(x, 1., axe=(330, -120), axe_a=-1.3, o=.3))
at(1560, 250, .62, lambda x: ares(x, 1., o=.6))
at(190, 860, .6, lambda x: oracle(x, 1., o=.3, glowe=.3))
for i, cu in enumerate(((0, 0, 0, 0), (.0, 1, 1, 1), (.45, .4, .4, .45), (1, 1, 1, 1))):
    at(480 + i * 210, 760, .9, lambda x, cu=cu: hand_(x, 0, 0, -1.3, 1, cu, .1 if i < 1 else .9))
at(560, 1000, .9, lambda x: (forearm(x, (-240, 0), (160, -40), chains=.8, burn=.8, t=1.), hand_(x, 200, -46, -.1, .8, (1, 1, 1, 1), 1.)))
for i in range(3): at(1180 + i * 130, 1040, .8, lambda x, i=i: small_soldier(x, i))
for i in range(3): at(1570 + i * 140, 1040, .8, lambda x, i=i: small_barb(x, i))
s.makeImageSnapshot().save('t2.png')
