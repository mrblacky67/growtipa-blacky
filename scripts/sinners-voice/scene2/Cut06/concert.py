"""Rephotograph the guitarist in the original Scene 1 set. Run in a separate process."""
from pathlib import Path
import sys,os,json
from timing import echoes,stage_frame,MEMORY,RETURN
from PIL import Image
HERE=Path(__file__).resolve().parent
base=(HERE/'../../scene1/Concert12').resolve()
out=HERE/'Study/band'
out.mkdir(exist_ok=True)
os.chdir(base)
sys.path.insert(0,str(base))
import film as f, perform as p, stage as st,venue as v
data={}
orig=p.guitar_hands
person=v.person
def tracked(i,x,y,s,t,face,d,nod,lean,e,cc,bl):
 if i==1:
    # Use the same head pivot as the original rig.
    from math import sin, pi
    hx,hy=p.pt(x,y,0,s*(-16+.26*sin(t*3+i)+e*.44*sin(p.beat(t)*pi)),lean*d)
    anchors['tilt']=(lean+nod)*d
    anchors['gaze']=p.pt(hx,hy,3.7*d*s,-10.5*s,(lean+nod)*d)
 return person(i,x,y,s,t,face,d,nod,lean,e,cc,bl)
v.person=tracked
def measured(i,b,energy,pfunc,inst,ax,ay,rot,gw,s,d,cc,bl):
 if i==1:
    q=p.fretwork.chart(i,b,energy)
    anchors.update(contact=inst(q.pick_x,q.neck),fret=inst(q.grip,q.neck),eye=pfunc(3.7,-26.5),width=gw,s=s,angle=rot)
 return orig(i,b,energy,pfunc,inst,ax,ay,rot,gw,s,d,cc,bl)
p.guitar_hands=measured
sheet=Image.new("RGB",(4*320,240*2))
angles={k:shot for shot in echoes for k in range(shot[0],shot[1])}
for k in [*range(MEMORY,RETURN),*angles]:
 fr=f.cue(-74)+k-MEMORY if k<RETURN else round(stage_frame(k))
 t=fr/15
 anchors={}
 f.begin()
 f.cues(t)
 v.focus_member=None
 st.bloom=.84
 st.vign=.561
 st.satval=.16
 if k in angles:
    a,b,anchor,z,center,truck,h=angles[k]
    u=(k-a)/(b-a-1)
    f.closeband(t,1,z*(1+.012*u),center,truck+.041*f.sm(u),0,h,(0,0))
 elif k<134:
    u=(k-126)/7
    f.closeband(t,1,7.85-.15*u,(.12+.038*u,.71),-.03,0.,0.,(0,0))
 else:
    u=(k-134)/14
    f.closeband(t,1,3.88+.12*f.sm(u),(.118,1.40),-.58+.14*f.sm(u),0,-.16,(0,0))
 st.grade=(1.,.986,1.,1.)
 im=f.output(fr)
 im.save(out/f'{k:03}.png',compress_level=1)
 data[k]=anchors
 if k in angles and k==a:print(k,anchor,tuple(round(x) for x in anchors[anchor]))
 samples=(126,128,131,133,134,139,145,148)
 if k in samples:
    j=samples.index(k)
    sheet.paste(im.resize((320,240),1),(j%4*320,j//4*240))
(out.parent/'anchors.json').write_text(json.dumps(data,indent=1))
sheet.save(out.parent/'band.jpg',quality=96)
