"""Pinhole projection for parallel sprite planes. Pure Python, no renderer required.

Lengths are in 1200 x 675 stage units at the convergence plane, Z=1. A
card's d=1/Z. d=0 is reserved for the display overlay. The camera trucks
off-axis and shifts the principal point to track a subject without rolling.
"""
from dataclasses import dataclass
from math import sin, cos
from bisect import bisect_right

HOME=(600.,337.5,1.,0.)

# start tick: (horizontal travel, vertical travel, point of peak speed,
# fraction of the magnification supplied by a physical push). Negative X
# tracks left. Each setup has its own lens and resets only on a hard cut.
TRAVEL={
 27:(-49,  8,.51,.50), 45:( 82, 49,.37,.58), 87:( 84,-36,.52,.74),
 106:(16, 10,.54,.43),112:(-52,-20,.38,.54),123:(-37, -4,.51,.26),
 214:(74,-21,.64,.64),231:( 63,-14,.39,.54),258:(122,-18,.61,.60),
 274:(-52,12,.73,.75),291:(-97, -9,.34,.57),316:(-39,-3,.41,.60),
 350:(77,-10,.37,.68),364:( 52, -7,.45,.55),378:( 16,-7,.40,.35),
 418:(67,-20,.48,.73),441:( 25, -6,.34,.39),
 472:(91,-10,.54,.50),500:( 58,  4,.32,.60),
 529:(38, -7,.70,.84),546:( 84,  1,.42,.68),562:(20,-23,.64,.81),
 578:(56,-17,.28,.48),591:( 47, -5,.35,.55),
 622:(142,-33,.57,.62),681:( 63,-8,.32,.52),
}

def ease(u,peak):
    """Integrate a smooth velocity pulse with zero speed at both ends."""
    def side(t):
        return t*t*t*(2.-t)
    if u<peak:
        return peak*side(u/peak)
    return 1.-(1.-peak)*side((1.-u)/(1.-peak))

@dataclass(frozen=True)
class View:
    base:tuple=HOME
    jitter:tuple=(0.,0.,0.)
    travel:tuple=(0.,0.)
    push:float=.55

    def plane(self,d=1.):
        if d==0:
            return HOME
        x,y,zoom,angle=self.base
        jx,jy,roll=self.jitter
        a=angle+roll
        # A physical dolly by q maps a point at Z to Z-q. Share extreme
        # magnifications with the lens so a nearby card cannot hit the eye.
        q=self.push*(1.-1./zoom)
        if d<0. or 1.-q*d<=.05:
            raise ValueError('Card lies outside the camera frustum')
        size=zoom*(1.-q)/(1.-q*d)
        tx,ty=self.travel
        # Shift the projected view by zoom*truck so Z=1 stays registered.
        # Shake is in image space, common to all optical depths.
        shift=d-zoom/size
        c,s=cos(a),sin(a)
        cx=600.+(x-600.)*d+tx*shift-(jx*c+jy*s)/size
        cy=337.5+(y-337.5)*d+ty*shift-(jy*c-jx*s)/size
        return cx,cy,size,a

    def point(self,x,y,d=1.):
        cx,cy,z,a=self.plane(d)
        return (600.+z*((x-cx)*cos(a)-(y-cy)*sin(a)),
                337.5+z*((x-cx)*sin(a)+(y-cy)*cos(a)))

def view(t,cuts,base,jitter):
    i=bisect_right(cuts,t)-1
    if i<0 or i>=len(cuts)-1:
        return View()
    start,end=cuts[i:i+2]
    dx,dy,peak,push=TRAVEL.get(start,(0.,0.,.5,.45))
    u=(t-start)/(end-start)
    # Retain some speed at a cut, then brake inside the new composition.
    p=.18*u+.82*ease(u,peak)-.5
    return View(base,jitter,(p*dx,p*dy),push)
