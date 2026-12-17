"""Draw the little prince sprite set. Run with Python 3 + Pillow from any directory.

All shapes are drawn here; no fonts, reference assets or network are required.
"""
from math import cos, sin, pi, radians
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / 'littleprince'
COUNTS = dict(idle=1, hello=5, jump=5, run=8, shake=5, drink=5,
              sleep=5, stretch=4, toilet=10, offwork=8)
S = 4
INK = '#63504a'
SKIN, BLUSH, HAIR = '#ffe5ca', '#f2b3a2', '#f1bd64'
GREEN, DARK, PALE = '#80b6a9', '#528e82', '#c5e1cc'
GOLD, YELLOW, BROWN = '#d9984c', '#ffda84', '#a26f58'


class Pen:
    def __init__(self, draw, transform=lambda x, y: (x, y)):
        self.d, self.transform = draw, transform

    def at(self, x, y, angle=0, sx=1, sy=1):
        a = radians(angle)
        return Pen(self.d, lambda u, v: self.transform(x+sx*u*cos(a)-sy*v*sin(a),
                                                       y+sx*u*sin(a)+sy*v*cos(a)))

    def coords(self, pts):
        return [(round(X*S),round(Y*S)) for X,Y in (self.transform(*p) for p in pts)]

    def line(self, pts, color=INK, w=2.25):
        pts = self.coords(pts)
        width = round(w*S)
        self.d.line(pts, fill=color, width=width, joint='curve')
        for x,y in (pts[0],pts[-1]):
            self.d.ellipse((x-width//2,y-width//2,x+width//2,y+width//2),fill=color)

    def shape(self, pts, fill, edge=INK, w=2.25):
        self.d.polygon(self.coords(pts),fill=fill)
        if edge:
            self.line(pts+[pts[0]],edge,w)

    def oval(self,x,y,rx,ry,fill,edge=None,w=2.25):
        self.shape([(x+rx*cos(i*pi/40),y+ry*sin(i*pi/40)) for i in range(80)],fill,edge,w)


def path(start,*segments):
    """A tiny path vocabulary: straight vertices or quadratic control + end."""
    pts = [start]
    for seg in segments:
        if len(seg)==2:
            pts.append(seg)
        else:
            (x,y),(cx,cy,X,Y) = pts[-1],seg
            for i in range(1,19):
                t=i/18; u=1-t
                pts.append((u*u*x+2*u*t*cx+t*t*X,u*u*y+2*u*t*cy+t*t*Y))
    return pts


def star(p,x,y,r,a=0):
    q=p.at(x,y,a)
    q.shape([(k*cos((i/5-.5)*pi),k*sin((i/5-.5)*pi))
             for i,k in enumerate([r,r*.47]*5)],YELLOW,'#9d7039',1.5)


def head(p, mood, glance):
    # Tumbled, wind-combed locks, an asymmetrical part and a small freckled face.
    p.oval(-29,2,6.6,7.5,SKIN,INK)
    p.oval(30,1,5.7,7.2,SKIN,INK)
    p.shape(path((-31,-8),(-32,-32,0,-33),(31,-35,32,-8),(34,20,9,25),
                 (-17,34,-28,14),(-32,8,-31,-8)),SKIN)
    # Round windblown waves, with a single cowlick instead of a saw-tooth outline.
    p.shape(path((-30,6),(-40,0,-33,-11),(-40,-22,-25,-29),(-23,-42,-10,-36),
                 (-2,-47,8,-42),(2,-41,3,-36),(25,-45,29,-29),(41,-23,32,-12),
                 (37,-3,30,4),(25,0,24,-11),(18,-5,12,-7),(19,-13,16,-19),
                 (7,-4,-6,-8),(-1,-12,-1,-17),(-11,-5,-21,-8),(-22,3,-30,6)),HAIR)
    p.shape(path((-30,-22),(-26,-34,-15,-31),(-8,-31,-6,-33),(-13,-23,-21,-23),
                 (-27,-22,-30,-18)), '#ffdc91',None)
    p.line(path((5,-30),(13,-36,20,-31)), '#ffe2a1',2.5)
    f=p.at(glance,0)
    for side in [-1,1]:
        x=side*11
        if mood in ('sleep','glee','stretch'):
            bend=3.3 if mood=='sleep' else -4.5
            f.line(path((x-3,4),(x,4+bend,x+3.3,4)),INK,2.2)
        else:
            f.line(path((x-3,-2),(x,-3.3,x+2,-2.5)),'#a68267',1.3)
            f.oval(x,4,2.4,3.2,INK)
            f.oval(x-.4,2,1.0,1.05,'#fff7df')
        f.oval(side*18,10,5,2.8,BLUSH)
        for k in range(2):
            f.oval(side*(18+k*3),9+k%2,.7,.7,'#bd7c63')
    if mood in ('sip','stretch'):
        f.oval(1,15,2.8 if mood=='sip' else 4,2.4 if mood=='sip' else 5,INK)
    elif mood=='glee':
        f.shape(path((-4,14),(2,16,7,13),(6,24,-4,14)),'#bc755e',INK,1.5)
    else:
        f.line(path((-3,15),(1,18.5,5,14.5)),INK,1.7)


def limb(p, shoulder, elbow, hand, color):
    pts=[shoulder,elbow,hand]
    p.line(pts,INK,13.5); p.line(pts,color,9.5)
    p.oval(*hand,5.4,5.8,SKIN,INK,1.8)


def leg(p, hip, knee, ankle, facing=1, back=False, tilt=0):
    pts=[hip,knee,ankle]
    p.line(pts,INK,13.5); p.line(pts,'#6e8378' if back else '#9eb7a0',9.4)
    q=p.at(*ankle,tilt,facing,1)
    q.shape(path((-5,-5),(4,-5),(6,-2),(13,-2,14,3),(15,6,9,6),
                 (-4,6),(-7,6,-6,2)), '#7c594c' if back else BROWN)
    q.line([(-3,3),(10,3)],'#dbab75',1.5)


def coat(p, seated):
    y=19 if seated else 26
    if seated:
        silhouette=path((-11,-19),(1,-23,13,-18),(18,-15,19,-6),(19,6,21,16),
                        (17,22,5,21),(-10,20,-23,17),(-27,16,-29,13),
                        (-28,9,-21,8),(-15,7,-15,1),(-17,-15,-11,-19))
    else:
        silhouette=path((-11,-19),(1,-23,13,-18),(18,-15,19,-6),(18,4,24,y-2),
                        (13,y+4,2,y),(-4,y-3),(-16,y+6,-25,y+1),(-17,5,-17,-6),
                        (-18,-15,-11,-19))
    p.shape(silhouette,GREEN)
    p.shape(path((-15,-9),(-12,8,-18,y-2),(-12,y+1,-5,y-3),(-2,-5)),DARK,None)
    p.line(path((5,-12),(3,5,6,y-2)), '#3e8069',1.7)
    p.line([(-17,y-3),(-8,y-5)],PALE,1.8)
    for y0 in [-2,7]: p.oval(7,y0,1.8,1.8,YELLOW,'#815f3a',.9)
    star(p,-7,-9,4.8)


def scarf_tail(p, flutter):
    p.shape(path((-9,-19),(-23,-15,-34,-23),(-45,-30,-57,-23+flutter),
                 (-51,-17+flutter),(-58,-12+flutter),(-48,-14+flutter,-37,-12),
                 (-23,-5,-9,-12)),YELLOW)
    p.line(path((-34,-19),(-45,-22,-51,-19+flutter)),GOLD,1.8)


def commode(p):
    q=p.at(134,183); rim='#567b89'; china='#edf9f5'
    q.shape(path((21,-36),(47,-36),(48,-34,48,-4),(47,0,42,0),(21,-1)), '#cfebeb',rim)
    q.shape(path((19,-38),(48,-38),(52,-37,50,-33),(20,-33),(17,-34,19,-38)),china,rim)
    q.line([(37,-28),(43,-28)],rim,2.8)
    q.shape(path((-33,0),(34,0),(33,12,14,18),(13,24,19,31),
                 (18,34,13,34),(-14,34),(-22,33,-18,28),(-12,20,-14,17),
                 (-31,14,-33,0)),china,rim)
    q.shape(path((-37,-2),(-33,-6,0,-6),(29,-6,37,-3),(39,2,32,4),
                 (-26,5),(-36,5,-37,-2)),'#c4e2e1',rim)
    q.line([(0,30),(12,30)],'#abcfd0',2)


def cup(p,x,y,a):
    q=p.at(x,y,a); edge='#3e7180'
    q.oval(11,0,7,7,'#a7e3ea',edge)
    q.oval(13,0,2.8,2.9,'#fff4ce',edge,1)
    q.shape(path((-12,-9),(11,-9),(10,8),(10,12,5,12),(-7,12),(-11,11,-11,7)),
            '#8cd1d8',edge)
    q.oval(-.5,-9,11.4,2.8,'#457a88',edge,1.5)
    q.line([(-7,-4),(-7,3)],'#e4faf1',2.4)


def rose(p, breeze):
    # Clear glass: leave the centre empty so the red petals stay bright at menu size.
    rim='#83a9ae'; q=p.at(0,-1,2*breeze)
    p.line(path((-17,18),(-18,7,-16,-12),(-16,-26,0,-28),(15,-29,17,-12),
                (19,4,17,18)),rim,2.1)
    p.line(path((-12,-11),(-12,-21,-5,-23)),'#fffaf0',2.8)
    q.line(path((0,17),(3,7,-1,-8)),'#587f68',2.8)
    for side,y in [(-1,7),(1,2)]:
        q.shape(path((0,y+4),(side*8,y+2,side*11,y-5),(side*4,y-6,0,y+4)),
                '#83af86','#5a826d',1.1)
    q.shape(path((-1,-5),(-11,-6,-11,-15),(-8,-22,-3,-18),(2,-25,6,-19),
                 (14,-19,10,-11),(7,-4,-1,-5)),'#cd5269','#964254',1.6)
    q.shape(path((-8,-16),(-1,-12,2,-18),(7,-20,8,-16),(5,-10,0,-9)), '#f78d93',None)
    q.line(path((-7,-16),(-2,-21,3,-17),(4,-14,0,-13),(-4,-14,-2,-16)), '#ac425c',1.3)
    p.oval(0,19,20,4,'#bf9870','#846d5a',1.6)


def fox(p, beat, running, sleepy):
    fur,edge,cream='#d7824c','#845743','#fff0d8'
    # The asymmetric white-tipped brush is separate from the ears and muzzle.
    p.shape(path((1,15),(12,18,21,9),(27,3,25,-5),(40,4,34,14),(27,29,6,23)),fur,edge,1.9)
    p.shape(path((25,-4),(37,4,33,13),(31,9),(28,11),(28,6),(25,7)),cream,None)
    p.oval(2,10,13,15,fur,edge,1.9)
    p.shape(path((-8,0),(0,5,7,2),(6,16,0,19),(-5,13,-8,0)),cream,None)
    for x,k in [(-5,1),(6,-1)]:
        p.oval(x+beat*k*3*running,23-abs(beat)*running*2,5,2.8,edge)
    h=p.at(-3,-7,(-6 if sleepy else -3)+4*beat)
    h.shape(path((-15,-1),(-18,-22),(-7,-16,-5,-11),(1,-13,7,-11),
                 (14,-21,18,-24),(19,-11,16,-2),(17,6,1,14),(-12,11,-15,-1)),fur,edge,2)
    for side in [-1,1]:
        h.shape([(side*10,-11),(side*16,-18),(side*14,-8)],'#ae6553',None)
    h.shape(path((-15,0),(-7,0,1,8),(10,0,16,-2),(14,8,1,13),(-10,9,-15,0)),cream,None)
    for x in [-7,8]:
        if sleepy: h.line(path((x-2,0),(x,3,x+2,0)),edge,1.4)
        else: h.oval(x,0,1.6,2.2,'#493e3c')
    h.oval(1,8,2.9,2,'#493e3c')


def render(action, i):
    im=Image.new('RGBA',(256*S,256*S)); screen=Pen(ImageDraw.Draw(im))
    t=2*pi*i/COUNTS[action]; s,c=sin(t),cos(t); e=(1-c)/2
    x,y,angle=127,151,0; sx=sy=1; hx=ha=look=0; hy=-47
    mood='smile'; flutter=0; seated=action=='toilet'
    rear=((12,33),(12,49),1,0); near=((-13,35),(-15,49),-1,0)
    armL=((-22,-2),(-25,11)); armR=((21,-1),(25,10))
    if action=='run':
        x+=2*c; y-=3+4*abs(s); angle=7; hx=3; ha=-4; look=4; flutter=-7+5*c
        # Two complete opposite swing arcs: lead knee extends while the trailing heel lifts.
        rear=((10-15*c,29-6*max(-c,0)),(6-32*c,45-14*(1-s)/2),1,18*c)
        near=((-1+18*c,30-6*max(c,0)),(-4+34*c,45-14*(1+s)/2),1,-16*c)
        armL=((-23-7*c,-2),(-20-17*c,-7-11*c)); armR=((23+5*c,-3),(23+16*c,-9+10*c))
    elif action=='hello':
        ha=-6+3*s; armR=((25,-17),(35+5*s,-43+5*c)); flutter=3*s
        star(screen,183+3*s,105+3*c,5+s,16*s)
    elif action=='jump':
        y+=[5,-8,-29,-15,6][i]; sy=[.91,1.03,1,1.04,.89][i]; angle=3*s
        lift=[0,7,17,10,0][i]; mood='glee'; armL=((-24,-7-lift),(-29,-5-2*lift)); armR=((22,-7-lift),(31,-6-2*lift))
        rear=((16,32),(19,48-lift),1,-lift); near=((-17,33),(-22,48-lift),-1,lift); flutter=lift*.4
    elif action=='shake':
        hx=6*s; ha=16*s; look=4*s; angle=-3*s; flutter=5*s
        for side in [-1,1]:
            q=screen.at(x+side*53,100,0,side,1); q.line(path((0,-5),(5,-1,3,6)), '#cb9e65',2.4)
    elif action=='drink':
        lift=[0,.5,1,1,.38][i]; hy+=3*lift; ha=2+3*lift; look=3; mood='sip'
        mx=28-18*lift; my=-3-16*lift; armR=((30,1-7*lift),(mx+10,my+2)); armL=((-19,2),(-6,-1-6*lift)); flutter=2*s
    elif action=='sleep':
        # Reclined rather than a standing pose with closed eyes.
        x=134; y=172; angle=-64+1.7*s; hy+=2*c; mood='sleep'; ha=-7
        armL=((-16,1),(-5,-3)); armR=((18,1),(7,-4)); near=((-17,33),(-10,45),1,-10); rear=((6,33),(9,47),1,-10)
        for j in range(2):
            q=screen.at(85+j*15+1.8*s,111-j*13-3*e,-10); k=7+3*j
            q.line([(0,0),(k,0),(0,k),(k,k)],'#64919e',2.6)
    elif action=='stretch':
        mood='stretch'; ha=-5+4*s; sy=1+.06*e; y-=3*e; flutter=4*s
        armL=((-24,-14-6*e),(-33,-24-23*e)); armR=((24,-14-6*e),(33,-26-23*e))
    elif seated:
        commode(screen); x=120; y=159+1.3*c; angle=2*s; ha=-5+3*c; hx=-3; look=-3
        rear=((-14,18),(-15,38),-1,-1); near=((-34,15),(-36,38),-1,1)
        armL=((-23,0),(-24,12)); armR=((17,2),(5,10)); flutter=2*s
    elif action=='offwork':
        mood='glee'; y-=9*e; angle=5*s; ha=3*c; flutter=-4+5*s
        armL=((-25,-11),(-37,-23-9*c)); armR=((24,-15),(33,-32+6*s))
        near=((-15,31),(-23,47-11*e),-1,12*e)
        for j,(X,Y,R) in enumerate([(66,96,6),(184,69,8),(195,122,5)]): star(screen,X+3*cos(t+j),Y+4*sin(t+j),R,12*s)
    rose(screen.at(40 if action=='sleep' else 58,188),s)
    if not seated: screen.oval(126,207,34-3*e,2.8,(69,82,70,49))
    p=screen.at(x,y+3,angle,sx,sy*.93)
    leg(p,(7,13),*rear[:2],rear[2],True,rear[3]); leg(p,(-6,13),*near[:2],near[2],False,near[3])
    scarf_tail(p,flutter); limb(p,(-12,-14),*armL,DARK); coat(p,seated)
    limb(p,(12,-14),*armR,GREEN)
    p.shape(path((-14,-21),(-1,-18,11,-24),(15,-21,15,-17),
                 (3,-10,-12,-13),(-18,-16,-14,-21)),YELLOW)
    head(p.at(hx,hy,ha+(-5 if action=='idle' else 0),1.08,1.08),mood,look)
    if action=='drink':
        cup(p,mx,my,-3-17*lift); p.oval(mx+11,my+4,4.5,4.2,SKIN,INK,1.7)
    running=action=='run'; sleepy=action=='sleep'
    fox(screen.at(202+3*c*running,187-4*abs(s)*running,0,.92,.92),s,running,sleepy)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for action,count in COUNTS.items():
        dest=OUT/action; dest.mkdir(parents=True,exist_ok=True)
        for i in range(count): render(action,i).save(dest/f'{i:02}.png')
    print(f'Rendered {sum(COUNTS.values())} frames for {len(COUNTS)} actions in {OUT}')
