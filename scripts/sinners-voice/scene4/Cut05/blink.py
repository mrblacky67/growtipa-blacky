"""Render four seconds of new matched exposures with Scene 3's room and stage rigs."""
import os,sys
from pathlib import Path
from math import sin,cos
here=Path(__file__).resolve().parent
out=here/'Study'/'Blink'
out.mkdir(exist_ok=True)
base=here.parents[1]/'scene3'/'Cut05'
os.chdir(base)
sys.path.insert(0,str(base))
import film as f
from PIL import Image,ImageDraw

# Same body, lens and hand on both sides of every blink. No running exposures.
spans=[(0,7,False),(7,13,True),(13,19,False),(19,24,True),
       (24,29,False),(29,34,True),(34,38,False),(38,42,True),
       (42,46,False),(46,49,True),(49,52,False),(52,55,True),
       (55,57,False),(57,60,True)]
def room(j):return next(p for a,b,p in spans if a<=j<b)
def make(j):
    # The new riff has three steps per second.
    k=397+round(j*180/185)
    p=f.Pose(k)
    p.face=16 if j<34 else 24
    for a in (7,29,46,59):
        if a-1<=j<=a+1:p.face=[18,21,18][j-a+1]
    p.lean*=.8
    p.nod-=.038
    if j<24:
        u=j/23
        key='portrait';s=17.8+3.2*u;cx=685+38*u;cy=413
        q=(1.7,-22.15);track=.45-.23*u;low=1.55
    elif j<38:
        u=(j-24)/13
        key='pick';s=49+5*u;cx=681+38*u;cy=550
        q=(-1.4,-9.5);track=.1;low=.08
    elif j<52:
        u=(j-38)/13
        key='portrait';s=24.1+1.8*u;cx=703;cy=378
        q=(2.,-22.5);track=.27-.34*u;low=1.28
    else:
        u=(j-52)/7
        key='eyes';s=43+4.2*u;cx=718;cy=440
        q=(3.45,-25.6);track=.13;low=.06
    cam=key,cx-q[0]*s+3.5*sin(j*.38),cy-q[1]*s+3.4*cos(j*.47),s,track,low
    f.begin()
    if room(j):f.dimroom(k,p,cam)
    else:f.stage_scene(k,p,cam)
    f.st.finish(600+j)
    return Image.frombytes('RGB',(1440,1080),f.frame.read(components=3,alignment=1))
if __name__=='__main__':
    grid=Image.new('RGB',(4*278,4*208))
    sel=[1,8,16,22,25,31,35,39,44,47,50,52,55,57,58,59]
    for j in range(60):
        a=make(j)
        a.save(out/('%02d.png'%j),compress_level=1)
        if j in sel:
            n=sel.index(j)
            p=a.resize((278,208),1)
            ImageDraw.Draw(p).text((4,4),str(j),stroke_width=1,stroke_fill="black")
            grid.paste(p,(n%4*278,n//4*208))
    grid.save(here/'Study'/'newblink.jpg',quality=94)
