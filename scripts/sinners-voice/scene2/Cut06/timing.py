"""One integer grid for the score, the pick, the chart and the edit."""
from bisect import bisect_right
import json
from pathlib import Path
import math
FPS=15
N=450
CUT=444
MEMORY=126
RETURN=149
# The stage and acoustic use one accelerando. Each interval carries four strokes.
# 23 two-beat figures. Compress the spacing, then hold 8 frames per figure.
bars=[round(247+8*i+13*(1-(max(0,15-i)/15)**2)) for i in range(24)]
assert bars[-1]==CUT
def stage_frame(k):
 j=max(0,min(len(bars)-2,bisect_right(bars,k)-1))
 beat=-46+2*(j+(k-bars[j])/(bars[j+1]-bars[j]))
 return 720+beat*900/185
# Stage and room alternate. The point of interest is fixed on each return.
# Entry, exit, anchor, stage magnification, aim, truck, height.
echoes=[
 (247,255,'contact',8.60,(.042,.74),-.12,-.04),
 (262,269,'eye',3.93,(.14,1.38),.42,-.16),
 (276,283,'fret',10.7,(.62,.77),.30,.10),
 (290,297,'eye',6.10,(.30,1.80),-.29,0.),
 (303,309,'eye',3.04,(.12,1.30),-.61,-.24),
 (315,321,'contact',9.6,(-.06,.77),.16,.11),
 (327,333,'fret',8.9,(.58,.80),-.26,.12),
 (339,345,'eye',4.38,(.20,1.48),.44,-.27),
 (350,355,'contact',6.40,(.15,.82),-.36,-.03),
 (359,364,'eye',7.48,(.33,1.86),.21,0.),
 (369,374,'fret',12.20,(.61,.78),.12,-.05),
 (379,383,'contact',10.28,(-.08,.76),-.19,0.),
 (388,392,'eye',3.32,(.16,1.35),-.54,-.15),
 (396,400,'contact',7.5,(.045,.8),.14,.07),
 (404,408,'eye',5.47,(.24,1.67),.24,-.08),
 (412,416,'fret',10.64,(.63,.78),-.2,.10),
 (420,423,'eye',3.85,(.17,1.44),-.17,-.21),
 (426,429,'contact',9.3,(-.08,.79),-.1,.06),
 (432,435,'eye',7.9,(.31,1.78),.11,0.),
 (438,441,'contact',12.45,(-.135,.79),-.15,0.)]
def onstage(k):
 return MEMORY<=k<RETURN or any(a<=k<b for a,b,*_ in echoes)
gait=json.loads(Path('Study/stride.json').read_text())
def smooth(a,b,x):
 f=max(0,min(1,(x-a)/(b-a)));return f*f*(3-2*f)
def lamp(k,i):
 # Break one circuit, let the filament cool, then the other goes with it.
 u=k*1.5-[0,.6,1,.34,0,1.4,.2][i%7]
 v=.62+.067*math.sin(.55*u+.61*i)
 if i%3!=0:v*=1-.83*(smooth(6,9,u)-smooth(9,11,u))
 v*=1-.76*(smooth(13,17,u)-smooth(18,23,u))
 if i in (0,3,6):v+=.23*(smooth(17,18,u)-smooth(18,20,u))
 v*=1-.91*smooth(24,32,u)
 return v
# Start, duration in exposures, resistance and note count.
phrases=[(49,19,0,4),(68,17,.58,3),(92,17,.69,3),(109,17,.76,3)]
surge=[RETURN,168,185,200,214,226]+[237]+bars
assert surge[-1]==CUT
phrases += [(a,b-a,min(1.,.74+.0325*i),4 if a>=237 else 3) for i,(a,b) in enumerate(zip(surge,surge[1:]))]
def attacks(span,n):
 if span in (8,9,10) and n==4:return (0,2,span//2,span-2)
 return tuple(round(span*z/30) for z in ((0,7,14,21) if n==4 else (0,7,14) if span>=15 else (0,9,18)))
def phase(k):
 i=max(0,bisect_right([b[0] for b in phrases],k)-1)
 base,span,pressure,count=phrases[i]
 times=attacks(span,count)
 u=k-base
 if u>=span:return 29,pressure,count
 # A pick contact is always a real exposure even at the shortest intervals.
 a=bisect_right(times,u)-1
 if a==count-1:f=a*7+(u-times[a])*(30-a*7)/(span-times[a])
 else:f=a*7+(u-times[a])*7/(times[a+1]-times[a])
 return f,pressure,count
