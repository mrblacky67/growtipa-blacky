"""Stereo performance on the edit grid. One tempo per musical section, unchanged pitch."""
from pathlib import Path
import numpy as np
from scipy import signal as ss
import subprocess as sp, imageio_ffmpeg, soundfile as sf
from timing import FPS, CUT, bars, stage_frame
R=48000
U=R//FPS
def performance():
    original,sr=sf.read('../../scene1/Concert12/Final/Mix.wav',dtype='float32',always_2d=True)
    assert sr==R
    out=np.zeros(((CUT-bars[0])*U,2),np.float32)
    ff=imageio_ffmpeg.get_ffmpeg_exe()
    # Render with handles to keep the stretcher warm before each splice.
    cuts=(0,3,10,13,23)
    for lo,hi in zip(cuts,cuts[1:]):
        a,b=bars[lo],bars[hi]
        va,vb=[round(stage_frame(k)*U) for k in (a,b)]
        speed=(vb-va)/((b-a)*U)
        blend=round(R*.013)
        preroll=round(.4*R*speed)
        chunk=original[va-preroll:vb+preroll]
        cmd=[ff,'-v','error','-f','f32le','-ac','2','-ar',str(R),'-i','pipe:0',
             '-af',f'rubberband=tempo={speed:.10f}:window=short:transients=crisp:channels=together',
             '-f','f32le','pipe:1']
        raw=sp.run(cmd,input=chunk.tobytes(),stdout=sp.PIPE,check=True).stdout
        warped=np.frombuffer(raw,'<f4').reshape(-1,2)
        i=(a-bars[0])*U
        j=(b-bars[0])*U
        t=round(preroll/speed)
        # Ease across the join just before the downbeat.
        if lo:
            mix=np.linspace(0,1,blend)[:,None]
            out[i-blend:i]=out[i-blend:i]*(1-mix)+mix*warped[t-blend:t]
        out[i:j]=warped[t:t+j-i]
        print('concert',a,b,'bpm',round(185*speed,1))
    # Compensate the ambience fade built into the concert's original ending.
    w=np.hanning(24001)
    power=ss.fftconvolve((out**2).mean(1),w/w.sum(),mode='same')
    out*=np.clip(.161/np.sqrt(power.clip(.0001)),.75,2.16)[:,None]
    return out

def dreamy():
    # The user's original stereo swell is never pitch shifted or time stretched.
    original=Path('Audio/black_kumizhi-dreamy-cinematic-riser-523158.mp3')
    data,sr=sf.read(original,always_2d=True)
    peak=np.argmax(np.max(abs(data),axis=1))
    end=peak+round(.029*sr)
    x=ss.resample_poly(data[:end],R,sr,axis=0)
    t=np.arange(len(x))/R
    # Lift the quiet first half, retain the last glissando, duck the other buses.
    gain=np.interp(t,[0,1,2.6,4.6,6.1,7.3,8.2,t[-1]],[1.85,2.36,2.34,1.62,.925,.986,1.09,1.38])
    x*=gain[:,None]
    x[:960]*=np.linspace(0,1,960)[:,None]
    print('riser timing',round(peak/sr,4),round(CUT/FPS-len(x)/R,4),round(CUT/FPS-.029,4))
    return x
