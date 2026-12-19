import subprocess as sp,imageio_ffmpeg as ff, numpy as np,soundfile as sf
from scipy.signal import find_peaks,correlate
def track(f):
 return np.frombuffer(sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-i',str(f),'-ac','2','-ar','48000','-f','f32le','-']),np.float32).reshape(-1,2)
def song():return track('../../scene4/Cut05/Audio/Dareka.m4a')[180*48000:]
if __name__=='__main__':
 s=song()
 print(len(s),len(s)/48000,len(s)/3200)
 v=s.mean(1)[::3]
 z=np.lib.stride_tricks.sliding_window_view(np.pad(v,(512,512)),1024)[::80]
 spec=abs(np.fft.rfft(z*np.hanning(1024),axis=1))
 m=np.log1p(spec*6.)
 diff=np.maximum(m[2:]-m[:-2],0)
 flux=diff[:,2:265].mean(1)
 rms=np.sqrt((z*z).mean(1))
 for a,b in [(0,45),(4,22),(23,45)]:
    w=flux[a*200:b*200];w=w-w.mean();c=correlate(w,w)[len(w)-1:]
    h=find_peaks(c,distance=6)[0];print([(round(k/200.,4),round(12000/k,3),round(c[k]/c[0],2)) for k in sorted(h[h>38],key=lambda k:-c[k])[:7]])
 print('strong onsets')
 for j in range(0,52,4):
    w=flux[j*200:(j+4)*200];p=find_peaks(w,distance=27)[0]
    print(j,np.round(rms[j*200:(j+4)*200].reshape(4,-1).mean(1),3),np.round(np.sort(p[np.argsort(-w[p])[:8]])/200+j,3))
 np.savez('Study/levels.npz',flux=flux,rms=rms)
