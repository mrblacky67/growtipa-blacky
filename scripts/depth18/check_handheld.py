"""Check image margins, continuous handheld amplitude and edit timing in the 18 fps render."""
import math
from bisect import bisect_right
import numpy as np
import camera,handheld,perspective
from handheld import clock,COUNT,FPS,TICKS
def main():
    assert COUNT==round(34.05625*FPS)
    cuts=camera.CUTS
    times=[clock(k) for k in range(COUNT)]
    idx=np.array([bisect_right(cuts,f)-1 for f in times])
    assert set(idx)==set(range(len(cuts)-1))
    errors=[abs(int(np.where(idx==i)[0][0])/FPS-f/TICKS) for i,f in enumerate(cuts[:-1])]
    assert max(errors)<.5/FPS+1e-8
    print('Shots',len(set(idx)),'max cut delta',round(1000*max(errors),3),'ms')
    frames=[j/16. for j in range(cuts[-1]*16)]
    track=np.asarray([handheld.rig(camera.lens(t),t) for t in frames])
    x,y,z,r=track.T
    assert np.isfinite(track).all()
    views=[perspective.view(t,cuts,camera.lens(t),handheld.offset(t)) for t in frames]
    assert np.allclose([v.plane() for v in views],track)
    assert all(v.plane(0.)==camera.HOME for v in views)
    for d in (.014,.12,.24,.34,.62,.735,.85,1.,1.25,1.42,1.72,1.98):
        x0,y0,z0,a=np.asarray([v.plane(d) for v in views]).T
        c=np.abs(np.cos(a));s=np.abs(np.sin(a))
        w=800-abs(x0-600)-(600*c+337.5*s)/z0
        h=450-abs(y0-337.5)-(337.5*c+600*s)/z0
        print('1600x900 background d=%.3f overscan %.1f %.1f'%(d,min(w),min(h)))
        assert min(w)>0 and min(h)>0
    assert all(abs(track[i,3])<1e-9 for i,t in enumerate(frames) if 137<=t<214 or 336<=t<350)
    for a,b in ((27,742),(27,63),(137,214),(274,336),(472,529),(529,591),(622,681),(681,742)):
        motion=np.array([handheld.offset(f) for f in times if a<=f<b])
        pan=motion[:,:2]*1.6
        v=np.linalg.norm(np.diff(pan,axis=0),axis=1)
        print('%3d-%3d   max shift %.2f px   median step %.2f   max step %.2f   peak roll %.3f deg'%(a,b,max(np.linalg.norm(pan,axis=1)),np.median(v),v.max(),np.rad2deg(np.abs(motion[:,2])).max()))
        assert np.max(np.abs(motion[:,2]))<math.radians(.52)
        assert v.max()<31. and np.median(v)>1.2
if __name__=='__main__':main()