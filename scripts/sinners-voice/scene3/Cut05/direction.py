"""Scene 1, exposure sheet in 15 fps delivery frames. All angles in radians."""
from math import floor,cos,sin,exp,pi
def ramp(a,b,k):
    x=max(0,min(1,(k-a)/(b-a)))
    return (3-2*x)*x*x

def curve(k,*points):
    value=points[0][1]
    for (a,x),(b,y) in zip(points,points[1:]):
        if k<=b:return x+(y-x)*ramp(a,b,k)
    return points[-1][1]

def mark(k,*pairs):
    return next(y for x,y in reversed(pairs) if k>=x)

def held(k):
    # Keep the big intervals between poses. Animate quickly through the accent.
    return 1.25*round(.8*k)

def vocal(k):
    # Breath, vowel onset, sustain, recovery. The jaw has its own exposure sheet.
    return curve(k,(0,.075),(12,.05),(17,-.11),(27,-.16),(36,.013),(43,.072),
        (53,-.095),(58,-.064),(62,-.029),(68,-.19),(76,-.153),(82,-.196),
        (90,-.042),(96,.014),(104,.08),(124,-.139),(133,-.084),(150,.07),
        (154,-.12),(162,-.096),(171,-.172),(181,.07),(192,.16),(210,.08),
        (223,-.121),(233,-.06),(241,-.125),(249,.06),(285,.079),
        (291,.084),(295,.038),(303,-.146),(308,-.103),(314,-.185),(322,-.14),
        (328,.031),(335,.102),(344,-.022),(376,.07),(389,.076),(395,-.088),
        (402,-.206),(411,-.171),(417,-.237),(424,-.126),(430,.04),(441,.13),
        (644,.04),(666,.13),(675,-.024),(683,.107),(696,-.066),(701,.04))

def handheld(t,ix):
    # A slow load, a smaller return and a single impact. Stable through the match cut.
    k=round(t*15)
    pressure=(.72,.54,.85,.71,.80,.29,.30,.64,.97,.81,.62,.74,.55,.49,
              .9,.21,.51,.30,.35,.74,.12,.08,.05)[ix]
    if ix==5 and k>=209:pressure=.22
    if k>=701:pressure=.38*(1-ramp(702,724,k))+.085*ramp(737,758,k)
    x=(5.38*sin(2.37*t+.15*sin(t*2))+2.85*cos(4.68*t-.26)+1.26*sin(9.79*t+.46))
    y=(4.64*cos(2.82*t+.38)+2.42*sin(5.73*t+.13)+1.33*cos(11.21*t+.73))
    impulse=0.
    for start,size in [(98,3.1),(331,6.4),(428,3.5),(487,4.0),(662,4.2)]:
        dt=k-start
        if 0<=dt<7:impulse+=size*(1,.54,.07,-.13,-.09,-.04,0)[dt]
    return (pressure*x+impulse*.21)/1440.,(pressure*y+impulse)/1080.
