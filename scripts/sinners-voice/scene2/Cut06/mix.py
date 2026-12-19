"""New guitar miniature and Foley. All events are keyed to film exposure indices."""
import os
from pathlib import Path
import numpy as np, soundfile as sf,scipy.signal as ss
from timing import *
R=48000;U=R//FPS;M=N*U
rng=np.random.default_rng(101)
foley=list(Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx')).rglob('*.mp3'))
out=Path('Final');out.mkdir(exist_ok=True)
room=np.zeros((M,2),np.float32)
music=room.copy()
secs=lambda d:np.arange(int(d*R))/R
def cut(name,d,start=0):
 p=next(f for f in foley if f.name.startswith(name))
 with sf.SoundFile(p) as f:
    sr=f.samplerate;f.seek(round(start*sr));z=f.read(round(d*sr),dtype='float32',always_2d=True).mean(1)
 from math import gcd
 g=gcd(R,sr);return ss.resample_poly(z,R//g,sr//g)
def filt(s,lo,hi):
 return ss.sosfilt(ss.butter(2,[lo,hi],btype='bandpass',fs=R,output='sos'),s,axis=0)
def peak(s):return abs(s).max()
def emit(bus,k,z,amp,pan=0,fade=.007,rms=False):
 z=np.array(z,dtype='float32');i=round(U*k)
 n=min(M-i,len(z));z=z[:n]
 if n<1:return
 z*=amp/max(float(np.std(z) if rms else peak(z)),.00001)
 if z.ndim==1:z=z[:,None]*np.sqrt([1-pan,1+pan])
 l=min(int(R*fade),len(z)//2)
 if l>0:
    a=np.linspace(0,1,l)[:,None];z[:l]*=a;z[-l:]*=a[::-1]
 bus[i:i+n]+=z
def key_sound(freq,d,color=.5):
 t=secs(d);w=filt(rng.normal(size=len(t)),300,4900)
 return (np.sin(6.28*freq*t)+.6*np.sin(6.28*freq*1.59*t)+color*w)*np.exp(-t*65)
def pluck(m,vel=.7,buzz=0):
 t=secs(1.64);freq=440*2**((m-69)/12)
 x=t+.000093*(1-np.exp(-t*22))-.000009*np.sin(2*np.pi*5.15*t)
 z=np.zeros_like(x)
 length=rng.uniform(.174,.217)
 for j in range(1,21):
    v=freq*j*(1+.000014*j*j)
    base=np.sin(np.pi*length*j)*np.sin(np.pi*.44*j)*j**(-1.01)
    gain=(1+.42*np.exp(-((v-477)/107)**2)+.39*np.exp(-((v-215)/59)**2))
    z+=gain*base*np.cos(2*np.pi*v*x+rng.uniform(-.11,.11))*np.exp(-t*(2.96+1.44*j**.87+18*buzz))
 noise=rng.normal(size=len(t))
 z+=filt(noise,1430,6540)*.125*np.exp(-t*145)
 if buzz:
    pad=filt(noise,940,4600)
    z+=.4*buzz*pad*(.22+.78*(np.sin(freq*6.28*t)**8))*np.exp(-t*27)
    z+=.19*buzz*np.sin(2*np.pi*freq*1.056*x)*np.exp(-t*16)
 return z*(1-np.exp(-t*980))
# New attacks are performed at tempo. A failed third note is choked off by the fret hand.
for k,span,pressure,count in phrases:
 gain=1+.63*smooth(155,261,k)
 hits=attacks(span,count)
 # Shift the bass and the ringing open string beneath the same failed exercise.
 # The last figure catches the G# and D# in the uploaded riser.
 root=0 if k<321 else 2 if k<355 else 4 if k<380 else 0 if k<404 else 2 if k<420 else 4
 third=3 if k<355 or root else 4
 phrase=[52+root,59+root,64+root,59+root]
 if k>=355:phrase=[52+root,59+root,63+root,59+root]
 if k>=428:phrase=[56,63,68,71]
 for n,h in enumerate(hits):
    now=k+h
    bad=pressure if n==2 and k not in (257,294,339,347,364,380,396,404,428,436) else 0
    miss={68:62,92:63,109:62,149:63,168:62,185:61,200:63,214:62,226:61,237:62,266:61,276:63,285:62,303:62,312:61,321:63,330:62,355:63,372:62,388:63,412:61,420:62}
    z=pluck((miss.get(k,62)+root if bad else phrase[n])+(rng.uniform(-.13,.13)*pressure),buzz=bad)
    if n in (0,3):z+=.47*np.roll(pluck((40 if not n else 47)+root),289)
    if k>=185:
        # Less and less care about catching the string next door.
        z+=.62*smooth(185,255,k)*np.roll(pluck(47+root+5*(n%2),buzz=.32),144)
    if k>=200 and n in (0,1,3):
        # With each frustrated restart the single pick turns into a ragged strum.
        for j,note in enumerate([40+root,47+root,52+third+root,59+root]):
            a=pluck(note,buzz=.14)
            delay=128+244*(j if n==0 else 3-j)
            z[delay:]+=(.25+.60*smooth(200,250,k))*a[:-delay]
    if k>=355 and not bad:
        z+=.54*np.roll(pluck([52,59,63,68][n]),337)
    if now==CUT-2:
        z+=.72*pluck(56)+.78*pluck(68)+.56*pluck(44)
    z*=np.exp(-secs(1.64)*(24/span-1)*2.22)
    if bad:
        stop={92:2.1,109:1.18,149:1.01,185:1.42}.get(k,1.55 if k<185 else 1.)
        z=z[:round(stop*U)]
        z[-680:]*=np.linspace(1,0,680)
        emit(music,now+stop-.08,key_sound(107,.11,1.36),.136*gain,.13,.0006)
    level=(.29 if not bad else .359)+.072*smooth(185,245,k)
    if now==CUT-2:level=.62
    emit(music,now,z,level*gain*rng.uniform(.92,1.05),.074-.054*n,.00055)
 t=secs(.12)
 slide=filt(rng.normal(size=len(t)),1240,3960)*np.sin(np.pi*t/.12)**1.68
 emit(music,k+hits[2]-.99,slide,gain*(.019+pressure*.04),.158)
 if pressure:emit(music,k+hits[2]+.2,key_sound(161,.09,1.41),.052*gain,.08,.0007)
# The intake before she attacks again, and the scrape of the pick hitting the guard.
for k in (122,165,197,224,245,264,283,301,319,337,353,370,386,402,418,434):
 t=secs(.14)
 z=filt(rng.normal(size=len(t)),780,3300)*np.sin(np.pi*t/.14)**2
 z+=.24*np.sin(2*np.pi*(1380*t-1420*t*t))*np.sin(np.pi*t/.14)**2
 emit(music,k,z,.071+.048*smooth(164,264,k),-.23)
for k in [168,200,226,247,266,285,303,321,339,355,372,388,396,404,412,420,428,436,CUT-2]:
 t=secs(.23)
 z=np.sin(2*np.pi*(64*t+1.47*(1-np.exp(-38*t))))*np.exp(-t*18)
 emit(room,k,z,.133+.128*smooth(168,264,k),0,.001)
def bed(name,k,d,level,pan=0,start=0):
 z=filt(cut(name,d,start),125,7310)
 emit(room,k,z,level,pan,.33,True)
bed('ambience-crickets-light',0,3.27,.012,.12,4)
bed('birds-in',49,2.45,.0086,-.34,7)
bed('ambience-crickets-light',85,2.64,.0051,-.12,19)
bed('ambience-brief',161,19,.008,-.216,2)
for side in (-1,1):
 emit(room,0,filt(rng.normal(size=M),64,403),.0065,.87*side,.48,True)
t=secs(N/FPS)
level=np.interp(t,[0,2,4,6,7.85,8.4,9.93,10.67,11.16,13.3,15.6,17.6,20.4,23.6],[0,.005,.004,.008,.011,.002,.003,.002,.001,.013,.023,.032,.024,.016])
air=sum(np.sin(t*6.283*v) for v in [55.,82.5,110.6,163.95])
room+=((air*level)[:,None]*[.82,1.])
# Circuit buzz changes with the bulbs.
t=secs(12/FPS)
volts=np.interp(t*15*21/11,np.arange(22),[lamp(k,1) for k in range(22)])
emit(room,0,volts*(np.sin(2*np.pi*100*t)+.3*np.sin(2*np.pi*300*t)+.313*filt(rng.normal(size=len(t)),900,2940)),.021,-.22,.017)
for k in [3,5,9]:emit(room,k,key_sound(273,.119,2.1),.046,-.12,.001)
ticks=cut('Clean Wall',6.5)
def tick(k,gain,j):
 i=round((.944+(j%4)-.04)*R)
 emit(room,k-.61,ticks[i:i+int(R*.44)],gain,.38,.004)
for n,k in enumerate([55,70,85,87,89,91,98,109,117,122]):
 tick(k,[.046,.063,.19,.157,.14,.108,.07,.081,.096,.091][n],n)
# The time-lapse bell converges with the notes. No tail after the cut.
for j,k in enumerate(surge[:-1]):
 g=.087+.017*min(8,j)
 tick(k,g,j)
 tick(k+(surge[j+1]-k)*.49,g*.72,j+1)
 if j>=6:tick(k+2.4,.091,j+2)
steps=cut('footsteps_hall',5)
for i,(k,x) in enumerate(gait['marks']):
 if k<28 or k>=65:continue
 c=[1.20,1.71,2.21,2.74][i%4]
 part=steps[int((c-.15)*R):int((c+.22)*R)]
 emit(room,k-16-2.25,filt(part,49,1390),.132*(1-.0031*abs(x-251)),(x-237)*.004,.026)
t=secs(37/FPS)
roughness=np.interp(t*15+28,np.arange(22,72),[np.cos(np.pi*gait['poses'][str(k)]['step']['phase']*2) for k in range(22,72)])
drag=filt(rng.normal(size=len(t)),182,946)*(.6+.29*roughness+.09*np.cos(36*t))
drag+=.026*np.sin(6.28*t*234+2.4*np.sin(35*t))*(1+roughness)
emit(room,12,drag,.072,-.147,.25)
for k in (19,27,34,41,48):emit(room,k,pluck(40,buzz=.78),.04,0,.001)
fabric=cut('clothing ruffle',1.7)
for k,a in [(12,.049),(46,.053),(94,.031),(114,.037),(162,.059),(205,.031),(243,.048)]:
 emit(room,k,fabric[:int(.95*R)],a,-.13,.031)
# Short room impulse, with a stereo tail.
for c in [0,1]:
 t=secs(.86);h=filt(rng.normal(size=len(t)),221,5510)*np.exp(-t*9)
 h*=np.minimum(1,t*164);h*=.23/np.linalg.norm(h)
 for z,v in [(.0134,.113),(.0279,.073),(.0466,-.054)]:h[round(R*(z+.0032*c))]+=v
 music[:,c]+=ss.oaconvolve(music[:,c],h)[:M]
 room[:,c]+=.58*ss.oaconvolve(room[:,c],h)[:M]
# Cut into the unfiltered stereo performance on its downbeat. The room drops away.
s,sr=sf.read('../../scene1/Concert12/Final/Mix.wav',start=360*U,frames=(RETURN-MEMORY)*U,dtype='float32')
assert sr==R and s.shape==((RETURN-MEMORY)*U,2)
seg=slice(MEMORY*U,RETURN*U)
room[seg]=music[seg]=0
emit(music,MEMORY,s,.57,0,.0012)
from crescendo import finish_sequence
riser=finish_sequence(music,room)
# The wooden pick taps tighten to a short roll under the final eight cuts.
for j,k in enumerate([388,396,404,408,412,416,420,422,424,426,428,430,432,434,436,437,438,439,440,441]):
 t=secs(.135)
 pitch=139+1.06*j
 z=np.sin(2*np.pi*(pitch*t+.34*(1-np.exp(-58*t))))*np.exp(-24*t)
 z+=.57*filt(rng.normal(size=len(t)),650,4190)*np.exp(-t*56)
 emit(room,k,z,(.074+.086*smooth(405,437,k))*(.72 if j%2 else 1),(-1)**j*.09,.00045)
# Anti-click only in the final 1.5 ms. The entire black section is silent.
end=np.ones(M);end[:U]=np.linspace(0,1,U)
end[CUT*U-72:CUT*U]=np.linspace(1,0,72)
end[CUT*U:]=0
room*=end[:,None];music*=end[:,None]
riser*=end[:,None]
# Linked peak control. Preserve the beginning and leave headroom for the AAC encode.
from scipy.ndimage import maximum_filter1d, uniform_filter1d
total=music+room+riser
transients=maximum_filter1d(np.max(abs(total),axis=1),size=2401)
gain=np.minimum(.795,.839/np.maximum(.0001,transients))
gain=uniform_filter1d(gain,size=1153)[:,None]
for n,b in [('Room',room),('Practice',music),('Build up',riser),('Mix',total)]:
 sf.write(out/(n+'.wav'),b*gain,R,subtype='PCM_24')
 print(n, 'peak',round(peak(b*gain),3),'rms',round(np.std(b*gain),4))
