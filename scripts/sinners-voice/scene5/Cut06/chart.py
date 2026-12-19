"""Exposure sheet. Music sample 8640000 is local frame zero, then 5-frame steps."""
from bisect import bisect_right
from math import sin,cos,exp
FPS=15
N=792
VOCAL=60
BLACK=733  # Frame 732 is the last picture. All 59 remaining frames are black.
# Host, world, opening and closing magnification, left and right registration,
# eye/heel offset from floor in source cells, vertical registration.
moves=[
(0,'rain',1.17,1.17,550,550,0,893),
(60,'rain',1.17,.845,550,620,0,893),
(86,'blue',1.65,1.84,478,515,25,472),
(106,'fire',1.84,1.82,515,535,25,472),
(116,'fire',.77,.88,586,640,0,821),
(146,'orbit',.88,.93,640,651,0,821),
(161,'hall',.93,1.01,651,589,0,821),
(181,'fire',1.01,.81,589,574,0,821),
(201,'tide',.81,.62,574,645,0,809),
(226,'tide',2.07,2.24,552,471,25,530),
(246,'hall',2.24,1.93,471,483,25,530),
(256,'hall',.99,.92,651,674,0,871),
(277,'clock',.92,.78,674,618,0,852),
(301,'clock',1.88,2.08,543,477,25,538),
(311,'ink',2.08,1.99,477,458,25,538),
(321,'ink',.86,.73,612,637,0,792),
(341,'scar',.73,.74,637,663,0,792),
(356,'scar',2.13,2.22,626,645,4,647),
(366,'orbit',2.22,2.38,645,658,4,647),
(381,'orbit',.6,.83,548,628,0,776),
(401,'orbit',1.32,1.49,535,571,23,519),
(411,'blue',1.49,1.62,571,585,23,519),
(421,'fire',1.62,1.78,585,596,23,519),
(431,'scar',1.78,1.96,596,610,23,519),
(437,'scar',.82,.83,654,651,0,842),
(441,'rain',.83,.86,651,622,0,842),
(456,'hall',.86,.85,622,608,0,842),
(471,'clock',.85,.82,608,600,0,842),
(491,'tide',.82,.7,600,569,0,842),
(506,'tide',2.48,2.16,498,478,26,527),
(521,'bloom',2.16,1.9,478,470,26,527),
(536,'bloom',.87,.76,579,601,0,812),
(557,'fire',.76,.74,601,620,0,812),
(567,'fire',2.,2.04,527,516,25,510),
(571,'ink',2.04,2.23,516,504,25,510),
(581,'scar',2.23,2.49,504,485,25,510),
(591,'tide',2.49,2.58,485,489,25,510),
(598,'tide',.91,.93,607,620,0,848),
(601,'orbit',.93,.96,620,642,0,848),
(611,'clock',.96,1.,642,649,0,848),
(621,'bloom',1.,1.05,649,655,0,848),
(631,'rain',1.05,1.09,655,650,0,848),
(641,'fire',1.09,1.10,650,650,0,848),
(651,'scar',1.10,1.11,650,650,0,848),
(656,'orbit',1.11,1.11,650,650,0,848),
(661,'white',1.11,1.07,650,652,0,848),
(681,'dawn',1.07,.72,652,609,0,840),
(711,'dawn',.72,.59,609,522,0,835),
]
times=[x[0] for x in moves]+[N]
# Actual moving memories. The stride clock runs on underneath the inserts.
memories=[
 (78,8,1,268),(137,12,1,343),(170,12,2,21),(216,16,2,61),
 (268,12,2,96),(294,7,2,214),(334,10,1,501),(374,7,3,444),
 (449,9,2,8),(486,7,2,269),(515,8,1,577),(550,10,1,717),
 (560,7,3,428),(595,3,2,405),(617,6,1,338),
 (628,5,2,316),(638,5,3,461),(648,5,3,485)]
flash={i:(scene,source+(i-k)) for k,dur,scene,source in memories for i in range(k,k+dur)}
# Crossing gates. The two worlds share the camera, the stride and one ground line.
gates={}
wipes={}
for prev,cur in zip(moves,moves[1:]):
    k,n=cur[:2]
    # A memory can carry a change by itself. Never cut back to a spare
    # exposure of the old landscape or insert a post on top of a memory.
    if n==prev[1] or k-1 in flash or k in flash:continue
    half=4 if k<366 or k==681 else 3 if k<651 else 2
    obj='g0' if k in (66,146,201,277,341,411,456,521,557,601,631,661) else 'post'
    gates[k]=(prev[1],n,half,obj)
    for j in range(-half,half+1):
        if k+j in wipes:raise ValueError(k+j)
        wipes[k+j]=(prev[1],n,j/half,obj,k)
assert not (set(wipes)&set(flash)),set(wipes)&set(flash)
def ss(x):
    a=min(1,max(0,x));return a*a*(3-2*a)
def camera(k):
    idx=bisect_right(times,k)-1
    a,n,z0,z1,x0,x1,offset,y=moves[idx]
    u=(k-a)/max(1,times[idx+1]-a-1)
    f=.34*u+.66*ss(u)
    z=z0+(z1-z0)*f
    x=x0+(x1-x0)*f
    # Same side of the axis and continuous shake through the matching cuts.
    # Contact moves up through the frame into a delayed rebound. The lateral
    # component swaps shoulders. The same camera acts on every scene layer.
    if k>=711:
        v=ss((k-711)/29)
        x=609-132*v
        y=835-112*ss((k-726)/16)
        z=.72+.095*v
    beat=k-1 if k<=666 else 665+(k-666)*.75
    g=(.68+.19*ss(k/170)+.36*ss((k-365)/245))*(1-.56*ss((k-655)/32))*(1-ss((k-719)/13))
    g*=1-.24*ss((z-1.4)/1.2)
    kick=2*3.14159265*beat/5
    x+=g*(6.3*sin(.19*k)+4.7*cos(.39*k)+7.5*sin(.5*kick-.67)+2.65*sin(1.48*k))
    y+=g*(7.*cos(.21*k)+4.3*sin(.462*k)-12.5*cos(kick-.99)-3.7*cos(2*kick-.9)+2.7*sin(1.71*k))
    y+=z*16*offset
    return n,z,x,y
