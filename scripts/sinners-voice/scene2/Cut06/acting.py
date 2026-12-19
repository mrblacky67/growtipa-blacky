"""Rushia. Contact and release on a common frame clock with mix.py."""
from perform import *
from timing import *
def piece(name,im):
 texture((0,3,name),im.resize((im.width*12,im.height*12),0));lighting_map(0,name,3,im)
blouse=avatar(0,17)[1]
coat_native=blouse.crop((0,0,64,45))
# Keep the continuous hem. Each outer one-pixel spur belongs to the old idle stance.
for u in (22,41):coat_native.putpixel((u,44),(0,0,0,0))
piece('coat',coat_native)
for i in range(2):piece('shoe%d'%i,blouse.crop((22+12*i,45,32+11*i,48)))
def fingering(f,pressure,count,k):
 # The whole native grasp hesitates a fret early, with a brief second effort.
 sh=step(9,13,f)
 loose=step(8,10,f)*(1-step(10,13,f))
 grip=5.13+1.46*step(3,6,f)+(2.61-2.36*pressure)*sh
 grip+=.38*pressure*(step(14,16,f)-step(17,20,f))
 grip-=(grip-5.13)*step(22,28,f)
 if k>=303:
    # Push to a higher fret on the approach, then pull back into the hand-off.
    grip+=.86*step(303,334,k)+.74*step(368,374,k)-1.1*step(391,399,k)
    grip+=.54*(step(412,418,k)-step(421,425,k))
 drift=sh*(1-step(13,15,f))
 # Rest on each side of the strings. Hit on the centre of each contact frame.
 swing=-1.
 for j in range(count):swing+=(-1)**j*2*step(7*j-2.46,7*j+2.46,f)
 swing+=(-1-swing)*step(24,28,f)
 if f>28:swing=-1+step(28,30,f)
 # Give the fastest attacks more travel without changing contact times.
 if k>=303:
    swing*=1+.20*step(303,430,k)
    if k>=436:swing*=-1.12
 axis=-6.5*36/512
 return fretwork.Stroke(axis,grip,loose,.255+.031*(grip-6),-5.5-.5*swing,axis+(1.33+.48*pressure)*swing,-.78-.14*swing,drift)

def hair_and_face(layer,head,s,angle,tint,pose=0,d=1):
 draw((0,layer,pose),*head,64*s*d,64*s,angle,tint,kind=1)
def expression(k,f):
 # The neutral mouth, lowered gaze and four-frame blink are from Cut 03.
 for fr in (78,103,161,192,218,272,347):
    if k in (fr,fr+3):return 18
    if k in (fr+1,fr+2):return 21
 if k<68:return 16 if k<60 else 17
 if k<126:return 20 if 14<=f<=22 else 16 if f<13 else 17
 if k<=152:return 24
 if k<168:return 17 if k<159 else 20
 if k<237:return 16 if f<13 else 17
 # Hold a single gaze over the faster hand inserts.
 if k in (297,298):return 21
 if k==299:return 18
 if k<303:return 17
 if k<339:return 16
 if k<364:return 17
 if k<392:return 16
 if k<420:return 17
 if k<435:return 16
 return 19 if k<438 else 17
# Catch the silhouette on the handover, then let the two players diverge.
handover=json.loads(Path('Study/anchors.json').read_text())
def actor(k,cc=None):
 t=k/FPS
 f,pressure,count=phase(k)
 force=step(149,262,k)
 lock=step(13,17,f)*(1-step(23,28,f))*pressure
 recoil=pressure*(step(14,19,f)-step(19,27,f))
 pulse=.43*sin(2*pi*f/15-.64)*exp(-max(f-22,0)*.37)
 # The jaw leads. She chokes off a note, checks her hand and lunges back in.
 brace=step(157,161,k)-step(164,169,k)
 lunge=step(164,168,k)-step(168,177,k)
 chop=(step(0,4,f)-step(6,13,f))+(step(10,14,f)-step(16,21,f))
 lean=.012*pulse+.012*sin(t*2.07)+.036*recoil+.047*force-.033*brace+.052*lunge+.034*force*chop
 nod=.021+.021*sin(t*3)+.044*pulse+.086*recoil+.055*force-.085*brace+.094*lunge+.064*chop*force
 # The shoulders load up through the fast riff. Take the weight off before the last hit.
 drive=step(315,432,k)
 anticipation=step(421,434,k)-step(436,443,k)
 lean+=.033*drive*chop-.068*anticipation+.041*step(440,443,k)
 nod+=.036*drive*chop-.067*anticipation+.103*step(440,443,k)
 x=232;s=2.65;y=278.;d=1
 def p(u,v):return pt(x,y,s*d*u,s*v,lean*d)
 face=expression(k,f)
 head=p(0,-16+.20*sin(t*2.3)+.21*pulse+.47*lock+.33*force*chop)
 th=d*(lean+nod)
 ax,ay=p(2.88,-9.52+.14*pulse+.095*sin(t*2)-.21*lock+.16*force*chop)
 rot=-.137+.42*lean+.011*pulse-.013*lock-.048*step(117,124,k)*(1-step(149,157,k))+.023*force*chop
 if k>=237:
    rot-=.046
    if k<=246:
        rot+=(handover['247']['angle']-rot)*step(241,246,k)
    for _,b,point,*_ in echoes:
        if b<=k<b+5:
            weight=1-step(0,5,k-b)
            if point=='eye':
                # Ease the head into the downstroke after looking across the cut.
                th+=(handover[str(b-1)]['tilt']-th)*weight*.91
            else:
                rot+=(handover[str(b-1)]['angle']-rot)*weight
 def inst(u,v):return pt(ax,ay,.918*s*u,.918*s*v,rot)
 q=fingering(f,pressure,count,k)
 if cc is None:
    return dict(fret=inst(q.grip,q.neck),eye=pt(*head,3.7*s,-10.5*s,th),contact=inst(q.pick_x,q.neck),width=33.048*s,s=s,angle=rot)
 hair_and_face(0,head,s,th,cc,d=d)
 draw((0,1,0),x,y-16*s,64*d*s,64*s,0.,cc,kind=1)
 hair_and_face(2,head,s,th,cc,face,d)
 guitar_hands(0,t*2,.21+.24*force,p,inst,ax,ay,rot,33.048*s,s,1,cc,0,q)
