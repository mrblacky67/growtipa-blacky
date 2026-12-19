"""One body, one pick chart. Her hands continue moving when there is nothing to hold."""
from perform import *
from score import beat as count,real
from fretwork import Stroke
from dataclasses import dataclass
@dataclass
class Pose:
 k:int
 def __post_init__(self):
    k=self.k;t=k/15
    b=count(k)
    ring=exp(-((b-round(b))/.205)**2)
    drift=step(565,611,k)
    live=1-step(598,622,k)
    phi=2*pi*b
    self.b=b
    self.live=live
    self.lean=.017*sin(2.04*t)+live*(.037*sin(b*pi*.5-.83)+.017*ring)
    self.nod=.028*sin(t*1.88)+.033+live*(.068*sin(.5*pi*b+.12)+.017*cos(phi-.51))-.106*step(313,323,k)+.122*step(346,373,k)
    self.nod+=.036*step(411,418,k)-.145*step(514,529,k)+.079*step(539,554,k)
    self.bob=live*(.43*sin(.5*phi+.38)+.34*ring)+.22*cos(t*2)
    self.rot=(-.135+.54*self.lean-.033*cos(.5*phi)*live)*step(299,317,k)
    self.face=17
    for frame,pose in [(300,17),(319,21),(326,18),(327,16),(338,22),(369,24),(380,17),(386,16),
        (414,17),(426,16),(464,17),(475,21),(484,18),(485,16),(491,17),
        (499,16),(514,22),(526,19),(532,17),(553,16),(565,17),(571,18),(573,16),(576,18),(577,21),(578,18),(579,16),
        (586,18),(587,21),(588,18),(589,24),(591,16),(593,18),(594,21),
        (595,18),(596,24),(598,18),(599,21)]:
        if k>=frame:self.face=pose
    # Alternate actual string crossings with snap and a slower release.
    n=floor(b)
    a,c=round(n*900/185),round((n+1)*900/185)
    frac=sat((k-300-a)/max(c-a,1))
    phase=2*pi*frac
    sweep=sin(phase+.168*sin(phase))*(1.6+.26*osc(b*pi*.5))
    idx=floor(b/2);f=b-idx*2
    frets=(5.13,6.73,8.46,6.65,7.38,9.12,8.3,5.91)
    x0=frets[idx%8];x1=frets[(idx+1)%8]
    release=step(1.02,1.39,f)-step(1.65,1.96,f)
    grip=x0+(x1-x0)*step(1.13,1.9,f)
    axis=-6.5*36/512
    self.q=Stroke(axis,grip,release,.28+.033*(grip-6),
          -5.52-.53*sweep*live,axis+sweep*live,-.82-.14*sweep,.41*release)
 def rig(self,x,y,s):
    def p(u,v):return pt(x,y,s*u,s*v,self.lean)
    head=p(0,-16+self.bob)
    th=self.lean+self.nod
    ax,ay=p(2.88,-9.52+.18*self.bob)
    def inst(u,v):return pt(ax,ay,.918*s*u,.918*s*v,self.rot)
    return p,head,th,ax,ay,inst
 def anchor(self,key):
    p,head,th,ax,ay,inst=self.rig(0,0,1)
    gaze=pt(*head,3.72,-10.5,th)
    return dict(string=inst(.68,self.q.neck),pick=inst(self.q.pick_x,self.q.neck),fret=inst(self.q.grip,self.q.neck+.31),
        eyes=gaze,portrait=(1.97,-22.15),house=(0.,-18.5),room=(0.,-18.5),back=(0.,-18.5))[key]
 def draw(self,x,y,s,cc,empty=False):
    k=self.k
    p,head,th,ax,ay,inst=self.rig(x,y,s)
    draw((0,0,0),*head,64*s,64*s,th,cc,kind=1)
    draw((0,1,0),x,y-16*s,64*s,64*s,0.,cc,kind=1)
    draw((0,2,self.face),*head,64*s,64*s,th,cc,kind=1)
    guitar_hands(0,self.b,.78 if not empty else .0,p,inst,ax,ay,self.rot,33.048*s,s,1,cc,0,self.q,empty)
