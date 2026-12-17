"""Render the Kris Wu storybook stage sprite. Python 3 + Pillow; no asset inputs."""
from math import sin, cos, pi, radians
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1] / 'kriswu'
COUNTS = dict(idle=1, hello=5, sleep=5, stretch=4, jump=5, shake=5,
              toilet=10, run=8, drink=5, offwork=8)
S = 4
INK = '#51454a'
SKIN, SHADE, BLUSH = '#ffe2c8', '#d39e88', '#eeaf9d'
HAIR, GLOSS = '#34343c', '#555563'
BERRY, DEEP, LIGHT = '#bd737b', '#8b5262', '#e9b19e'
TEE, PANTS, SILVER = '#404655', '#606272', '#dfdcce'


def path(start, *segments):
    pts = [start]
    for seg in segments:
        if len(seg) == 2:
            pts.append(seg)
        else:
            x,y=pts[-1]; a,b,c,d=seg
            for i in range(1,19):
                t=i/18; u=1-t
                pts.append((u*u*x+2*t*u*a+t*t*c,u*u*y+2*t*u*b+t*t*d))
    return pts


class Pen:
    def __init__(self, draw, xf=lambda x,y:(x,y)):
        self.draw, self.xf=draw, xf

    def at(self, x,y,deg=0,sx=1,sy=1):
        c,s=cos(radians(deg)),sin(radians(deg))
        return Pen(self.draw, lambda a,b:self.xf(x+a*sx*c-b*sy*s,y+a*sx*s+b*sy*c))

    def xy(self, pts):
        return [(round(x*S),round(y*S)) for x,y in (self.xf(*pt) for pt in pts)]

    def line(self, pts, col=INK, w=2):
        xy=self.xy(pts); wid=max(1,round(w*S)); r=wid/2
        self.draw.line(xy,fill=col,width=wid,joint='curve')
        for x,y in (xy[0],xy[-1]): self.draw.ellipse((x-r,y-r,x+r,y+r),fill=col)

    def shape(self, pts, fill, edge=INK, w=2.15):
        self.draw.polygon(self.xy(pts),fill=fill)
        if edge: self.line(pts+[pts[0]],edge,w)

    def oval(self,x,y,rx,ry,fill,edge=None,w=2):
        self.shape([(x+rx*cos(2*pi*i/64),y+ry*sin(2*pi*i/64)) for i in range(64)],fill,edge,w)


def head(p, mood, look):
    # Tapered cheek/jaw and an asymmetric high side part, not the prince's round curls.
    for x in [-30,30]:
        p.oval(x,2,5.5,7.1,SKIN,INK); p.line(path((x-1,3),(x,0,x+2,1)),SHADE,1.4)
    p.shape(path((-30,-10),(-30,-33,1,-34),(30,-34,31,-9),(31,7,25,16),
                 (18,26,5,30),(1,32,-4,30),(-20,25,-26,14),(-31,7,-30,-10)),SKIN)
    # Single airbrushed-looking cel shadow beneath the temple, tiny silver earring.
    p.oval(-30.5,9.2,1.7,1.8,SILVER,INK,1)
    p.shape(path((-29,5),(-32,1,-33,-8),(-37,-18,-30,-28),(-24,-40,-4,-41),
                 (7,-42,15,-37),(26,-39,32,-26),(36,-19,32,-7),(32,2,28,7),
                 (28,-2,24,-8),(18,-14,16,-24),(11,-18,5,-14),(-2,-8,-13,-7),
                 (-9,-10,-6,-15),(-16,-8,-23,-7),(-25,1,-29,5)),HAIR)
    p.shape(path((-28,-20),(-17,-36,1,-35),(8,-35,12,-33),(-4,-31,-13,-23),
                 (-23,-16,-28,-16),(-23,-22,-21,-23)),GLOSS,None)
    p.line(path((20,-32),(26,-30,28,-22)),'#62606a',2)
    p.line(path((-23,-12),(-9,-19,1,-27)),'#484851',1.4)
    f=p.at(look,0)
    for side in [-1,1]:
        q=f.at(side*13,0,0,side,1)
        q.shape(path((-6,-1),(-2,-4.3,4,-4.5),(7,-4,8,-2.8),(3,-1,-5,1)),HAIR,None)
        if mood in ('sleep','yawn','joy'):
            q.line(path((-4.6,7),(0,10 if mood=='sleep' else 3,4.9,6)),INK,2.05)
        else:
            q.line(path((-5,6.4),(0,3.5,5.5,5.3)),INK,1.85)
            q.oval(.3,6.6,2.5,2.9,INK); q.oval(-.2,5.6,.78,.78,'#fff5dd')
        q.oval(6.9,12.1,4,2.05,BLUSH)
    f.line(path((.8,10),(-.9,12,1.1,12.4)),SHADE,1.15)
    if mood in ('sing','joy','yawn','sip'):
        f.oval(.9,20,2.1 if mood=='sip' else 4,4.5 if mood=='yawn' else 2.7,'#996978',INK,1.25)
    else: f.line(path((-3.1,19.2),(0,21.3,5.2,18.8)),'#94665f',1.65)


def jacket(p):
    p.shape(path((-15,-18),(-9,-23,0,-21),(9,-22,16,-18),(23,-15,20,-6),
                 (17,3,20,16),(19,20,12,20),(-14,20),(-20,20,-20,16),
                 (-17,3,-20,-6),(-22,-14,-15,-18)),BERRY)
    p.shape(path((-7,-20),(1,-17,7,-20),(3,-5,7,17),(-6,17),(-4,-5,-7,-20)),TEE,INK,1.6)
    for side in [-1,1]:
        q=p.at(0,0,0,side,1)
        q.shape([(6,-21),(13,-18),(9,-12),(13,-9),(5,0),(4,-8)],DEEP,INK,1.25)
        q.line([(10,8),(16,5)],LIGHT,1.65); q.line([(8,17),(16,16)],DEEP,1.8)
    p.shape([(-14,-8),(-10,-9),(-10,-5),(-13,-3)],'#eac38d',None)
    p.line(path((-4,-14),(0,-8,4,-14)),SILVER,1.25)
    p.line([(0,-10),(0,-7)],SILVER,1.25)


def leg(p, hip,knee,ankle, facing,tilt,back):
    p.line([hip,knee,ankle],INK,12.5); p.line([hip,knee,ankle],'#535563' if back else PANTS,8.7)
    q=p.at(*ankle,tilt,facing,1)
    q.shape(path((-5,-4),(4,-5),(6,-1),(12,-1,14,3),(16,7,9,7),(-5,7),(-7,5,-5,-4)),
            '#52525c' if back else '#666775')
    q.line([(-3,4.8),(11,4.8)],SILVER,2.1); q.line([(3,-2),(6,0)],SILVER,1.5)


def arm(p,side, elbow,hand,back=False):
    sh=(side*16,-13); col=DEEP if back else BERRY
    p.line([sh,elbow,hand],INK,13.5); p.line([sh,elbow,hand],col,9.5)
    x,y=sh; a,b=elbow
    p.line([(x+(a-x)*.13-2,y+(b-y)*.13),(x+(a-x)*.42-2,y+(b-y)*.42)],LIGHT,2)
    p.oval(*hand,5.1,5.3,SKIN,INK,1.8)


def mic(p,x,y,angle):
    q=p.at(x,y,angle)
    q.shape(path((-2.2,7),(2.1,7),(3.5,-5),(-3.4,-5)),TEE,INK,1.6)
    q.oval(0,-8.5,5.2,6.1,'#8c909b',INK,1.8)
    q.line([(-4.8,-7.8),(4.8,-7.8)],'#c5c6cb',1.45)
    q.line([(-1.6,-12),(1,-12.9)],'#e8e4d7',1.4)


def monitor(p, parked):
    # Touring wedge: inclined grille plane, recessed woofer, side jack and curling lead.
    dark='#555968'; trim='#414651'
    p.line(path((13,3),(31,0,27,9),(22,14,12,12),(3,10,0,13)),trim,1.8)
    p.shape([(-24,6),(-13,-18),(14,-18),(23,-3),(22,8),(-19,10)],dark,trim,2)
    p.shape([(-24,6),(-13,-18),(14,-18),(4,6)],'#8b9096',trim,1.8)
    q=p.at(-5,-6,12,1,.83); q.oval(0,0,9,10,'#69717e',trim,1.5)
    q.oval(0,0,4,4.8,'#424955'); q.line(path((-5,-6),(-2,-8,2,-7)),'#bfc4b7',1.3)
    p.line([(13,-8),(17,-2)],'#9ca0a4',2.2); p.oval(16,3,1.7,1.7,'#edc383')
    if parked: mic(p,-4,-20,76)


def cup(p,x,y,a):
    q=p.at(x,y,a); edge='#526e71'; fill='#9ed1c3'
    q.oval(10,0,6.5,6.7,fill,edge); q.oval(10.8,-.4,3,3.4,'#e9f2e4',edge,1)
    q.shape(path((-11,-9),(9,-9),(9,7),(8,11,5,11),(-7,11),(-11,9,-11,4)),fill,edge)
    q.oval(-1,-9,10,2.6,'#79665c',edge,1.5); q.line([(-7,-3),(-7,4)],'#edf5df',2)


def toilet(p):
    edge='#626d79'; china='#eef3ef'
    p.shape(path((16,-37),(43,-37),(46,-36,45,-32),(45,-7),(44,-3,40,-3),(16,-4)), '#c8dadb',edge)
    p.shape(path((14,-39),(45,-39),(48,-38,47,-34),(15,-34),(12,-35,14,-39)),china,edge)
    p.line([(34,-29),(39,-29)],edge,2)
    p.shape(path((-32,0),(33,0),(31,13,12,18),(11,22,16,29),(19,33,13,33),
                 (-14,33),(-18,32,-16,28),(-10,21,-13,17),(-29,13,-32,0)),china,edge)
    p.shape(path((-35,-3),(-27,-7,5,-6),(31,-6,35,-2),(37,3,28,4),
                 (-24,4),(-35,4,-35,-3)),'#cedcdd',edge)


def note(p,x,y,a):
    q=p.at(x,y,a); ink='#9b6372'
    q.oval(-2,3,3.5,2.6,'#dca0a7',ink,1.4); q.line([(1,3),(1,-7),(6,-4)],ink,1.9)


def case(p,x,y,a):
    q=p.at(x,y,a); q.line(path((-5,0),(-5,-8,0,-7),(6,-8,5,0)),INK,2.4)
    q.shape(path((-12,0),(12,0),(15,0,15,4),(15,15),(15,18,11,18),(-11,18),(-15,18,-15,14),(-15,4),(-15,1,-12,0)), '#91aaa8',INK)
    q.line([(-13,6),(13,6)],'#d7d8c5',2.2); q.oval(0,6,2.2,2,'#ebd19f',INK,1)


def render(action,i):
    im=Image.new('RGBA',(S*256,S*256)); g=Pen(ImageDraw.Draw(im))
    t=2*pi*i/COUNTS[action]; s,c=sin(t),cos(t); e=(1-c)/2
    x,y,a=123,151,-2; hy=-46; hx=0; ha=3; look=1; sy=.96; mood='smile'
    L=((-23,-1),(-24,10)); R=((25,-2),(24,5)); ma=-26
    far=((10,30),(13,48),1,0); near=((-10,31),(-13,48),-1,0)
    held=action not in ('drink','sleep','toilet','stretch','offwork')
    if action=='hello':
        L=((-26,-17),(-38+5*s,-40+4*c)); R=((25,-5),(24,-13)); ma=-27
        ha=4+4*s; hx=1.5*s; note(g,66+2*s,99+3*c,-14)
    elif action=='jump':
        lift=[0,8,19,13,1][i]; y+=[7,-8,-27,-13,6][i]; sy*=[.9,1.04,1,1.04,.9][i]
        L=((-24,-6-lift),(-32,-7-1.6*lift)); R=((26,-5-lift),(34,-7-1.45*lift)); ma=23
        far=((17,31),(22,47-lift),1,-lift); near=((-15,30),(-22,47-lift),-1,lift); mood='joy'
    elif action=='run':
        x+=2*c; y-=2+4*abs(s); a=8; ha=-6; look=3
        far=((7-16*c,30-4*max(-c,0)),(6-31*c,43-10*(1-s)/2),1,19*c)
        near=((-5+19*c,31-5*max(c,0)),(-4+34*c,43-15*(1+s)/2),1,-18*c)
        L=((-24-7*c,-1),(-20-17*c,-10-10*c)); R=((24+5*c,-2),(23+17*c,-7+10*c)); ma=-20+17*c
    elif action=='shake':
        hx=6*s; ha=17*s; look=3*s; a=-4*s; ma=-24+6*s
        for sign in [-1,1]:
            q=g.at(x+sign*50,100,0,sign,1); q.line(path((0,-5),(5,-1,2,6)),'#bb9288',2.2)
    elif action=='drink':
        lift=[0,.5,1,.98,.28][i]; mx=24-19*lift; my=-1-17*lift; ma=-3-12*lift
        hy+=3*lift; ha=1+6*lift; look=2; mood='sip'; R=((29,1-7*lift),(mx+10,my+1)); L=((-20,1),(-8,0))
    elif action=='sleep':
        x=127; y=177; a=-69+1.8*s; hy+=2*c; mood='sleep'; ha=-5
        L=((-18,2),(-4,-2)); R=((17,0),(6,-4)); far=((13,29),(12,45),1,-9); near=((-1,28),(-3,43),1,-6)
        for k in [0,1]:
            q=g.at(68+15*k+s*2,128-k*13-3*e,-9); h=6+2*k
            q.line([(0,0),(h,0),(0,h),(h,h)],'#778798',2.3)
    elif action=='stretch':
        mood='yawn'; ha=2+4*s; a=-4+3*s; sy+=.055*e; y-=3*e
        L=((-27,-18-7*e),(-34,-32-22*e)); R=((28,-17-8*e),(37,-29-23*e))
    elif action=='toilet':
        toilet(g.at(134,184)); x=119; y=160+1.3*c; a=-2+2*s; ha=-6+3*c; hx=-2; look=-2
        far=((-12,18),(-15,39),-1,-1); near=((-32,16),(-35,39),-1,2)
        L=((-22,0),(-24,12)); R=((17,0),(6,10))
    elif action=='offwork':
        a=5*s; ha=3*c; x+=2*s; y-=5*e; mood='joy'; L=((-25,-14),(-37,-26-7*c)); R=((24,-1),(31,9+4*s))
        near=((-13,31),(-20,46-11*e),-1,11*e); note(g,64+3*c,109+3*s,-14); note(g,177+2*s,86+3*c,10)
    if action!='toilet': g.oval(122,205,35-5*e,3,(73,66,70,47))
    monitor(g.at(203 if action!='toilet' else 210,197,0,.9,.9),not held)
    p=g.at(x,y+3,a,1,sy)
    leg(p,(8,13),*far,True); leg(p,(-7,13),*near,False)
    arm(p,-1,*L,True); jacket(p); arm(p,1,*R)
    head(p.at(hx,hy,ha,1.06,1.03),mood,look)
    if held:
        h=R[1]; mic(p,*h,ma); p.oval(h[0]+.9,h[1]+1,3.3,3.7,SKIN,INK,1.3)
    elif action=='drink':
        cup(p,mx,my,ma); p.oval(mx+9,my+2,3.8,3.9,SKIN,INK,1.4)
    elif action=='offwork':
        xh,yh=R[1]; case(p,xh,yh+6,7*s)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for act,count in COUNTS.items():
        dest=ROOT/act; dest.mkdir(parents=True,exist_ok=True)
        for i in range(count): render(act,i).save(dest/f'{i:02d}.png')
    print(f'Rendered {sum(COUNTS.values())} frames to {ROOT}')
