"""Verify the GT rig in the local plane of each instrument. Run on Cut 12."""
import numpy as np
from math import sin,cos,hypot
import film as f
import perform as p
import fretwork as fw
import cv2
from functools import lru_cache
from collections import defaultdict

orig=p.draw
hands=p.guitar_hands
metrics=defaultdict(list)
@lru_cache(None)
def contour(key):
    tex=f.texs[key]
    w,h=tex.size
    a=np.frombuffer(tex.read(),dtype=np.uint8).reshape(h,w,4)[:,:,3]
    pts=cv2.findNonZero((a>127).astype('uint8'))
    outline=cv2.convexHull(pts).reshape(-1,2)
    return (outline+.5)/[w,h]-.5
def pts(draw):
    key,x,y,w,h,a=draw
    return contour(key)*[w,h]@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])+[x,y]
def joined(a,b,s):
    poly1=np.float32(pts(a))
    poly2=np.float32(pts(b))
    return cv2.intersectConvexConvex(poly1,poly2)[0]/(s*s)

def validate(i,b,energy,pivot,inst,ax,ay,rot,gw,s,d,cc,bl):
    log=[]
    def watch(key,x,y,w,h=None,angle=0,*args,**kwargs):
        if (type(key)==tuple and key[0]==i) or key=='white' or (key==('inst',i) and kwargs.get('kind')==12):
            log.append((key,x,y,w,h,angle))
        orig(key,x,y,w,h,angle,*args,**kwargs)
    p.draw=watch
    try:
        hands(i,b,energy,pivot,inst,ax,ay,rot,gw,s,d,cc,bl)
    finally:
        p.draw=orig
    shoulder,arm,thumb,guitar,grasp,wrist,pick,fist=log
    assert [a[0] for a in log]==[(i,3,'wrist'),(i,3,'wrist'),(i,3,'thumb'),('inst',i),(i,3,'grasp'),(i,3,'wrist'),'white',(i,3,'fist')]
    axis,end=fw.strings(i)
    scale=abs(gw)/(35.5 if i==1 else 35.8)
    pts_local=(pts(grasp)-[ax,ay])@np.array([[cos(rot),-sin(rot)],[sin(rot),cos(rot)]])/np.array([scale*d,scale])
    gap=end-pts_local[:,0].max()
    chord=np.array(inst(fw.chart(i,b,energy).grip,axis))
    on=cv2.pointPolygonTest(pts(grasp).astype('float32'),tuple(chord),False)
    joins=[joined(arm,grasp,s),joined(shoulder,arm,s),joined(wrist,fist,s),joined(pick,fist,s)]
    assert min(joins)>.05 and on>=0 and gap>0,(k,i,gap,on,joins)
    if abs(b-round(b))<=185/1800.:
        assert abs(fw.chart(i,b,energy).pick_y-axis)<1e-6,(k,i,b)
    metrics[i].append([gap,*joins])
p.guitar_hands=validate
for k in range(825):
    f.take(k)
for i in [1,3]:
    data=np.asarray(metrics[i])
    print('Guitar',i,'poses',len(data),'minimum headstock clearance',round(float(data[:,0].min()),3),'minimum contacts',data[:,1:].min(0).round(3))
    assert len(data)>100
