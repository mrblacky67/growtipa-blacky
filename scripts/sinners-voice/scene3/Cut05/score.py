"""One timeline for the stage, the room, and the voices. All times in frames."""
from bisect import bisect_right
FPS=15
N=600
RIFF=300
VO=4
BPM=185
def beat(k):return (k-RIFF)*BPM/900
def hit(b):return round(RIFF+b*900/BPM)
# Anchor, first and last projected pixels per native pixel, target position,
# horizontal camera travel, vertical offset. Anchors live on Rushia's rig.
shots=[
 (0,'mind',0,0,0,0,0,0,0),
 (300,'portrait',16.1,16.92,729,421,.48,.26,1.84),
 (319,'portrait',33,30,755,396,.28,.06,1.15),
 (339,'house',6.3,8.6,701,646,-.92,.40,1.84),
 (368,'eyes',43,47,773,525,.32,.17,.09),
 (390,'fret',60,67,838,537,-.35,-.12,.09),
 (412,'portrait',21.5,24,630,384,.64,.86,1.36),
 (436,'portrait',15.2,16.45,643,432,.59,.3,1.78),
 (456,'pick',69,77,635,578,.17,.31,.04),
 (475,'eyes',41,45,770,495,-.35,-.11,-.16),
 (495,'house',8.55,7.4,733,642,.86,.05,2.21),
 (514,'portrait',21.7,23.15,732,365,.4,-.15,1.37),
 (534,'fret',69,74,819,544,.07,.17,.04),
 (553,'eyes',48,50,708,515,.19,.08,-.01),
 (572,'portrait',22,23.7,665,378,.69,.34,1.31),
 (591,'eyes',53,56.5,767,485,.09,.08,-.02)]
# Shorter alternations, then the last stage frame on the outgoing cut.
room_spans=[(378,386),(402,407),(427,436),(466,474),(485,493),(505,511),
            (524,534),(544,550),(558,566),(577,583),(587,591),(594,597)]
def real(k):return any(a<=k<b for a,b in room_spans)
marks=[x[0] for x in shots]+[N]
def shot(k):return bisect_right(marks,k)-1
