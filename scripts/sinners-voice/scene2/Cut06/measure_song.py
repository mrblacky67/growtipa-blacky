from pathlib import Path
import numpy as np, subprocess,imageio_ffmpeg as ff, soundfile as sf
from scipy.signal import find_peaks,correlate
def read_audio(path):
 return np.frombuffer(subprocess.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-i',str(path),'-ac','2','-ar','48000','-f','f32le','-']),np.float32).reshape(-1,2)
path=Path('../../scene3/Cut05/Audio/Color-Hakubi.m4a')
if __name__=='__main__':
 s=read_audio(path)
 u=s.mean(1)[::3];sr=16000
 n=len(u)//160
 z=np.lib.stride_tricks.sliding_window_view(np.pad(u,(256,256)),512)[::160][:n]
 m=abs(np.fft.rfft(z*np.hanning(512),axis=1))
 def onset(x):
    a=np.log1p(m[:,x]*6)
    return np.maximum(0,a-np.roll(a,2,axis=0)).sum(1)
 bass=onset(slice(1,6));hi=onset(slice(110,220))
 flux=onset(slice(1,220));rms=np.sqrt((z**2).mean(1))
 np.savez("measurements.npz",rms=rms,flux=flux,bass=bass,hi=hi)
 for st,en in [(0,44),(172,239),(205,239)]:
    p=flux[st*100:en*100];p=p-p.mean();r=correlate(p,p)[len(p)-1:]
    a=find_peaks(r)[0];a=a[(a>26)&(a<220)];print(st,sorted([(round(float(r[k]/r[0]),3),int(k),round(6000/float(k),3)) for k in a],reverse=True)[:8])
 for i in range(184,240,2):
    s=flux[i*100:i*100+200]
    print(i,' '.join(str(j) for j in (rms[100*i:100*i+200].reshape(10,20).mean(1)*100).astype(int)),find_peaks(s,distance=22,prominence=33)[0])
