"""Draw Snorlax and his berry picnic, from paths (Python 3 + Pillow).

Reuses only the little prince's supersampled pen, not its artwork. All coordinates
are in the original 256px sprite space. Render from anywhere with this script.
"""
from math import cos, pi, sin
from pathlib import Path
from PIL import Image, ImageDraw
from draw_littleprince import Pen, S, path

OUT = Path(__file__).resolve().parents[1] / 'snorlax'
COUNTS = dict(idle=1, hello=5, jump=5, run=8, shake=5, drink=5, sleep=5,
              stretch=4, toilet=10, offwork=8)
INK, FUR, SHADOW, LIGHT = '#514b42', '#537f78', '#3d6664', '#83a394'
CREAM, MILK, HONEY, CLAW = '#f6e4bc', '#fff0cf', '#e3c99c', '#fff6dd'
LEAF, PEACH, RED = '#82935d', '#edb396', '#c66659'


def patch(p, start, *segs, fill, edge=None, w=2.45):
    p.shape(path(start,*segs),fill,edge,w)


def line(p, start, *segs, col=INK, w=2.0):
    p.line(path(start,*segs),col,w)


def leaves(p):
    # A dropped pair of woodland leaves, folded along the middle.
    patch(p,(0,0),(-9,-1,-13,-9),(-5,-10,0,-3),(1,-12,8,-15),(12,-5,0,0),
          fill=LEAF,edge='#59654d',w=1.5)
    line(p,(0,0),(5,-7),col='#c8c88a',w=1.25)


def berry(p,x,y,r):
    p.oval(x,y,r,r*.90,RED,'#885548',1.3)
    p.oval(x-r*.32,y-r*.32,r*.23,r*.19,'#ffdba9')


def rice(p):
    patch(p,(-12,7),(-14,4,-11,-1),(-5,-11,-1,-12),(3,-14,8,-7),
          (17,4,14,8),(12,11,-5,11),(-10,11,-12,7),fill=MILK,edge=INK,w=1.9)
    patch(p,(-4,10),(-4,2),(-1,0,5,1),(6,10),fill=SHADOW)
    for x,y in [(-5,-3),(2,-7),(8,-1)]: line(p,(x,y),(x+1.5,y-.6),col='#d7ba89',w=1.15)


def lunch(p):
    # Red-checked bento cloth and a single seaweed-wrapped onigiri.
    patch(p,(-22,4),(-13,1,-6,2),(9,1,21,6),(15,11,1,13),(-14,11,-22,4),
          fill='#dc9980',edge='#8a6456',w=1.6)
    for x in (-12,-4,4): line(p,(x,5),(x+8,10),col='#ffe1b7',w=1.45)
    rice(p.at(-2,-5,-8,.88,.88)); berry(p,12,4,4); leaves(p.at(13,1,-12,.50,.50))


def arm(p,side,angle):
    # Near the shoulder the contour opens onto the torso instead of adding a seam.
    q=p.at(47*side,-8,side*angle,side,1)
    patch(q,(-3,-8),(4,-16,11,-8),(18,0,20,14),(22,23,15,26),
          (8,30,1,20),(-6,13,-7,6),(-9,-2,-3,-8),fill=FUR,edge=INK)
    patch(q,(-5,4),(-4,17,7,21),(16,25,20,16),(20,26,14,26),
          (6,29,-1,16),(-5,11,-5,4),fill=SHADOW)
    line(q,(8,-6),(15,1,15,6),col=LIGHT,w=2.0)
    for x,y,t in [(18,20,3),(14,24,2),(9,24,0)]:
        patch(q,(x-2,y),(x+1,y-2,x+2,y),(x+3+t,y+6,x+t,y+6),
              (x-1,y+3,x-2,y),fill=CLAW,edge=INK,w=1.0)


def foot(p,side,x,y,a):
    q=p.at(x,y,side*a,side,1)
    patch(q,(-15,0),(-17,-14,-5,-19),(8,-23,16,-13),(22,-6,19,3),
          (17,13,5,15),(-10,18,-15,8),(-17,5,-15,0),fill=CREAM,edge=INK,w=2.4)
    patch(q,(-12,5),(-2,19,12,9),(17,6,18,3),(17,13,5,14),(-7,16,-12,10),fill=HONEY)
    patch(q,(-8,-1),(-7,-10,1,-10),(11,-11,13,-2),(15,6,5,9),(-7,12,-9,4),fill='#bc906d',edge='#90715b',w=1.3)
    line(q,(-4,-4),(-2,-7,3,-7),col='#deaf86',w=1.6)
    for u,v in [(-8,-14),(-1,-18),(7,-17)]:
        patch(q,(u-2,v+1),(u-2,v-3,u,v-6),(u+4,v-3,u+4,v+1),
              (u+2,v+3,u-2,v+1),fill=CLAW,edge=INK,w=1.15)


def torso(p):
    # Firm outer bean with an asymmetrical haunch and a low, weight-bearing curve.
    patch(p,(-34,-37),(-49,-32,-57,-14),(-73,11,-65,34),(-59,54,-29,57),
          (0,63,33,57),(61,55,68,36),(78,7,56,-20),(47,-33,33,-38),
          (1,-52,-34,-37),fill=FUR,edge=INK,w=2.9)
    patch(p,(-66,23),(-59,48,-32,50),(4,58,36,49),(56,45,68,27),
          (67,51,39,55),(9,62,-27,56),(-59,54,-65,36),fill=SHADOW)
    patch(p,(-41,-12),(-27,-34,3,-33),(37,-34,50,-8),(65,16,57,34),
          (47,54,12,54),(-27,58,-49,43),(-69,28,-53,0),(-48,-7,-41,-12),fill=CREAM)
    patch(p,(-48,2),(-36,-25,-5,-26),(23,-30,38,-16),(13,-23,-7,-18),
          (-27,-15,-38,0),(-46,11,-49,21),(-52,14,-48,2),fill=MILK)
    patch(p,(-56,29),(-43,49,-9,48),(37,50,58,27),(55,51,22,53),
          (-18,59,-43,45),(-54,39,-56,29),fill=HONEY)
    line(p,(27,28),(30,28,33,25),col='#ccac82',w=1.5)
    line(p,(-50,-15),(-54,-11,-57,-4),col=LIGHT,w=2.4)


def head(p,mood):
    # Small upright ears are part of the same continuous crown; cheeks taper
    # into a wide neck, overlapping the pear-shaped belly.
    patch(p,(-43,-18),(-46,-31,-44,-42),(-44,-48,-39,-46),(-28,-42,-23,-36),
          (-6,-43,16,-39),(22,-38,27,-36),(35,-46,42,-47),(48,-48,46,-38),
          (44,-28,44,-21),(54,-6,49,9),(46,25,26,31),(-4,39,-29,29),
          (-51,22,-50,4),(-51,-8,-43,-18),fill=FUR,edge=INK,w=2.8)
    patch(p,(-41,-41),(-39,-46,-26,-35),(-35,-36,-41,-30),fill=LIGHT)
    patch(p,(32,-35),(37,-43,43,-43),(42,-35,39,-30),fill=SHADOW)
    line(p,(-18,-34),(-5,-38,3,-36),col=LIGHT,w=2.4)
    patch(p,(-45,8),(-47,-4,-34,-14),(-23,-24,-15,-22),(-6,-21,0,-13),
          (7,-24,16,-24),(30,-23,39,-11),(50,3,42,15),(34,29,9,31),
          (-14,34,-32,24),(-43,18,-45,8),fill=MILK)
    patch(p,(-42,12),(-24,35,10,27),(32,25,44,10),(40,28,16,31),
          (-17,37,-35,22),(-40,17,-42,12),fill=CREAM)
    for sig in [-1,1]:
        q=p.at(19*sig,0,0,sig,1)
        ey=-2 if mood in ('happy','wave') else 0
        line(q,(-9,ey+1),(-4,ey-5,5,ey-5),(7,ey-5,9,ey-4),w=2.9)
        q.oval(12,5,6,2.9,PEACH)
        for k in [-1,2]: q.oval(12+k,4.5,.8,.7,'#ce8e76')
    if mood in ('happy','yawn','sip'):
        if mood=='happy':
            patch(p,(-10,10),(-2,13,11,8),(11,22,1,22),(-8,22,-10,10),fill='#865a50',edge=INK,w=2)
            patch(p,(-5,18),(0,14,7,17),(5,23,-2,20),fill='#e79b85')
        else: p.oval(1,13,3.2 if mood=='sip' else 6,3.8 if mood=='sip' else 7.2,'#8e6355',INK,1.7)
    else:
        line(p,(-12,10),(-3,16,10,11),(12,10,13,9),w=2.1)
    if mood not in ('sip','yawn'):
        for x in (-10,9):
            patch(p,(x-2,10),(x-1,7,x,5),(x+2,7,x+3,11),(x+1,12,x-2,10),fill=CLAW,edge=INK,w=1.15)


def cup(p):
    # Enamel camping mug with a berry illustration.
    p.oval(12,0,6,6,CREAM,INK,2); p.oval(13,0,2.6,3,FUR)
    patch(p,(-13,-9),(12,-9),(12,8),(12,13,6,13),(-6,13),(-12,13,-12,7),fill='#da9a70',edge=INK,w=2.1)
    p.oval(-.5,-8.5,12.2,3.4,MILK,INK,1.6); p.oval(0,-8,9.7,1.7,'#986850')
    line(p,(-8,-3),(-8,4),col='#ffdfb5',w=1.8); berry(p,2,4,3.4)
    line(p,(2,.5),(4,-2),col=SHADOW,w=1.4)


def commode(p):
    blue,white,edge='#c0dad4','#f5f7e9','#597676'
    patch(p,(168,140),(198,140),(196,169),(182,180),(164,173),fill=blue,edge=edge)
    patch(p,(171,107),(213,107),(211,146),(211,151,207,151),(177,151),
          (174,151,174,146),(171,107),fill=white,edge=edge)
    patch(p,(205,114),(211,112),(208,146),(206,149,179,148),(179,144),(203,144),fill=blue)
    patch(p,(170,106),(171,103,177,103),(211,103),(215,103,215,108),(215,111),
          (169,111),(168,109,170,106),fill=white,edge=edge,w=2)
    line(p,(198,120),(205,120),col=edge,w=3)
    patch(p,(119,187),(156,186),(151,199,160,205),(164,211,156,212),(116,212),
          (109,211,114,205),(123,197,119,187),fill=white,edge=edge)
    patch(p,(137,195),(152,191),(148,200,154,207),(147,207),(140,204,137,195),fill=blue)
    patch(p,(74,166),(190,166),(186,186,167,193),(146,202,118,198),(87,195,79,180),
          (75,173,74,166),fill=white,edge=edge)
    patch(p,(83,181),(105,198,139,193),(175,190,186,174),(180,190,159,195),
          (136,201,112,195),(90,191,83,181),fill=blue)
    p.oval(132,166,59,6.5,white,edge,2.5); p.oval(132,165.5,50,2.5,'#9abcb5')


def render(action,i):
    im=Image.new('RGBA',(256*S,256*S)); page=Pen(ImageDraw.Draw(im))
    t=2*pi*i/COUNTS[action]; s,c=sin(t),cos(t); e=(1-c)/2
    x,y,roll=126,150,0; sy=sx=1; hx,hy,hr=0,-40,-3
    la,ra=6,7; lx,rx=-36,38; ly,ry=45,45; lp,rp=9,13; mood='smile'
    # Front-limb angle is measured from dangling, positive towards the belly.
    if action=='idle': la=24; ra=16
    elif action=='hello':
        ra=-106-17*s; la=12; roll=-3; hr=2+4*s; mood='wave'
    elif action=='jump':
        y+=[5,-7,-26,-12,4][i]; sy=[.91,1.01,1.04,.96,.93][i]; sx=2-sy
        la=ra=[14,-30,-77,-43,17][i]; ly-=7*e; ry-=9*e; lp+=12*e; rp+=20*e; mood='happy'
    elif action=='run':
        x+=3*c; y-=3+4*abs(s); roll=7+2*s; hr=-6; hx=3
        la=6+42*c; ra=12-45*c; lx+=13*c; rx-=13*c; ly-=11*(1+s)/2; ry-=11*(1-s)/2
        lp+=37*c; rp-=35*c
    elif action=='shake':
        x+=3*s; roll=6*s; hr=11*s; hx=4*s; la=-13+14*c; ra=-13-14*c
    elif action=='stretch':
        la=-29-100*e; ra=-43-86*e; hy-=4*e; roll=3*s; hr=4*s; sy=1+.06*e; sx=1-.04*e; mood='yawn'
    elif action=='sleep':
        x=119; y=168; roll=-15; sx=1.04; sy=.72+.024*c; hr=-11; hy=-34; la=53; ra=44; lx-=3; rx+=2
    elif action=='drink':
        la=21-5*c; ra=30+12*e; hy+=3*e; hx=3+2*e; hr=4+4*e; mood='sip'
    elif action=='toilet':
        x=110; y=124; roll=-1+.85*s; sx=.79; sy=.70+.009*c; hy+=2*e; hr=-3+2*s; lx=-29; rx=31
        ly=58+2*s; ry=58-2*s; la=16+4*s; ra=19-4*s
    elif action=='offwork':
        y-=7*e; roll=5*s; la=-85-22*s; ra=-90+21*s; hr=4*s; mood='happy'

    page.oval(127,211,48-8*e if action=='jump' else 51,3.2,'#a58b6d')
    if action=='toilet': commode(page)
    if action=='run':
        for ax,ay,r in [(48,175,4),(41,181,2.4)]: page.oval(ax+3*s,ay-3*e,r,r*.56,'#baa988')
    body=page.at(x,y,roll,sx,sy); torso(body)
    h=body.at(hx,hy,hr); head(h,mood)
    leaves(h.at(22,-37,-8+3*s,.8,.8))
    arm(body,-1,la)
    if action!='drink': arm(body,1,ra)
    foot(body,-1,lx,ly,lp); foot(body,1,rx,ry,rp)
    if action=='drink':
        u,v=27-15*e,-2-23*e
        patch(body,(47,-17),(59,-19,58,-3),(59,8,50,9),(u+8,v+11,u+6,v+4),
              (u+3,v-3,u+12,v-5),(41,-6,47,-17),fill=FUR,edge=INK)
        cup(body.at(u,v,-13*e)); body.oval(u+12,v+2,5.5,5,FUR,INK,1.4)
        line(body,(u+10,v),(u+12,v-1),col=LIGHT,w=1.3)
    if action in ('idle','sleep'):
        lunch(page.at(185 if action=='idle' else 181,202,3,1,1))
    if action=='hello':
        for a,b,k in [(198,106,1),(203,113,.65)]: line(page,(a+2*s,b),(a+5*k+2*s,b-4*k),col='#bc8c59',w=2.1)
    if action=='sleep':
        for a,b,k in [(172,111,.7),(185,95,1)]:
            q=page.at(a+s*2,b-4*e,-9,k,k); line(q,(0,0),(9,0),(0,8),(10,8),col='#698b86',w=2.7)
    if action=='shake':
        for a,sg in [(49,-1),(203,1)]: line(page,(a,115),(a+sg*4,119,a+sg*3,125),col='#a19477',w=2)
    if action=='offwork':
        # Picnic time! Toss the rice ball and catch it when the loop restarts.
        rice(page.at(180+15*c,97-62*e,15*s,.83,.83))
        for ax,ay,ang in [(73,83,32),(198,118,-24)]:
            q=page.at(ax+3*c,ay-5*e,ang+9*s,.66,.66); leaves(q)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for action,count in COUNTS.items():
        folder=OUT/action; folder.mkdir(exist_ok=True,parents=True)
        for i in range(count): render(action,i).save(folder/f'{i:02d}.png')
