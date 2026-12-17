"""Cloud Café: a cream puppy delivers the very last cinnamon bun.

Draw the ten transparent sprite loops with Python 3 and Pillow. All artwork is
constructed here; the scallops, flour curls and ribbon tails are drawn paths.
"""
from math import sin, cos, pi, radians
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / 'cinnamoroll'
ACTIONS = dict(idle=1, hello=5, drink=5, jump=5, run=8, shake=5,
               sleep=5, stretch=4, toilet=10, offwork=8)
S = 4
INK, CREAM, CLOUD, LIGHT = '#655d64', '#fff9ed', '#c9dfe9', '#fffefa'
BLUE, EYE, ROSE = '#82bac8', '#408ba4', '#efa995'
GOLD, CRUST, CINNAMON = '#edb35e', '#f3c783', '#9b6548'


def curve(start, *parts):
    pts = [start]
    for part in parts:
        if len(part) == 2:
            pts.append(part); continue
        x,y = pts[-1]; u,v,X,Y = part
        for j in range(1,17):
            t=j/16; s=1-t
            pts.append((s*s*x+2*t*s*u+t*t*X, s*s*y+2*t*s*v+t*t*Y))
    return pts


class Pen:
    def __init__(self, d, tr=lambda x,y:(x,y)):
        self.d, self.tr = d, tr

    def at(self, x, y, a=0, sx=1, sy=1):
        co,si=cos(radians(a)),sin(radians(a))
        return Pen(self.d,lambda u,v:self.tr(x+co*sx*u-si*sy*v,y+si*sx*u+co*sy*v))

    def coords(self, pts):
        return [(round(x*S),round(y*S)) for x,y in (self.tr(*p) for p in pts)]

    def stroke(self, pts, ink=INK, w=2.35):
        pp=self.coords(pts); width=max(1,round(w*S)); r=width/2
        self.d.line(pp,fill=ink,width=width,joint='curve')
        for x,y in (pp[0],pp[-1]):self.d.ellipse((x-r,y-r,x+r,y+r),fill=ink)

    def line(self, start, *parts, ink=INK, w=2):
        self.stroke(curve(start,*parts),ink,w)

    def shape(self, pts, fill, edge=INK, w=2.35):
        self.d.polygon(self.coords(pts),fill=fill)
        if edge:self.stroke(pts+[pts[0]],edge,w)

    def blob(self, fill, start, *parts, edge=INK, w=2.35):
        self.shape(curve(start,*parts),fill,edge,w)

    def oval(self, x,y,rx,ry,fill,edge=None,w=2):
        self.shape([(x+rx*cos(j*pi/36),y+ry*sin(j*pi/36)) for j in range(72)],fill,edge,w)


def ear(p, end, loft, far):
    # A cloth-like sweep with a shoulder, dipped wrist and rounded wingtip.
    tip,dy=end
    p.blob(CREAM,(0,-3),(12,-17,25,-8+loft),(35,dy-8,tip-4,dy-10),
           (tip+8,dy-11,tip+7,dy+1),(tip+6,dy+14,tip-6,dy+16),
           (tip-20,dy+19,24,14+loft),(16,7+loft,4,13),(-4,12,0,-3))
    p.blob(CLOUD,(22,8+loft),(tip-12,dy+18,tip+5,dy-1),
           (tip+3,dy+11,tip-7,dy+14),(tip-18,dy+17,22,8+loft),edge=None)
    if not far:p.line((12,-3),(18,-7,23,-4+loft),ink='#e1bda6',w=1.5)


def roll(p, baked=False):
    color,shade,edge=(CRUST,'#dfa263',CINNAMON) if baked else (CREAM,CLOUD,INK)
    p.blob(color,(-17,14),(-16,8,-14,2),(-15,-13,-1,-16),(14,-21,20,-7),
           (29,8,13,17),(3,24,-9,18),(-14,17,-17,14),edge=edge)
    p.blob(shade,(-11,13),(4,22,17,9),(21,4,20,-1),(24,12,12,16),
           (0,22,-11,13),edge=None)
    p.line((-10,8),(-14,-3,-5,-9),(6,-17,14,-7),(21,4,10,10),
           (1,16,-5,7),(-10,-1,-1,-4),(6,-7,8,-1),(10,3,5,4),ink=edge if baked else '#91a9ba',w=2.4)
    p.line((-9,-9),(-4,-15,2,-14),ink='#ffead0' if baked else LIGHT,w=2.4)


def head(p, act, i, beat, ear_l, ear_r):
    lengths=[52,48]; lifts=[-9,1]; drops=[10,27]
    if act=='run': lengths=[59,37]; lifts=[-8,-5]; drops=[-19,10]
    elif act=='jump': drops=[-9,5]
    elif act=='stretch': drops=[-12,1]; lifts=[-12,-8]
    elif act=='shake': drops=[0,8]
    elif act=='drink': lengths=[47,43]; drops=[19,26]
    elif act=='sleep': lengths=[49,38]; drops=[17,28]
    elif act=='toilet': lengths=[45,38]; drops=[22,20]
    for side,n,ang in [(-1,0,ear_l),(1,1,ear_r)]:
        ear(p.at(side*37,-10,ang,side,1),(lengths[n],drops[n]),lifts[n],n==1)
    # Crown narrows gently; the cheeks turn out halfway down the silhouette.
    p.blob(CREAM,(-48,0),(-47,-24,-28,-33),(-13,-41,0,-38),
           (13,-43,28,-33),(44,-27,47,-10),(48,-2,53,5),(60,20,43,27),
           (23,38,-7,36),(-39,38,-51,23),(-59,13,-48,0))
    p.blob(CLOUD,(-51,16),(-45,30,-15,30),(16,35,42,22),(51,20,52,13),
           (52,24,39,27),(19,37,-11,34),(-41,35,-51,16),edge=None)
    p.line((-32,-22),(-20,-32,-10,-32),ink=LIGHT,w=3.3)
    q=p.at(4 if act=='run' else 0,1)
    for side in [-1,1]:
        x=side*23; y=6
        if act=='sleep' or (act=='drink' and i in (2,3)):
            q.line((x-4,y),(x,y+4.5,x+5,y-1),ink=EYE,w=2.5)
        elif (act=='jump' and i==2) or (act=='stretch' and i==2) or (act=='toilet' and i in (3,4,5)):
            q.line((x-4,y+1),(x,y-7,x+5,y),ink=EYE,w=2.6)
        else:
            q.oval(x,y,3.65,4.85,EYE);q.oval(x-.85,y-1.6,1.15,1.3,LIGHT)
        q.oval(side*35,16,8,3.85,ROSE)
        for j in range(2):q.line((side*35-3+j*3,16.8),(side*35-1+j*3,14.7),ink='#ffe2c9',w=1.05)
    if act=='stretch' and i in (1,2):q.oval(0,18,3.4,4.6,'#af7167',INK,1.3)
    else:q.line((-7,16),(-5,23,0,17),(4,23,8,16),ink=EYE,w=2.1)


def foot(p, a, back=False):
    q=p.at(0,0,a)
    q.blob(CLOUD if back else CREAM,(-7,-9),(0,-13,6,-7),(7,-2,12,-1),
           (20,1,17,7),(15,11,4,10),(-8,11,-9,4),(-10,-2,-7,-9))
    q.line((7,6),(13,7,15,4),ink='#9ebdca',w=1.3)


def paw(p, start, end, shade=False):
    x,y=start; X,Y=end
    # Tapered curved mitten; no stand-alone shoulder or joint circles.
    dx,dy=X-x,Y-y; L=max(1,(dx*dx+dy*dy)**.5); u,v=-dy/L,dx/L
    def k(t,w):return (x+t*dx+w*u,y+t*dy+w*v)
    p.blob(CLOUD if shade else CREAM,k(0,5),(*k(.48,8),*k(1,7)),(*k(1.45,6),*k(1.44,0)),
           (*k(1.43,-6),*k(1,-7)),(*k(.5,-7),*k(0,-5)),(*k(-.2,0),*k(0,5)))


def neckerchief(p,flutter):
    p.blob(BLUE,(-13,-20),(-27,-21,-36,-14+flutter),(-42,-12+flutter),(-38,-7+flutter),
           (-38,-3+flutter),(-25,-4,-14,-12))
    p.blob('#aad5db',(-20,-22),(1,-15,18,-24),(14,-9,7,-4),(-6,-7,-20,-18))
    p.line((-11,-17),(-2,-14,7,-14),ink='#e6f4ea',w=1.6)
    p.oval(7,-8,2.6,2.6,GOLD,'#9a7459',1)


def parcel(p):
    roll(p.at(0,-6,-10,.55,.55),True)
    p.blob('#e6b680',(-14,-6),(-8,-4),(-4,-6),(1,-3),(7,-6),(14,-5),
           (12,12),(0,16,-11,11),(-14,-6),edge=CINNAMON,w=1.9)
    p.line((-11,-1),(-2,6,10,-1),ink='#fff0cc',w=1.8)
    p.oval(0,5,2.5,2.6,'#90c2c4',CINNAMON,.9)


def cup(p):
    edge='#526d73'
    p.oval(14,1,8,7,BLUE,edge,2.2);p.oval(15,1,3.5,3.2,CREAM,edge,1.2)
    p.blob(BLUE,(-16,-9),(1,-12,15,-9),(16,7,9,13),(0,19,-10,13),(-16,8,-16,-9),edge=edge)
    p.oval(-.5,-9,15.5,3.7,'#f9e8c9',edge,1.7);p.oval(-1,-9,11,1.7,'#9e755d')
    p.blob(CREAM,(-8,5),(-10,1,-5,1),(-4,-5,0,-2),(4,-5,6,1),(12,1,8,6),(0,9,-8,5),edge=None)


def commode(p):
    edge='#587e89'; white='#e5f3ee'
    p.blob('#b6d8db',(22,-36),(24,-39,29,-39),(49,-39),(53,-39,53,-35),(53,-3),(50,2,45,1),(22,0),edge=edge)
    p.blob(white,(21,-40),(52,-40),(56,-39,54,-35),(21,-35),(18,-37,21,-40),edge=edge,w=2)
    p.line((42,-29),(48,-29),ink=edge,w=3)
    p.blob(white,(-36,-1),(36,-1),(35,12,16,18),(14,25,20,29),(24,35,15,35),
           (-12,35),(-20,35,-16,29),(-11,23,-13,17),(-33,15,-36,-1),edge=edge)
    p.blob('#a0ccd1',(-37,-4),(-18,-10,31,-6),(41,-6,39,0),(39,5,30,5),
           (-24,5),(-40,5,-37,-4),edge=edge,w=2)
    p.line((-23,0),(-6,2,9,0),ink=LIGHT,w=1.8)


def twinkle(p,x,y,r):
    p.blob('#ffd891',(x,y-r),(x+1,y-1,x+r,y),(x+1,y+1,x,y+r),
           (x-1,y+1,x-r,y),(x-1,y-1,x,y-r),edge='#ae8157',w=1.2)


def draw(act,i,n):
    im=Image.new('RGBA',(256*S,256*S)); p=Pen(ImageDraw.Draw(im))
    a=sin(2*pi*i/n); b=cos(2*pi*i/n)
    hop=[0,-2,37,21,0][i] if act=='jump' else 0
    p.oval(132,211,44-max(hop,0)*.4,4,(114,96,92,48))
    x,y,tilt,sx,sy=126,178,0,1,1
    hx,hy,ht=0,-55,-4
    el,er=0,0; feet=[(-14,22,-10),(12,22,4)]; near=(-12,4); far=(19,4)
    if act=='idle': near=(-23,3); far=(17,0);el=3;er=-3
    elif act=='hello':
        ht=-7+2*a; near=(-17,6); far=(29+2*b,-18-6*a); el=3;er=-10-8*a
    elif act=='jump':
        y=179-hop; sy=[1,.81,1.03,.99,.87][i]; ht=[-3,2,-5,-8,0][i];
        el=[0,-9,21,12,-5][i];er=-el; feet=[(-17,21,-20-hop*.7),(13,19,4+hop*.6)]
        near=(-23,-3-hop*.4);far=(26,-5-hop*.4)
    elif act=='run':
        x=125+3*b; y=175-5*abs(a); tilt=9;hx=4; ht=0
        el=6+9*a;er=-8+5*a;feet=[(-7-20*a,22-9*max(a,0),-5+40*a),
                                  (2+21*a,23-10*max(-a,0),-8-36*a)]
        near=(-12+12*a,-2-4*a);far=(17-12*a,-4+4*a)
    elif act=='shake':
        ht=14*a; hx=4*a;el=22*b;er=-15*b;near=(-22,1);far=(23,0)
    elif act=='stretch':
        sy=[.92,1.03,1.09,.98][i];ht=[-5,-8,-13,-5][i];y=179
        reach=[0,14,21,5][i];el=reach;er=-reach;near=(-25,-3-reach);far=(24,-7-reach)
    elif act=='drink':
        ht=[1,4,8,6,0][i];hx=1;hy=-54+[0,2,4,2,0][i];el=-3;er=-6
    elif act=='sleep':
        p.blob('#a9c9d2',(64,199),(58,189,77,182),(107,169,131,175),(161,165,182,181),
               (209,185,196,201),(202,211,174,211),(134,220,89,213),(66,216,64,199),edge='#688697')
        p.line((78,206),(100,215,132,211),ink='#dfebe4',w=2.3)
        x=143;y=181;tilt=-12;sy=.74+.015*b; hx=-12;hy=-41;ht=-10;el=-10;er=0
        feet=[(-9,18,0),(16,18,5)];near=(-22,4);far=(9,6)
    elif act=='toilet':
        commode(p.at(133,179));x=121;y=159+1.4*a;tilt=-5;sy=.83
        hx=-3;hy=-49;ht=2+2*a;el=-4+3*b;er=-9+2*b;feet=[(-26,21,12),(-7,25,-5)]
        near=(-22,8);far=(9,8)
    elif act=='offwork':
        x=127+2*b; y=177-3*abs(a);tilt=3+2*a;ht=-2+2*a;er=5*a;el=5*a
        feet=[(-11-14*a,22-5*max(a,0),-9+23*a),(9+13*a,22-6*max(-a,0),4-20*a)];near=(-20,-2)
    q=p.at(x,y,tilt,sx,sy)
    roll(q.at(36,0,-13+4*a,.88,.88))
    foot(q.at(*feet[1][:2]),feet[1][2],True)
    q.blob(CREAM,(-21,-22),(-13,-31,4,-28),(19,-28,21,-13),(21,-3,26,6),
           (35,23,15,26),(4,28,-4,23),(-17,28,-25,19),(-32,12,-25,0),(-18,-10,-21,-22))
    q.blob(CLOUD,(-22,15),(-13,22,-3,18),(16,23,26,12),(28,22,15,24),
           (5,27,-4,21),(-18,26,-22,15),edge=None)
    foot(q.at(*feet[0][:2]),feet[0][2]);neckerchief(q,3*a)
    head(q.at(hx,hy,ht),act,i,a,el,er)
    if act=='drink':
        lift=[0,12,28,24,5][i]; X=3;Y=-1-lift
        cup(q.at(X,Y,[-5,-8,-14,-11,-5][i]));paw(q,(-17,-7),(-13,Y+6));paw(q,(18,-8),(18,Y+6))
        if i in (0,4):q.line((9,-18),(12,-21,9,-24),ink='#ad927d',w=1.5)
    elif act=='offwork':
        paw(q,(-16,-10),near);parcel(q.at(22,2,-8+5*a));paw(q,(15,-10),(13,3))
    elif act=='idle':
        parcel(q.at(-21,4,-16,1.15,1.15));paw(q,(-16,-10),(-29,5));paw(q,(15,-10),(1,4))
    else:
        paw(q,(-15,-10),near);paw(q,(16,-10),far)
    if act=='hello':twinkle(q,41,-30-4*a,5);twinkle(q,48,-39-3*a,3)
    if act=='jump' and i in (2,3):twinkle(p,83,178,4);twinkle(p,177,165,3)
    if act=='sleep':
        for j in range(2):
            X=166+12*j;Y=121-12*j-2*a;r=5+2*j;p.line((X,Y),(X+r,Y-1),(X+1,Y+r),(X+r+2,Y+r-1),ink='#7098aa',w=2)
    if act=='toilet' and i in (3,4,5,6):
        p.blob('#94ccda',(72,112),(72,118,66,119),(62,117,65,113),(69,110,71,106),(72,109,72,112),edge='#6797a9',w=1.4)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for action,n in ACTIONS.items():
        (OUT/action).mkdir(parents=True,exist_ok=True)
        for i in range(n):draw(action,i,n).save(OUT/action/f'{i:02d}.png',optimize=True)
