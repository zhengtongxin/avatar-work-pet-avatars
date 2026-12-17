"""Two little travel diaries: an ice fisher and a yuzu-bath keeper.

Run with Python and Pillow. Geometry is in 256px scene coordinates; reuse the
Little Prince's supersampled ink pen for a consistent picture-book line.
"""
from pathlib import Path
from math import sin, cos, pi, atan2, degrees, hypot
from PIL import Image, ImageDraw
from draw_littleprince import Pen, path, S, COUNTS, commode

ROOT = Path(__file__).resolve().parents[1]
INK = '#55484b'
NAVY, BLUE, CREAM = '#426079', '#62849a', '#fff0d6'
OCHRE, RED, YELLOW = '#cb8451', '#e88d63', '#fbc780'
FUR, SUN, SHADE, COCO = '#c28e5b', '#dfb17d', '#ac764c', '#705144'
WATER, FOAM, SEA = '#9ed5d6', '#edf9ed', '#578991'

def shape(p, fill, start, *rest, edge=INK,w=2.15):
    p.shape(path(start,*rest),fill,edge,w)

def line(p, color, w, start,*rest):
    p.line(path(start,*rest),color,w)

def drops(p,x,y,s,d=1):
    for j,(u,v) in enumerate([(0,0),(8,-12)]):
        q=p.at(x+d*(u+3*s),y+v-3*s,24*d,0.8,0.8)
        shape(q,'#a9dcd9',(0,-5),(-7,2,-3,5),(4,9,4,2),(0,-5),edge=SEA,w=1.35)

def zzz(p,x,y,s):
    for i in range(2):
        q=p.at(x+i*13+1.5*s,y-15*i-2*s,-7); n=6+2*i
        q.line([(0,0),(n,0),(0,n),(n,n)],SEA,2.1)

def mug(p,x,y,tilt=0,yuzu=False):
    q=p.at(x,y,tilt); border='#537678'; china='#90bfc0' if not yuzu else '#f4e0b7'
    q.oval(10,-1,7,6,china,border,1.9); q.oval(11,-1,3.8,3.2,FOAM,border,1.1)
    shape(q,china,(-11,-9),(11,-9),(10,6),(10,11,4,12),(-5,12),(-11,10,-11,4),edge=border)
    q.oval(0,-9,11,2.9,'#996c4d' if yuzu else '#619caa',border,1.55)
    if yuzu:
        q.oval(0,2,3.6,3.8,'#e8a54e'); q.line([(1,-2),(3,-4)],'#748c59',1.5)
    else: line(q,FOAM,1.5,(-7,3),(-4,-1,0,3),(4,6,7,2))

def fish(p,x,y,a,scale=1):
    q=p.at(x,y,a,scale,scale)
    shape(q,'#8fc3bd',(-6,1),(-16,-6),(-15,6),(-6,2),edge=SEA,w=1.65)
    shape(q,'#9dd0c8',(-9,0),(-2,-10,7,-5),(15,-1,12,2),(4,9,-3,5),(-9,0),edge=SEA,w=1.65)
    shape(q,'#e0ead3',(-4,2),(3,5,11,0),(7,8,-2,4),edge=None)
    line(q,SEA,1.2,(1,-3),(4,0,2,3)); q.oval(7,-1,1.45,1.45,INK)

def ice(p,x,y,scale=1):
    q=p.at(x,y,0,scale,scale)
    shape(q,'#b8dce0',(-22,-2),(-11,-7),(3,-6),(10,-8),(26,-2),(22,5),(14,8),(-6,6),(-20,4),edge=SEA,w=1.65)
    shape(q,'#e6f6ec',(-22,-2),(-11,-7),(3,-6),(10,-8),(26,-2),(12,3),(-9,2),edge=SEA,w=1.35)
    q.oval(1,-2,11,3.1,'#76abb2'); line(q,'#b0dfe1',1.2,(-6,-2),(-1,0,4,-2))

def rod(p,swing=0):
    # Flexible cane, red-and-ivory float and a slack fishing line.
    q=p.at(0,0,swing)
    line(q,INK,4,(0,0),(15,-32,32,-43),(42,-51,50,-46)); line(q,'#dca56f',1.9,(0,0),(15,-32,32,-43),(42,-51,50,-46))
    line(q,'#797f80',1.25,(50,-46),(54,-27,49,14),(47,24,49,37)); q.oval(49,38,2.5,4,RED,INK,1.1); q.oval(49,39.5,1.9,1.6,CREAM)
    line(q,'#835a43',5,(-2,4),(4,-6)); q.oval(2,0,3.5,3.5,YELLOW,INK,1.3)

def wing(p,x,y,angle,back=False):
    q=p.at(x,y,angle)
    shape(q,NAVY if back else BLUE,(-5,-2),(-12,4,-11,17),(-10,27,-6,32),(-3,34,2,24),(9,12,7,4),(5,-3,-5,-2))
    if not back: line(q,'#9ebac4',1.55,(-7,8),(-8,14,-6,19))

def boot(p,x,y,angle,back=False):
    q=p.at(x,y,angle)
    shape(q,'#d79957' if back else '#edb66f',(-6,-5),(1,-8,5,-4),(8,-1,13,0),(17,3,12,5),(7,6,1,5),(-8,6,-9,3),(-9,-1,-6,-5))
    line(q,'#a67553',1, (6,1),(9,3))

def peng_head(p,mood):
    shape(p,NAVY,(-32,7),(-35,-4,-29,-18),(-19,-34,3,-32),(28,-32,36,-12),(43,3,33,17),(24,30,3,31),(-23,31,-32,14))
    shape(p,CREAM,(-28,11),(-33,-3,-22,-11),(-12,-19,-1,-10),(3,-16,12,-17),(28,-20,33,-5),(41,14,25,22),(11,30,-8,26),(-24,24,-28,11),edge=None)
    for x,side in [(-10,-1),(18,1)]:
        if mood in ('sleep','joy'):
            line(p,INK,2.3,(x-3,0),(x,-5 if mood=='joy' else 4,x+3,0))
        else:
            p.oval(x,0,2.5,3.3,INK); p.oval(x+.55,-1.5,.85,.95,CREAM)
        p.oval(x+side*6,8,4.5,2.2,'#e5a997')
    shape(p,'#eaa05d',(1,8),(5,2,11,6),(14,8,12,10),(7,16,2,11),edge='#896044',w=1.5)
    if mood=='joy': line(p,'#976247',1.1,(4,9),(8,11,11,8))
    # A crooked, ribbed watch cap, tipped opposite the beak.
    q=p.at(-3,-24,-10)
    shape(q,'#dd8c64',(-30,3),(-29,-13,-21,-18),(-11,-28,4,-24),(18,-24,26,-12),(30,-3,29,6),(-7,3,-30,3))
    line(q,'#edb48a',2.1,(-19,-13),(-14,-20,-7,-21)); line(q,'#b57559',1.4,(6,-21),(17,-16,19,-9))
    shape(q,'#f3b682',(-31,-1),(-2,-9,29,-1),(31,3,30,8),(-3,2,-29,9),(-33,7,-31,-1))
    for x in range(-25,29,7):
        y=abs(x)*.11-3; line(q,'#b57b60',1.2,(x,y),(x+1,y+5))
    shape(q,'#f9d09a',(-14,-22),(-20,-21,-21,-26),(-25,-30,-19,-33),(-17,-39,-12,-36),(-7,-38,-5,-33),(0,-29,-5,-25),(-7,-21,-14,-22),w=1.75)

def penguin(screen,a,i):
    t=2*pi*i/COUNTS[a]; s,c=sin(t),cos(t); e=(1-c)/2
    x,y=124,154; ang=ha=dx=dy=0; sx=sy=1; mood='smile'; far,near=-19,-32; L,R=(-14,48,0),(13,48,4)
    if a=='idle': near=-62; far=21; ha=5
    elif a=='hello': far=38+3*s; near=-123+24*s; ha=-7+4*c; ang=-3
    elif a=='jump':
        y+=[5,-9,-28,-14,5][i]; sy=[.90,1.04,1,1.03,.91][i]; ang=6*s; near=-78-49*e; far=65+57*e; mood='joy'; L=(-14-4*e,48-10*e,12*e); R=(13+6*e,48-12*e,-15*e)
    elif a=='run':
        x+=2*c; y-=3+4*abs(s); ang=9; ha=-5; far=20+39*c; near=-12-48*c; L=(-12-20*c,47-12*(1+s)/2,-17*c); R=(12+23*c,47-12*(1-s)/2,21*c)
    elif a=='shake': ang=5*s; ha=17*s; dx=4*s; near=-49-16*s; far=47-13*s
    elif a=='drink': lift=[0,.48,1,.84,.25][i]; ha=3+8*lift; dy=3*lift; near=-58-55*lift; far=8; x=120
    elif a=='stretch': sy=1+.055*e; y-=2*e; ha=-8-7*e; far=72+63*e; near=-71-65*e; mood='joy'
    elif a=='sleep': x=129; y=175; ang=-74+1.3*s; ha=8; sy=.96; near=-2; far=8; mood='sleep'; L=(-13,45,-12); R=(9,44,4)
    elif a=='toilet': x=128; y=138+1.2*s; ang=3-2*c; ha=5*s; far=2; near=-38+3*c; L=(-5,49,-10); R=(22,49,-6)
    elif a=='offwork': y-=6*e; ang=-3+7*s; ha=7*c; mood='joy'; far=52+28*c; near=-85-26*s; L=(-14,47-10*e,-9*e); R=(13,48,6)
    if a=='toilet': commode(screen.at(256,0,0,-1,1))
    else: screen.oval(123,207,35-6*e,2.8,(61,88,90,49))
    if a=='idle': ice(screen,205,204,.91)
    elif a=='sleep': ice(screen,185,205,.78); zzz(screen,75,115,s)
    elif a=='jump': ice(screen,183,206,.67); drops(screen,181,179,s)
    elif a=='shake': drops(screen,69,117,c,-1); drops(screen,180,114,s)
    elif a=='offwork':
        ice(screen,194,206,.93); fish(screen,192+9*c,157-28*e,-66+35*s,.84); drops(screen,202,172-10*e,s)
    p=screen.at(x,y,ang,sx,sy)
    boot(p,*L,True); boot(p,*R); wing(p,-24,-4,far,True)
    shape(p,NAVY,(-24,-20),(-36,-13,-34,9),(-41,31,-22,43),(-8,51,12,45),(34,41,35,18),(35,-4,25,-17),(10,-31,-12,-25))
    shape(p,'#fbebce',(-17,4),(-21,-10,-9,-15),(13,-26,26,-6),(42,27,19,39),(1,50,-16,39),(-25,30,-17,4),edge=None)
    shape(p,'#dce3ce',(-19,25),(-14,42,5,41),(20,40,27,31),(19,47,-2,44),(-16,42,-19,34),edge=None)
    # The long end of the sea-green kerchief changes direction in the gale.
    flutter=6*s if a not in ('idle','sleep') else 0
    shape(p,'#6ba9a4',(-20,-20),(-32,-17,-41,-23),(-48,-25,-54,-22+flutter),(-48,-17+flutter),(-52,-12+flutter),(-40,-14,-34,-11),(-25,-8,-18,-12))
    line(p,'#d5e6c7',1.6,(-47,-19+flutter),(-43,-20+flutter)); peng_head(p.at(dx,-38+dy,ha),mood)
    shape(p,'#7eb9ae',(-26,-19),(-3,-10,24,-19),(24,-12,19,-9),(-2,-2,-23,-10),(-29,-12,-26,-19))
    line(p,'#d9e8cb',1.5,(-17,-15),(-5,-10,5,-12))
    if a!='drink': wing(p,22,-4,near)
    if a=='idle': rod(p.at(37,8),-2)
    if a=='drink':
        mx,my=44-22*lift,5-28*lift
        mug(p,mx,my,-4-14*lift)
        vx,vy=mx+7-23,my+7-3
        grip=p.at(23,3,-degrees(atan2(vx,vy)),.84,hypot(vx,vy)/31)
        wing(grip,0,0,0)

# The bath keeper is a barrel-shaped quadruped. Its eye sits above the muzzle;
# short ears, flat nose, and blunt toes distinguish it from a bear or marmot.
def yuzu(p,x,y,angle=0,scale=1):
    q=p.at(x,y,angle,scale,scale)
    shape(q,'#efb449',(-10,-1),(-10,-9,-4,-11),(0,-12,3,-10),(11,-12,14,-3),(17,7,9,10),(2,14,-6,10),(-11,8,-10,-1),edge='#91694b',w=1.7)
    line(q,'#fbd58a',2.2,(-6,-4),(-5,-7,-2,-7)); q.oval(8,6,.9,.9,'#bd8648'); q.oval(5,8,.8,.8,'#bd8648')
    line(q,'#705e45',1.8,(1,-9),(3,-15)); shape(q,'#88a873',(2,-13),(5,-20,15,-18),(12,-12,2,-13),edge='#627c59',w=1.35)

def steam(p,x,y,s):
    for j,k in [(0,1),(8,.7)]:
        line(p,'#93b7b2',1.75,(x+j,y-j*.3),(x+j-5*k,y-5*k,x+j-1*k,y-10*k),(x+j+4*k+s,y-16*k,x+j+1+s,y-20*k))

def bath(p,x,y,scale,s,fruit=True,front=False):
    q=p.at(x,y,0,scale,scale); wood='#bb8b64'; trim='#7a6352'
    if not front:
        q.oval(0,-8,25,7,'#d7ab79',trim,1.8); q.oval(0,-8,21,4.3,WATER,SEA,1.4)
        if fruit: yuzu(q,-6,-11,-6,.34)
        steam(q,4,-17,s); return
    shape(q,wood,(-25,-8),(-24,4,-20,8),(-3,15,20,9),(25,8,25,-8),(12,0,0,-1),(-16,-1,-25,-8),edge=trim,w=1.8)
    for u in [-14,-4,8,19]: line(q,'#906c50',1.15,(u,-1-abs(u)/7),(u*.91,8-abs(u)/8))
    line(q,'#dfb891',2.2,(-23,2),(0,14,23,3)); line(q,'#75928c',1.9,(-22,5),(0,16,22,6))

def paw(p,x,y,angle=0,back=False,length=18):
    q=p.at(x,y,angle); fur=SHADE if back else FUR
    shape(q,fur,(-5,-5),(1,-9,6,-3),(8,2,4,length-4),(11,length-3,10,length+1),(7,length+4,-4,length+2),(-9,length+2,-8,length-2),(-5,4,-5,-5),edge=COCO,w=1.95)
    for u in (2,6): line(q,COCO,1.2,(u,length),(u+.5,length+2))

def c_head(p,mood,tilt):
    # One continuous cheek and weighty, squared snout, a small far ear in profile.
    q=p.at(9,-25,tilt); q.oval(0,0,4.8,7.2,SHADE,COCO,1.7)
    shape(p,FUR,(-26,10),(-30,-8,-21,-18),(-16,-30,-3,-30),(14,-33,25,-20),(30,-10,36,-7),(44,-6,45,1),(50,14,43,20),(34,28,19,25),(7,34,-10,30),(-24,27,-26,10),edge=COCO)
    shape(p,SUN,(-16,-15),(-4,-30,14,-23),(19,-21,23,-16),(10,-23,-3,-18),(-11,-15,-16,-11),edge=None)
    shape(p,'#d3a477',(13,2),(18,-8,29,-8),(46,-8,45,5),(49,20,36,22),(20,27,12,19),(9,12,13,2),edge=None)
    q=p.at(-20,-21,-17+tilt*.6)
    shape(q,FUR,(-5,7),(-12,2,-10,-5),(-9,-12,-2,-11),(7,-11,8,-3),(8,3,3,7),edge=COCO,w=1.95)
    shape(q,'#ad7956',(-5,2),(-8,-6,-2,-6),(3,-6,4,-1),(4,3,0,3),edge=None)
    line(p,'#a16f55',1.5,(-2,-11),(4,-13,8,-10));
    if mood=='happy': line(p,COCO,2.2,(-1,-3),(3,-8,8,-4))
    elif mood in ('sleep','calm','stretch'): line(p,COCO,2.3,(-2,-4),(3,0,8,-5))
    else: p.oval(5,-4,2.3,3,COCO); p.oval(5.5,-5,.8,.85,CREAM)
    p.oval(1,5,5.8,2.7,'#daa18a')
    # Low, wide nostril at the very end, and two stout whiskers.
    shape(p,'#835d48',(34,-1),(37,-7,42,-5),(45,-3,43,0),(40,2,36,2),(33,2,34,-1),edge=COCO,w=1.5)
    line(p,COCO,1.5,(41,4),(44,10,42,13),(40,17,35,16))
    for u,v in [(23,7),(26,10),(20,11)]: p.oval(u,v,.85,.85,'#a37455')
    line(p,'#a87957',1.2,(26,9),(37,7)); line(p,'#a87957',1.2,(25,13),(35,14))

def towel(p):
    # The keeper's folded bath towel carries a hand-stitched hot spring symbol.
    q=p.at(-20,-24,-6)
    shape(q,'#82aaa0',(-14,-2),(-6,-8,10,-5),(17,-6,19,-2),(15,3,14,14),(2,19,-10,16),(-10,7,-14,-2),edge='#61736b',w=1.8)
    line(q,'#f3e3c1',1.65,(-9,11),(0,13,13,9)); line(q,'#edebcd',1.5,(-4,4),(0,8,7,3))
    for u in [-1,3]: line(q,'#edebcd',1.25,(u,3),(u-2,1,u,-1));
    for u in [-7,-3,4,8]: line(q,'#627f74',1.1,(u,16),(u,18))

def capybara(screen,a,i):
    t=2*pi*i/COUNTS[a]; s,c=sin(t),cos(t); e=(1-c)/2
    x,y=117,166; rot=0; sx=sy=1; hx,hy,ha=20,-25,0; fruitx=fruity=0; fruitang=0; mood='calm'
    legs=[[-25,16,0,17],[21,13,-5,18],[-29,18,4,19],[23,17,0,20]]
    if a=='idle': x=124; y=167; ha=-4
    elif a=='hello': rot=-8; x=120; y=164; ha=6+4*s; legs[3]=[24,8,-76-27*s,22]; mood='happy'
    elif a=='sleep': x=124; y=183; sy=.81; hy=-15+1.1*s; hx=19; ha=9; legs=[[-25,15,-65,14],[21,14,-69,12],[-28,20,-67,17],[20,20,-65,17]]; mood='sleep'
    elif a=='stretch': x=121; rot=5+9*e; y=160; hx=25; hy=-19+10*e; ha=4+7*e; legs[3]=[18,12,-46-20*e,28]; legs[2]=[-31,16,-6-11*e,26]; legs[0][3]=21; legs[1]=[23,9,-46,24]; mood='stretch'
    elif a=='jump':
        y+=[4,-11,-30,-15,5][i]; sy=[.90,1.04,1,1.03,.88][i]; rot=-9*s; ha=-5; fruity=-7*e; mood='happy'
        for j,l in enumerate(legs): l[2]+=(-1 if j%2 else 1)*40*e
    elif a=='run':
        x+=2*c; y-=4+4*abs(s); rot=3*s; hy+=2*c; ha=-5; fruitang=8*s; mood='alert'
        for j,l in enumerate(legs):
            k=(1,-1,-1,1)[j]; l[2]=k*47*c-6; l[3]=19-5*max(0,s*k)
    elif a=='shake': rot=3*s; ha=15*s; hx+=4*s; fruitang=-20*s; fruity=-6*abs(s); mood='happy'
    elif a=='drink': lift=[0,.44,1,.9,.22][i]; x=107; ha=2+8*lift; hy+=2*lift; legs[3]=[25,7,-47-34*lift,22]; mood='calm'
    elif a=='toilet': x=132; y=152+1.2*c; sx=.87; sy=.9; rot=-18+2*s; ha=10+3*c; legs[2]=[-18,17,-35,20]; legs[3]=[28,9,-39,20]
    elif a=='offwork': x=124; y=171+1.8*c; hy+=2*s; ha=-4-4*c; fruitang=4*s; mood='happy'
    if a=='toilet': commode(screen.at(269,0,0,-1,1))
    elif a=='offwork': bath(screen,126,191,2.12,s,False); steam(screen,177,167,s)
    else: screen.oval(123,207,49-5*e,3,(103,78,56,38))
    if a=='idle': bath(screen,51,199,.94,s); bath(screen,51,199,.94,s,front=True)
    elif a=='sleep': zzz(screen,170,113,s)
    elif a=='jump': drops(screen,61,182,c,-1); drops(screen,184,175,s)
    elif a=='shake': drops(screen,193,133,s); drops(screen,65,134,c,-1)
    p=screen.at(x,y,rot,sx,sy)
    for j in [0,1]: u,v,b,n=legs[j]; paw(p,u,v,b,True,n)
    shape(p,FUR,(-49,11),(-57,-5,-46,-19),(-36,-34,-14,-32),(7,-36,26,-25),(45,-19,44,-1),(48,17,26,23),(11,29,-13,26),(-41,30,-49,11),edge=COCO)
    shape(p,SHADE,(-47,7),(-36,23,-8,22),(14,26,40,10),(34,26,5,27),(-31,31,-44,18),edge=None)
    for j in [2,3]: u,v,b,n=legs[j]; paw(p,u,v,b,False,n)
    line(p,'#dfb182',1.7,(-46,-10),(-43,-19,-36,-22));
    for u,v in [(-42,1),(-37,3),(-39,7),(-29,2)]: line(p,'#a77653',1.1,(u,v),(u+3,v-1.7))
    towel(p); h=p.at(hx,hy,ha); c_head(h,mood,5*s)
    yuzu(h,1+fruitx,-40+fruity,-7+fruitang,.84)
    if a=='drink': mug(p,54+6*lift,11-26*lift,-6-13*lift,True)
    if a=='offwork':
        # Water laps over the belly; the forelegs disappear below its surface.
        q=screen.at(126,191,0,2.12,2.12)
        shape(q,WATER,(-25,-8),(-22,-10,-15,-8),(-11,-7,-7,-8),(-2,-9,4,-8),(12,-6,17,-8),(23,-10,25,-8),(26,0,2,3),(-16,4,-25,-8),edge=SEA,w=1.35)
        bath(screen,126,191,2.12,s,False,True); yuzu(screen,90-2*c,174+s,15,.50)
        line(screen,FOAM,1.8,(96,179),(100,181,105,179)); steam(screen,69,176,s)

def render(fn,action,index):
    im=Image.new('RGBA',(S*256,S*256)); fn(Pen(ImageDraw.Draw(im)),action,index)
    return im.resize((256,256),Image.Resampling.LANCZOS)

if __name__=='__main__':
    for fn in [penguin,capybara]:
        for action,n in COUNTS.items():
            dest=ROOT/fn.__name__/action; dest.mkdir(exist_ok=True,parents=True)
            for i in range(n): render(fn,action,i).save(dest/f'{i:02}.png')
        print(f'{fn.__name__}: {sum(COUNTS.values())} frames')
