"""Check head separation and clearance of instrument contours in projected stage pixels."""
import film as f, venue as v, perform as a, numpy as np, cv2
from itertools import combinations
hulls={}
for i in [0,1,3]:
 tex=a.texs['inst',i];w,h=tex.size
 y,x=np.where(np.frombuffer(tex.read(),dtype='u1').reshape(h,w,4)[:,:,3]>120)
 q=np.stack(((x+.5)/w-.5,(y+.5)/h-.5),axis=-1)
 hulls[i]=cv2.convexHull(q.astype('f')).reshape(-1,2),h/w
frames=[];collision=[];orig=a.draw
def log(key,x,y,w,h=None,angle=0,*args,**kwargs):
 if isinstance(key,tuple) and key[0]=='inst' and kwargs.get('kind')==12:
    i=key[1];pts,r=hulls[i];bottom=y+max(pts[:,0]*w*np.sin(angle)+pts[:,1]*abs(w)*r*np.cos(angle))
    if i>0:
        _,xx,yy,zz,s,_=next(t for t in v.members if t[0]==i)
        xx,foot,m=v.locate(xx,yy,zz)
        if -400<xx<1840:frames.append((k,i,(foot-bottom)/(s*m)))
 if isinstance(key,tuple) and key[0] in (1,2,3,4) and key[1]==2:
    s=abs(w)/64.
    heads.append((key[0],x+np.sin(angle)*11*s,y-np.cos(angle)*11*s,s))
 return orig(key,x,y,w,h,angle,*args,**kwargs)
a.draw=log
for k in range(701):
 if 195<=k<209 or 253<=k<292 or 506<=k<545 or 564<=k<662:continue
 heads=[]
 f.take(k)
 for (i,x,y,s),(j,X,Y,S) in combinations(heads,2):
    dist=max(abs(X-x)/(12*(s+S)),abs(Y-y)/(8.5*(s+S)))
    if dist<1 and 0<x<1440 and 0<X<1440:collision.append((k,i,j,round(dist,2)))
from collections import Counter
print(Counter((i,j) for k,i,j,d in collision))
for lo,hi in zip(f.marks,f.marks[1:]):
 overlaps=[(d,k) for k,_,__,d in collision if lo<=k<hi]
 if overlaps:print('shot',lo,hi,len(overlaps),min(overlaps))
print('possible head overlap',len(collision),collision[:6])
for i in (1,3):
 gaps=[(round(q,2),k) for k,n,q in frames if n==i]
 print(i,'min',min(gaps),'negative count',sum(q<0 for q,k in gaps),len(gaps),'close',min((q,k) for q,k in gaps if 117<=k<136 or 209<=k<253 or 350<=k<389))
