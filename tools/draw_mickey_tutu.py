"""Render Mickey and Tutu with a shared pose rig and separately drawn costumes and faces."""
from math import cos, sin, tau
from PIL import Image, ImageDraw
from draw_cat_shiba_panda import ROOT, S, COUNTS, INK, Brush, cup, porcelain, accent

BLACK, PEACH, SKIN, RED, GOLD = '#39353d', '#ffdfbf', '#ffdcbd', '#d95653', '#f4c663'


def star(p,x,y,r):
    from math import pi
    p.shape([(x+cos(i*pi/5-pi/2)*k,y+sin(i*pi/5-pi/2)*k) for i,k in enumerate([r,r*.45]*5)],GOLD,'#bc823e',1.2)


def face(p,mouse,closed):
    for side in (-1,1):
        if mouse:
            p.oval(side*29,-30,17,17,BLACK,INK); p.at(side*29,-30,-28).oval(-3,-8,6,2,'#656069')
        else:
            p.oval(side*36,2,14,17,SKIN,INK); p.at(side*36,2,side*-12).stroke('#d79a83',2,(-6,3),(-4,-9,4,-5),(9,-1,4,4))
    if mouse:
        p.oval(0,-1,32,33,BLACK,INK)
        p.fill(PEACH,(-25,2),(-27,-27,-12,-27),(-5,-28,0,-15),(9,-36,21,-23),(27,-13,23,-1),(39,-5,35,8),(30,27,4,29),(-19,32,-30,16),(-39,5,-34,0),(-29,-3,-25,2))
    else:
        p.fill(SKIN,(-37,1),(-39,-30,-10,-33),(22,-40,33,-18),(43,1,32,17),(17,34,-10,29),(-38,25,-37,1))
        for x,a in [(-11,-6),(-3,-4),(4,2)]:p.stroke(INK,2.4,(x,-30),(x+a+3,-40,x+a-1,-43))
    for side in (-1,1):
        x=side*(8 if mouse else 12)
        if closed: p.stroke(INK,2,(x-4,-2),(x,-5,x+4,-2))
        elif mouse:
            p.oval(x,-6,4.3,9,'#fff9e8',INK,1.4); p.oval(x+1,-3,2.5,4.5,BLACK)
        else:
            p.oval(x,-2,3,4.2,INK);p.oval(x-.8,-3,1,1,'#fff9ea');p.stroke(INK,1.7,(x-4,-10),(x,-13,x+3,-10))
        if not mouse:p.oval(side*23,8,5,2.7,'#eeae9f')
    if mouse:
        p.oval(1,3,9,5.7,BLACK);p.oval(-1,1.2,3,1.4,'#817783')
    else:p.stroke('#ba8976',1.4,(-1,3),(3,2,3,6))
    p.fill('#934c49',(-9,13),(-1,17,10,11),(9,22,2,23),(-5,23,-9,13),w=1.5)
    p.oval(2,20,3.8,1.6,'#eeaa9b')


def draw(kind,a,i):
    mouse=kind=='mickey'; im=Image.new('RGBA',(256*S,256*S)); screen=Brush(ImageDraw.Draw(im))
    t=tau*i/COUNTS[a]; s,c=sin(t),cos(t); e=(1-c)/2
    x,y=128,162; rot=tilt=0; sx=sy=1; eyes=False
    hands=[(-29,4),(26,3)];feet=[(-13,39),(15,38)]
    if a=='run':
        y-=3+5*abs(s); rot=7+2*c;feet=[(-13+21*c,38-12*max(0,s)),(14-21*c,38-12*max(0,-s))];hands=[(-24-10*c,-7+10*c),(24+10*c,-7-10*c)]
    elif a=='hello':hands[1]=(37+4*s,-33+4*c);tilt=4*s
    elif a=='jump':y-=25*e;feet=[(-16-8*e,36-13*e),(18+8*e,36-12*e)];hands=[(-31,-9-20*e),(31,-9-20*e)];rot=3*s
    elif a=='shake':tilt=14*s;rot=-3*s;hands=[(-30-3*c,1),(32+3*c,0)]
    elif a=='offwork':y-=9*e;rot=5*s;hands=[(-30,-19+8*c),(34,-24-9*c)];accent(screen,186+3*s,105-11*e,10*s)
    elif a=='stretch':sy=1+.06*e;tilt=-5+3*s;eyes=True;hands=[(-36,-20-22*e),(34,-21-23*e)]
    elif a=='sleep':x=121;y=171;rot=-61+1.5*s;sy=.96+.02*c;eyes=True;hands=[(-7,6),(8,4)]
    elif a=='toilet':porcelain(screen.at(143,182)); x=115;y=151+1.6*c;rot=2*s;feet=[(-36,45),(-7,43)];hands=[(-21,15),(8,14)]
    elif a=='drink':lift=[0,.52,1,.94,.3][i];mx=22-18*lift;my=-4-22*lift;hands=[(-15+9*lift,6-12*lift),(mx+9,my+3)];tilt=4*lift+1.4*s
    if a!='toilet':screen.oval(128,209,31,3,(100,76,68,45))
    p=screen.at(x,y,rot,sx,sy); limb=BLACK if mouse else SKIN
    if mouse:p.stroke(BLACK,3,(-10,15),(-37,29,-44,14),(-46,6,-51,9))
    for j,(fx,fy) in enumerate(feet):
        root=j*20-10; knee=(fx-4,fy-15) if a=='toilet' else (root+(fx-root)*.38,26)
        for col,w in [(INK,8.5),(limb,5.8)]:p.line([(root,15),knee,(fx,fy-3)],col,w)
        q=p.at(fx,fy,(-8 if j==0 else 6));q.oval(1,1,14 if mouse else 10,7,GOLD if mouse else '#f7eacb',INK);q.stroke('#c49a63',1.3,(-6,4),(0,6,9,4))
    p.oval(0,-6,18,26,BLACK if mouse else RED,INK)
    p.fill(RED if mouse else '#82a77b',(-18,4),(0,8,18,4),(21,15,18,23),(4,24),(0,20),(-5,24),(-20,22),(-22,14,-18,4))
    if mouse:
        for k in (-7,7):p.oval(k,12,2.7,4.4,'#fff1ca')
    else:star(p,0,-4,10)
    for side,(hx,hy) in zip((-1,1),hands):
        pts=[(side*15,-17),(side*24,(hy-15)/2),(hx,hy)]
        p.line(pts,INK,7.8);p.line(pts,limb,5.6);p.oval(hx,hy,7.5 if mouse else 5.3,6,'#fffaed' if mouse else SKIN,INK,1.6)
        if mouse:
            for k in (0,3):p.line([(hx-2+k,hy-2),(hx-1+k,hy+1)],'#a49791',.95)
    face(p.at(0,-48,tilt),mouse,eyes)
    if a=='drink':cup(p.at(mx,my,-4-12*lift,.81,.81)); p.oval(mx+9,my+4,4,3.4,'#fff9ec' if mouse else SKIN,INK,1.25)
    if a=='sleep':
        q=screen.at(154+2*s,102-3*e,-9);q.line([(0,0),(9,0),(0,9),(10,9)],'#839ca8',2)
    return im.resize((256,256),Image.Resampling.LANCZOS)


if __name__=='__main__':
    for kind in ('mickey','tutu'):
        for action,n in COUNTS.items():
            dest=ROOT/kind/action;dest.mkdir(parents=True,exist_ok=True)
            for i in range(n):draw(kind,action,i).save(dest/f'{i:02d}.png')
