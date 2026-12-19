"""Pointed pen lettering for Sinner's Voice. Centre lines in pen order, in local
baseline units. Each cubic has its own pressure samples, independent of timing."""
import math, numpy as np, cv2
from pathlib import Path
from functools import lru_cache
W,H=1440,1080
SS=3
paths=[]
def start(x,y,width=1,delay=0):
    paths.append(([np.array((x,y,width),float)],delay))
def c(ax,ay,bx,by,x,y,w=1.28,m=None):
    path=paths[-1][0]
    x0,y0,w0=path[-1][-1] if path[-1].ndim==2 else path[-1]
    t=np.linspace(0,1,1+max(10,round(2.5*(math.hypot(x0-ax,y0-ay)+math.hypot(bx-ax,by-ay)+math.hypot(x-bx,y-by)))))[1:,None]
    p=1-t
    mid=(w0+w)/2 if m==None else m
    shape=np.array([x0,y0,w0])*p**3+3*np.array([ax,ay,mid])*p*p*t+3*np.array([bx,by,mid])*p*t*t+np.array([x,y,w])*t**3
    path.append(shape)
def n(x,y=0):
    c(x-1,y-33,x+5,y-70,x+18,y-68,2.1,1.1)
    c(x+26,y-67,x+22,y-45,x+21,y-32,11.3,11.6)
    c(x+20,y-22,x+20,y-7,x+19,y,9.5,10.)
    c(x+24,y-29,x+38,y-69,x+52,y-68,1.9,1.1)
    c(x+67,y-67,x+51,y-35,x+53,y-14,11.4,13.7)
    c(x+54,y+14,x+68,y,x+79,y-24,1.35,1.22)
def e(x,y=0):
    c(x+19,y-28,x+44,y-69,x+27,y-69,1.72,1.2)
    c(x+9,y-69,x+1,y-44,x+1,y-25,11.6,11.8)
    c(x+1,y+10,x+27,y+9,x+49,y-26,1.45,1.38)
def dot(x,y,delay=1.3):
    start(x+1,y-2,2,delay)
    c(x-3,y-2,x-3,y+4,x-2,y+5,4.5,11.2)

# S. A fine returning loop through the upper bowl and a broad descending curve.
start(92,-103,.36)
c(120,-112,124,-168,80,-166,2.2,1.36)
c(44,-165,13,-126,36,-97,13.8,7.)
c(54,-73,100,-70,106,-36,14,19.1)
c(111,4,46,28,4,9,2.3,3.4)
c(-25,-4,-17,-35,7,-38,8.45,2.)
c(43,-45,82,24,142,-24,1.42,1.13)
# i
c(150,-36,153,-55,158,-69,2.1,1.15)
c(158,-48,148,-18,153,-6,9.77,13.44)
c(158,6,169,2,181,-24,1.31,1.23)
n(181,1)
n(260,-2)
e(339,0)
# r
c(395,-39,401,-57,398,-65,3.5,1.34)
c(396,-76,385,-70,392,-60,5.5,9)
c(400,-52,417,-61,419,-65,2.3,1.34)
c(407,-35,404,-3,415,-3,5.9,15.5)
c(425,-3,437,-17,453,-48,1.53,1.17)
# The small s is a high loop with a taper that turns beneath it.
c(469,-83,457,-77,459,-55,5.7,1.24)
c(460,-43,483,-12,462,-1,5.2,14.73)
c(446,8,432,-6,439,-16,5,1.7)
c(446,-25,475,18,513,-28,.39,1.25)
# Apostrophe and the dot of the i.
start(418,-96,.65,1.9)
c(426,-102,430,-111,427,-117,7.5,2.24)
c(422,-123,414,-114,424,-112,5.5,10.8)
dot(162,-99)
# V. Entry flourish, full-pressure downstroke and a very fine upstroke.
start(472,-105,.5,2.)
c(474,-124,507,-143,530,-140,2,1.27)
c(562,-136,562,-93,561,-55,14.8,15.6)
c(561,-33,562,-8,571,1,4.4,13.4)
c(581,-51,601,-163,647,-174,1.8,1.18)
c(688,-184,659,-106,600,-112,1.9,4.9)
c(562,-116,541,-183,515,-166,.33,1.23)
# o
start(652,-53,1,1.)
c(645,-83,610,-63,609,-22,11.6,10.95)
c(609,18,652,-2,649,-53,2.12,1.37)
c(648,-70,638,-62,641,-51,7.1,7.8)
c(645,-35,667,-47,681,-69,1.42,1.34)
# i
c(681,-52,669,-14,675,-6,8.3,13.25)
c(679,4,693,0,704,-24,1.23,1.3)
dot(685,-99,1.12)
start(704,-24,1.27,.6)
# c
c(712,-73,747,-81,740,-54,7.7,1.41)
c(737,-43,731,-46,733,-58,3.1,9.1)
c(733,-81,704,-57,704,-24,11.5,9.74)
c(704,13,731,5,751,-25,1.25,1.3)
e(751,1)
# Finish the e with a low sweeping hairline.
c(835,-77,880,-65,876,-35,2.43,1.38)
c(868,24,695,58,568,42,2.18,2.)
c(442,27,303,9,222,53,.28,5.4)
def shape():
    strokes=[]
    for pieces,gap in paths:
        a=np.vstack(pieces)
        a[:,0]-=.408*a[:,1]
        a[:,1]-=.033*(a[:,0]-425)
        steps=np.hypot(*np.diff(a[:,:2],axis=0).T)
        cost=np.cumsum(np.r_[0.,steps*(.76+.43*np.minimum(1.,a[1:,2]/10.))])
        strokes.append([a,cost,gap])
    return strokes
# Balance the script as a single lockup around the centre of the aperture.
DURATION=72
def timed():
    from scipy.ndimage import gaussian_filter1d
    aa=shape()
    allpts=np.concatenate([a[:,:2] for a,_,_ in aa])
    lo,hi=allpts.min(0),allpts.max(0)
    scale=1072./(hi[0]-lo[0])
    durations=[50,2.5,1.8,17.5,10,1.8,32]
    gaps=[0,1.,1.3,2.5,.9,.6,.6]
    stop=0
    for j,(a,_,_) in enumerate(aa):
        a[:,:2]=(a[:,:2]-(lo+hi)/2)*scale+np.array([720.,540.])
        if j==1:a[:,0]-=12.
        a[:,2]=a[:,2]*scale+.65*np.minimum(1.,a[:,2])
        # Arc length with a soft speed change where the nib turns. All advances
        # are evaluated in continuous time, then integrated over each exposure.
        a=gaussian_filter1d(a,1.7,axis=0,mode='nearest')
        d=np.diff(a[:,:2],axis=0)
        dist=np.hypot(*d.T)
        tangent=np.unwrap(np.arctan2(d[:,1],d[:,0]))
        bend=gaussian_filter1d(abs(np.gradient(tangent)),6)
        load=.83+.23*np.minimum(1.,a[1:,2]/10.)+.37*np.clip(bend*39,0,1)
        q=np.cumsum(np.r_[0.,dist*load]); q/=q[-1]
        t0=stop+gaps[j]
        t=t0+durations[j]*(.77*q+.23*np.arccos(1-2*q)/np.pi)
        stop=t0+durations[j]
        yield a,t*DURATION/(sum(durations)+sum(gaps))

class Pen:
    """Time of first ink contact per subpixel. Sample a smooth shutter function
    at each point along the pen path, including where loops cross older ink."""
    def __init__(self):
        self.trace=list(timed())
        self.box=(128,318,1312,762)
        x0,y0,x1,y1=self.box
        self.times=np.full(((y1-y0)*SS,(x1-x0)*SS),500,np.float32)
        # Reverse time so each opaque sample retains its earliest contact.
        for a,t in reversed(self.trace):
            for (x,y,w),f in zip(a[::-1],t[::-1]):
                cv2.circle(self.times,(round((x-x0)*SS),round((y-y0)*SS)),max(1,round(w*SS/2)),float(f),-1)
        self.mask=np.zeros((H,W),np.uint8)
    def ink(self,k):
        x,y,r,b=self.box
        coverage=np.clip((float(k)-self.times+.52)/2.04,0.,1.)
        opacity=coverage*coverage*(3.-2.*coverage)
        self.mask[y:b,x:r]=cv2.resize(np.uint8(255*opacity),(r-x,b-y),interpolation=cv2.INTER_AREA)
        tip=None
        tk=k-.52
        for a,u in self.trace:
            if u[0]<tk<u[-1]:
                w=min(1.,(tk-u[0])/1.35,(u[-1]-tk)/1.35)
                tip=(*[np.interp(tk,u,p) for p in a[:,:2].T],w)
                break
        return self.mask,tip
if __name__=='__main__':
    a,_=Pen().ink(DURATION+2)
    cv2.imwrite('Study/Script.png',a[318:762,128:1312])
