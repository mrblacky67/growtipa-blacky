"""Ankle-local linkage. The two GT boots stay rigid, only the cuff below the skirt flexes."""
from acting import *
from dataclasses import dataclass

# Native trouser fabric from the same wardrobe. The skirt trim belongs to the
# torso. Removing that row from the boot keeps it from moving with the sole.
piece('stocking',blouse.crop((27,42,33,44)))
@dataclass
class Shoe:
    index:int
    boot:tuple
    ankle:tuple
    socket:tuple
    w:float
    h:float
    angle:float
    lift:float

def gait_at(k):
    pose=gait['poses'][str(k)]
    s=3.5
    ground=293.
    x=pose['x'];swing=pose['step']['swing']
    phase=pi*pose['step']['phase']
    # Carry the forward lean above the belt. Keep the hem centred and level
    # between both boots as they pass one another.
    lean=.043+.013*swing+.029*step(25,42,k)
    hem=.010+.009*sin(phase-.42)
    y=ground+s*pose['sink']*.58
    def p(u,v):return pt(x,y-8*s,s*u,s*(v+8),lean)
    def base(u,v):return pt(x,y-8*s,s*u,s*(v+8),hem)
    legs=[]
    for i in [1,0]:
        # Anchor is on the sole. Foot pitch rotates around the ankle socket.
        offset,lift,roll=pose['step']['feet'][i]
        width=(9.22 if not i else 8.45)*s
        height=3.17*s
        pitch=roll*.42
        heel=width/3
        ankle_height=height*.72
        rise=(width-heel if pitch>0 else heel)*abs(sin(pitch))+ankle_height*(cos(pitch)-1)
        lift=1.10*lift*s
        anchor=x+s*offset
        ankle=(anchor-s*.90,ground-ankle_height-rise-lift)
        boot=pt(*ankle,width*.5-heel,ankle_height-.5*height,pitch)
        # Keep the upper leg under its half of the skirt, carrying only a
        # fraction of the ankle travel. The sole remains in set coordinates.
        socket=base((-.94 if not i else .94)+.40*offset,-7.38)
        legs.append(Shoe(i,boot,ankle,socket,width,height,pitch,lift))
    coat=(*base(0,-25.5),hem)
    return x,y,s,ground,phase,swing,lean,p,legs,coat

def leg(a,s,draw_part='both',mask=False):
    i=a.index
    dx=a.ankle[0]-a.socket[0];dy=a.ankle[1]-a.socket[1]
    co,si=cos(a.angle),sin(a.angle)
    along=co*dx+si*dy;length=-si*dx+co*dy
    assert length>1.55*s
    if draw_part!='boot':
        # Extend under the skirt and INTO the opaque middle of the shoe.
        # In ankle space the two cloth edges run parallel to the shoe opening.
        extra=.26*s
        quad.program['skew'].value=st.scale*along*(length+2*extra)/length
        try:
            draw((0,3,'stocking'),(a.ankle[0]+a.socket[0])/2,(a.ankle[1]+a.socket[1])/2,
                s*(5.53 if not i else 5.14),length+2*extra,a.angle,
                1. if mask else ((.37,.35,.32) if not i else (.18,.17,.16)),kind=4 if mask else 1)
        finally:quad.program['skew'].value=0.
    if draw_part!='cuff':
        draw((0,3,'shoe%d'%i),*a.boot,a.w,a.h,a.angle,1. if mask else
            ((.435,.411,.373) if i==0 else (.234,.223,.205)),kind=4 if mask else 1)

def torso(coat,s,cc,mask=False):
    draw((0,3,'coat'),coat[0],coat[1],64*s,45*s,coat[2],cc,kind=4 if mask else 1)
