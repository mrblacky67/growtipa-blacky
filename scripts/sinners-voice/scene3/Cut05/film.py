"""Rushia, Scene 3. Concert and bedroom share one contact and pose clock."""
from score import *
import score as edit
import roomlight as home
import venue as v
import audience as aud
import inner
from rushia import *
from defocus import focus_layer
from score import marks, shots, shot, real, FPS, N
from functools import lru_cache
from dataclasses import dataclass
# Two slightly diverging colour temperatures at opposite ends of the stage.
lilac=(.85,.49,1.42);cyan=(.32,.96,1.28);peach=(1.4,.54,.43)
blush=(1.38,.34,.57);moon=(.83,.92,1.44)
# The concert is her projection. Only Rushia stands on stage.
v.members=[]
S=.071
SOLE=(0.,1.35,1.48)
X,Y,SROOM=232,278,2.65
@lru_cache(None)
def first(start,key):
    return Pose(start).anchor(key)
def camera(k):
    i=shot(k)
    start,key,s0,s1,cx,cy,tr0,tr1,low=shots[i]
    u=sat((k-start)/max(1,marks[i+1]-start-1))
    a=.23*u+.77*sm(u)
    s=s0+(s1-s0)*a
    track=tr0+(tr1-tr0)*a
    q=first(start,key)
    # One shared film gate for both spaces, including the perspective centre shift.
    amp=(.61 if key in ('string','eyes','fret','pick') else 1.)*(1-step(622,657,k))
    t=k/FPS
    dx=(2.15*sin(t*3.27)+1.23*cos(t*8.29)+.57*sin(13.1*t))*amp
    dy=(2.81*cos(t*2.41)+.87*sin(t*5.2)+.71*cos(11.18*t))*amp
    dx+=min(22.,s*.59)*a*(-1 if i%2 else 1)
    dy+=min(16.,s*.43)*a
    if start==300:dy=0;dx=0
    tx=cx-q[0]*s+dx
    ty=cy-q[1]*s+dy
    return key,tx,ty,s,track,low
def align(tx,ty,s,truck,low):
    # Only translation moves the background. No roll, and no independent sprite zoom.
    dist=8.4 if 17<s<=26 else 5.34 if s>26 else (9.1 if s>10 else 16.2)
    eye=(truck,SOLE[1]+low,SOLE[2]+dist)
    aim=SOLE
    focal=(s/S)*hypot(dist,hypot(low,truck))
    v.lens(eye,aim,focal,0,(tx-720,ty-540))
    return v.locate(*SOLE)
def cue(k):
    b=edit.beat(k)
    t=48+(k-300)/15.-16*60/185*4
    v.cues(t)
    # Restore stage brightness independently of Scene 1's blackout.
    v.show=1.;v.closing=0.
    v.accent=.62*exp(-((b-round(b))/.21)**2)+.38*exp(-((b-2*round(b/2))/.33)**2)
    v.vol=.72+.208*v.accent
    v.A=mix((.38,.53,1.33),blush,osc(b*.22-.87)*.84)
    v.B=mix((.20,.91,1.35),moon,osc(b*.23+.59))
    return t
def stage_lights(k,t,x,y,s):
    b=edit.beat(k)
    with shine():
        c=mix(blush,peach,.64*osc(t))
        halo(x-4*s,y-20*s,s*51,s*52,v.B,.22+.124*v.accent)
        halo(x-9*s,y-32*s,s*24,s*33,c,.27)
        # The original star is echoed in a backlit cloud of loose petals.
        if s<26:
            # A pale overhead pool gives the soloist a centred silhouette.
            v.beam3('ray',(-.38,8.15,1.12),(.15,1.355,1.34),3.96,moon,.177)
            v.flat('glow',0.,1.357,1.34,4.9,2.34,moon,.35)
        if s<17:
            v.fog((0,5.8,-1.73),7.,moon,.22)
            v.flare((-.87,4.37,-1.33),1.65,peach,.67,.35)
            v.flare((.67,3.31,-1.23),1.41,v.B,.62,.46)
def stage_scene(k,pose,cam):
    key,tx,ty,s,truck,low=cam
    t=cue(k)
    st.dream=1.;st.vign=.51;st.satval=.26;st.bloom=1.24
    st.expval=.952
    st.grade=(.986,.975,1.03,1.)
    if key=='house':st.expval=.918;st.bloom=1.12;v.vol*=.88
    x,y,m=align(tx,ty,s,truck,low)
    assert abs(m*S-s)<.001 and hypot(x-tx,y-ty)<.001
    blur=min(7.1,max(0,(s-9.)*.157))
    with focus_layer(blur):
        v.venue(t)
    stage_lights(k,t,x,y,s)
    # Floor shadows follow the same plane as the deck, after light spill.
    assert s>26 or v.locate(0.,1.35,3.4)[1] > y+3*s
    v.flat('glow',-.16,1.353,1.77,3.83,2.96,(.033,.019,.071),.89)
    v.flat('glow',.01,1.354,1.55,3.01,1.53,(.037,.012,.066),.96)
    for foot in (-5.2,5.6):
        halo(x+s*foot,y+.04*s,19*s,2.68*s,(.014,.006,.024),.98)
        halo(x+s*foot,y-.04*s,12*s,.94*s,(.008,.005,.017),.87)
    light(x+17*s,y-43*s,1.18+.28*v.accent,t,True)
    pose.draw(x,y,s,(1.025,.906,1.01))
    with focus_layer(min(5.23,blur*1.22)):
        v.edge(t)
    if key=='house':
        aud.barrier(t)
        aud.crowd(t)
    aud.backlight(t)
    if s<18:
        with shine():
            v.fog((-2.3,3.23,1.75),6.34,cyan,.235)
            v.fog((3.79,3.4,-.6),5.03,lilac,.14)
    if key in ('portrait','house'):
        with shine():
            v.fog((-2.54,2.,2.02),4.21,blush,.21)
            v.fog((2.71,1.47,2.43),5.3,cyan,.19)
    aud.specks(t,.73,112)
    inner.flowers(k,58 if key=='house' else 27,.74)
def dimroom(k,pose,cam):
    key,x,y,s,track,low=cam
    t=k/15.
    # Camera plane is registered to the same point of the same moving figure.
    scale=s/SROOM
    lx=X-(x-720)/scale
    ly=Y-(y-540)/scale
    setcam3(lx,ly,scale,0,(lx-235)*.062+track*7,(ly-182)*.067,.086)
    assert hypot(screen(X,Y)[0]-x,screen(X,Y)[1]-y)<.001
    blur=min(5.7,max(0.,(s-10.)*.138))
    st.dream=.12
    st.bloom=1.115;st.expval=.99;st.vign=.603;st.satval=.47
    st.grade=(.912,.994,1.05,1.)
    home.room(k,0.,blur)
    with depth(.98):
        # An untouched guitar in the corner with the blanket over its lower half.
        with focus_layer(blur*.47):
            halo(352,268,68,13,(.011,.008,.029),1.)
            halo(318,271.2,24,6,(.011,.008,.029),1.)
            halo(350,266,40,5,(.012,.011,.023),1.)
            draw(('inst',0),344,221,91,None,-1.82,(.55,.59,.703),kind=12)
            draw('cover',350,246,48,43,-.04,(.49,.46,.61))
            draw('daisy',318,258,14,26,c=(.76,.72,.84))
            with shine():halo(318,248,41,44,moon,.19)
    shadow(X,Y,SROOM)
    light(*screen(123,57),.96,t,True)
    pose.draw(X,Y,SROOM,(.651,.715,.823),True)
    home.front(k,0.)
texture('cover',ramp(cut('Blanket Cape'),'121124 2e2446 51405e 806b87 b7adc4').resize((220,160),0))

def take(k):
    if k<300:
        return 0
    begin()
    p=Pose(k)
    cam=camera(k)
    if real(k):dimroom(k,p,cam)
    else:stage_scene(k,p,cam)
    return shot(k)

def finish(k):
    if k<300:
        inner.update(k)
        return
    st.finish(k)
    if 300<=k<308:inner.reveal(k)

def output(k):
    finish(k)
    return Image.frombytes('RGB',(W,H),frame.read(components=3,alignment=1))
