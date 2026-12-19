"""S4 and S5 share a cut on PCM sample 4,265,600. Never pad with an extra silent frame."""
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal

R=48000
U=3200
L=300*U
join=1333*U
previous=Path('../../scene4/Cut05/Final')
four,r=sf.read(previous/'Slipping into Run.wav',dtype='float32')
assert r==R and len(four)==1392*U
t=np.arange(L)/R
rng=np.random.default_rng(8213)
def sm(x):
    u=np.clip(x,0,1)
    return u*u*(3.-2.*u)
def eq(x,a,b):
    return signal.sosfilt(signal.butter(2,[a,b],btype='bandpass',fs=R,output='sos'),x,axis=0)
def unit(x):return x/(np.std(x)+1e-10)
def put(dest,at,w,vol,pan=0):
    i=round(at*R)
    w=w[:len(dest)-i]
    dest[i:i+len(w)] += vol*w[:,None]*np.sqrt([1.-pan,1.+pan])

# Low air from the vents and a barely audible two-speed fan.
room=unit(eq(rng.normal(size=(L,2)),67,1930))*.0031
room+=unit(eq(rng.normal(size=(L,2)),120,370))*.0036
room+=(.002*np.sin(2*np.pi*98.7*t+.2*np.sin(4*t))+.0014*np.sin(2*np.pi*149*t))[:,None]
room*=np.interp(t,[0,.35,2.,3.,7.,11.4],[0,.54,.81,.92,.79,.81])[:,None]
fx=np.zeros_like(room)

# Three discrete pulses followed by the continuous tone exactly at Scene 5 frame 74.
for j in [8,20,32,44]:
    long=j==44
    q=t[:int((3.41 if long else .146)*R)]
    tone=np.sin(2*np.pi*845*q)+.089*np.sin(2*np.pi*1690*q)
    if long:
        env=sm(q/.009)*(.82+.18*np.exp(-13*q))*(1.-sm((q-1.16)/2.23))
        g=.042
    else:
        env=sm(q/.008)*sm((.124-q)/.043)*np.exp(-q*2.71)
        g=.053
    put(fx,(j+30)/15,env*tone,g,-.055)
# Early reflections and the diffuse tail of the room.
for side in range(2):
    impulse=rng.normal(size=R)
    z=np.arange(R)/R
    kernel=eq(impulse,133,3980)*np.exp(-z*7.1)*sm((z-.032)/.014)
    kernel*=.18/np.linalg.norm(kernel)
    for a,h in [(.024,.13),(.042,.084),(.084,.062)]:kernel[int((a+.003*side)*R)]+=h
    room[:,side]+=signal.fftconvolve(fx.mean(1),kernel)[:L]
room+=fx
# Fade to the unoccupied ward once the sustained sound has died away.
room *= (1-.52*sm((t-7.5)/3.3))[:,None]
room*=(1.-sm((t-12.2)/1.2))[:,None]
room*=sm((t-2)/.075)[:,None]*sm((t[-1]-t)/1.2)[:,None]
song=np.zeros_like(room)
song[:len(four)-join]=four[join:]
mix=room+song
assert np.max(abs(mix))<.97
for n,w in [('Room',room),('Ward',mix),('Combined',np.vstack([four[:join],mix]))]:
    sf.write('Final/'+n+'.wav',w,R,subtype='PCM_24')
    print(n,len(w)/R,np.max(abs(w)),np.std(w))
