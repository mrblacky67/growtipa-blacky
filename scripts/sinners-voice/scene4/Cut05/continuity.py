"""Check first contacts and the time base of the master against the render chart."""
from pathlib import Path
import numpy as np
import cv2
from meter import song,track
from chart import flash,N
from kinetic import shoe,position
from mix import U,at
from scipy.signal import correlate
def run():
    max_slip=0
    for k in range(1,665,5):
        leg=((k-1)//5)%2
        plant=[]
        for i in range(k,k+4):
            x,y,a,w,h,lift=shoe(leg,i)
            assert abs(y+(abs(np.sin(a))*w+np.cos(a)*h)/2)<.0001 and lift<.0001
            plant.append(x+position(i))
        max_slip=max(max_slip,np.ptp(plant))
    assert max_slip<.001
    print('Sole anchors, max displacement during plant:',max_slip)
    v=track('Final/Rushia - Scenes 3 and 4.mp4')[600*U:]
    s=song()
    for start in (0,26,44):
        idx=start*48000
        ref=s[idx:idx+3*48000,0]
        out=v[idx:idx+3*48000,0]
        cc=correlate(out,ref,mode='full')
        diff=cc.argmax()-len(ref)+1
        print('Song position',start+180,'lag in samples',diff,'correlation',np.corrcoef(ref,out)[0,1])
        assert abs(diff)<=1
    assert sorted(flash)[-1]<N
if __name__=='__main__':run()
