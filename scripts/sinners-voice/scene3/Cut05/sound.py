"""Stereo sound design. Keep a dry centre and let the doubles move outside it."""
import os
from score import *
from pathlib import Path
from measure_song import read_audio
import numpy as np, soundfile as sf
from scipy import signal as ss
from scipy.ndimage import gaussian_filter1d, maximum_filter1d, uniform_filter1d
rng=np.random.default_rng(511)
R=48000
U=R//FPS
M=N*U
out=Path('Final')
out.mkdir(exist_ok=True)
def shaped(x,lo,hi):
 return ss.sosfilt(ss.butter(2,[lo,hi],btype='bandpass',fs=R,output='sos'),x,axis=0)
def ease(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
def unit(x):
 return x/max(np.std(x),1e-8)
def put(bus,pos,x,gain=1,pan=0):
 p=round(pos*R)
 a=max(0,-p)
 n=min(len(x),M-p)
 if a>=n:return
 s=x[a:n]
 if x.ndim==1:s=s[:,None]*np.sqrt([1-pan,1+pan])
 bus[p+a:p+n]+=s*gain
def verb(x,dur,lo,hi,pre=.02):
 t=np.arange(round(dur*R))/R
 ans=[]
 for side in [0,1]:
    ir=shaped(rng.normal(size=len(t)),lo,hi)*np.exp(-5*t/dur)*ease((t-pre)/.057)
    ir/=np.linalg.norm(ir)
    for dt,amp in [(.058,.16),(.095,.1),(.154,-.086)]:
        ir[int((pre+dt+.009*side)*R)]+=amp
    ans.append(ss.oaconvolve(x,ir))
 return np.stack(ans,1)
def window(x,ds=.022,de=.022):
 t=np.arange(len(x))/R
 return x*ease(t/ds)*ease((t[-1]-t)/de)
def bitcrush(x,inside=False):
 # Time is in the finished mix, including the 4-frame lead. Reduce the
 # number of sample values and the held-sample rate as each sentence lands.
 n=min(len(x),20*R)
 t=np.arange(n)/R
 keys=np.array([0,2.95,6.44,9.53,12.30,14.64,16.21,18.46,19.67,20.])
 bits=np.interp(t,keys,[16,16,6.9,5.8,5.05,4.45,4.1,3.82,3.48,3.48])
 hz=np.interp(t,keys,[48000,48000,16300,10300,8200,6830,5700,4650,3850,3780])
 wet=np.interp(t,keys,[0,0,.39,.54,.63,.69,.75,.78,.81,.81])
 if inside:
    wet=np.minimum(.99,wet*1.2)
    bits-=.55
    hz*=.79
 # A common sample clock for both channels leaves the stereo image in place.
 clock=np.floor(np.cumsum(hz/R))
 sample=np.maximum.accumulate(np.where(np.diff(clock,prepend=-1)>0,np.arange(n),0))
 scale=.42 if inside else .56
 levels=np.maximum(2.,2.**(bits[sample]-1.)-1.)[:,None]
 data=x[sample].astype('float64')
 crushed=np.rint(np.clip(data/scale,-1.,1.)*levels)
 crushed=np.clip(crushed,-levels,levels)*scale/levels
 # Keep quantizer edges audible without the harshest upper harmonics.
 crushed=ss.sosfilt(ss.butter(2,10900,fs=R,output='sos'),crushed,axis=0)
 wet*=ease((20.-t)/.04)
 out=x.copy()
 out[:n]=x[:n]*(1.-wet[:,None])+crushed*wet[:,None]
 # Keep the final consonants above the reverse guitar tail.
 lift=ease((t-12.)/7.4)*ease((20.-t)/.07)
 out[:n]*=(1.+lift*(-.11 if inside else .27))[:,None]
 return out

def run():
 t=np.arange(M)/R
 dry,echo,world,band=[np.zeros((M,2),np.float32) for _ in range(4)]
 raw=read_audio('Audio/Belle B.mp3').mean(1)
 v=shaped(raw,78,13800)
 vt=np.arange(len(v))/R
 # Mild parallel saturation on consonants. Intelligibility stays in the centre.
 mono=.83*v+.035*np.tanh(7*v)
 mono=unit(mono)*.117
 smear=ease((vt-2.3)/16.8)
 put(dry,VO/FPS,mono*(1-.09*smear))
 roomy=verb(mono,3.3,175,5800)
 put(echo,VO/FPS,unit(roomy)*np.interp(np.arange(len(roomy))/R,[0,5,11,15,19,21],[.016,.019,.027,.024,.049,.024])[:,None])
 # Two unstable, asymmetrical copies. Delay modulates independently of pitch.
 for n in [-1,1]:
    delay=.052+.027*n+(.002+.011*smear)*np.sin(3.18*vt+n*1.88)+.0011*np.sin(19.8*vt+.96*n)
    fractured=np.interp(vt-delay,vt,mono,left=0,right=0)
    layer=shaped(np.tanh(fractured*6),211,3760)
    put(echo,VO/FPS,unit(layer)*(.015+.023*smear)*(.77+.23*np.sin(3.5*vt+n)),1.*n)
 # Reverse room, timed to reach the breath just before each line.
 for i,(a,b,pan,rate,offset,vol) in enumerate([
    (1.78,2.84,.66,.865,.28,.025),(5.29,6.14,-.8,1.066,.30,.023),
    (9.13,9.66,.8,.895,.155,.016),(10.70,11.71,-.67,.81,.22,.033),
    (13.54,14.31,.81,.91,.225,.034),(14.79,15.57,-.8,.825,.254,.034),
    (14.79,15.57,.53,.97,.556,.021),(18.68,19.49,-.55,.78,.159,.037)]):
    x=window(v[round(a*R):round(b*R)])
    x=shaped(np.interp(np.arange(0,len(x),rate),np.arange(len(x)),x),147,3890)
    x=unit(np.tanh(9*x))
    put(echo,VO/FPS+a+offset,x,vol,pan)
    ghost=verb(x[::-1],1.45,195,3900)[::-1]
    put(echo,VO/FPS+a-1.45,unit(ghost),vol*.67)
 # A broken low double intrudes at the end of each thought.
 for a,b,direction in [(1.72,2.84,-1),(5.08,6.12,1),(10.29,11.71,-1),(14.78,15.61,1),(17.62,19.44,-1)]:
    x=window(mono[int(a*R):int(b*R)])
    tx=np.arange(len(x))/R
    read_at=tx-.017*np.sin(tx*9.3)-.005*np.sin(25*tx)
    x=shaped(np.tanh(9*np.interp(read_at,tx,x)),90,2160)
    x*=.6+.4*np.sin(2*np.pi*(21*tx+1.3*np.sin(2.2*tx)))
    put(echo,VO/FPS+a+.04,unit(x)*ease(tx/.13),.019+.016*a/19,direction*.49)
 # Hiss and small, scattered rain drops cross the speaker field as the room leaks in.
 rain=next(Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx')).rglob('ambience-brief-but-intense-rain*.mp3'))
 r=read_audio(rain)
 rain=unit(shaped(np.tile(r,(1+M//len(r),1))[:M],280,8500))
 ambience=np.interp(t,[0,4,7,10.4,12.2,14.5,19,20,40],[.001,.003,.008,.017,.014,.008,.019,.0,0])
 # Room cuts muffle the song as if the ear has popped.
 hush=np.zeros(M)
 for a,b in room_spans:
    hush=np.maximum(hush,ease((t*FPS-a+.16)/.57)*ease((b-t*FPS+.55)/1.12))
 world+=rain*(ambience+.013*hush)[:,None]
 hum=np.sin(2*np.pi*82.4*t+.12*np.sin(3*t))+.6*np.sin(2*np.pi*123.47*t)
 hum*=.55+.3*np.cos(t*1.03)+.14*np.sin(2.2*t)
 world+=hum[:,None]*(np.interp(t,[0,6,12,14,19.8,20,40],[0,.019,.04,.016,.061,0,0])+.013*hush)[:,None]
 # The same instrumental phrase as the concert. The vocal comes out of the voiceover only.
 original=read_audio('Audio/Color-Hakubi.m4a')
 start=round(22.67*R)
 riff=original[start:start+round(20.48*R)]
 guitar=np.zeros_like(band)
 put(guitar,20,riff,.485)
 blur=shaped(guitar,90,1420)
 g=np.interp(t,[0,19.98,20.02,35,40],[0,0,1,1,1.035])
 band+=guitar*((1-hush*.984)*g)[:,None]
 band+=blur*(.31*hush*g)[:,None]
 cloud=verb(riff.mean(1),3.72,110,5600)
 put(band,20,unit(cloud),.026)
 # Original concert ambience, without the earlier music.
 crowd=read_audio('../../scene1/Concert12/Final/Venue.wav')[22*R:43*R]
 tmp=np.zeros_like(world)
 put(tmp,20,unit(shaped(crowd,196,6400)),.026)
 world+=tmp*((1-.93*hush)*g)[:,None]
 # Let the instrumental arrive backwards through the last word.
 wash=verb(riff[:R,0][::-1],2.44,90,5300)[::-1]
 put(world,20-len(wash)/R,unit(wash)*(.063*ease(np.arange(len(wash))/len(wash)))[:,None])
 # Do not decimate the rain, the waveform cue or the band.
 dry=bitcrush(dry)
 echo=bitcrush(echo,True)
 # Track the full mix for an unobtrusive linked stereo peak limiter.
 buses={'Voice':dry,'Inside':echo,'Room':world,'Illusion':band}
 end=ease(((M-1)/R-t)/.003)*ease(t/.085)  # 3 ms de-click at the edit only
 master=sum(buses.values())*end[:,None]
 gain=uniform_filter1d(np.minimum(.979,.832/np.maximum(.001,maximum_filter1d(abs(master).max(1),2401))),1153)
 for n,x in buses.items():
    sf.write(out/(n+'.wav'),x*(gain*end)[:,None],R,subtype='PCM_24')
 sf.write(out/'Mix.wav',master*gain[:,None],R,subtype='PCM_24')
 sf.write(out/'Rushia - VO.wav',master[:20*R]*gain[:20*R,None],R,subtype='PCM_24')
 print('Mix',float(np.max(abs(master*gain[:,None]))),np.round(np.std(master.reshape(12,-1),axis=1),4))
if __name__=='__main__':run()
