"""Three garden tales. Rebuild with Python 3 and Pillow; no external artwork.

Uses the little prince illustrator's vector pen, paths and matching porcelain.
Each animal has its own inked silhouette, costume, setting and walking prop.
"""
import sys
sys.dont_write_bytecode = True
from math import sin, cos, pi
from pathlib import Path
from PIL import Image, ImageDraw
from draw_littleprince import Pen, path, S, COUNTS, commode

ROOT = Path(__file__).resolve().parents[1]
INK = '#58463e'
PETS = {
    'rabbit': ('#fff0de','#dbbaaa','#e7a79f'),
    'bear': ('#c38957','#a36a49','#e7a783'),
    'frog': ('#93bf81','#659778','#efb69b'),
}

def shape(p, color, start, *parts, edge=INK, w=2.2):
    p.shape(path(start,*parts),color,edge,w)

def line(p, color, w, start, *parts):
    p.line(path(start,*parts),color,w)

def daisy(p, n=6):
    for i in range(n):
        q=p.at(0,0,i*360/n)
        q.oval(0,-3.8,2.4,3.4,'#fff4cd','#a78868',.85)
    p.oval(0,0,2.8,2.5,'#ecb459','#a88152',1)

def leaf(p,col='#8aab79'):
    shape(p,col,(0,0),(-9,-5,-5,-15),(4,-12,0,0),edge='#597965',w=1.3)
    line(p,'#597965',.9,(0,0),(-4,-10))

def carrot(p):
    for a in [-43,10,50]: leaf(p.at(0,-6,a, .65,.8))
    shape(p,'#e59155',(-6,-5),(-5,-10,3,-8),(10,-7,7,-1),(1,11,-6,16),(-9,15,-6,-5),edge='#9a6547',w=1.8)
    p.line([(-5,-1),(-1,0)],'#b86d45',1.5); p.line([(0,5),(4,6)],'#b86d45',1.3)

def jar(p):
    shape(p,'#e5aa52',(-8,-9),(8,-9),(8,-5),(13,-1,12,10),(12,15,6,15),(-8,15),(-13,14,-12,7),(-13,-1,-8,-5),(-8,-9))
    p.oval(0,4,7,5.4,'#fff0c2','#ad8152',1.2)
    p.shape([(-3,4),(-1,1),(2,1),(4,4),(2,7),(-1,7)],'#c28b46',None)
    shape(p,'#d77b68',(-10,-11),(10,-11),(12,-6),(7,-5),(4,-7),(0,-5),(-4,-7),(-9,-5),(-12,-6),w=1.5)
    p.line([(-7,-9),(7,-9)],'#ffe9bf',1.4)

def bee(p):
    p.oval(-2,-3,3.5,4,'#edf3e9','#928f79',1); p.oval(2,-4,3,4,'#edf3e9','#928f79',1)
    p.oval(0,0,6,3.7,'#f1c668',INK,1.3); p.line([(-1,-2.5),(-2,2.5)],INK,2); p.oval(3,-.3,.8,.8,INK)

def pad(p):
    shape(p,'#87b99b',(0,0),(11,7),(27,5,30,-4),(23,-17,2,-15),(-23,-17,-31,-5),(-30,7,-8,9),(11,7),(0,0),edge='#517d70',w=1.8)
    for end in [(-24,-4),(-7,-12),(19,-9)]: line(p,'#659783',1.1,(-2,-2),end)

def droplet(p):
    shape(p,'#94ced7',(0,-8),(1,-4,4,0),(7,6,0,7),(-7,6,-4,0),(0,-6,0,-8),edge='#6395a5',w=1.3)
    p.line([(-2,1),(-2,3)],'#effaf2',1.3)

def lotus(p):
    for a,color in [(-58,'#e7a49d'),(58,'#e7a49d'),(-31,'#f6c2b3'),(31,'#f6c2b3'),(0,'#ffe2cc')]:
        q=p.at(0,0,a); shape(q,color,(0,0),(-8,-5,0,-15),(8,-5,0,0),edge='#b9847e',w=1.15)
    p.oval(0,0,3,2,'#f2c76b')

def vignette(p,k,s,a):
    # A small landscape at the edge of the page, not an opaque backdrop.
    if k=='rabbit':
        q=p.at(61,201); q.oval(0,1,23,4,'#c79970','#9a775e',1.4)
        carrot(q.at(-8,-5,-14,.75,.75)); carrot(q.at(4,-6,20,.8,.72))
        line(q,'#678868',1.8,(14,-1),(19,-8,17,-17)); daisy(q.at(17,-19,5*s,.72,.72))
        q.oval(0,4,22,2,'#c79970'); q.line([(-10,3),(-5,2)],'#98785f',1.2)
    elif k=='bear':
        q=p.at(60,195)
        shape(q,'#e9a391',(-26,5),(-11,-6),(21,-3),(30,9),(-6,14),(-26,5),edge='#a57565',w=1.6)
        for x in [-13,0,11]: q.line([(x,-2),(x+10,9)],'#f9d9b3',2)
        q.line([(-18,3),(22,7)],'#f9d9b3',2); jar(q.at(0,-8,2,.85,.85))
        if a not in ('sleep','toilet'): bee(p.at(64+4*s,157-4*cos(s),-12*s,.86,.86))
    else:
        q=p.at(60,201); pad(q.at(0,0,-2,.83,.72)); lotus(q.at(-4,-4,4*s,.83,.83)); droplet(q.at(14,-4,16,.44,.42))


def eye(p,x,y,mood):
    if mood in ('sleep','happy','stretch'):
        bend=4 if mood=='sleep' else -4.2
        line(p,INK,2.4,(x-4,y),(x,y+bend,x+4,y)); return
    p.oval(x,y,2.6,3.6,INK); p.oval(x-.8,y-1.4,.85,1,'#fff2cf')

def rabbit_face(p,m,s,g):
    fur,shade,blush=PETS['rabbit']
    for x,angle,wide in [(-16,-13-3*s,10),(14,11+5*s,9)]:
        q=p.at(x,-16,angle)
        shape(q,fur,(-7,4),(-wide,-10,-wide,-25),(-wide,-51,0,-55),(10,-54,wide,-34),(wide,-13,6,3),(-7,4))
        shape(q,'#ebb6aa',(-3,-4),(-7,-21,-4,-36),(-1,-51,2,-44),(6,-31,4,-12),(2,-5,-3,-4),edge=None)
    shape(p,fur,(-34,0),(-36,-24,-12,-29),(-2,-32,9,-28),(34,-27,37,-3),(42,15,29,22),(14,33,-6,29),(-34,28,-38,14),(-40,5,-34,0))
    daisy(p.at(-24,-25,-12,.82,.82))
    for n in [-1,1]:
        eye(p,n*13+g,1,m); p.oval(n*22,11,6,3,blush)
        for yy in [0,4]: p.line([(n*26,12+yy),(n*36,10+yy*1.6)],'#b39180',1.05)
    shape(p,'#ad7169',(g-3.5,8),(g,6,g+3.5,8),(g+2,12,g,12),(g-2,12,g-3.5,8),edge='#896457',w=1.1)
    line(p,INK,1.6,(g,12),(g,18,g-5,15)); line(p,INK,1.6,(g,12),(g,18,g+5,15))

def bear_face(p,m,s,g):
    fur,shade,blush=PETS['bear']
    for n in [-1,1]:
        q=p.at(n*29,-22,n*20); q.oval(0,0,13,14,fur,INK); q.oval(0,0,7.5,8,'#ab7352'); q.oval(0,2,5,4,'#d99c74')
    shape(p,fur,(-38,-1),(-38,-24,-18,-28),(-1,-33,12,-29),(35,-27,39,-9),(46,11,35,23),(22,37,0,34),(-25,36,-39,19),(-44,8,-38,-1))
    for n in [-1,1]:
        eye(p,g+16*n,0,m); p.oval(28*n,11,5.3,2.8,blush)
        line(p,'#916345',1.4,(n*20,-9),(n*17,-12,n*14,-10))
    p.oval(g,14,16,12,'#f3d0a0'); p.oval(g,9,6,3.7,INK); p.oval(g-1.8,7.8,1.6,.8,'#ae8d77')
    line(p,INK,1.8,(g,12),(g,21,g-6,17)); line(p,INK,1.8,(g,12),(g,21,g+6,17))
    for x,y in [(-22,-17),(-18,-18),(-15,-19)]: p.line([(x,y),(x+2,y-3)],'#e5b183',1.4)

def frog_face(p,m,s,g):
    fur,shade,blush=PETS['frog']
    shape(p,fur,(-40,-5),(-40,-25,-27,-29),(-19,-35,-9,-23),(-4,-20,6,-22),(17,-38,28,-33),(42,-28,40,-11),(53,0,43,14),(34,29,0,29),(-33,30,-44,16),(-52,1,-40,-5))
    for n in [-1,1]:
        p.oval(24*n,-17,10,11,'#ffefc4'); eye(p,n*24+g,-16,m)
        p.oval(n*32,9,6.5,3.7,blush)
        for i in range(3): p.oval(n*(34+i*2),-2+(i%2)*2,1,1,'#648f69')
    for n in [-1,1]: p.oval(n*4,4,1.1,1.45,'#567d60')
    if m in ('happy','stretch'):
        shape(p,'#99665b',(-18,12),(1,18,19,10),(6,36,-11,22),(-17,18,-18,12),w=1.6)
    else: line(p,INK,2.1,(-21,11),(-4,24,16,15),(20,14,22,10))

FACES={'rabbit':rabbit_face,'bear':bear_face,'frog':frog_face}

def body(p,k):
    fur,shade,blush=PETS[k]
    if k=='rabbit':
        p.oval(-24,17,10,10,'#fff5e5',INK)
        shape(p,fur,(-14,-19),(10,-27,17,-12),(19,3,25,18),(26,33,2,34),(-29,35,-25,17),(-23,0,-14,-19))
        shape(p,'#89ada0',(-14,-18),(-8,-18),(-6,-7,7,-7),(9,-20),(15,-18),(15,-2,17,4),(22,13,24,25),(9,36,-22,28),(-21,12,-15,2),(-14,-18))
        shape(p,'#bad0ac',(-7,8),(10,7),(10,20,3,20),(-5,20,-7,8),edge='#688b7e',w=1.4)
        carrot(p.at(2,10,17,.34,.38)); p.oval(-11,-7,1.8,1.8,'#efca7e'); p.oval(11,-7,1.8,1.8,'#efca7e')
    elif k=='bear':
        shape(p,fur,(-21,-19),(6,-31,23,-14),(37,3,35,22),(32,39,1,37),(-32,39,-36,24),(-37,-2,-21,-19))
        p.oval(0,15,21,17,'#dfac78')
        shape(p,'#c76c59',(-25,-18),(0,-13,22,-21),(24,-15),(11,-1,3,7),(-2,10,-4,5),(-14,-7,-25,-12),(-25,-18))
        for u,v in [(-14,-11),(-6,-9),(1,-7),(9,-11)]: p.line([(u,v),(u+5,v+6)],'#f4c39a',1.6)
        p.line([(-9,-4),(9,-13)],'#f4c39a',1.6)
    else:
        shape(p,fur,(-15,-22),(2,-31,18,-22),(23,-13,23,2),(34,26,20,32),(3,42,-21,32),(-35,27,-26,9),(-23,-8,-15,-22))
        p.oval(0,11,19,18,'#e2dfab')
        # Lily-leaf shoulder cape and a little dew-shaped clasp.
        shape(p,'#689d85',(-18,-23),(1,-18,19,-24),(23,-13,30,-7),(20,-8,18,-4),(10,-9,7,-5),(0,-11,-4,-5),(-11,-8,-18,-3),(-21,-8,-28,-6),(-21,-14,-18,-23))
        droplet(p.at(5,-11,0,.48,.55))

def leg(p,k,side,knee,foot,tilt,back):
    fur,shade,_=PETS[k]; fill=shade if back else fur; width={'rabbit':13,'bear':18,'frog':9}[k]
    pts=[(side*13,22),knee,foot]; p.line(pts,INK,width+4); p.line(pts,fill,width)
    q=p.at(*foot,tilt)
    if k=='frog':
        shape(q,fill,(-5,-3),(2,-4,6,-2),(15,-8,16,-5),(16,-3,10,0),(20,-2,20,1),(21,4,11,4),(15,7,12,8),(6,8,-4,5),(-9,3,-5,-3),w=1.7)
    else:
        q.oval(2,0,14 if k=='rabbit' else 12,6.8 if k=='rabbit' else 8,fill,INK,2)
        for x in [6,10]: q.line([(x,1),(x+1,4)],shade if not back else '#8e694f',1)

def paw(p,k,pos):
    f=PETS[k][0]; x,y=pos; p.oval(x,y,6 if k!='bear' else 8,6.8 if k!='bear' else 8,f,INK,1.8)
    if k=='frog':
        for j in range(3): p.oval(x+2+j*1.8,y-4+j*3,2.4,2.2,f,'#61816c',.8)

def arm(p,k,side,elbow,hand,back=False):
    f=PETS[k][1 if back else 0]; w={'rabbit':10,'bear':15,'frog':7}[k]
    pts=[(side*(22 if k=='bear' else 16),-10),elbow,hand]; p.line(pts,INK,w+4); p.line(pts,f,w); paw(p,k,hand)

def mug(p,k):
    col={'rabbit':'#e9a376','bear':'#edbf68','frog':'#81bdce'}[k]; edge='#685b4d'
    p.oval(11,0,6.8,7,col,edge,1.6); p.oval(12.3,-.2,3.1,3.4,'#f9edcf',edge,.9)
    shape(p,col,(-12,-8),(11,-8),(10,8),(9,13,0,13),(-11,13,-11,6),(-12,-8),edge=edge,w=1.8)
    p.oval(-.5,-8,11.3,2.9,'#a8dadd',edge,1.5); p.line([(-8,-2),(-8,4)],'#fff0ca',1.8)
    if k=='rabbit': daisy(p.at(0,3,0,.45,.45))
    elif k=='bear': p.shape([(-4,3),(-2,0),(2,0),(4,3),(2,6),(-2,6)],'#fff0bd','#ab834e',1)
    else: droplet(p.at(0,3,0,.48,.5))

def walk_prop(p,k,hand,s):
    x,y=hand
    if k=='frog':
        # A leaf parasol, growing on its own crooked stem.
        q=p.at(x,y,3*s); line(q,'#567866',3,(0,4),(18,-38,22,-80)); pad(q.at(22,-80,8,.9,.86)); droplet(q.at(37,-92,18,.5,.55))
    else:
        q=p.at(x+2,y+13,8*s,.85,.85)
        line(q,'#815f48',2.8,(-14,3),(-14,-15,0,-15),(14,-15,15,3))
        if k=='rabbit': carrot(q.at(-4,0,-29,.65,.65)); carrot(q.at(6,-1,35,.63,.68))
        else: jar(q.at(0,-2,4,.7,.7))
        shape(q,'#cca372',(-18,3),(18,3),(15,17,10,18),(-12,18),(-16,16,-18,3),edge='#84674f',w=1.7)
        for u in [-11,-3,5,13]: q.line([(u,5),(u-2,16)],'#a2815f',1.3)
        q.line([(-14,11),(14,11)],'#edd2a0',1.6)

def render(k,a,i):
    im=Image.new('RGBA',(256*S,256*S)); page=Pen(ImageDraw.Draw(im)); t=2*pi*i/COUNTS[a]; s=sin(t); c=cos(t); e=(1-c)*.5
    x=137; y=157; rot=0; sy=1; head_y={'rabbit':-45,'bear':-42,'frog':-35}[k]; head_x=0; tilt=-2; g=0; mood='smile'; lift=0
    knees=[(-16,31),(15,32)]; feet=[(-17,44),(17,44)]; angles=[-4,5]; hands=[(-25,7),(25,7)]; elbows=[(-25,-2),(25,-2)]
    vignette(page,k,s,a)
    if a=='run':
        x+=3*c; rot=6; y-=3+5*abs(s); tilt=-4; g=3
        knees=[(-7-18*c,31-4*max(c,0)),(7+19*c,30-4*max(-c,0))]; feet=[(-9-29*c,41-9*(1+s)/2),(8+30*c,41-9*(1-s)/2)]; angles=[14*c,-14*c]
        elbows=[(-26-4*c,-1),(28+3*c,-2)]; hands=[(-27-12*c,4-6*c),(34+5*c,2+3*c)]
    elif a=='jump':
        y+=[4,-9,-27,-14,5][i]; sy=[.91,1.03,1,1.04,.88][i]; lift=[0,8,16,9,1][i]; rot=3*s; mood='happy'; feet=[(-21,44-lift),(22,44-lift)]; angles=[-lift,lift]; hands=[(-31,-5-2*lift),(31,-8-2*lift)]
    elif a=='hello':
        tilt=-6+3*c; hands[1]=(43+7*s,-35+7*c); elbows[1]=(35,-16); g=1.6*s
        q=page.at(192,115,14*s); line(q,'#c89e66',2,(0,-5),(6,0,4,6)); line(q,'#ddb784',1.4,(7,-8),(14,-1,11,5))
    elif a=='shake':
        head_x=6*s; tilt=15*s; rot=-3*s; g=3*s
        for n in [-1,1]:
            q=page.at(x+n*52,105,0,n,1); line(q,'#bc9c78',2,(0,-6),(6,0,2,6))
    elif a=='stretch':
        mood='stretch'; sy=1+.065*e; tilt=-7+5*s; y-=3*e; hands=[(-34,-20-23*e),(35,-20-25*e)]; elbows=[(-28,-15),(27,-14)]
    elif a=='drink':
        lift=[0,.48,1,.93,.32][i]; tilt=2+6*lift; head_y+=3*lift; g=2; hx=25-16*lift; hy=1+(head_y+22)*lift; hands=[(-7,-2-4*lift),(hx+10,hy+4)]; elbows=[(-24,2),(29,-2)]
    elif a=='sleep':
        x=152 if k=='rabbit' else 144; y=174; rot=-60+2*s; head_y+=2*c; tilt=-5; mood='sleep'; hands=[(-7,0),(7,1)]; feet=[(-13,39),(14,36)]; angles=[-15,-8]
        for j in range(2):
            q=page.at(71+j*16+2*s,107-j*15-3*e,-9); d=7+2*j; q.line([(0,0),(d,0),(0,d),(d,d)],'#7896a0',2.7)
    elif a=='toilet':
        commode(page.at(5,0)); x=121; y=151+1.4*c; rot=-3+2*s; tilt=-4+3*c; g=-2
        knees=[(-29,24),(-5,25)]; feet=[(-31,43),(-7,43)]; angles=[177,180]; hands=[(-26,6),(3,9)]
    elif a=='offwork':
        mood='happy'; rot=7*s; y-=11*e; tilt=3*c; hands=[(-37,-20-8*c),(38,-24+8*s)]; feet=[(-22,42-10*e),(18,41)]; angles=[-14*e,5]
        for j,(xx,yy) in enumerate([(73,113),(188,66),(202,117)]):
            q=page.at(xx+4*cos(t+j),yy+5*sin(t+j),s*15,.63,.63)
            if k=='rabbit': daisy(q)
            elif k=='bear': bee(q)
            else: droplet(q)
    if a not in ('toilet','sleep'): page.oval(135,207,32-5*e,2.7,(110,92,73,48))
    p=page.at(x,y,rot,1,sy)
    for j in [1,0]: leg(p,k,[-1,1][j],knees[j],feet[j],angles[j],j==1)
    arm(p,k,-1,elbows[0],hands[0],True); body(p,k)
    arm(p,k,1,elbows[1],hands[1]); FACES[k](p.at(head_x,head_y,tilt),mood,s,g)
    if a in ('hello','jump','stretch','offwork'): paw(p,k,hands[1])
    if a=='drink': mug(p.at(hx,hy,-3-18*lift),k); paw(p,k,(hx+10,hy+4))
    if a=='run': walk_prop(p,k,hands[1],s); paw(p,k,hands[1])
    return im.resize((256,256),Image.Resampling.LANCZOS)

if __name__=='__main__':
    for pet in PETS:
        for action,count in COUNTS.items():
            dest=ROOT/pet/action; dest.mkdir(parents=True,exist_ok=True)
            for i in range(count): render(pet,action,i).save(dest/f'{i:02d}.png')
        print(f'{pet}: {sum(COUNTS.values())} frames')
