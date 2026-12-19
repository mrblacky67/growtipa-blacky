"""Original Scene 3 speech analysis with a stable node beneath the stem."""
from pathlib import Path
from math import pi
import numpy as np
from score import VO
W=1440
def sm(u):
    u=min(1.,max(0.,u))
    return u*u*(3.-2.*u)
def step(a,b,t):return sm((t-a)/(b-a))
from scipy.ndimage import gaussian_filter1d
from scipy.signal import hilbert, resample_poly
import soundfile as sf
raw,r=sf.read('../../scene3/Cut05/Audio/Belle B.mp3')
raw=raw.mean(1) if raw.ndim==2 else raw
# Compute the acoustic envelope, accent and vocal energy directly from the supplied file.
sample=resample_poly(raw,2000,r)
analytic=hilbert(sample)
rms=np.sqrt(gaussian_filter1d(sample**2,33))
level=np.clip(rms/.106,0,1.27)**.69
air=np.clip(gaussian_filter1d(abs(np.gradient(sample)),14)*16,0,1.15)
analytic/=np.maximum(.016,rms)
chron=np.arange(len(level))/2000.
grid=np.linspace(-.5,.5,1800)
def env(t):
 return float(np.interp(t,chron,level,left=0,right=0))
def update(k):
 t=(k-VO)/15
 live=env(t)
 a=sm(k/294)
 g=.61*a+.39*step(172,279,k)
 op=step(9,29,k)
 lift=step(285,300,k)
 x=grid
 def fetch(a,clip=level):
    return np.interp(a,chron,clip,left=0,right=0)
 # Speech advances at normal speed through the centre. Use the local
 # energy and its high frequency content to shape each crest.
 u=t+x*(1.37+.44*g)
 h=fetch(u)
 c=fetch(u,air)
 w=np.cos(x*pi)**1.36
 mag=(.09+.91*w)*(.44+.56*live)*(39+139*g)
 phase=x*(69+19*g)-t*4.27+1.82*np.sin(19*x+t*.81)
 voice=np.tanh(fetch(t+x*.111,analytic.real))*.135
 primary=mag*(h*(np.sin(phase)+.38*np.sin(phase*1.61+.75*t)+voice)+.25*c*np.sin(3.12*phase+.3*t))
 longwave=(11+32*g)*w*(.18+.71*h)*np.sin(27*x+2.02*t)
 body=gaussian_filter1d(primary,3.3)+longwave+1.45*w*np.sin(x*17+t*3)
 # Feed a single displacement and its local slope to the screen-space filter.
 body=gaussian_filter1d(body,1.3+5.8*g**2)
 body*=1.-.26*lift
 # Keep the root at the centre of the voice without translating the baseline.
 radius=np.abs(x)*W
 s=np.clip((radius-45.)/131.,0.,1.)
 body*=s*s*(3.-2.*s)
 slope=np.gradient(body)*len(body)/W
 return np.stack([body,slope],1).astype('f').tobytes(),(k/300.,op,lift,live)
