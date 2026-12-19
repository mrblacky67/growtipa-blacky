"""Depth cards, moving practicals and time of day."""
from perform import *
from defocus import focus_layer
for path in Path('../../scene2/Cut06/room').glob('*.png'):
 im=Image.open(path);texture('loft_'+path.stem,im.resize((im.width*4,im.height*4),0))
for n in ['Door','Wooden Background','Bush','Clouds','Rose','Window Curtains','Wood Block','Royal Carpet']:
 if n not in gt._items():continue
 p=cut(n);texture(n,p.resize((p.width*8,p.height*8),0))
r=random.Random(13)
dust=[(r.uniform(0,480),r.uniform(0,330),r.uniform(.35,1.48),r.uniform(.18,1),r.uniform(.5,2)) for _ in range(235)]
gold=(.993,.857,.64);blue=(.607,.687,.739)
def motes(t,day,power=1):
 with shine():
    for u,v,w,sp,n in dust:
        x=u+17*sin(sp*t*.43+v)+5*cos(t*.78+u)
        y=(v-sp*t*2.66+4*cos(n+t*.39))%340
        br=.24*exp(-((x-y*.5-91)/89)**2)+.068
        draw('disk' if n>1 else 'glow',x,y,w,w,t*sp,mix((.77,.8,1.),(1.,.88,.72),day),br*power*(.31+.69*osc(t*n+v)))
def card(k,c=1,op=1):draw("loft_"+k,240,180,560,420,c=c,op=op)
def sky(t,day):
 draw('white',240,159,750,510,c=mix((.059,.073,.088),(.758,.766,.735),day))
 with shine():
    halo(230,213,713,342,(.94,.876,.733),.11+.28*day)
    for x,y,w,sp,h in dust[:102]:
        draw('disk',x,y,w,w,c=(.83,.9,1.12),op=(1-day)*sp*(.75+.25*sin(x+t*h)))
    for j in range(4):
        draw('Clouds',-2+125*j-15*sin(t*.1),72+j*17,156,69,c=(.98,.9,.84),op=day*.22)
def sun(k):
 return 1-step(85,92,k)+.65*step(140,149,k)-.65*step(164,175,k)
def hands(k):
 # Hands turn together; the bob reverses at the audible escapement.
 t=k/15
 mins=2*60+47+t/60
 m=2*pi*(mins%60)/60;h=2*pi*(mins%720)/720
 x,y=298,95
 for a,r,w in [(h,12.6,2.25),(m,18,1.15),(2*pi*floor(t)/60,19,.52)]:
    line(x-sin(a)*3,y+cos(a)*3,x+sin(a)*r,y-cos(a)*r,w,(.16,.081,.102) if w>.6 else (.74,.21,.16))
 draw('disk',x,y,3.66,c=(.38,.21,.13))
 z=.135*cos(pi*t);px,py=pt(x,122,0,68,z)
 line(x,122,px,py,1.67,(.8,.539,.27))
 for w,c in [(15,(.48,.24,.128)),(13,(1.,.69,.319)),(10,(.75,.463,.23)),(7,(1.,.773,.49))]:draw('disk',px,py,w,c=c)
 for sx in [-10,10]:
    line(x+sx,120,x+sx,158+sx*.63,.45,(.53,.318,.141))
    draw('white',x+sx,161+sx*.63,3.6,14,c=(.52,.301,.11))
    draw('white',x+sx-.71,161+sx*.63,.72,13,c=(.95,.632,.286))
 with shine():halo(px-2,py-2,12,13,gold,.59)
def room(k,d,blur=0):
 t=k/15;late=step(149,191,k)
 amb=mix((.42,.51,.67),(.791,.813,.779),d)
 sky(t,d)
 # Rain falling behind the narrow glass, painted on a more distant plane.
 with depth(.685):
    halo(125,126,172,362,(.27,.55,.78),.81)
    for i,(x,y,w,sp,n) in enumerate(dust[:100]):
        ax=77+x*.22;ay=32+(y+t*(89+68*n))%188
        draw('white',ax,ay,.40,4+3*n,.14,(.58,.76,.92),.12*sp,blur=.72)
 with focus_layer(blur):
    with depth(.72):
        card('attic',mult(amb,.841))
        with shine():halo(124,118,142,190,mix(blue,(.96,.929,.831),d),.133+.077*d)
        halo(300,150,101,300,(.017,.013,.04),.52)
        card('clock',mix((.43,.5,.63),(.817,.812,.795),d));hands(k)
        with shine():halo(290,95,58,53,gold,.11)
    card('boards',mult(amb,.79))
    with depth(.93):
        halo(106,267,215,25,(.01,.009,.02),.78)
        halo(375,265,240,43,(.015,.01,.025),.93)
        if 'loft_storage' in texs:card('storage',mult(amb,.84))
        card('bed',mix((.443,.462,.516),(.776,.79,.759),d))
        card('desk',mix((.595,.588,.586),(.83,.853,.843),d))
        with shine():
            halo(149,179,214,204,gold,(.196-.09*d)*(1-.37*late))
            halo(149,179,46,32,(1.12,.993,.807),.47-.21*d)
            draw('ray',148,212,68,72,0,gold,.325)
            halo(106,233,203,55,gold,.16)
    with shine():
        beam=mix((.554,.702,.804),(.987,.939,.857),d)
        for u in [117,130]:
            draw('ray',u+72,207,74,251,-.577+.017*sin(t*.18),beam,.213+.167*d)
        halo(226,279,233,51,beam,.133+.168*d,-.043)
        halo(400,234,136,57,blue,.069)
        halo(194,200,146,193,beam,.078+.049*d)
    card('loose',mix((.42,.48,.59),(.75,.75,.719),d),.86)
def front(k,d):
 t=k/15
 with depth(1.24):motes(t,d,.79)
 with depth(1.40):
    with focus_layer(3.2):card('jamb' if 'loft_jamb' in texs else 'near',(.57,.54,.61))
def key(k,d):
 t=k/15;light(*screen(124,81),.692+.145*d,t,d<.32)
 return mix((.702,.755,.755),(.964,.977,.951),d)
