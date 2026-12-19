"""Split at picture frame 600. Source song begins at decoded PCM sample 8640000."""
import os
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from meter import track,song
import soundfile as sf
from chart import N,FPS,flash,camera,gates,BLACK,VOCAL
R=48000
U=R//FPS
L=N*U
base=Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx'))
folder=Path('Final')
prev=Path('../../scene3/Cut05/Final/Mix.wav')
def read(name):return track(next(base.rglob(name+'*.mp3')))
def smooth(x):
 x=np.clip(x,0.,1.)
 return x*x*(3.-2.*x)
def band(x,lo,hi):
 return signal.sosfilt(signal.butter(2,[lo,hi],fs=R,btype='bandpass',output='sos'),x,axis=0)
def norm(x):return x/(np.std(x)+1.e-7)
def taper(x,a=.01,b=.026):
 s=np.arange(len(x))/R
 return x*(smooth(s/a)*smooth((s[-1]-s)/b)).reshape((-1,)+(1,)*(x.ndim-1))
def place(bus,start,snd,vol=1,pan=0):
 p=round(R*start); a=max(-p,0);b=min(len(snd),len(bus)-p)
 if b<=a:return
 q=snd[a:b]
 if q.ndim==1:q=q[:,None]*np.sqrt([1.-pan,1.+pan])
 bus[a+p:b+p]+=q*vol
def gain(x):
 env=maximum_filter1d(abs(x).max(axis=1),1921)
 return uniform_filter1d(np.minimum(.998,.831/np.maximum(.001,env)),721)
def at(k):
 if k<=666:return k-1
 if k<=726:return 665+.75*(k-666)
 d=min(1,(k-726)/29.)
 return 710+10.*(2*d-d*d)
def join_songs(first,mix):
 # Keep the second song locked to 03:00. The previous instrumental continues
 # under the new attack, with a short wet tail well before Color's own vocal.
 R0=len(first)
 out=np.vstack((first,mix))
 src=track(prev.parent.parent/'Audio'/'Color-Hakubi.m4a')
 a=round(42.67*R)
 # Keep a continuous filtered guitar under the last room flickers.
 before=src[a-2*R:a]*.485
 warm=signal.sosfiltfilt(signal.butter(2,3100,fs=R,output='sos'),before,axis=0)
 fill=smooth((np.arange(2*R)/R)/.48)[:,None]*.49
 out[R0-2*R:R0]=(1.-fill)*first[-2*R:]+fill*warm
 orig=src[a-R:a+round(.6*R)]*.485*1.035
 t=np.arange(len(orig))/R-1.
 dry=out[R0-R:R0-R+len(orig)].copy()
 blend=smooth((t+.18)/.155)
 color=dry*(1.-blend[:,None])+orig*blend[:,None]
 lp=signal.sosfiltfilt(signal.butter(3,2400,fs=R,output='sos'),color,axis=0)
 # Hand the drum beat to the incoming track and retain the upper guitar.
 take=smooth((t+.23)/.69)
 color+=((lp-color)*take[:,None])*.74
 color-=signal.sosfiltfilt(signal.butter(3,165,fs=R,output='sos'),color,axis=0)*smooth((t+.11)/.18)[:,None]
 handoff=np.interp(t,[-1.,-.35,0,.085,.28,.53],[0.,0.,.25,.57,.87,1.])
 seg=color*np.cos(handoff[:,None]*(np.pi/2))
 seg[R:]+=mix[:len(orig)-R]*np.sin(handoff[R:,None]*(np.pi/2))
 out[R0-R:R0-R+len(orig)]=seg
 # Short, diffuse stereo reflections link the two spaces in both directions.
 rng=np.random.default_rng(407)
 m=round(.95*R)
 u=np.arange(m)/R
 ir=rng.normal(size=(m,2))*np.exp(-u[:,None]*6.)*smooth(u[:,None]/.041)
 def bloom(a):
    y=signal.fftconvolve(band(a,270,3810),ir,axes=0)
    return taper(norm(y),.06,.33)
 leading=bloom(mix[:round(.64*R)][::-1])[::-1]
 trailing=bloom(taper(orig[:R+round(.19*R)],.21,.13))
 place(out,40+.51-len(leading)/R,leading,.028)
 place(out,39.18,trailing,.024)
 out[R0-R:R0+R*2]*=gain(out[R0-R:R0+R*2])[:,None]
 return out
def run():
 t=np.arange(L)/R
 music=np.zeros((L,2),np.float32)
 bed=music.copy();feet=music.copy();reverie=music.copy()
 v=song()
 assert (N-1)*U<len(v)<=L
 place(music,0,v,.413)
 music[:142]*=smooth(np.arange(142)/142)[:,None]
 # A small high-frequency dip on the empty hands. Full bandwidth at the voice.
 hush=np.zeros(4*R)
 u=np.arange(len(hush))/U
 for a,b in ((7,13),(19,24),(29,34),(38,42),(46,49),(52,55),(57,60)):
    hush=np.maximum(hush,smooth((u-a+.42)/.97)*smooth((b-u)/.93))
 real=signal.sosfiltfilt(signal.butter(2,2140,fs=R,output='sos'),music[:4*R],axis=0)
 music[:4*R]+=.23*hush[:,None]*(real-music[:4*R])
 # A small shift of space as the street floods, with full tempo and stereo image intact.
 sea=np.zeros_like(t)
 for a,b in [(201,246),(491,521),(591,601)]:
    sea=np.maximum(sea,smooth((t*FPS-a+1)/4)*smooth((b-t*FPS+1)/3))
 music+=(band(music,42,1320)-music)*(.13*sea[:,None])
 rain=read('ambience-brief')
 wind=read('Dark Wind Ambience')
 air=norm(band(np.vstack([wind,wind[::-1]])[:L],108,3980))
 bed+=air*np.interp(t,[0,2,7,12,23,35,43.8,44.22,49,50.4,52.8],[.016,.019,.011,.009,.016,.012,.019,.003,.004,.009,.001])[:,None]
 bed+=norm(band(rain[:L],256,9100))*np.interp(t,[0,3.93,4.14,5.55,28.8,29.4,30.9,34.1,41.5,42.9,44.23,52.8],[0,0,.015,.001,0,.012,.008,0,0,.01,0,0])[:,None]
 # A new sole lands every five frames until the slowing final phrase.
 raw=read('footsteps_hallway').mean(1)
 cloth=read('clothing ruffle').mean(1)
 pool=[1.18,4.42,5.89,6.33,8.94,16.55,20.16,21.38,26.92,29.51]
 rng=np.random.default_rng(343)
 steps=[k for k in range(VOCAL,727) if int(at(k)//5)>int(at(k-1)//5)]
 for j,k in enumerate(steps):
    name=camera(k)[0]
    ref=pool[(j*3)%len(pool)]
    a=round((ref-.057)*R)
    frag=taper(raw[a:a+round(.222*R)],.009,.045)
    q=np.interp(np.arange(0,len(frag),rng.uniform(.94,1.19)),np.arange(len(frag)),frag)
    q=norm(band(q,74,6190))
    pan=.23*(-1)**j
    footgain=.023 if k<661 else .008
    if k in flash:footgain*=.43
    if name=='tide':footgain*=.58
    if 11<=k<26 or 356<=k<376:footgain=.049
    if k==726:footgain=.024
    place(feet,k/15-.054,q,footgain*rng.uniform(.73,1.08),pan)
    if j%2==0:
        b=int(rng.uniform(0,1.44)*R)
        w=norm(band(taper(cloth[b:b+int(R*.24)],.09,.09),300,7800))
        place(feet,k/15-.185,w,.24*footgain,-pan*.9)
    if j%4==0 and k<661:
        u=np.arange(int(.165*R))/R
        knock=np.exp(-u*28)*np.sin(2*np.pi*(83*u-94*u*u))*smooth(u/.004)
        place(feet,k/15,knock,.071)
 # Passes accelerate with the memories, never offsetting the beat grid.
 sweep=read('woosh-low-end').mean(1)
 for j,k in enumerate(sorted(set(gates)|{7,19,29,38,46,52,57,60,116,256,301,321,381,536})):
    d=.39 if VOCAL<=k<570 else .19
    span=round(R*d)
    a=round(R*(1.13+j%8*.29))
    q=norm(band(taper(sweep[a:a+span],.58*d,.39*d),84,2465))
    pan=np.linspace(.83,-.83,len(q))
    place(reverie,k/15-.59*d,q[:,None]*np.sqrt(np.column_stack([1.-pan,1.+pan])),(.016 if gates.get(k,('',))[-1]=='g0' else .009) if k!=661 else .026)
 # A memory of the auditorium under the flashes of Scene 1.
 crowd=norm(band(track('../../scene1/Concert12/Final/Venue.wav')[21*R:30*R],185,6600))
 for f in sorted(flash):
    if flash[f][0]!=1 or f-1 in flash:continue
    place(reverie,f/15-.082,taper(crowd[:int(.52*R)],.094,.26),.027)
 # Only her last scuff and the coat moving into the cut. No sound of impact.
 scuff=raw[int(4.36*R):int(4.69*R)]
 place(feet,727/15-.06,norm(band(taper(scuff,.01,.11),48,2300)),.012,.12)
 scrub=norm(band(taper(cloth[int(.36*R):int(.82*R)],.19,.12),215,6700))
 place(feet,726/15,scrub,.011,.22)
 tail=smooth((BLACK/FPS-t)/.12)*smooth(t/.006)
 buses={'Hakubi':music,'Steps':feet,'Wind':bed,'Memories':reverie}
 for key in ('Steps','Wind','Memories'):buses[key]*=tail[:,None]
 matrix=sum(buses.values())
 g=gain(matrix)[:,None]
 for key,x in buses.items():sf.write(folder/(key+'.wav'),x*g,R,subtype='PCM_24')
 mix=matrix*g
 sf.write(folder/'Run.wav',mix,R,subtype='PCM_24')
 first,rate=sf.read(prev,dtype='float32')
 assert len(first)==600*U and rate==R
 full=join_songs(first,mix)
 # Carry a short air movement across the closed-eye splice.
 q=norm(band(taper(sweep[2*R:2*R+round(.59*R)],.36,.22),113,3618))
 place(full,43.61,q,.021,-.13)
 # The preceding room is briefly audible between the last three blinks.
 for n in (558,577,587,594):
    a=n*U;b=a+int(.195*R)
    place(full,n/15-.044,taper(air[a:b],.031,.086),.023,.19)
 sf.write(folder/'Slipping into Run.wav',full,R,subtype='PCM_24')
 print('new song samples',len(v),'pad samples',L-len(v),'steps',len(steps),'peak',abs(full).max(),'rms',np.std(mix),flush=True)
if __name__=='__main__':run()
