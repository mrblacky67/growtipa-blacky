import os
from pathlib import Path
import subprocess as sp,imageio_ffmpeg as iio
import numpy as np, soundfile as sf
from scipy.signal import sosfilt,butter
import sys
F=48000;FPS=24;N=720*F//FPS;ff=iio.get_ffmpeg_exe()
src=Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx'))
if len(sys.argv)!=2: raise SystemExit("Usage: python mix.py AUDIO_FILE")
ref=Path(sys.argv[1])
rng=np.random.default_rng(1938)
def decode(file,d=48):
 a=sp.check_output([ff,'-v','error','-i',str(file),'-vn','-t',str(d),'-f','f32le','-ac','2','-ar',str(F),'-'])
 return np.frombuffer(a,'<f').reshape(-1,2)
def norm(a):return a/(np.mean(a*a)**.5+1e-9)
def sfx(pattern,sec):
 path=next(src.rglob(pattern))
 v=decode(path,sec).mean(1);v=v[np.argmax(abs(v)>.092*np.max(abs(v))):]
 return norm(v)
song=decode(ref)
assert len(song)>=N-2000
song=norm(np.pad(song,((0,max(N-len(song),0)),(0,0)))[:N])
# Centre vocal energy on a 24 fps timeline, interpolated between neighbouring beats.
voice=butter(3,[430,3260],fs=F,btype='bandpass',output='sos')
mid=sosfilt(voice,song.mean(1));side=sosfilt(voice,(song[:,0]-song[:,1])*.5)
strength=lambda a:np.mean(a.reshape(-1,2000)**2,axis=1)**.5
env=strength(mid)-.61*strength(side)
env=np.convolve(env,[.15,.72,.13],mode='same')
p10,p95=np.percentile(env,[13,94])
np.save('syllables.npy',np.clip((env-p10)/(p95-p10),0,1))
beds=np.zeros_like(song);bus=np.zeros_like(song)
t=np.arange(N)/F
def add(a,at,g,p=0,bed=False):
 offset=int(at*F)
 n=min(len(a),N-offset)
 if n<2:return
 a=a[:n]*np.minimum(1,np.minimum(np.arange(n)/95.,np.arange(n)[::-1]/min(n//3+1,1043)))
 if offset<0:a=a[-offset:];offset=0
 b=(beds if bed else bus)[offset:offset+len(a)]
 b[:,0]+=g*a*(1-p)**.5;b[:,1]+=g*a*(1+p)**.5
def air(sec,l,h):
 return norm(sosfilt(butter(3,[l,h],fs=F,btype='bandpass',output='sos'),rng.standard_normal(round(sec*F))))
shut=sfx('Camera Shutter Sound Effects*.mp3',1.35)
tick=sfx('Clean Wall Clock Ticking*.mp3',3)
surf=sfx('*8946.mp3',12)
leaf=sfx('*10763.mp3',6)
print('source and effect lengths',len(song),len(shut),len(tick),len(surf),len(leaf))
for p in [-.8,.8]:
 add(air(30,103,533),0,.044,p,True)
 add(air(30,1410,6750),0,.008,p,True)
for start in [0,89,179,269,475,630]:
 for i in range(4):add(tick[:11900],(start+12*i)/FPS,.112,(-1)**i*.29,True)
for start in (486,):
 q=surf[:int(6.4*F)]
 add(q*np.sin(np.linspace(0,np.pi,len(q)))**1.5,start/FPS,.083,.35,True)
for k in [22,45,89,113,135,158,179,225,269,315,428,472,494,589,630,675,700]:
 p=rng.uniform(-.7,.7)
 a=np.arange(23100)/F
 wave=np.exp(-((a-.21)/.099)**2)
 whoosh=air(len(a)/F,199,2535)*wave
 add(whoosh,k/FPS-.224,.156,p)
 a=np.arange(24523)/F
 hit=np.sin(2*np.pi*(51*a+1.91*(1-np.exp(-51*a))))*np.exp(-a*9.4)
 add(hit,k/FPS,.68 if k in (89,179,269,315,428,589,675) else .415,p*.16)
for j in [16,48,88,107,164,225,268,279,283,291,314,448,486,510,551,581,675,690,712]:
 a=int(rng.uniform(.0,.78)*(len(leaf)-28000))
 add(leaf[a:a+26000],j/FPS-.038,.097,rng.uniform(-.7,.7))
for j,k in enumerate([315,327,339,350,360,372,384,395,406,417]):
 a=np.arange(8203)/F
 flick=air(len(a)/F,1209,7100)*np.exp(-((a-.066)/.024)**2)+.67*air(len(a)/F,440,2200)*np.exp(-((a-.077)/.011)**2)
 add(flick,k/FPS-.069,.152,(-1)**j*.53)
for j in [135,269,448,630,700]:
 add(shut[:15140],j/FPS,.092,.26)
# Time two fast hand releases to the arc and leave space around the vocal.
for k in (82,690):
 a=np.arange(20400)/F
 add(air(len(a)/F,800,4800)*np.exp(-((a-.123)/.077)**2),k/FPS-.052,.177,.52)
 for j in range(4):
    partial=np.sin(a*2*np.pi*[1479.98,2217.5,2959.96,4434.9][j]+.06*np.sin(a*43.))
    add(partial*np.exp(-a*(11+3.2*j)),k/FPS+.035*j,.162-.025*j,.41-.22*j)
for k in (89,700):
 a=np.arange(33000)/F
 add(air(len(a)/F,69,234)*np.exp(-a*11),k/FPS,.244)
 add(air(len(a)/F,1847,7189)*np.exp(-a*45),k/FPS,.195)
# Smooth only the added effects peaks and create space under big swishes.
bus=np.tanh(bus*.92)
envelope=sosfilt(butter(2,14,fs=F,output='sos'),np.max(abs(bus),axis=1))
fx=(bus+beds)*.214
sf.write('Foley.wav',fx,F,subtype='PCM_24')
z=song*.222*(1.-.26*envelope[:,None])+fx
z=np.tanh(z*1.15)*.907
fade=np.clip((N/F-t)/.49,0,1)*np.clip(t/.009,0,1)
z*=fade[:,None]
sf.write('Mix.wav',z,F,subtype='PCM_24')
print('rms, peak, effects RMS',20*np.log10([np.sqrt((z*z).mean()),np.max(abs(z)),np.sqrt((fx*fx).mean())]))
