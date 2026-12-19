"""Closing stereo crescendo for The Wall. Time is in project frames until the sound mix."""
import os
from pathlib import Path
from ramp import performance, dreamy
import numpy as np
import soundfile as sf
from scipy import signal as ss
from timing import echoes, CUT, FPS, N, surge
RATE=48000
U=RATE//FPS
def ease(u):
    u=np.clip(u,0.,1.)
    return u*u*(3.-2.*u)

def finish_sequence(practice,room):
    # The singer has stopped here. Keep one accelerating guitar riff under
    # both spaces, so a note leaves the stage and resolves on the acoustic.
    start=echoes[0][0]
    sel=slice(start*U,CUT*U)
    t=np.arange(start*U,CUT*U)/U
    lead=performance()
    assert lead.shape==(len(t),2)
    stage=np.zeros_like(t)
    for a,b,*_ in echoes:
        # A very short handover protects the pick attack at a picture cut.
        stage+=ease((t-a+.14)/.22)*ease((b-t+.12)/.31)
    progress=(t-start)/(CUT-start)
    # The memory lingers in the room as the cuts close in.
    level=.087+.248*progress**1.5
    weight=level+(.49+.075*progress-level)*stage
    weight*=ease((t-start)/.06)
    # Make the original pick audible over the increasingly short cutaways.
    depth=ease((t-341)/85)
    practice[sel]*=((1-.85*stage)*(1-.17*depth))[:,None]
    room[sel]*=(1-.56*stage)[:,None]
    practice[sel]+=np.tanh(lead*1.52)*(weight*(1-.35*depth))[:,None]
    # Riser reaches the last visible frame. Leave the sample's impact and tail off.
    fx=np.zeros((N*U,2),dtype=np.float32)
    path=next(Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx')).rglob('Epic_Riser.wav'))
    rise,sr=sf.read(path,always_2d=True)
    rise=ss.resample_poly(rise[:round(sr*5.55)],RATE,sr,axis=0)
    size=len(rise)
    ix=slice(CUT*U-size,CUT*U)
    phase=np.arange(size)/size
    def band(z,lo,hi):
        return ss.sosfilt(ss.butter(2,(lo,hi),fs=RATE,btype='bandpass',output='sos'),z,axis=0)
    # Narrow the low end, open up the upper register in the last few strums.
    rise=band(rise,41,7200)
    body=band(rise.mean(1),42,255)[:,None]
    rise=rise*.76+body*.30+band(rise,1250,6700)*ease((phase-.45)/.55)[:,None]*.72
    rise=rise/max(1e-6,np.std(rise[-RATE//2:]))*.079
    fx[ix]+=rise*ease(phase/.11)[:,None]
    # A rising whisper follows the fret noise above the electric guitars.
    scratch=next(Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx')).rglob('*Dark Cinematic Rise - 02*'))
    air,ar=sf.read(scratch,always_2d=True)
    air=band(ss.resample_poly(air[:round(ar*5.66)],RATE,ar,axis=0)[-size:],1250,6300)
    air*=ease(phase/.64)[:,None]
    fx[ix]+=air*(.017/max(.001,np.std(air[-RATE//2:])))
    # Swell into the last pick from a reversed scrape across Rushia's own strings.
    size=15*U
    rev=practice[237*U:237*U+size][::-1]
    stage_air=band(rev,760,6000)
    soften=np.hanning(1101)
    env=np.sqrt(ss.fftconvolve(stage_air**2,soften[:,None]/soften.sum(),mode='same').clip(1e-7))
    reverse=np.tanh(stage_air/(env+.006))
    fx[(CUT-15)*U:CUT*U]+=reverse*np.linspace(0,.059,size)[:,None]**1.16
    # Briefly duck under the actual downbeat. Let the last swell reach black.
    for k in surge:
        if k<start or k>=CUT:continue
        fx[k*U:(k+1)*U]*=(1-.27*np.sin(np.linspace(0,np.pi,U))**2)[:,None]
    # A second, longer swell in front of the original low rise and pick noise.
    custom=dreamy()
    fx[CUT*U-len(custom):CUT*U]+=custom
    return fx
