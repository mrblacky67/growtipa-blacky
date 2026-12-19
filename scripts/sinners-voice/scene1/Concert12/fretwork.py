"""Concert 12. Two-handed contacts, using native GT sprite units in the instrument's chart."""
from math import sin, cos, pi, floor
from dataclasses import dataclass

def smooth(a,b,x):
    f=max(0.,min(1.,(x-a)/(b-a)))
    return f*f*(3.-2.*f)

def strings(i):
    # Source line at y=111. Centre and limits from the unrotated artwork.
    w,h,width,last=(496,240,35.5,425) if i==1 else (512,224,35.8,431)
    return (111.5-.5*h)*width/w,(last-w*.5)*width/w

@dataclass(frozen=True)
class Stroke:
    neck: float
    grip: float
    release: float
    angle: float
    pick_x: float
    pick_y: float
    wrist: float
    trailing: float

# In each pair of beats, settle at a fret, pull away slightly, slide, then press.
# The fretting hand stays clear of the tuners even on the longest slide.
def chart(i,b,energy):
    axis,_=strings(i)
    electric=i==1
    frets=(6.22,8.43,7.14,9.06,8.41,6.22,7.14,5.14) if electric else (6.28,7.61,6.28,8.86,7.61,5.14,6.28,7.61)
    n=floor(b*.5)
    phase=b-2*n
    x0,x1=frets[n%8],frets[(n+1)%8]
    slide=smooth(1.14,1.91,phase)
    loose=smooth(1.03,1.33,phase)*(1.-smooth(1.68,1.97,phase))
    fret=x0+(x1-x0)*slide
    # Let the wrist lead the forearm by about one exposure on slides.
    trailing=fret-(x0+(x1-x0)*smooth(1.32,2.09,phase))
    if phase<.09:
        trailing=(x0-frets[(n-1)%8])*(1.-smooth(1.32,2.09,phase+2))
    roll=.36+.061*(fret-7.)+.028*loose+.032*trailing
    # One downbeat every 4.865 exposures. Carry a recognisable contact
    # through the quicker part of the swing, then ease into the recovery.
    # Pin the contact to one actual exposure even when 185 BPM lands between frames.
    beat_id=floor(b)
    interval=900./185.
    f0=round(beat_id*interval)
    f1=round((beat_id+1)*interval)
    k=round(b*interval)
    phi=2*pi*(beat_id+(k-f0)/(f1-f0))
    swing=sin(phi+.14*sin(phi))
    strength=(.75+.25*energy)*(.91+.09*cos(pi*b))
    sweep=(1.58 if electric else 1.15)*strength*swing
    lag=sin(phi-.46)
    tip=-4.97-.24*swing*swing+.12*cos(phi)
    return Stroke(axis,fret,loose,roll,tip,axis+sweep,-1.04+.149*lag+.032*sin(pi*b),trailing)
