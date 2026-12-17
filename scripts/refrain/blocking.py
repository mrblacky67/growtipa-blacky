"""Validate world-space foot contact and same-row staging for all camera samples."""
from theatre import *
import theatre as th
import itertools
for i in range(10):
    mask=np.array(avatar(i)[1])[:,:,3]
    assert mask.nonzero()[0].max()==47 and mask[47,:32].any() and mask[47,32:].any()
views=[(0,22,0),(22,45,1),(179,225,3),(472,494,2)]
current=None
def record(i,x,y,s,*a,**kw):
    people.append((i,x,y,s))
def recordcam(self,t,ring):global current;current=self
def skip(*a,**kw):pass
Camera.ground=recordcam
th.actor=record
th.contact=th.background=th.draw=th.strip=th.falling=th.key=th.light=th.particles=skip
checked=0;closest=99
for a,b,mode in views:
 for frameid in range(a,b):
    for off in (0,.087,-.087):
        f=max(a,frameid+off)
        people=[]
        grouping(f,(f-a)/(b-a),mode)
        assert len(people)==10
        for (i,x,z,s),(ii,sx,sy,sh) in zip(lineup(mode==2),people):
            # Actual foot anchors must project to y=0 on the ground in each shot.
            xx,yy,k=current.project(x,0,z)
            assert i==ii and abs(sy-yy)<1e-6 and abs(sx-xx)<1e-6 and abs(sh-k*s)<1e-6
            assert abs(x)+13*s<1750 and z<616
            if mode==2:assert hypot(abs(x)+13*s,z)<690
            checked+=1
        for row in [people[:5],people[5:]]:
            for x,y in itertools.combinations(row,2):
                # 22 native-pixel face, 20-pixel torso, swept head tilt margin.
                gap=abs(y[1]-x[1])/(x[3]+y[3])
                closest=min(gap,closest)
                assert gap>13.4,(x,y,frameid)
print('Supported feet for',checked,'actor samples. Minimum horizontal centre spacing in normalised native units',closest)
