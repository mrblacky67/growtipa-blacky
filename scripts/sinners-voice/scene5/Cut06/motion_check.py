"""Measure the camera from both the 3D path and the exported movie."""
import numpy as np,cv2
from deliver import master
import hospital as h
markers=[(807,495),(720,656),(521,951),(930,304)]
def view(steady):
    p=[]
    for i in range(57,270):
        h.setcam3(*h.camera_pose(i,steady))
        p.append([h.screen(*v) for v in markers])
    return (np.array(p)-[720,540])/.972+[720,540]
if __name__=='__main__':
    path=view(False)
    stable=view(True)
    assert np.max(abs(stable[:,1]-[720,540]))<1.e-5
    diff=path-stable
    speed=np.linalg.norm(np.diff(path[:,0],axis=0),axis=-1)
    accel=np.linalg.norm(np.diff(path[:,0],2,axis=0),axis=-1)
    assert abs(diff).max()<6 and speed.max()<7 and accel.max()<1
    print('Operator displacement peak per axis',abs(diff).max(axis=(0,1)))
    print('Flower speed and acceleration maxima',speed.max(),accel.max())
    cap=cv2.VideoCapture(str(master));cap.set(1,87)
    # Track the flower and guitar by local optical flow, excluding the title and curtain.
    drift=[]
    prev=None
    for p in path[:,0,:]:
        ok,img=cap.read();assert ok
        img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        if prev is not None:
            mask=np.zeros_like(img)
            cv2.circle(mask,tuple(np.round(last).astype(int)),105,255,-1)
            mask[462:,:]=0
            xy=cv2.goodFeaturesToTrack(prev,75,.02,7,mask=mask)
            out,valid,err=cv2.calcOpticalFlowPyrLK(prev,img,xy,None,winSize=(29,29),maxLevel=2)
            a,inliers=cv2.estimateAffinePartial2D(xy[valid>0],out[valid>0],ransacReprojThreshold=1.2)
            measure=a@np.r_[last,1]
            drift.append(np.linalg.norm(measure-p))
        prev=img
        last=p
    cap.release()
    print('Residuals in pixels, 50%, 95%, 100%',np.percentile(drift,[50,95,100]))
    assert len(drift)==212 and max(drift)<1.4
