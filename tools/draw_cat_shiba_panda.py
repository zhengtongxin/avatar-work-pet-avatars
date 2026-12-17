"""Three small picture-book animals. From any directory: python tools/draw_cat_shiba_panda.py

Only dependency: Pillow. All ink paths, colours, gestures and props are defined here.
The fixed miniature paper grain is applied to painted pixels only (transparent BG).
"""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops

ROOT = Path(__file__).resolve().parents[1]
COUNTS = dict(idle=1, hello=5, sleep=5, stretch=4, jump=5, shake=5,
              toilet=10, run=8, drink=5, offwork=8)
S = 4
PI = math.pi
sin, cos = math.sin, math.cos
INK = '#57483f'; CREAM = '#fff1da'; RUST = '#c77842'; GOLD = '#efb967'
RED = '#cd7950'; GREEN = '#457c78'; BLACK = '#45474a'; IVORY = '#fcf4dd'


def curve(start, *segs):
    out = [start]
    for v in segs:
        if len(v)==2:
            out.append(v); continue
        x,y=out[-1]; a,b,c,d=v
        for k in range(1,15):
            t=k/14; u=1-t
            out.append((u*u*x+2*u*t*a+t*t*c,u*u*y+2*u*t*b+t*t*d))
    return out


class Brush:
    def __init__(self,d,T=(1,0,0,1,0,0)):
        self.d,self.T=d,T
    def xy(self,x,y):
        a,b,c,d,e,f=self.T
        return a*x+c*y+e,b*x+d*y+f
    def at(self,x,y,angle=0,sx=1,sy=1):
        a,b,c,d,_,_=self.T; t=math.radians(angle); h,k=cos(t),sin(t)
        return Brush(self.d,((a*h+c*k)*sx,(b*h+d*k)*sx,(-a*k+c*h)*sy,(-b*k+d*h)*sy,*self.xy(x,y)))
    def points(self,pts):
        return [(round(x*S),round(y*S)) for x,y in (self.xy(*p) for p in pts)]
    def line(self,pts,col=INK,w=2):
        p=self.points(pts); w=max(1,round(w*S)); self.d.line(p,fill=col,width=w,joint='curve')
        r=w/2
        for x,y in (p[0],p[-1]):self.d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    def stroke(self,col,w,start,*v): self.line(curve(start,*v),col,w)
    def shape(self,pts,col,edge=INK,w=2):
        self.d.polygon(self.points(pts),fill=col)
        if edge:self.line(pts+[pts[0]],edge,w)
    def fill(self,col,start,*v,edge=INK,w=2): self.shape(curve(start,*v),col,edge,w)
    def oval(self,x,y,a,b,col,edge=None,w=2):
        self.shape([(x+a*cos(i*PI/30),y+b*sin(i*PI/30)) for i in range(60)],col,edge,w)


def fish(p):
    p.fill('#89b4ac',(-12,0),(-2,-11,8,-3),(14,-8),(14,6),(8,3),(-2,11,-12,0),w=1.5)
    p.oval(-6,-1,1.3,1.3,INK); p.stroke('#487c7b',1,(-2,-5),(1,-1,-1,4))


def yarn(p):
    p.stroke('#a65c55',2.1,(-44,7),(-23,13,-28,1),(-30,-5,-33,0),(-34,10,-10,5))
    p.oval(0,0,14.5,13,'#cd7877','#874e52',1.9)
    for j in range(3):
        p.stroke('#f4b4a3',1.5,(-11+j*3,-7-j*1.6),(-9+j*3,0,4+j*2,9-j*.6))
    for j in range(3):p.stroke('#a65c60',1.3,(2+j*3,-10+j),(-2+j*2,-7,0+j*3,-3))


def disc(p):
    p.oval(0,0,21,6,'#70a9a4','#486d6a',2);p.oval(0,-2,19,4,'#a4cec3','#486d6a',1.35)
    p.stroke('#edbb77',1.6,(-13,-2),(-2,-5,11,-3))


def leaf(p,col='#739169'):
    p.fill(col,(0,0),(4,-8,14,-8),(11,-1,0,0),edge='#58775b',w=1.15)
    p.stroke('#acc099',.9,(2,-1),(9,-6))


def grove(p):
    for x,y,h,tilt in [(7,0,46,-12),(-2,0,68,-4)]:
        q=p.at(x,y,tilt); q.stroke('#6c8a63',4.8,(0,1),(1,-h/2,0,-h));q.stroke('#afc49a',1.3,(-1,-h+2),(0,-1))
        for j in (12,29,43,59):
            if j<h-2:q.line([(-2,-j),(2,-j-.2)],'#58785e',1.4)
        for j,k in [(h*.7,-1),(h*.85,1)]:
            q.line([(0,-j),(k*7,-j-5)],'#60805d',1.4);leaf(q.at(k*5,-j-3,0,k*.8,.8))


def shoot(p):
    p.fill('#beab6d',(-9,8),(-8,-2,3,-17),(2,-9,8,-2),(15,9,2,11),(-8,12,-9,8),w=1.5)
    for n in range(2):p.stroke('#8c7e51',1.4,(-6+2*n,6-8*n),(-1,4-7*n,5+n,-1-6*n))
    leaf(p.at(4,-11,-5,.53,.55))


def scarf(p,wind):
    p.fill('#649e99',(-15,-21),(-29,-15,-40,-23+wind),(-52,-28+wind,-59,-23+wind),(-54,-18+wind),(-59,-13+wind),(-48,-10+wind,-35,-14),(-23,-10,-14,-14))
    p.stroke('#b4d6c5',1.8,(-51,-21+wind),(-45,-21+wind,-40,-19+wind))
    p.fill('#8dbeb0',(-21,-25),(0,-18,22,-27),(25,-24,22,-18),(8,-11,-6,-9),(-19,-12,-21,-25))
    p.fill('#598f85',(-12,-17),(-17,-11,-12,-3),(-6,-6,0,-13),(-5,-18,-12,-17),w=1.6)


def eye(p,x,y,mood,cat=False):
    if mood in ('nap','joy','stretch','blink'):
        k=4 if mood in ('nap','blink') else -5
        p.stroke(INK,2.4,(x-4,y),(x,y+k,x+4,y-.4));return
    if cat:
        p.fill('#789182',(x-5,y),(x-1,y-6,x+5,y-1),(x+2,y+6,x-5,y),edge=INK,w=1.5)
        p.oval(x+.8,y-.2,1.6,3,INK)
    else:p.oval(x,y,3.3,4,'#39383a')
    p.oval(x-.8,y-1.5,1.1,1.1,'#fff9e7')


def mouth(p,x,y,mood):
    if mood in ('joy','stretch','sip'):
        p.fill('#79534c',(x-5,y),(x,y+2,x+5,y-.5),(x+4,y+9,x,y+8),(x-4,y+7,x-5,y),w=1.5)
        p.oval(x+.2,y+5.4,2.4,1.4,'#e9a49a')
    else:
        p.stroke(INK,1.7,(x-6,y+1),(x-2,y+5,x,y),(x+3,y+4,x+6,y-.4))


def cat_head(p,mood):
    # Asymmetric tabby cap, tufted cheek silhouette and the long whiskers of a mouser.
    p.fill(CREAM,(-34,-4),(-36,-19,-33,-42),(-29,-47,-13,-28),(0,-33,12,-28),(30,-43,35,-43),(38,-29,34,-12),(36,-2,41,2),(34,3),(38,8),(32,8),(33,20,12,25),(-12,32,-29,18),(-36,18),(-32,12),(-40,9),(-34,5),(-39,1),(-34,-4))
    p.fill('#e1a05c',(-32,-39),(-30,-42,-15,-25),(0,-29,9,-27),(4,-24,0,-17),(-2,-12,-2,-6),(-5,6,-16,8),(-28,8,-34,-1),(-31,-6,-33,-14),(-34,-25,-32,-39),edge=None)
    for side in [-1,1]:
        q=p.at(0,0,0,side,1);q.fill('#dc9990',(22,-25),(28,-35,32,-37),(33,-28,31,-17),(27,-21,22,-25),edge=None)
    for x,y in [(-19,-25),(-11,-27),(-3,-27)]:
        p.fill(RUST,(x,y),(x+5,y-2,x+4,y),(x+1,y+10,x-2,y+11),(x-1,y+5,x,y),edge=None)
    for side in (-1,1):
        eye(p,side*14,-2,mood,True);p.oval(side*22,9,4.6,2.1,'#e6b5a0')
        for n in range(2):p.stroke('#816b59',1.25,(side*21,10+3*n),(side*36,8+5*n,side*(44-n),7+8*n))
    p.fill('#cc8b82',(-4,6),(0,4,4,6),(3,9,.3,10),(-3,9,-4,6),w=1.3)
    mouth(p,0,12,mood)


def shiba_head(p,mood):
    # The round-tipped triangular ears are part of the silhouette, not stickers on a ball.
    p.fill(RED,(-37,4),(-38,-9,-31,-17),(-34,-29,-29,-42),(-27,-47,-12,-27),(0,-31,13,-27),(22,-43,29,-43),(35,-34,33,-16),(40,-8,40,5),(41,24,15,29),(-9,34,-29,22),(-38,17,-37,4))
    for side in (-1,1):
        q=p.at(0,0,0,side,1);q.fill('#915d50',(18,-26),(23,-36,28,-38),(30,-30,28,-20),(25,-23,18,-26),edge=None)
        q.oval(15,-12,5.6,3.2,'#fbe3b4')
    p.fill(CREAM,(-36,4),(-24,-2,-15,7),(-6,3,1,4),(10,4,16,7),(28,-2,38,4),(39,20,16,27),(-3,32,-25,21),(-34,16,-36,4),edge=None)
    for side in (-1,1):eye(p,side*14.5,-3,mood);p.oval(side*23,10,4.3,2,'#e9b199')
    p.fill('#4a4240',(-6,7),(0,4,6,7),(7,10,1,13),(-4,12,-6,7),w=1.2);p.oval(-1,7.2,1.9,.9,'#aca091');mouth(p,1,15,mood)


def panda_head(p,mood):
    for x,y in [(-27,-26),(29,-26)]:
        p.oval(x,y,13.5,14,BLACK,INK);p.oval(x,y-1,7,7,'#626164');p.stroke('#817c78',1.3,(x-6,y-3),(x-4,y-9,x+1,y-7))
    p.fill(IVORY,(-37,5),(-38,-19,-20,-28),(-7,-35,12,-31),(33,-29,37,-10),(47,13,27,24),(12,34,-11,29),(-37,25,-37,5))
    for side in (-1,1):
        q=p.at(side*15,-2,side*31);q.oval(0,0,8.5,12.3,BLACK)
        if mood in ('joy','nap','stretch','blink'):q.stroke('#f9ead1',1.8,(-3.7,0),(0,(3 if mood=='nap' else -3),3.8,0))
        else:
            q.oval(0,0,2.9,3.5,'#22282a');q.oval(-1,-1.7,1.3,1.4,'#fff8e7')
        p.oval(side*24,13,4.5,2,'#e7b8a4')
    p.fill(BLACK,(-5.4,8),(0,5.5,5.4,8),(5,11,0,13),(-5,11,-5.4,8),w=1.3);mouth(p,0,15,mood)
    p.stroke('#60805d',1.6,(21,-25),(26,-31,31,-37));leaf(p.at(24,-29,-12,.8,.7));leaf(p.at(26,-33,-100,.65,.65))


HEAD={'cat':cat_head,'shiba':shiba_head,'panda':panda_head}


def tail(p,k,s):
    if k=='cat':
        q=p.at(-19,18,4*s)
        stroke=curve((0,0),(-19,11,-34,-2),(-45,-13,-37,-29),(-30,-43,-36,-49))
        q.line(stroke,INK,13);q.line(stroke,'#dc9e59',9.8)
        for x,y,dx,dy in [(-19,3,2,-7),(-34,-5,5,-4),(-39,-18,7,1),(-35,-32,6,2)]:q.line([(x-2,y),(x+dx,y+dy)],RUST,3.1)
        q.stroke(CREAM,8.6,(-35,-43),(-34,-47,-36,-49))
    if k=='shiba':
        q=p.at(-22,5,4*s)
        q.fill('#e09b65',(8,16),(-19,25,-31,7),(-43,-11,-28,-24),(-14,-35,-4,-23),(2,-16,-5,-9),(-13,-3,-19,-9),(-19,4,-9,4),(3,4,8,16))
        q.fill(CREAM,(-29,-12),(-24,-27,-14,-24),(-4,-23,-7,-14),(-11,-9,-17,-10),(-13,-14,-17,-16),(-23,-20,-29,-12),edge=None)
    if k=='panda':p.oval(-26,13,8,7,'#e2ddc9',INK)


def torso(p,k):
    if k=='cat':
        p.fill('#e3ac6e',(-15,-26),(-3,-33,13,-26),(18,-14,18,-1),(25,6,24,17),(25,29,10,30),(-12,34,-24,25),(-31,17,-23,4),(-17,-8,-15,-26))
        p.fill(CREAM,(-10,-24),(3,-18,14,-24),(13,-8,18,4),(20,17,13,23),(2,30,-6,22),(-11,17,-9,4),(-8,-9,-10,-24),edge=None)
        for y in (3,11):p.stroke(RUST,2.6,(-21,y),(-17,y,-14,y+2))
        p.stroke('#6a9992',3.6,(-16,-17),(-1,-7,17,-18));fish(p.at(3,-7,13,.64,.62))
    elif k=='shiba':
        p.fill(RED,(-22,-24),(-6,-32,17,-24),(23,-20,23,-6),(35,15,25,25),(14,35,-8,30),(-34,31,-31,12),(-30,2,-25,-8),(-26,-17,-22,-24))
        p.fill(CREAM,(-13,-21),(2,-17,18,-23),(25,-5,18,14),(13,30,-3,26),(-16,23,-15,8),(-12,-4,-13,-21),edge=None)
    else:
        p.fill(IVORY,(-26,-20),(-13,-33,8,-28),(25,-27,29,-7),(36,7,32,20),(30,33,7,34),(-20,36,-30,25),(-39,13,-30,-4),(-30,-13,-26,-20))
        p.fill(BLACK,(-24,-21),(-15,-29,6,-28),(25,-26,28,-10),(18,-14,12,-5),(-2,2,-18,-6),(-23,-11,-30,-6),(-30,-15,-24,-21),edge=None)
        p.stroke('#c8c8af',1.8,(-26,16),(-24,24,-18,26))


def limb(p,k,root,mid,end,back=False,foot=False):
    ink=INK; col={'cat':'#c58c57' if back else '#e7af70','shiba':'#b57150' if back else RED,'panda':'#515354' if back else BLACK}[k]
    rad={'cat':6.5,'shiba':8,'panda':9}[k] + foot*1.2
    pts=curve(root,(*mid,*end));p.line(pts,ink,2*rad+2.6);p.line(pts,col,2*rad-1.1)
    x,y=end; paw=('#d7c4aa' if back else CREAM) if k!='panda' else col
    p.oval(x+foot*2,y,rad+foot*1.6,rad*.79,paw,ink,1.55)
    mark='#ad9a83' if k!='panda' else '#817c78'
    for n in (0,1):p.stroke(mark,1,(x-1+n*3,y+1),(x-1.5+n*3,y+3))


def porcelain(p):
    # High cistern, visible lever, ceramic lip, narrowing trap and pedestal foot.
    e='#637e83'; pale='#f3f6e9'; blue='#c4dfda'
    p.fill(blue,(24,-40),(50,-40),(53,-39,53,-35),(51,-7),(49,-4,44,-4),(24,-7),edge=e)
    p.fill(pale,(22,-43),(51,-43),(54,-42,54,-38),(53,-36,50,-36),(23,-36),(20,-37,22,-43),edge=e)
    p.line([(39,-30),(46,-30)],e,3)
    p.fill(pale,(-42,0),(31,-2),(31,12,14,19),(9,25,17,30),(18,34,14,35),(-18,35),(-23,34,-21,31),(-15,23,-19,17),(-39,14,-42,0),edge=e)
    p.fill(blue,(-45,-3),(-43,-8,-10,-8),(23,-9,32,-5),(37,-1,29,2),(-33,5,-43,1),(-46,0,-45,-3),edge=e)
    p.stroke('#9cbfbe',1.7,(-29,7),(-19,15,-9,15));p.line([(-12,30),(6,30)],'#b5cfca',2)


def cup(p):
    e='#476e77';p.oval(12,-1,7,7,'#90c5c8',e);p.oval(12.5,-1,3.1,3.2,'#c3e3de',e,1.2)
    p.fill('#87c3cd',(-14,-12),(11,-12),(10,9),(9,14,4,14),(-6,14),(-12,13,-12,9),(-14,-12),edge=e)
    p.oval(-1.5,-12,12.5,3.2,'#548ba1',e,1.6);p.stroke('#c1e9e6',1.3,(-9,-11.6),(-5,-13,0,-12.6))
    p.stroke('#d8f4e8',2.4,(-8,-5),(-7,3));p.line([(-3,9),(3,9)],'#5c9fac',1.5)


def ground(p):p.oval(127,210,39,3.2,(96,85,65,44))


def accent(p,x,y,angle=0):
    q=p.at(x,y,angle);q.fill('#f5d48c',(0,-5),(1,-.8,4.5,0),(1.1,1,0,5),(-1,1,-4.5,0),(-1,-1,0,-5),edge='#ad8960',w=1)


def quadruped(p,k,action,t,s,c,i):
    """Side-on gait and play-bow; body pitches independently of each of the four feet."""
    walking=action=='run'; pitch=3*c if walking else 10+4*c
    b=p.at(121,166-3*abs(s) if walking else 167,pitch)
    tail(b.at(-10,-3),k,s)
    for front,depth,phase in [(-1,1,PI),(1,1,0),(-1,0,0),(1,0,PI)]:
        # Far pair first, curved back and belly between far and near legs.
        if front==-1 and depth==0:
            b.fill('#e4ad6d' if k=='cat' else RED,(-36,-9),(-21,-22,6,-17),(20,-20,29,-24),(39,-21,37,-6),(39,6,27,11),(11,18,-1,13),(-13,23,-32,14),(-44,9,-36,-9))
            b.fill(CREAM,(0,11),(20,14,32,2),(32,12,21,13),(8,17,0,11),edge=None)
            if k=='cat':
                for j in range(3):b.stroke(RUST,3.2,(-26+7*j,-12-j%2*2),(-24+7*j,-8,-25+7*j,-4))
        x=front*(23 if k=='cat' else 22)+(3 if depth else 0)
        if walking:
            swing=cos(t+phase+(0.55 if front<0 else 0));lift=max(0,sin(t+phase));end=(x+19*swing,36-13*lift);mid=(x+front*-8+9*swing,23-5*lift)
        else:
            end=(x+(18+4*c if front>0 else -8),31 if front>0 else 39);mid=(x+6,25)
        limb(b,k,(x,5),mid,end,bool(depth),True)
    h=b.at(32,-24 if walking else -12,(-4+2*c if walking else -5),.92,.92)
    if k=='shiba':scarf(b.at(31,-1 if walking else 8,5,.83,.83),-4+3*s)
    HEAD[k](h,'joy' if walking else 'stretch')


def snooze(p,k,s,c):
    q=p.at(124,183+1.1*c,-4);tail(q.at(-9,-4,20,.82,.82),k,s)
    q.fill({'cat':'#e0a462','shiba':RED,'panda':IVORY}[k],(-40,8),(-53,-9,-34,-24),(-17,-37,11,-26),(27,-20,39,-4),(44,16,24,22),(-14,28,-35,19),(-41,18,-40,8))
    if k=='cat':
        for j in range(3):q.stroke(RUST,3.5,(-31+8*j,-23-j%2*2),(-30+8*j,-18,-32+8*j,-13))
    if k=='panda':q.oval(-26,11,17,11,BLACK,INK)
    if k=='shiba':scarf(q.at(17,5,-30,.85,.76),1)
    h=q.at(24,-3+1.1*s,13,.82,.82);HEAD[k](h,'nap');limb(q,k,(-8,13),(1,18),(16,18),False,True)
    for j in range(2):
        a=p.at(149+14*j+2*s,125-13*j-2*c,-11);r=6+j*2;a.line([(0,0),(r,0),(0,r),(r,r)],'#859da2',1.9)


def setpiece(p,k,action,s,c):
    if k=='panda':
        grove(p.at(65 if action!='sleep' else 54,205,0,.82,.82));shoot(p.at(189,204,4,.76,.76))
    elif k=='cat' and action not in ('run','offwork','toilet'):
        yarn(p.at(199 if action!='sleep' else 201,200,2*s,.8,.8))
    elif k=='shiba' and action not in ('run','offwork','toilet'):
        disc(p.at(196,205,-9,.85,.8))


def paper_grain():
    g=random.Random(94017);grain=Image.new('L',(256,256));grain.putdata([128+round(g.triangular(-7,7)) for _ in range(256*256)])
    return Image.merge('RGB',(grain,grain,grain))


GRAIN=paper_grain()


def render(k,a,i):
    buf=Image.new('RGBA',(256*S,256*S));p=Brush(ImageDraw.Draw(buf));t=2*PI*i/COUNTS[a];s,c=sin(t),cos(t); e=(1-c)/2
    if a!='toilet':ground(p)
    setpiece(p,k,a,s,c)
    if a in ('run','stretch') and k!='panda':quadruped(p,k,a,t,s,c,i)
    elif a=='sleep':snooze(p,k,s,c)
    else:
        x,y=128,169;pitch=0;sy=1;hx=0;hy=-40 if k=='cat' else -42;ha=-4 if k=='cat' else (3 if k=='shiba' else -3)
        mood='calm';wind=2*s;stand=not a=='toilet';lift=0
        feet=[(-16,34),(16,34)];knees=[(-20,24),(20,24)];hands=[(-19,8),(18,6)];elbows=[(-23,-3),(22,-5)]
        if a=='hello':
            ha+=4*s;hands[1]=(42+6*s,-38+5*c);elbows[1]=(34,-13);mood='joy';accent(p,183+3*s,112+2*c,12*s)
        elif a=='jump':
            y+=[3,-12,-33,-17,4][i];sy=[.92,1.03,.99,1.04,.9][i]; lift=[0,8,16,11,1][i];pitch=3*s
            mood='joy';hands=[(-30,-11-1.55*lift),(30,-12-1.6*lift)];elbows=[(-28,-7-lift),(29,-8-lift)]
            feet=[(-18-lift*.65,34-lift*.9),(18+lift*.7,34-lift)];wind+=lift*.5
        elif a=='shake':
            hx=5*s;ha+=17*s;pitch=-4*s;mood='blink';hands=[(-23-4*c,4),(25+4*c,3)];wind+=5*s
            for d in (-1,1):
                u=p.at(128+51*d,121+2*c,0,d,1);u.stroke('#b69576',1.9,(0,-6),(6,-2,3,6))
        elif a=='drink':
            lift=[0,.47,1,.88,.27][i];hx=2*lift;hy+=3*lift;ha=2+5*lift;mood='sip' if lift>.4 else 'calm'
            mx=24-20*lift;my=-2-15*lift;hands=[(-14+10*lift,5-11*lift),(mx+10,my+3)];elbows=[(-23,0),(28,-1-8*lift)]
        elif a=='toilet':
            porcelain(p.at(137,177));x=121;y=151+1.35*c;pitch=1.8*s;ha+=3*c;hx=-2
            feet=[(-30,42),(-4,43)];knees=[(-32,16),(-6,20)];hands=[(-22,14),(8,12)];mood='blink' if i in (4,5) else 'calm'
        elif a=='offwork':
            pitch=6*s;y-=9*e;mood='joy';ha+=3*c;wind-=6
            hands=[(-31,-17-8*c),(30,-20-10*s)];feet=[(-18,34-11*e),(18,34-5*e)];
            if k=='cat':fish(p.at(183+7*c,104-20*e,-21+20*s,1,1))
            if k=='shiba':disc(p.at(188+12*c,99-22*e,-17+8*s,.94,.94))
            if k=='panda':shoot(p.at(176+9*c,105-20*e,19*s))
            accent(p,75+c*3,113-5*s,16*s)
        elif a=='run':
            # A broad, rolling two-footed panda waddle with pendulum arms.
            x+=3*c;y-=3+3*abs(s);pitch=6*c;ha-=4*c;hx=2;feet=[(-14-17*c,34-13*max(0,s)),(16+16*c,34-13*max(0,-s))]
            knees=[(-17-7*c,24),(17+7*c,24)];hands=[(-23+10*c,3+7*c),(23-11*c,2-7*c)];mood='joy'
        elif a=='stretch':
            pitch=-5+3*c+3*s;ha-=4*s;y-=3*e;sy=1+.04*e;mood='stretch';hands=[(-36,-32-12*e+4*s),(35,-37-13*e-4*s)];elbows=[(-32,-18),(31,-23)]
        q=p.at(x,y,pitch,1,sy);tail(q,k,s)
        if stand:
            for j in (0,1):limb(q,k,(j*21-11,14),knees[j],feet[j],j==0,True)
        torso(q,k)
        if not stand:
            for j in (0,1):limb(q,k,(j*21-10,17),knees[j],feet[j],j==0,True)
        if k=='shiba':scarf(q.at(0,9),wind)
        for j in range(2):limb(q,k,(j*33-16,-16),elbows[j],hands[j],j==0)
        HEAD[k](q.at(hx,hy,ha),mood)
        if a=='drink':
            # The cup rim is lifted onto the lower lip, and the near paw wraps the handle.
            cup(q.at(mx,my,-3-16*lift));q.oval(mx+11,my+4,5.8,4.8,BLACK if k=='panda' else CREAM,INK,1.6)
    im=buf.resize((256,256),Image.Resampling.LANCZOS);alpha=im.getchannel('A')
    im=ImageChops.add(im.convert('RGB'),GRAIN,offset=-128).convert('RGBA');im.putalpha(alpha)
    # Clear hidden grain; transparent pixels should compress as empty space.
    im.paste((0,0,0,0),mask=alpha.point(lambda a: 255 if a==0 else 0));return im


if __name__=='__main__':
    for pet in HEAD:
        for action,n in COUNTS.items():
            dest=ROOT/pet/action;dest.mkdir(parents=True,exist_ok=True)
            for idx in range(n):render(pet,action,idx).save(dest/f'{idx:02d}.png')
        print(f'{pet}: {sum(COUNTS.values())} frames')
