from cast import *
L=Light('#ffe9d6','#6f5f92','#ffae55','#1d1018',(-.75,-.5))
s=surf();c=s.getCanvas();c.clear(col('#6a3a3a'))
c.save();c.translate(560,520);c.scale(1.0,1.0)
both(c,L,lambda x:warrior(x,1.0,head=dict(turn=.35,angry=.8,o=.0),wind=.5,hl=(-250,250),hr=(240,240),bl=-1.2,br=-1.9,bs=.8,hot=.6));c.restore()
c.save();c.translate(1430,560);c.scale(.95,.95)
both(c,L,lambda x:soldier(x,1.0,o=.5,point=1,hand=(-230,60)));c.restore()
s.makeImageSnapshot().save('t1.png')
