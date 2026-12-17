"""Pleasant Goat and Wolffy, an ink-and-gouache sprite pair. Run with Pillow."""
import sys
sys.dont_write_bytecode = True
from math import sin, cos, pi
from PIL import Image, ImageDraw, ImageChops
from draw_cat_shiba_panda import Brush, curve, S, ROOT, COUNTS, GRAIN, cup, porcelain, accent

INK='#51443f'; WOOL='#fff8e5'; WSH='#ded9c5'; PEACH='#f6d6b2'; HORN='#ad754b'
BLUE='#438fb5'; GOLD='#edb845'; FUR='#85858a'; LIGHT='#b5b1ab'; DARK='#68666f'
CAP='#c17b46'; PATCH='#ecd17d'; SCARF='#e3a947'; NOSE='#423d41'


def goat_head(p,mood,look):
    # Fluted crescent horns behind a scalloped fleece hood and long leaf ears.
    for side in (-1,1):
        q=p.at(0,0,0,side,1)
        q.fill(HORN,(19,-20),(20,-35,32,-50),(37,-57,36,-47),(34,-38,37,-29),(36,-20,30,-15),(19,-20))
        for x,y in [(28,-39),(25,-32),(23,-25)]: q.stroke('#70513e',1.6,(x,y),(x+4,y+4,x+9,y+3))
        q.fill(WOOL,(31,-12),(42,-20,55,-13),(55,-5,43,-2),(37,0,31,-5),(31,-12))
        q.fill(PEACH,(36,-8),(44,-13,50,-12),(45,-5,37,-5),edge=None)
    p.fill(WOOL,(-38,-9),(-44,-18,-34,-25),(-34,-33,-24,-33),(-22,-42,-9,-38),(-1,-44,8,-38),(19,-42,24,-33),(36,-35,36,-23),(47,-18,40,-7),(46,2,37,8),(40,20,28,22),(24,32,13,28),(3,36,-7,29),(-19,34,-24,25),(-37,26,-36,17),(-46,12,-39,3),(-46,-3,-38,-9))
    p.fill(PEACH,(-31,-5),(-31,-20,-15,-24),(3,-32,20,-21),(34,-16,33,-1),(36,17,18,22),(0,30,-18,23),(-33,19,-31,-5),w=1.6)
    # Forelock rolls forward in one large hook over the forehead.
    p.fill(WOOL,(-32,-11),(-38,-20,-27,-27),(-31,-37,-19,-36),(-15,-44,-3,-39),(6,-48,18,-41),(26,-35,19,-27),(12,-20,6,-26),(9,-23,11,-20),(13,-14,7,-10),(-1,-5,-6,-13),(-10,-20,-2,-23),(-8,-24,-14,-20),(-17,-12,-24,-15),(-28,-10,-32,-11))
    p.stroke('#c6ba9e',1.6,(8,-32),(15,-33,16,-37)); p.stroke('#c6ba9e',1.6,(-2,-16),(0,-10,5,-14))
    f=p.at(look,0)
    for x in (-13,14):
        if mood in ('sleep','squeeze','joy','yawn'): f.stroke(INK,2.4,(x-5,1),(x,-5 if mood!='sleep' else 6,x+5,1))
        else:
            f.oval(x,-.5,4.1,6.7,NOSE); f.oval(x-1,-3,1.4,1.8,'#fffbee')
        f.oval(x*1.6,9,4.6,2.6,'#e9ad98')
    f.fill('#77584d',(-4,5),(0,3,4,5),(2,9,0,9),(-3,8,-4,5),w=1)
    if mood in ('joy','yawn','sip'): f.oval(1,15,4.3,4.6,'#95635a',INK,1.5)
    else: f.stroke(INK,1.8,(-6,14),(1,20,8,12))


def wolf_head(p,mood,look):
    # Triangular ears, serrated sideburns, long muzzle, tilted newsboy cap.
    for side in (-1,1):
        q=p.at(0,0,0,side,1);q.fill(DARK,(16,-24),(25,-39,33,-48),(37,-50,36,-37),(38,-18,31,-10),(16,-24));q.fill('#c29690',(24,-24),(29,-34,33,-40),(34,-29,31,-20),(24,-24),edge=None)
    p.fill(FUR,(-34,-9),(-33,-30,-13,-32),(10,-40,30,-24),(38,-15,35,-5),(38,-5,44,-9),(43,-3,38,2),(44,2,47,0),(44,8,36,11),(40,12),(34,18,24,19),(14,33,-5,28),(-21,28,-30,18),(-39,18,-44,12),(-38,11),(-47,6,-47,1),(-39,3),(-45,-3,-42,-8),(-37,-5,-34,-9))
    hat=p.at(-8,-26,-13)
    hat.fill(CAP,(-26,1),(-26,-13,-15,-18),(-4,-24,10,-16),(17,-16,22,-4),(28,-2,28,2),(9,6,-10,7),(-22,7,-26,1))
    hat.fill('#a86c45',(-25,0),(-3,2,18,-5),(29,-7,34,-4),(40,2,23,4),(3,7,-15,6),(-22,6,-25,0),w=1.7)
    hat.shape([(-16,-14),(-4,-17),(-1,-7),(-13,-4)],PATCH,INK,1.25)
    for x,y in [(-15,-11),(-11,-15),(-5,-14),(-4,-9),(-9,-5)]:hat.line([(x-1.5,y-1.5),(x+1.4,y+1.4)],INK,1.05)
    f=p.at(look,0)
    for side in (-1,1):
        q=f.at(side*13,-3,side*-5,side,1)
        if mood in ('sleep','squeeze','joy','yawn'):q.stroke(INK,2.5,(-6,2),(0,6 if mood=='sleep' else -4,7,0))
        else:
            q.fill('#fff5df',(-7,-3),(0,-5,8,-7),(8,4,2,6),(-6,6,-7,-3),w=1.4);q.oval(-1,0,2.6,4.5,NOSE);q.oval(-1.6,-1.7,.75,1,'#fff8dc')
        q.fill(NOSE,(-8,-5),(-4,-7,4,-12),(8,-14,10,-11),(4,-6,-6,-3),(-8,-5),edge=None)
    f.fill(LIGHT,(-21,12),(-15,4,-5,6),(2,1,15,5),(21,3,28,8),(35,16,24,21),(10,29,-6,23),(-16,22,-21,12),edge=None)
    f.fill(NOSE,(-2,7),(2,3,12,4),(16,5,12,11),(9,17,5,15),(0,13,-2,7),w=1.5);f.oval(4,7,2.5,1.15,'#a9a3a0')
    f.stroke(INK,1.9,(-12,15),(0,26,18,15));f.shape([(-7,18),(-2,20),(-3,24)],'#fff4d7',INK,1.0)
    f.line([(-32,-3),(-21,14)],'#614d49',2.4)
    for x,y in [(-30,0),(-27,5),(-24,10)]:f.line([(x-2.4,y+1.4),(x+2.4,y-1.4)],'#614d49',1.6)


def tail(p,goat,s):
    q=p.at(-16,11,7*s)
    if goat:
        q.fill(WOOL,(1,5),(-12,11,-20,2),(-23,-4,-16,-5),(-18,-13,-11,-10),(-8,-15,-4,-9),(3,-7,1,5),w=1.7)
    else:
        q.fill(DARK,(4,4),(-8,19,-25,12),(-39,8,-47,-10),(-47,-11,-39,-8),(-47,-18,-41,-29),(-34,-18,-26,-18),(-28,-23),(-13,-20,-12,-7),(-8,1,4,-3),(4,4)); q.fill('#9a999a',(-42,-24),(-35,-16,-27,-16),(-22,-13,-19,-8),(-25,-11),(-22,-4),(-31,-8,-36,-9),(-40,-14,-42,-24),edge=None)


def body(p,goat,s):
    if goat:
        p.fill(WOOL,(-18,-16),(-12,-24,0,-21),(12,-24,18,-16),(25,-13,21,-5),(27,2,22,9),(25,18,17,19),(14,26,6,22),(-3,28,-10,21),(-21,23,-21,15),(-28,11,-22,3),(-28,-5,-21,-9),(-24,-15,-18,-16)); p.stroke('#d3c9b2',1.5,(-12,12),(-8,18,-4,13))
        p.fill(BLUE,(-17,-19),(0,-11,18,-20),(19,-16,16,-11),(2,-3,-12,-10),(-17,-12,-17,-19),w=1.65)
        p.oval(3,-4,3.3,4.1,GOLD,INK,1.2); p.oval(3,2,7.6,7.6,GOLD,INK,1.7);p.stroke('#ffdf84',2,(-1,-1),(0,-3,2,-3));p.oval(3,5,1.6,1.6,INK);p.line([(3,5),(3,9)],INK,1.4)
    else:
        p.fill(FUR,(-16,-21),(0,-24,16,-18),(20,-13,18,-6),(26,6,21,16),(17,24,2,23),(-17,25,-22,15),(-26,8,-20,-4),(-22,-16,-16,-21));p.fill(LIGHT,(-8,-7),(6,-14,12,-2),(22,17,7,18),(-11,21,-12,11),(-14,1,-8,-7),edge=None)
        p.fill(SCARF,(-14,-16),(-23,-11,-40,-18+s*2),(-38,-11),(-45,-9),(-33,-3,-22,-8),(-14,-10,-14,-16),w=1.6)
        p.fill(SCARF,(-19,-20),(0,-11,19,-20),(21,-10,11,-4),(7,0,3,5),(-2,1,-7,-1),(-20,-7,-19,-20));p.stroke('#b57942',1.4,(-11,-12),(-3,-8,8,-9))


def limb(p,goat,pts,foot=False,back=False,angle=0):
    skin=('#d7b697' if back else PEACH) if goat else (DARK if back else FUR)
    p.line(pts,INK,9.7 if foot else 8.7);p.line(pts,skin,6.1 if foot else 5.3)
    x,y=pts[-1];q=p.at(x,y,angle)
    if foot and goat:
        q.fill('#4b8198' if back else BLUE,(-6,-4),(1,-5,5,-2),(11,-2,12,3),(12,7,5,7),(-6,7),(-9,6,-6,-4),w=1.7);q.line([(-5,4.5),(10,4.5)],'#eedfb9',1.7);q.line([(1,-2),(5,0)],'#fff6d9',1.5)
    else:
        q.oval(1 if foot else 0,0,8 if foot else 5.7,5.2,skin,INK,1.7);q.line([(3,1),(4,3)],'#956e5d' if goat else '#595961',1.0)


def render(pet,a,i):
    goat=pet=='pleasantgoat'; im=Image.new('RGBA',(S*256,S*256));g=Brush(ImageDraw.Draw(im));t=2*pi*i/COUNTS[a];s,c=sin(t),cos(t);e=(1-c)/2
    x,y,tilt=126,169,0;hx,hy,ha=0,-47,0;sy=1;look=1;mood='smile'
    feet=[(-14,37),(15,37)];knees=[(-12,26),(13,26)];angles=[-8,1];hands=[(-25,8),(26,7)];elbows=[(-23,0),(23,-1)]
    if a=='hello':
        ha=-5+3*c; hands[1]=(46+5*c,-42+5*s);elbows[1]=(40,-18);mood='joy';accent(g,184+2*c,114-3*s,15*s)
    elif a=='shake':
        ha=16*s;hx=6*s;tilt=-4*s;look=3*s;hands=[(-28,3+3*c),(28,3-3*c)]
        for d in (-1,1):g.at(x+55*d,124,0,d,1).stroke('#b99976',1.8,(0,-7),(6,0,1,7))
    elif a=='jump':
        h=[0,11,34,21,1][i];y+=5-h;sy=[.88,1.04,.96,1,.91][i];ha=-h/10; feet=[(-16-h*.34,40-h*.46),(15+h*.38,40-h*.36)];knees=[(-18-h*.23,25),(18+h*.24,25)];hands=[(-28-h*.58,-2-h),(27+h*.6,-3-h)];elbows=[(-27-h*.33,-6-h*.4),(26+h*.35,-7-h*.4)];mood='joy'
    elif a=='run' or a=='offwork':
        x+=2*c;y-=3+3*abs(s);tilt=7 if a=='run' else 4;hx=3;ha=-4+3*c;look=3
        for j,d in enumerate((-1,1)):
            f=d*c;lift=max(0,d*s);feet[j]=(d*5+30*f,39-17*lift);knees[j]=(d*4+16*f+6,27-11*lift);angles[j]=-17*f;hands[j]=(d*17-16*f,-1-10*max(0,-f));elbows[j]=(d*18-12*f,3-4*max(0,-f))
        if a=='offwork': hands[1]=(30+4*s,8-4*c);hands[0]=(-42-4*s,-35+6*c);elbows[0]=(-35,-13);mood='joy';accent(g,188+2*s,112-4*c,15*s)
    elif a=='stretch':
        h=[0,12,20,9][i];tilt=-4+2*s;sy=1+h*.002;hands=[(-44,-28-h),(44,-31-h)];elbows=[(-34,-16-h*.4),(35,-18-h*.4)];ha=-5+s*3;mood='yawn'
    elif a=='drink':
        h=[0,.48,1,.89,.25][i];mx=34-26*h;my=6-28*h;ca=-2-15*h;hands[1]=(mx+10,my+2);elbows[1]=(35,3-5*h);hy+=3*h;ha=4*h;mood='sip' if h>.8 else 'smile'
    elif a=='toilet':
        porcelain(g.at(139,181));bend=[0,.48,.85,1,1,.96,.98,.91,.78,.37][i];x=117-2*bend;y=148+10*bend+.6*c;tilt=-2-4*bend;ha=1+4*s;look=-2; hy+=1.7*bend
        knees=[(-16-5*bend,16),(-25-7*bend,16)]; feet=[(-16-6*bend,45-7*bend),(-27-7*bend,48-9*bend)];angles=[-10,-10];hands=[(-19,11),(-2,11+2*s)];mood='squeeze' if i in (3,4,5) else 'smile'
    elif a=='sleep':
        x=134;y=182;tilt=-70+1.5*s;hy=-39+1.2*c;ha=2;sy=.92;hands=[(-17,-4),(7,-8)];knees=[(-12,21),(14,19)];feet=[(-6,28),(15,26)];mood='sleep'
        for j in range(2):
            z=g.at(68+j*13+1.5*s,137-j*15-2*c,-7);v=6+j*1.5;z.line([(0,0),(v,0),(0,v),(v,v)],'#819895',1.7)
    if a!='toilet':g.oval(126,209,35-(6*e if a=='jump' else 0),3,(85,74,64,42))
    p=g.at(x,y,tilt,1,sy);tail(p,goat,s)
    for j,d in enumerate((-1,1)):limb(p,goat,[(d*9,14),knees[j],feet[j]],True,j==0,angles[j])
    limb(p,goat,[(-15,-14),elbows[0],hands[0]],back=True);body(p,goat,s);limb(p,goat,[(15,-14),elbows[1],hands[1]])
    (goat_head if goat else wolf_head)(p.at(hx,hy,ha),mood,look)
    if a=='drink':
        q=p.at(mx,my,ca,.92,.92);cup(q);q.oval(11,3.3,5,4,PEACH if goat else FUR,INK,1.5)
    if a=='offwork':
        q=p.at(*hands[1],4+8*s);q.stroke(INK,2.5,(-5,7),(-6,-2,0,0),(6,-2,6,7));q.fill('#ab8266',(-13,6),(13,6),(16,6,16,10),(16,20),(15,24,12,24),(-13,24),(-16,23,-16,19),(-16,9,-13,6));q.stroke('#e9c9a0',1.7,(-13,12),(0,16,13,12));q.oval(0,13,2,2,GOLD,INK,1)
    im=im.resize((256,256),Image.Resampling.LANCZOS);alpha=im.getchannel('A');im=ImageChops.add(im.convert('RGB'),GRAIN,offset=-128).convert('RGBA');im.putalpha(alpha);im.paste((0,0,0,0),mask=alpha.point(lambda a:255 if a==0 else 0));return im


if __name__=='__main__':
    for pet in ('pleasantgoat','wolffy'):
        for act,count in COUNTS.items():
            dest=ROOT/pet/act;dest.mkdir(parents=True,exist_ok=True)
            for i in range(count):render(pet,act,i).save(dest/f'{i:02}.png')
        print(f'{pet}: {sum(COUNTS.values())} frames')
