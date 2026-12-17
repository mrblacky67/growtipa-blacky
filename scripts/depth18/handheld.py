"""Continuous shoulder and wrist drift with separate, directional contact impulses."""
from math import exp,sin,cos,tau,radians
from bisect import bisect_right
from perspective import View

FPS=18
TICKS=24
COUNT=613
MASTER='After the Bell GT - Depth 18fps.mp4'
PREVIEW='After the Bell GT - Depth 18fps Preview.mp4'
STRENGTH=1.16
IMPACT=1.
# Changing the envelope never resets the operator's phase.
LEVELS=((0,.28),(19,.46),(32,.97),(47,1.23),(58,.88),(68,.32),(81,.32),
 (92,1.04),(111,1.17),(120,.85),(132,.72),(142,.57),(166,.65),(197,.58),
 (212,.82),(223,1.02),(250,.82),(265,1.08),(277,.87),(290,1.10),(309,.83),
 (320,.78),(338,.55),(350,1.09),(368,1.04),(385,.66),(403,.53),(423,.91),
 (442,.66),(470,.56),(497,.76),(508,.94),(525,.83),(534,1.12),(545,.90),
 (553,1.19),(566,1.19),(574,.93),(580,.49),(591,.55),(597,.77),(616,.46),
 (632,.71),(661,.79),(688,.74),(711,.56),(729,.45),(742,.31),(790,.18),(794,0.))
TIMES=tuple(v[0] for v in LEVELS)
# Kicks follow the visible action. The fourth wide at 578 has no kick.
KICKS=((34,2.4,-3.1),(50,6.8,7.6),(96,-2.6,3.5),(112,1.4,-7.7),
 (138,-3.4,2.7),(162,.8,-4.2),(214,-.9,3.8),(259,4.5,-2.8),
 (290,-3.7,1.4),(317,-2.7,2.6),(350,2.6,3.3),(365,-2.7,2.9),
 (418,1.4,-2.4),(501,1.2,2.5),(532,-4.2,5.5),(564,-1.7,8.2),(626,-1.1,2.2))

def level(f):
    i=bisect_right(TIMES,f)
    if i==0 or i==len(TIMES):return 0.
    a,x=LEVELS[i-1]; b,y=LEVELS[i]
    u=(f-a)/(b-a)
    return x+(y-x)*u*u*(3.-2.*u)

def offset(f):
    w=tau*f/TICKS
    g=level(f)*STRENGTH
    # Correlate the axes slightly. Vary the wrist phase with the shoulder.
    lean=.57*w+.71*sin(.213*w)
    wrist=1.51*w+.68*sin(.377*w+.35)
    x=5.8*sin(lean)+2.91*cos(wrist+.17)+1.54*sin(2.43*w+.74*cos(.51*w))+.48*cos(4.16*w)
    y=4.25*cos(.82*w+.54*cos(.23*w))+2.28*sin(wrist+.89)+1.25*cos(2.77*w+.51*sin(.44*w))+.53*sin(3.83*w)
    x,y=g*x,g*(y-.14*x)
    roll=g*(.092*sin(lean+.57)+.039*cos(wrist+.81))
    for tick,dx,dy in KICKS:
        dt=f-tick
        if -4.<dt<9.:
            p=IMPACT*(exp(-((dt-.56)/1.34)**2)-.34*exp(-((dt-3.)/1.83)**2))
            x+=dx*p
            y+=dy*p
    if 137<=f<214 or 336<=f<350 or 378<=f<409:roll=0.
    return x,y,radians(roll)

def rig(base,f):
    return View(base,offset(f)).plane()

def clock(index):
    return (index+.5)*TICKS/FPS
