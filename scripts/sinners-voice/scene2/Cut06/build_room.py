"""Stage miniatures. A unit in the room is 3 output pixels in a master shot."""
from palette import *
import random
random.seed(29)
from PIL import ImageEnhance
import cv2
P=Path('room');P.mkdir(exist_ok=True)
L=Path("Study/objects.txt").read_text(encoding='utf-8-sig').splitlines()
wood='140f1e 2e202c 503138 815142 b57d5a'
dark='0d0c18 191725 2c2231 483343 785447'
brass='251728 865336 ce9357 ffe5a3'
cloth='140f26 372131 673044 a45154 e69979'
ivory='483139 8a6358 caa16d fbe1ac'
def block(a,n,x,y,w,h,c='',flip=False):
 pin(a,L[n] if isinstance(n,int) else n,int(x),int(y),int(w),int(h),c,flip)
def b(*args):block(a,*args)
def box(x,y,w,h,c):D.rectangle((x,y,x+w-1,y+h-1),'#'+c)
def ln(x,y,u,v,c,w=1): D.line((x,y,u,v),'#'+c,w)
def start():
 global a,D
 a=blank(560,420);D=ImageDraw.Draw(a)
def save(n,grain=0,glaze=None):
 ar=np.array(a,dtype='f')
 if grain:ar[:,:,:3]+=np.random.default_rng(456).normal(0,grain,(*ar.shape[:2],1))
 if glaze is not None:ar[:,:,:3]*=glaze[:,:,None]
 Image.fromarray(np.clip(ar,0,255).astype('uint8')).save(P/(n+'.png'))
y,x=np.mgrid[:420,:560]
def cone(x0,y0,s,r):return np.exp(-((x-x0)/s)**2-((y-y0)/r)**2)
def score(angle=0):
 p=Image.new('RGBA',(30,39),'#d5b78c');d=ImageDraw.Draw(p)
 d.rectangle((9,3,21,4),'#684049')
 for v in (8,17,26):
    for j in range(4):d.line((2,v+2*j,27,v+2*j),'#aa8667')
    for k in range(4):block(p,random.choice([29,30,31]),2+k*6,v+random.randint(-2,1),5,7,'3d2633 8f6f5a c9ab84 e5cc9c')
 return p.rotate(angle,0,expand=True)
start()
# Interior. Window left, panelled skirt and wainscoting.
for v in range(0,270,31):
 for u in range(0,560,31):b(114,u,v,31,31,'433039 50353c 573a3e 634543 765048')
for u in range(0,560,40):
 b(7,u,227,40,62,dark)
 for j in range(2):b(141,u+j*20,227,20,52,wood)
for v,h,c in [(217,8,'261824'),(220,2,'926148'),(224,3,'593331'),(226,1,'140f19'),(268,12,'211824'),(269,2,'5f4041'),(278,2,'130e1b')]:box(0,v,560,h,c)
for u in [18,212,370,508]:
 b(141,u,0,12,217,dark);ln(u,0,u,217,'755044')
for j in range(3):
 for u in range(-24,560,52):b(7,u,6+j*12,52,16,dark)
box(0,39,560,8,'342735');box(0,47,560,1,'92604a')
for j in range(4):b(208,6,64+52*j,72,60,'110d20 2c1c30 482635 835442 c28960')
b(141,74,57,7,224,dark);b(141,3,57,7,224,dark)
box(3,58,80,6,'1a1420')
# Inset window with sash, lace curtains and a thin brass rail.
box(113,80,108,146,'1a1727')
for i in range(2):
 for j in range(3):a.paste((0,0,0,0),(122+46*i,88+42*j,165+46*i,126+42*j))
for i in [117,165,210]:box(i,85,2,129,'bb7750')
for j in [85,127,169,211]:box(120,j,94,1,'dd9b69')
b(141,105,214,125,10,wood)
ln(98,69,231,69,'221c2a',5);ln(98,68,231,68,'af8556')
for i in [95,228]:b(59,i,65,8,9,brass)
curt=ramp(cut(L[81]),'1d1c2d 393247 666078 c09384 fee7bd').resize((125,156),0)
ar=np.array(curt);ar[np.array(cut(L[81]).resize((125,156),0))[:,:,0]<163]=0; ar[30:146,34:91]=0; ar[105:,27:98]=0
a.alpha_composite(Image.fromarray(ar),(104,71))
# Layered practice pages and student concert poster
b(129,227,106,72,87,wood)
for u,v,r in [(232,115,7),(261,112,-9),(237,139,-5),(258,144,11)]:
 a.alpha_composite(score(r),(u,v));b(59,u+13,v,3,3,brass)
for i,n in enumerate([29,30,31,29,31]):b(n,227+14*i,84,14,14,'271b29 73504c b58c68 dab997')
b(129,397,87,73,79,dark)
b(114,402,92,63,69,'151428 262338 392037 5a2838')
b(83,410,110,48,25,brass);b(33,427,96,14,12,brass)
for u in range(407,463,11):b(29+(u%3),u,142,9,9,ivory)
for j in range(4):b(208,494,55+j*56,75,60,dark)
box(487,51,10,226,'211a29')
save('mouldings',2,.64+.58*cone(183,130,166,133)+.32*cone(438,172,84,113))
# Floorboards, perspective woven carpet.
start()
for j in range(12):
 for u in range(-180+(j%2)*95,560,180):
    b(7,u,280+j*19,180,19,wood)
    ln(u,280+j*19,u+180,280+j*19,'211521')
for i in range(-8,9):ln(280+i*51,280,280+i*76,420,'291a27',1)
car=blank(394,238)
for v in range(0,241,26):
 for u in range(0,400,26):block(car,114,u,v,26,26,'441d30 612736 803236 933936 b55944')
for i in range(6):
 for j in range(3):
    block(car,383,42+i*54,42+j*54,41,41,'3a1d2b 743042 984435 bc624b')
for u in range(12,377,18):
 for v in [10,210]:block(car,108,u,v,18,18,'2b1c27 6e3243 b16450 dca965')
for u in [10,366]:
 for v in range(10,210,18):block(car,108,u,v,18,18,'2b1c27 6e3243 b16450 dca965')
d=ImageDraw.Draw(car)
for i,c in [(1,'200f23'),(4,'b97952'),(7,'482437'),(29,'c68663'),(31,'3a2032'),(34,'c58a56')]:
 d.rectangle((i,i,393-i,237-i),outline='#'+c,width=2)
for u in range(4,394,4):d.line((u,236,u+1,234),'#d6a66e')
m=cv2.getPerspectiveTransform(np.float32([[0,0],[394,0],[0,238],[394,238]]),np.float32([[109,284],[441,284],[34,387],[526,387]]))
a.alpha_composite(Image.fromarray(cv2.warpPerspective(np.asarray(car),m,(560,420),flags=0)))
save('boards',3,.47+.52*cone(223,328,224,137))
# Clock. The brass pendulum and hands will be rendered separately.
start()
b(141,310,104,55,169,wood);b(143,313,143,49,115,dark)
box(322,150,32,92,'171320')
for u in [312,357]:b(60,u,143,7,114,wood)
for v in [243,261]:
 b(141,308,v,60,10,wood);ln(309,v,366,v,'956343')
b(290,303,79,70,84,'231224 4f302c 724332 9e6444 f7c784')
b(82,313,100,50,50,'261625 845932 c4965b f4d69a')
for j in range(60):
 th=j*pi/30
 for r in ([18,19,20,21] if j%5==0 else [21]):
    D.point((int(338+r*sin(th)),int(125-r*cos(th))),'#764738')
save('clock',1)
start()
# Study desk and vintage beige CRT, screen opening x 78..123, y 166..200.
for u in [91,205]:b(141,u,248,11,48,dark)
b(143,155,246,48,48,wood);b(130,156,251,45,32,wood)
box(83,241,139,11,'231724');ln(82,242,223,242,'c4855a',2)
b(141,81,246,143,8,wood)
b(390,101,188,80,55,'241825 5d4440 9d836c d6ac7e')
box(108,188,65,48,'2a2030');box(109,187,63,47,'99745d');box(110,188,61,43,'b79776')
box(113,191,55,39,'67504a');box(115,192,51,38,'312738');box(118,195,45,34,'10162a')
ln(164,232,166,232,'a7f084')
b(34,173,200,31,42,'29182a 9a573a f5ae56 fff3ad')
b(61,83,215,21,27,'221932 3f5349 737b51 f4c67b')
for v in [233,235,237]:box(111,v,51,2,'4b3430')
for v in [237,239,241]:
 for u in range(112,163,4):box(u,v,3,2,'d9b798')
save('desk')
start()
# Mahogany bed, cream pillows, dark quilt.
for u in (352,480):
 b(141,u,207,12,91,wood);b(59,u-1,201,14,15,brass)
b(21,357,218,131,79,'211523 513039 7f4650 b86b54 e6b990 ffe2bd')
b(286,393,224,89,45,'39243a 602f45 914043 b96050')
b(141,351,268,143,12,wood);ln(351,268,493,268,'b97952',2)
for i in [352,481]:b(141,i,269,12,30,wood)
# Make the receiving plane distinct from the vertical apron below the guitar.
box(358,221,126,13,'4d2e37')
D.polygon([(364,222),(475,222),(486,246),(356,246)],'#996058')
D.polygon([(364,222),(398,222),(398,244),(356,244)],'#d2987a')
for u in range(397,475,9):
 ln(u,222,u+3,245,'85404c',4)
 ln(u+3,222,u+6,245,'cf8363',1)
ln(356,246,486,246,'e4a578',2)
ln(357,248,486,248,'553241',2)
save('bed',1)
start()
for u,v,r in [(151,339,14),(168,346,-12),(350,343,9),(387,325,-25),(136,355,-3)]:
 e=score(r);a.alpha_composite(e.resize((45,21),0),(u,v))
save('loose')
start()
for u in [3,22,480,511]:
 b(141,u,365,49,80,dark)
 b(208,u,326,49,49,dark)
for u in [35,493]:
 b('Bush',u-25,294,92,81,'090c18 111422 212131 3e3541')
 b(61,u,234,51,97,dark)
save('near')
# Miniature cross-gabled house and porch.
start()
for i in range(18):
 for j in range(4):b(7,142+69*j,94+12*i,69,12,wood)
for j in range(90):
 box(128+j*17//10,131-j,308-2*(j*17//10),2,'52343a' if j%7<2 else '694039')
for sign in [-1,1]:
 for q,c in [(0,'120f1d'),(-9,'1b1622'),(-14,'402734'),(-16,'725042')]:
    ln(281,40+q,113 if sign<0 else 449,139+q,c,6)
for v in [137,241]:
 for u in [161,318]:
    if u>300 and v==241:continue
    b(142,u,v,68,60,wood)
    for j in range(2):
     for k in range(2):box(u+9+j*26,v+6+k*26,23,23,('fcb875' if v==241 else '111628'))
    for off in [-13,68]:b(7,u+off,v,13,60,dark)
b(1,320,235,56,80,wood);b(407,261,70,41,39,wood)
for u in [134,408]:b(141,u,220,12,107,dark)
for u in range(151,321,11):b(141,u,289,5,33,wood)
for u in range(119,421,31):b(172,u,198,37,32,dark)
box(127,289,195,6,'442733');box(127,320,303,11,'251623')
for i in range(3):b(141,308-5*i,320+i*7,76+10*i,9,dark)
save('house',2,.52+.67*cone(248,253,132,92))
start()
for j in range(7):
 for u in [7,55,421,475]:
    b('Bush',u+random.randint(-22,20),j*50+6,125,117,'0b0e1d 101427 191b2c 232335')
for u in range(-20,570,50):b('Bush',u,345+random.randint(-5,25),83,50,dark)
save('trees')
print('Plates written')
