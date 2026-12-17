"""Winnie-the-Pooh, a honey-coloured storybook bear. Run directly with Pillow."""
from math import cos, pi, sin, atan2, degrees, hypot
from pathlib import Path
import sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw
from draw_littleprince import Pen, S, path, COUNTS, commode

OUT = Path(__file__).resolve().parents[1] / 'pooh'
INK, FACE = '#765038', '#493b33'
FUR, SHADE, LIGHT = '#efba61', '#dba254', '#ffda8b'
RED, WINE, SEAM = '#cd5549', '#914940', '#f09673'


def fill(p, col, a, *segments, edge=INK, w=2.2):
    p.shape(path(a, *segments), col, edge, w)


def stroke(p, col, w, a, *segments):
    p.line(path(a, *segments), col, w)


def honey(p):
    # Thrown-stoneware crock, honey caught on the lip and a hand-lettered label.
    fill(p, '#a87a57', (-13,-11), (-14,-5,-18,0), (-23,19,-10,21),
         (0,24,12,20), (22,15,17,-1), (13,-6,13,-11))
    fill(p, '#f8dfab', (-16,1), (0,4,17,0), (18,8,15,13), (0,18,-16,12), (-18,7,-16,1), edge=None)
    p.oval(0,-11,16,4,'#dfab6b',INK,1.7); p.oval(0,-11,12.6,2.3,'#805237')
    fill(p, '#f6b841', (-12,-11), (-5,-13,4,-11), (12,-12,15,-10), (14,-8,11,-8), (10,-1,7,-3),
         (5,-5,6,-9), (4,-6,1,-9), (-5,-8,-12,-11), edge='#a36f37',w=1.1)
    q=p.at(-11,5,-3); col='#764833'
    for pts in [[(0,0),(0,6)],[(3.7,0),(3.7,6)],[(0,3),(3.7,3)],[(6,0),(6,4),(7,6),(9,5),(9,0)],
                [(11,6),(11,0),(14.4,6),(14.4,0)],[(16.5,6),(16.5,0),(20,6),(20,0)],[(22,0),(24,3),(26,0)],[(24,3),(24,6)]]:
        q.line(pts,col,1.04)


def bee(p, flap):
    p.at(-2,-4,-25).oval(0,0,2.7,4.2+flap,'#f4efda','#927f68',1)
    p.at(1,-4,23).oval(0,0,2.6,4.3-flap,'#e0f1ec','#927f68',1)
    p.oval(0,0,6.3,3.8,'#f7c55c',INK,1.4); p.oval(4.8,0,2.7,3.1,FACE)
    stroke(p,INK,1.8,(-2,-2.8),(0,-.5,-2,2.9))


def head(p, mood, glance, brow):
    for x,y,rot in [(-25,-27,-26),(23,-31,24)]:
        q=p.at(x,y,rot);q.oval(0,0,11.5,12.4,FUR,INK);q.oval(0,1,6.8,7.3,'#d89d5b');stroke(q,'#ffe0a0',1.8,(-6,-5),(-4,-10,2,-9))
    fill(p,FUR,(-30,-13),(-29,-31,-7,-32),(17,-37,27,-20),(31,-15,30,-7),
         (40,2,37,12),(35,26,11,29),(-14,34,-26,22),(-42,13,-33,-4),(-30,-8,-30,-13))
    fill(p,LIGHT,(-29,-8),(-29,-25,-11,-29),(-5,-31,2,-29),(-16,-26,-23,-11),(-27,-5,-29,-8),edge=None)
    f=p.at(glance,0)
    fill(f,'#f7c979',(-13,11),(-11,3,2,1),(21,-4,28,7),(34,18,21,23),(5,30,-7,23),(-14,20,-13,11),edge=None)
    for x,y in [(-10,-4),(17,-6)]:
        stroke(f,FACE,2.4,(x-4,y-8-brow),(x-1,y-12-brow,x+3,y-10-brow))
        if mood in ('sleep','joy','yawn','blink'):
            bend=4 if mood in ('sleep','blink') else -4
            stroke(f,FACE,2.25,(x-4,y+1),(x,y+bend,x+4,y+.5))
        else:
            f.oval(x,y+1,2.25,3.25,FACE); f.oval(x-.5,y-.25,.72,.8,'#fff7dd')
    f.oval(-20,11,5.8,2.5,'#e8a16e'); f.oval(28,9,3.8,2,'#e8a16e')
    fill(f,FACE,(1,3),(4,-1,13,0),(19,0,17,4),(14,9,9,9),(5,9,1,5),edge=FACE,w=1.3)
    stroke(f,'#a78564',1.6,(5,2),(8,1,11,1.4))
    if mood in ('joy','yawn'):
        fill(f,'#835345',(-4,14),(5,19,17,13),(16,24,7,23),(0,23,-4,14),edge=FACE,w=1.6)
        stroke(f,'#eda392',2.4,(5,21),(9,19,12,20))
    elif mood=='sip': f.oval(8,17,2.8,2.3,FACE)
    elif mood=='hmm': stroke(f,FACE,1.7,(4,18),(8,14,14,16))
    else:
        stroke(f,FACE,1.8,(-6,14),(3,24,17,14),(19,12,20,11));stroke(f,INK,1.1,(-8,15),(-8,13,-5,12))


def arm(p,x,y,end,back=False):
    # Independent shoulder and wrist: a loose short sleeve breaks over the arm.
    dx,dy=end[0]-x,end[1]-y; length=hypot(dx,dy);q=p.at(x,y,degrees(atan2(dy,dx))-90)
    fill(q,SHADE if back else FUR,(-6,0),(-9,length*.57,-7,length-1),(-6,length+7,1,length+7),
         (11,length+6,9,length-3),(7,length*.45,6,0))
    fill(q,'#b94e43' if back else RED,(-8,-1),(-8,-10,0,-10),(8,-10,9,-1),(10,7),(2,11,-9,8),(-8,-1),edge=WINE)
    stroke(q,SEAM,1.2,(-6,6),(0,8,6,6));stroke(q,'#ffe0a0',1.45,(4,length+2),(7,length,6,length-3))


def leg(p,x,y,knee,foot,back=False, tilt=0):
    pts=path((x,y),(*knee,*foot));p.line(pts,INK,17);p.line(pts,SHADE if back else FUR,13.5)
    q=p.at(*foot,tilt);q.oval(1,0,13.3,8.4,SHADE if back else FUR,INK,2)
    stroke(q,'#bc884d',1.3,(-5,5),(1,7,8,4))


def body(p):
    fill(p,FUR,(-20,-23),(-7,-34,12,-23),(21,-17,24,-3),(34,8,32,21),(30,38,9,38),
         (-13,41,-24,30),(-35,20,-28,4),(-23,-7,-20,-23))
    fill(p,SHADE,(-26,11),(-28,28,-11,33),(7,40,20,33),(6,41,-13,35),(-28,32,-27,20),edge=None)
    stroke(p,LIGHT,2.4,(20,12),(26,15,25,19));stroke(p,'#b98448',1.45,(9,26),(12,28,14,25))
    fill(p,RED,(-21,-23),(-1,-31,18,-24),(24,-17,23,-7),(26,-2,28,1),
         (9,11,-15,7),(-23,7,-27,4),(-25,-8,-25,-15),(-25,-20,-21,-23),edge=WINE)
    stroke(p,SEAM,1.4,(-20,3),(2,9,24,0));stroke(p,'#a8463f',1.4,(13,-9),(15,-6,22,-6))


def glass(p):
    col='#547d84';fill(p,'#d9eff0',(-10,-11),(11,-11),(9,10),(7,13,-7,12),(-9,11,-10,-11),edge=col,w=2)
    fill(p,'#88c7cf',(-8,-3),(-3,-4,1,-2),(6,0,9,-4),(7,10),(-6,10),edge=None)
    p.oval(.3,-10.5,10.5,2.7,'#f2fbef',col,1.5);stroke(p,'#fafff0',2,(-6,-6),(-5,4))


def render(action,i):
    im=Image.new('RGBA',(256*S,256*S)); canvas=Pen(ImageDraw.Draw(im));t=2*pi*i/COUNTS[action];s,c=sin(t),cos(t);e=(1-c)/2
    x,y,rot,sx,sy=131,153,0,1,1;hx,hy,ha,g,b=0,-49,-4,0,0;m='smile'
    aleft=(-27,10);aright=(24,9);left=((-16,36),(-16,47),-8);right=((14,34),(16,47),1)
    jar=(62,185,-6);fly=None; drink=None
    if action=='idle':
        ha=-7;aleft=(-26,8);aright=(18,12);fly=(177,77,-14)
    elif action=='hello':
        aleft=(-25,11);aright=(43+6*s,-36-8*c);ha=-5+4*s;b=2;m='joy' if i in (1,2) else 'smile';fly=(188+4*c,74+5*s,-12*s)
    elif action=='run':
        # Contact, passing, flight: the front foot passes behind the trunk midway.
        x+=3*s;y-=3+5*abs(s);rot=8;ha=-5+2*c;g=3;m='joy' if i in (1,5) else 'smile'
        left=((-13+18*c,32-5*max(c,0)),(-8+34*c,42-15*(1+s)/2),-22*c)
        right=((11-18*c,34-5*max(-c,0)),(9-34*c,42-15*(1-s)/2),22*c)
        aleft=(-26-13*c,-1-11*c);aright=(26+15*c,-3-12*c);jar=None;fly=(189+5*c,91+6*s,-12+7*s)
    elif action=='jump':
        up=[0,14,34,19,2][i];y+=3-up;sy=[.92,1.03,1,1.04,.9][i];rot=4*s;ha+=4*s;m='joy' if up>10 else 'hmm'
        aleft=(-29-up*.32,6-up);aright=(29+up*.32,4-up);left=((-19,35),(-22,48-up*.4),up*.6);right=((19,32),(22,47-up*.5),-up*.6)
    elif action=='shake':
        hx=6*s;ha=21*s;g=-2*s;b=2*e;rot=-3*s;m='blink' if i in (1,4) else 'hmm';aleft=(-27+2*s,8);aright=(25+2*s,9)
        for side in (-1,1):stroke(canvas.at(130+side*50,99,0,side,1),'#c49d78',1.8,(0,-7),(5,-3,4,3))
    elif action=='drink':
        lift=[0,.45,1,1,.35][i];hx=1+2*lift;hy+=3*lift;ha=-1-6*lift;g=1;m='sip' if i!=3 else 'blink'
        # Top left rim meets the muzzle, then the tumbler tips during the swallow.
        dx,dy=29-12*lift,3-22*lift;drink=(dx,dy,4+19*lift+3*s);aright=(dx+8,dy+4);aleft=(-25+9*lift,11-4*lift)
    elif action=='sleep':
        x,y,rot=132,177,-70+1.6*s;hy+=2*c;ha=-14;b=-2;m='sleep';aleft=(-9,-3);aright=(7,5);left=((-16,34),(-6,41),-23);right=((14,35),(22,42),-14);jar=(52,187,-8)
        for j in range(2):
            q=canvas.at(73+15*j+2*c,130-13*j-3*s,-12);k=5+3*j;q.line([(0,0),(k,0),(-1,k),(k,k)],'#789397',2.2)
    elif action=='stretch':
        lift=[0,12,23,9][i];sy=1+.055*e;rot=-5*s;ha=-10+4*s;m='yawn';aleft=(-39-lift*.07,-23-lift);aright=(37+lift*.07,-26-lift);b=2
    elif action=='toilet':
        commode(canvas);x,y=122,152+1.3*c;rot=-4+2*s;sx=-1;sy=.8;hy=-46;ha=2+5*s;g=2;b=1+2*c
        left=((12,30),(11,55),0);right=((35,29),(38,54+3*s),-5+5*s)
        aleft=(-22,12);aright=(27,14+2*c);m='hmm' if i<4 else ('blink' if i==4 else 'smile');jar=None
    elif action=='offwork':
        y-=7*e;rot=5*s;ha=-8+4*c;m='joy';aleft=(-34,-12-6*c);aright=(31,-4+3*s)
        left=((-16,34),(-21,46-9*e),12*e);right=((16,35),(18,47),4);jar=None;fly=(188+10*c,82+7*s,-10+13*s)
    if action!='toilet':canvas.oval(130,205,33-2*e,3,(94,74,43,39))
    if jar:honey(canvas.at(*jar))
    if fly:bee(canvas.at(*fly),s)
    p=canvas.at(x,y,rot,sx,sy)
    if action!='toilet':leg(p,11,22,*right[:2],True,right[2]);leg(p,-11,22,*left[:2],False,left[2])
    arm(p,-17,-17,aleft,True);body(p)
    if action=='toilet':leg(p,9,25,*left[:2],True,left[2]);leg(p,14,25,*right[:2],False,right[2])
    head(p.at(hx,hy,ha,1,1.18 if action=='toilet' else 1),m,g,b)
    arm(p,20,-16,aright)
    if drink:
        glass(p.at(*drink));p.at(drink[0]+8,drink[1]+4,-18).oval(0,0,5,4.3,FUR,INK,1.5)
    if action=='offwork':
        honey(p.at(29,2+3*s,-10+2*s,.81,.81));p.at(36,1+3*s).oval(0,0,5.5,4.5,FUR,INK,1.5)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for action,n in COUNTS.items():
        (OUT/action).mkdir(exist_ok=True,parents=True)
        for i in range(n):render(action,i).save(OUT/action/f'{i:02}.png', optimize=True)
