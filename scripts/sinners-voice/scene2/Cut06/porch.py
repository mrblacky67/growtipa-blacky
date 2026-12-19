"""Build the clapboard model, entrance and foreground flats. Same local tile library."""
from palette import *
from PIL import ImageDraw
import random
import cv2
rng=random.Random(815)
def canvas(w=560,h=420):return blank(w,h)
a=canvas()
def painter(p):
 global a,D
 a=p;D=ImageDraw.Draw(p)
painter(a)
def rect(x,y,u,v,c):D.rectangle((x,y,u,v),'#'+c)
def ln(x,y,u,v,c,w=1):D.line((x,y,u,v),'#'+c,w)
def poly(p,c):D.polygon(p,'#'+c)
def ellipse(x,y,w,h,c):D.ellipse((x-w,y-h,x+w,y+h),'#'+c)
def put(n,x,y,w,h,c):pin(a,n,x,y,w,h,c)
def at(x,y,r,s):return np.exp(-((X-x)/r)**2-((Y-y)/s)**2)
def save(name,value,noise=2):
 ar=np.asarray(a).astype('float32')
 ar[:,:,:3]*=value[:,:,None]
 ar[:,:,:3]+=np.random.default_rng(24).normal(0,noise,(*ar.shape[:2],1))
 Image.fromarray(np.uint8(ar.clip(0,255))).save('room/'+name+'.png')
Y,X=np.mgrid[:420,:560]
trim='2a2223 524840 928372 c7bb9b f9efcf';shutter='100f16 201b20 27222a 362e30'
def boards(x0,x1,v,j):
 for h in range(j):
    y=v+h*7
    rect(x0,y,x1,y+6,rng.choice(['887e69','938873','9e927b','968a73','a1967d']))
    ln(x0,y,x1,y,'574b45');ln(x0,y+1,x1,y+1,'b6a888')
    for n in range((x1-x0)//4):
        x=rng.randint(x0,x1-3);r=y+rng.randint(1,6)
        ln(x,r,min(x1,x+rng.randint(1,11)),r,rng.choice(['847665','ad9e83','786e5f']))
    for u in [x0+5,x1-5]:ln(u,y+5,u+1,y+5,'53493f')
def sash(x,y,w,h,closed=True,lit=False):
 rect(x-4,y-3,x+w+4,y+h+3,'4a3930')
 rect(x-2,y-2,x+w+2,y+h+1,'c7b997')
 rect(x+1,y+1,x+w-1,y+h-1,'f5dca2' if lit else '15151a')
 for xx in (x+2,x+w//2):ln(xx,y+1,xx,y+h-1,'8b785c')
 ln(x,y+h//2,x+w,y+h//2,'a49477',2)
 ln(x-5,y+h+3,x+w+5,y+h+3,'dfcea7',2)
 if closed:
    for xi in [x-19,x+w+4]:
        put('Wooden Background',xi,y-3,16,h+5,shutter)
        for v in range(y,y+h,4):ln(xi,v,xi+14,v,'130f14')
def pillar(x,y0,y1):
 rect(x,y0,x+5,y1,'4a3e36')
 rect(x+1,y0,x+3,y1,'cdb998')
 ln(x+4,y0,x+4,y1,'7f6b57')
# Side bay and chimney
for u in [199,201]:
 put('Wooden Background',u,72,20,92,shutter)
rect(195,70,224,76,'403236')
poly([(354,106),(394,49),(424,108)],'261e21')
boards(350,415,108,30)
for y in [114,209]:sash(387,y,18,46,False)
for x in [380,411]:pillar(x,104,315)
poly([(371,109),(395,39),(433,111),(421,111),(395,54),(379,113)],'131015')
ln(375,106,395,48,'78634e',2)
# Peaked roof and cornice
for i in range(19):
 d=3+i*5
 boards(282-d,282+d,52+7*i,1)
for s in [-1,1]:
 ln(282,47,282+s*99,182,'1b161b',11)
 ln(282,49,282+s*96,181,'a79776',3)
 for i in range(14):
    u=282+s*(7*i+3);v=52+i*10
    ln(u,v,u,v+5,'c1ad8c',2)
    ln(u+s*2,v-1,u+s*2,v+5,'3a302b')
sash(270,122,25,48)
for radius,c in [(19,'463b34'),(17,'d1c49f'),(15,'96886b'),(13,'14151b')]:
 ellipse(282,96,radius,radius,c)
ln(270,96,294,96,'897b65',2);ln(282,84,282,108,'897b65',2)
# Porch
boards(160,380,202,18)
poly([(188,179),(381,179),(395,202),(147,202)],'21191a')
for u in range(181,381,10):ln(u,181,u-6,201,'2a2021')
rect(151,201,394,209,'7c674f')
for v,c in [(201,'b6a88d'),(204,'ae9878'),(207,'4a372d')]:ln(153,v,395,v,c)
sash(192,225,31,60)
sash(260,231,36,50,False,True)
# Real GT sprites behind the frosted pane.
put('Bush',260,259,35,20,'392e2c 46312d 91634a d4a764')
put('Potted Daisy' if 'Potted Daisy' in gt._items() else 'Rose',267,239,17,34,'5c3e32 965a37 ce8551 ffe6a0')
ln(278,232,278,280,'9b7a5f',2);ln(260,254,296,254,'9a7852',2)
rect(316,237,357,327,'352b28')
put('Door',318,237,38,90,trim);sash(324,245,25,30,False)
for u in [153,378]:pillar(u,202,328)
rect(140,325,423,338,'392b28')
for j in range(4):
 rect(302-j*3,326+j*6,392+j*4,331+j*6,'322827');ln(302-j*3,326+j*6,392+j*4,326+j*6,'786455',2)
for u in [147,296,384]:
 rect(u,294,u+9,331,'312327');rect(u-1,291,u+10,297,'594132')
for u in range(159,296,11):
 rect(u,299,u+5,325,'271e1f');ln(u+1,298,u+1,325,'664c3b')
for v in [295,321]:
 rect(150,v,302,v+6,'352421');ln(150,v,302,v,'8d745c')
rect(386,295,419,300,'301e1e')
for i in range(7):ellipse(170+i*33,211,3,3,'fffbdc')
base=.13+.47*at(277,119,102,110)+.93*at(241,222,148,71)+.49*at(366,225,53,65)
base[:,382:]*=.59
base[170:205]*=.58
save('manor',base,4)
# Draw curtains in a separate focal plane.
painter(canvas())
for j in (-1,1):
 for i in range(125):
    u=280+(280-i)*j
    c=int(12+4*cos(.18*i)+5*sin(.069*i)+3*sin(i*.42))
    ln(u,0,u+j*64,420,('%02x%02x%02x'%(c+4,c+1,c+7)),4)
save('wings',np.ones_like(X)*.9,1)
# Door is open towards the lens on screen right.
painter(canvas())
poly([(343,73),(455,43),(452,377),(342,339)],'281f20')
poly([(346,74),(451,49),(450,372),(344,337)],'675346')
for j in range(3):
 for k in range(2):
    u=354+j*31;x=u+22
    v=83-j*7 if k==0 else 220;h=186 if not k else 323+j*9
    poly([(u,v),(x,v-5),(x,h+3),(u,h)],'30272a')
    poly([(u+3,v+2),(x-2,v-2),(x-2,h-2),(u+3,h-2)],'59463b')
    ln(u,v-1,x,v-6,'90745a');ln(x,v-6,x,h,'937859',2)
    ln(u,h,x,h+3,'90745a')
ln(345,73,343,336,'bb9d7e',1)
rect(434,193,445,209,'241d21')
ellipse(442,201,6,6,'170f13')
ellipse(441,199,3,2,'63503d')
save('open',.13+.71*at(345,164,71,183),2)
painter(canvas())
rect(0,0,232,420,'241f22');rect(341,0,559,420,'211d21')
rect(0,0,559,71,'251e22')
for v in [68,70,71]:ln(225,v,344,v,'594c41')
rect(227,70,232,340,'423731')
ln(232,71,232,339,'b9ab8a')
ln(226,65,226,339,'140f15',2)
rect(0,326,230,340,'171218')
poly([(232,340),(187,420),(0,420),(0,340)],'151116')
poly([(344,340),(400,420),(560,420),(560,340)],'151116')
save('wall',.41+.33*at(223,160,133,196),1)
painter(canvas())
for j in range(2):
 for u in range(0,560,82):put("Wooden Background",u,312+52*j,82,52,trim)
poly([(162,322),(413,322),(437,332),(154,332)],'825448')
for v in (323,326,330):ln(180,v,431,v,'472731')
rect(0,334,559,340,'534237')
ln(0,334,559,334,'b39b84')
save('threshold',.21+at(280,316,101,24),2)
