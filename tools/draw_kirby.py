"""Paint Kirby and a travelling little comet. Python 3 + Pillow, no assets.

Run from any directory. The only output is kirby/<action>/NN.png.
"""
from math import cos, sin, pi, radians
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / 'kirby'
COUNTS = dict(idle=1, hello=5, jump=5, run=8, shake=5, drink=5,
              sleep=5, stretch=4, toilet=10, offwork=8)
S = 4
INK, PINK, SHADE = '#794954', '#ffbcb9', '#e8899c'
LIGHT, SHOE, SOLE, EYE = '#ffdbcc', '#d94a63', '#ab3657', '#293347'
GOLD, HONEY, SEA = '#ffdc7e', '#987144', '#599993'


def path(start, *segments):
    """Connected quadratic ink strokes in the painter's local coordinates."""
    pts = [start]
    for seg in segments:
        if len(seg) == 2:
            pts.append(seg)
        else:
            x,y = pts[-1]; cx,cy,X,Y = seg
            for i in range(1,19):
                t = i/18; u = 1-t
                pts.append((u*u*x+2*u*t*cx+t*t*X, u*u*y+2*u*t*cy+t*t*Y))
    return pts


class Pen:
    def __init__(self, draw, transform=lambda x,y: (x,y)):
        self.draw, self.transform = draw, transform

    def at(self,x,y,angle=0,sx=1,sy=1):
        a = radians(angle)
        return Pen(self.draw, lambda u,v: self.transform(
            x+sx*u*cos(a)-sy*v*sin(a), y+sx*u*sin(a)+sy*v*cos(a)))

    def coords(self,pts):
        return [(round(x*S),round(y*S)) for x,y in (self.transform(*pt) for pt in pts)]

    def line(self,pts,color=INK,w=2.35):
        points = self.coords(pts); width = max(1,round(w*S))
        self.draw.line(points,fill=color,width=width,joint='curve')
        for x,y in [points[0],points[-1]]:
            self.draw.ellipse((x-width//2,y-width//2,x+width//2,y+width//2),fill=color)

    def shape(self,pts,fill,edge=INK,w=2.35):
        self.draw.polygon(self.coords(pts),fill=fill)
        if edge: self.line(pts+pts[:1],edge,w)

    def oval(self,x,y,rx,ry,fill,edge=None,w=2):
        self.shape([(x+rx*cos(i*pi/48),y+ry*sin(i*pi/48)) for i in range(96)],fill,edge,w)


def glint(p,x,y,r):
    p.shape(path((x,y-r),(x+.15*r,y-.12*r,x+.74*r,y),(x+.1*r,y+.16*r,x,y+r),
                 (x-.12*r,y+.12*r,x-.74*r,y),(x-.12*r,y-.15*r,x,y-r)),GOLD,None)


def star(p,x,y,r,angle=0,friend=True):
    # A rounded star like a little cut-paper figure, with a teal comet tail.
    q = p.at(x,y,angle,r/17,r/17)
    if friend:
        q.shape(path((-8,4),(-16,9,-24,2),(-23,7,-21,10),(-30,11),
                     (-19,18,-8,10)), '#91c9bc', SEA, max(1,r*.09))
    q.shape(path((-2,-14),(0,-21,3,-14),(7,-7),(16,-6),(21,-6,16,-1),
                 (10,5),(12,14),(13,19,8,16),(0,12),(-8,16),(-13,19,-12,13),
                 (-10,5),(-17,-1),(-21,-5,-16,-6),(-6,-7),(-2,-14)),GOLD,HONEY,max(1.2,r*.13))
    q.line(path((-9,-4),(-4,-4,-1,-10)),'#fff1ad',max(1,r*.12))
    if friend:
        for side in [-1,1]: q.oval(side*3.5,2,1.35,2.05,INK)
        q.oval(0,5,1,.85,'#c88966')


def shoe(p,x,y,angle,side,back=False,scale=1):
    q=p.at(x,y,angle,side*scale,scale)
    # Heel dips underneath the round body; the cherry toe turns upwards.
    q.shape(path((-18,2),(-19,-9,-11,-14),(-3,-18,8,-15),(24,-12,30,-3),
                 (37,9,26,13),(13,18,-6,14),(-18,13,-18,2)),SOLE)
    q.shape(path((-16,0),(-16,-9,-9,-13),(5,-19,22,-7),(29,-3,30,3),
                 (26,10,12,10),(-13,11,-16,0)), '#c44a67' if back else SHOE,None)
    q.line(path((15,-7),(20,-5,23,-2)), '#fb9b9b',2.7)


def arm(p,side,angle,scale=1):
    q=p.at(side*47,3,angle*side,side*scale,scale)
    pts=path((-3,-11),(9,-19,23,-14),(37,-9,37,1),(35,12,17,14),(7,15,-3,9))
    q.shape(pts,PINK,None)
    q.shape(path((36,-1),(36,8,21,10),(12,12,7,10),(15,16,26,11),(36,8,36,-1)),SHADE,None)
    q.line(pts,INK,2.6)


def body(p):
    shape=path((-57,12),(-66,-12,-47,-38),(-32,-58,-7,-60),
               (20,-65,42,-46),(59,-31,61,-5),(66,25,43,44),
               (21,65,-13,56),(-47,53,-57,12))
    p.shape(shape,SHADE,INK,3)
    p.shape(path((-57,10),(-62,-16,-44,-38),(-28,-59,-3,-58),
                 (25,-61,43,-42),(59,-23,58,-2),(51,33,23,44),
                 (-7,53,-31,37),(-51,26,-57,10)), PINK,None)
    # Two broken pools of warm wash, rather than a concentric highlight.
    p.shape(path((-44,-34),(-31,-56,-7,-53),(-.5,-52,-7,-49),
                 (-24,-45,-32,-38),(-45,-28,-44,-34)),LIGHT,None)
    p.oval(-46,-26,2.1,2.8,'#ffddd1')
    p.line(path((17,48),(30,46,40,36)), '#f3a1a8',2)


def face(p,mood,look=0):
    for side in [-1,1]:
        x=side*14.2; q=p.at(x,-8,side*3)
        if mood in ('sleep','yawn','glee'):
            bend=5 if mood=='sleep' else -7
            q.line(path((-6,2),(0,2+bend,6,2)),EYE,3)
        else:
            q.oval(0,0,7.5,15.4,EYE)
            q.oval(.2,6,5.1,7,'#447bb3'); q.oval(.3,9,4,3.6,'#72c4db')
            q.oval(-1.3+look,-7,3.9,5.5,'#fffaf4'); q.oval(2.7,1,1.05,1.15,'#bfdedf')
        blush=p.at(side*32,9,side*8)
        blush.oval(0,0,10,5.4,'#ec8894')
        for n in [-2,2]: blush.line([(n-.6,1),(n+.7,-1.2)],'#ffc5b6',1.35)
    if mood in ('happy','glee'):
        p.shape(path((-9,13),(-1,16,9,12),(8,29,0,28),(-8,27,-9,13)), '#9f4459',INK,1.8)
        p.oval(.4,23,4.8,2.6,'#f79c9d')
    elif mood in ('sleep','sip','yawn','ooh'):
        p.oval(1,16,5.8 if mood=='yawn' else 3.6,8 if mood=='yawn' else 4,'#98475c',INK,1.5)
    else:
        p.line(path((-7,14),(-1,23,8,13)),INK,2.7)


def cup(p,lift,tilt):
    x,y=22-17*lift,32-15*lift
    # The presenting arm folds *into* the handle rather than leaving a spare hand.
    pts=path((50,0),(65,6,59,18),(53,25,x+16,y+7),(x+6,y+8,x+8,y-1),
             (x+9,y-6,x+17,y-7),(49,12,50,7))
    p.shape(pts,PINK,None); p.line(pts,INK,2.5)
    q=p.at(x,y,-10+13*lift+tilt)
    rim='#496e70'
    q.oval(17,-1,9,9,'#a4cebd',rim,2.6); q.oval(18,-1,3.5,4,PINK,rim,1.4)
    q.shape(path((-16,-10),(15,-10),(15,8,10,13),(2,18,-10,13),(-15,11,-16,-10)), '#84bdb4',rim,2.6)
    q.oval(0,-10,15.5,4.2,'#ffebbe',rim,1.8); q.oval(0,-9.5,12.5,2.1,'#689fa9')
    q.line(path((-11,-4),(-11,2,-9,5)),'#d9ece0',2.5); glint(q,1,3,4.4)
    q.oval(19,6,7,5.5,PINK,INK,1.9)


def commode(p):
    q=p.at(139,180); rim='#547b81'; china='#f6f1df'
    q.shape(path((17,-42),(51,-42),(55,-40,55,-33),(53,-3),(18,-2)), '#c3dcd4',rim,2.6)
    q.shape(path((17,-46),(52,-46),(58,-46,56,-40),(54,-38,49,-38),(17,-38),(11,-39,13,-44)),china,rim,2.4)
    q.line([(39,-32),(47,-32)],rim,3.5)
    q.shape(path((-39,0),(38,0),(37,15,18,21),(16,26,20,31),(27,37,20,39),
                 (-17,39),(-23,38,-18,30),(-12,21,-16,20),(-37,17,-39,0)),china,rim,2.7)
    q.shape(path((11,19),(26,16,31,7),(19,13,6,15),(2,21,0,27),(1,31,9,32),(4,26,11,19)), '#c3dcd4',None)
    q.oval(-1,-.5,41,6.4,'#a5c5bf',rim,2.4)
    q.line([(-12,35),(14,35)],'#b0c7bf',2)


def render(action,i):
    im=Image.new('RGBA',(256*S,256*S)); page=Pen(ImageDraw.Draw(im))
    t=2*pi*i/COUNTS[action]; s,c=sin(t),cos(t); h=(1-c)/2
    x,y,a,sx,sy=122,146,-6,1,1
    l,r=23,-26; feet=[(-32,46,-13,-1),(34,47,15,1)]
    glance,fy=3,-3; mood='smile'; comet=None
    if action=='idle': comet=(201,108,14,-13)
    elif action=='hello':
        a=-10+4*s; y-=3*h; l=24; r=-63-22*s; mood='happy'; glance=4
        comet=(207+4*c,76+5*s,12,14*s)
    elif action=='jump':
        y=[153,124,93,120,155][i]; sy=[.8,1.04,1.04,1.09,.77][i]; sx=2-sy
        a=[-4,-11,-14,6,8][i]; l=[28,-30,-65,-48,24][i]; r=l-6; mood='happy'
        feet=[(-28,46,-23-17*h,-1),(30,44,21-31*h,1)]
        comet=(199-10*h,141-56*h,12,12-20*h)
    elif action=='run':
        # Alternating contact / passing poses. Both toes point down the path;
        # far shoe crosses behind Kirby, near shoe clears the belly on each pass.
        y=145-6*abs(s); x=122+4*s; a=9+3*c; glance=13; l=15+46*s; r=21-48*s
        feet=[(-12-48*s,48-18*max(0,-c),-8+32*s,1),
              (9+47*s,54-18*max(0,c),-7-37*s,1)]
        mood='happy'; comet=(42+4*c,146-10*s,10,-12+11*s)
    elif action=='shake':
        a=17*s; x=125+5*s; glance=13*s; l=10+16*c; r=10-16*c; mood='ooh'
        for d in [-1,1]:
            q=page.at(126+90*d,136,0,d,1); q.line(path((0,-8),(6,0,1,8)),'#c2878f',2.4)
    elif action=='drink':
        x=129; a=-5-6*h+2*s; l=36; r=52; glance=4; mood='sip'
    elif action=='sleep':
        x=119; y=162+1.6*c; a=-12+s; sy=.61+.03*c; sx=1.10; l=26; r=15; mood='sleep'
        comet=(190+2*s,175,12,-19+3*c)
        for j in range(2):
            q=page.at(164+j*15+2*s,110-j*15-3*h,-12); n=7+j*3
            q.line([(0,0),(n,0),(0,n),(n,n)],'#64979b',2.5)
    elif action=='stretch':
        a=-9+9*s; l=-34-48*h; r=-37-44*h; sy=1+.13*h; sx=1-.10*h; y-=6*h; mood='yawn'
        feet=[(-37,47,-20,-1),(36,47,14,1)]
    elif action=='toilet':
        x=113; y=142+1.8*c; a=-5+2*s; sx=.81; sy=.71; l=20+7*s; r=43-7*s
        glance=-9; fy=0; mood='sip'; feet=[(-40,49,-20,-1),(-7,57,-6,-1)]
    elif action=='offwork':
        # Catch the comet! Kirby surfs home on a larger shooting star.
        x=137+7*s; y=121-10*h; a=-14+8*s; l=-32+16*s; r=-53-12*c; mood='glee'
        feet=[(-31,46,-20,-1),(32,47,14,1)]
    page.oval(128,218,42-(146-y)*.28,3.1,(114,84,85,52))
    if action=='toilet': commode(page)
    if action=='offwork':
        q=page.at(x-3,y+58,-8+3*s)
        q.shape(path((-5,-9),(-41,-14,-83,-3),(-68,-1),(-91,11),(-48,4,-68,17),
                     (-29,15,0,6)), '#efb477','#aa795b',1.8)
        q.line(path((-66,8),(-41,0,-17,2)),'#ffe0a0',3.5)
        star(q,8,0,26,14); glint(q,-99,18,5)
    if comet:
        cx,cy,cr,ca=comet; star(page,cx,cy,cr,ca)
        if action not in ('sleep','run'):
            glint(page,cx+cr+5,cy-10,4.6); page.oval(cx+cr+1,cy-18,1.5,1.5,'#dc9f67')
    p=page.at(x,y,a,sx,sy)
    shoe(p,*feet[0],back=True); shoe(p,*feet[1]); body(p); arm(p,-1,l)
    if action!='drink': arm(p,1,r)
    face(p.at(glance,fy),mood,look=.65 if glance>3 else -.2)
    if action=='drink': cup(p,h,4*s)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for action,count in COUNTS.items():
        dest=OUT/action; dest.mkdir(parents=True,exist_ok=True)
        for i in range(count): render(action,i).save(dest/f'{i:02d}.png')
