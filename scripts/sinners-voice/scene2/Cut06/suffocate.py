"""Miniature attic for The Wall. 560 x 420 cards, painted in native room units.
Run after build_room.py from scene2. All item samples come from the local GT set.
"""
from palette import *
import cv2, random
R=random.Random(317)
rng=np.random.default_rng(995)
P=S/'room'
L=(S/'Study/objects.txt').read_text(encoding='utf-8-sig').splitlines()
W,H=560,420
Y,X=np.mgrid[:H,:W]
def start():
 global a,d
 a=blank(W,H);d=ImageDraw.Draw(a)
def box(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),rgb(c))
def ln(points,c,w=1):d.line(points,rgb(c),width=w,joint='curve')
def shape(points,c):d.polygon(points,rgb(c))
def b(n,x,y,w,h,pal,rot=0):
 q=ramp(cut(L[n] if isinstance(n,int) else n),pal).resize((w,h),0)
 if rot:q=q.rotate(rot,expand=True)
 a.alpha_composite(q,(x,y))
def warp(im,pts):
 w,h=im.size
 M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(pts))
 a.alpha_composite(Image.fromarray(cv2.warpPerspective(np.asarray(im),M,(W,H),flags=0)))
def grain(s):
 return cv2.resize(rng.normal(0,1,(H//s,W//s)).astype('f'),(W,H),interpolation=cv2.INTER_CUBIC)
def save(name,g=1):
 ar=np.asarray(a).astype('f')
 ar[:,:,:3]=np.clip(ar[:,:,:3]*(g if np.isscalar(g) else g[:,:,None])+grain(1)[:,:,None]*1.85,0,255)
 ar[ar[:,:,3]==0]=0
 Image.fromarray(ar.astype('uint8')).save(P/(name+'.png'))
def pool(x,y,w,h):return np.exp(-((X-x)/w)**2-((Y-y)/h)**2)
def cable(x1,y1,x2,y2,sag,w=2,col='100d19'):
 ln([(round(x1+(x2-x1)*t),round(y1+(y2-y1)*t+4*t*(1-t)*sag)) for t in np.linspace(0,1,95)],col,w)
def book(x,y,w,h,tint):
 box(x,y,w,h,'160f18')
 box(x+1,y+1,w-2,h-3,tint)
 box(x+2,y+1,w-4,h-3,'a67e59')
 ln([(x+3,y+2),(x+w-4,y+2)],'d6ad73')
 box(x+1,y+1,3,h-2,tint)
 if h>=7:
  ln([(x+4,y+h-4),(x+w-6,y+h-4)],'845c44')
  box(x+2,y+2,1,h-4,'985836')
 if (x+y)%3==1:
  box(x+w-9,y+h-4,3,6,'712434')
  box(x+w-9,y+h+1,1,2,'9e4935')
def stack(x,y,w,n):
 for i in range(n):
  h=R.randrange(5,11);y-=h
  book(x+R.randrange(-3,4),y,w+R.randrange(-6,4),h,R.choice(['553438','352438','812e30','35423e']))
def crate(x,y,w,h):
 b(7,x,y,w,h,walnut)
 box(x,y,w,4,'281725');box(x,y,w,1,'8e5341')
 for u in (x+3,x+w-7):
  box(u,y,4,h,'241821');box(u+1,y+3,2,2,'b1835a')
 box(x+w//2-6,y+6,12,4,'1c1320')
 ln([(x+w//2-6,y+10),(x+w//2+5,y+10)],'985c47')
walnut='160f19 39202a 5a3430 844837 ae694d'
soot='0c0c17 201623 33232b 513134 724534'
ruby='251320 541823 7d2530 a73b38 d17b4e'
gold='221622 65412e ab6b3c e8ab61'
ivory='47303a 8c614b bd8e63 e5c391'
start()
# Blistered limewash over old damask. Continuous damp marks run down from the rafters.
for y in range(0,286,32):
 for x in range(0,W,32):b(114,x,y,32,32,'4f1e2a 68252d 763034 863635 a64b37')
a0=np.array(a)
blotch=.68*grain(21)+.31*grain(9)+.15*grain(3)+.045*grain(1)
wear=(pool(335,133,115,132)+pool(144,212,34,41)*.67+blotch*.16)
plaster=np.array([155,111,82])[None,None,:]+(blotch*13+grain(1)*3+grain(6)*3)[:,:,None]
a0[:,:,:3]=np.clip(np.where((wear>.44)[:,:,None],plaster,np.where((wear>.406)[:,:,None],plaster*.68,a0[:,:,:3])),0,255)
a0[283:]=0
a=Image.fromarray(a0);d=ImageDraw.Draw(a)
# Long vertical fractures branch at corners of the clock recess.
for pts in [[(385,66),(382,91),(377,98),(379,113),(375,117),(375,133),(370,138),(362,141)],
 [(375,123),(394,116),(400,107),(414,105)],[(413,153),(394,165),(390,173),(384,175),(368,192),(365,212)],
 [(395,165),(402,170),(409,183)],[(253,74),(262,84),(261,96),(270,102),(277,129),(287,135)],
 [(262,95),(242,115),(240,133)],[(297,155),(291,173),(297,178),(294,189),(302,207),(294,227)]]:
 p=[]
 for (x,y),(u,v) in zip(pts,pts[1:]):
  n=max(abs(u-x),abs(v-y))//3+1
  p.extend((round(x+(u-x)*i/n)+R.randint(-1,1),round(y+(v-y)*i/n)) for i in range(n))
 ln([(x+1,y) for x,y in p],'d9a773');ln(p,'523034')
for x,y in [(376,114),(389,169),(296,180),(271,104)]:
 shape([(x-1,y-2),(x+3,y+2),(x-2,y+5)],'553333')
# Wainscot, socket and mouldings
for x in range(0,W,35):
 b(143,x,223,36,54,walnut)
for y,h,c in [(219,7,'281921'),(220,2,'ab6545'),(224,2,'513032'),(270,12,'291b25'),(271,2,'805340')]:box(0,y,W,h,c)
# Splayed side walls and low pitched roof.
for row in range(3):
 im=blank(122,104)
 for j in range(2):pin(im,L[208],60*j,0,62,104,'160f19 2d1923 58302f 8f5540 b58a52')
 y=8+row*121;v=74+row*69
 warp(im,[(0,y),(119,v),(119,v+70),(0,y+122)])
b(141,106,65,14,225,walnut)
ln([(117,71),(117,285)],'bd7251',2)
shape([(405,57),(560,0),(560,357),(405,279)],'241923')
for x in range(405,560,18):
 b(141,x,52-(x-405)//2,19,230+(x-405),soot)
ln([(405,63),(405,281)],'301925',7)
ln([(406,72),(406,275)],'915438',2)
# Window. Heavy theatre velvet over leaded panes, amber silk piping on the folds.
box(115,81,99,141,'20131d')
box(123,89,80,124,'714137')
a.paste((0,0,0,0),(146,96,180,213))
for x in (145,178):
 box(x,92,3,122,'412126');box(x+1,97,1,116,'f6ba79')
for y in (118,165,199):
 box(143,y,41,4,'361d24');box(144,y,40,1,'d49354')
box(111,213,106,8,'281621');box(110,213,107,2,'c28653')
for side in (-1,1):
 def curtain(q):return [(163+side*x,y) for x,y in q]
 shape(curtain([(8,88),(47,88),(56,229),(29,224),(16,202),(21,168),(17,129)]),'331423')
 for idx,col in enumerate(['77212d','511728','8d2930','581c2a']):
  x=9+idx*8
  shape(curtain([(x,88),(x+8,88),(x+16,164),(x+11,210+idx*5),(x+7,207+idx*5),(x+12,165)]),col)
 ln(curtain([(8,88),(15,126),(21,165),(17,202),(29,223)]),'d68a58',2)
 ln(curtain([(20,170),(39,174),(50,172)]),'b77d46',3)
b(84,107,75,113,34,ruby)
# Pinboard, curling pages, fading concert card. Keep the face's silhouette quiet below.
b(129,218,104,73,82,walnut)
box(222,109,65,72,'49272a')
def score(x,y,w,th):
 im=Image.new('RGBA',(29,39),'#c9a576');dr=ImageDraw.Draw(im)
 dr.rectangle((9,3,19,4),'#6c3934')
 for j in [9,18,27]:
  for s in range(4):dr.line((2,j+s*2,26,j+s*2),'#a17d5d')
  for s in range(4):pin(im,L[R.choice([29,30,31])],2+s*6,j+R.randint(-2,1),5,7,'37222a 57322e 9b7254 c9a576')
 im=im.resize((w,round(w*1.37)),0).rotate(th,expand=True)
 a.alpha_composite(im,(x,y))
 box(x+im.width//2,y+3,3,3,'65232a')
score(223,114,30,8);score(252,107,32,-6);score(235,130,32,-10)
# Rafters converge on the back wall. Iron cleats, end grain and worn edges.
box(0,0,W,66,'1c131e')
for y in [0,19,35,49]:
 for x in range(0,W,101):b(7,x,y,102,19,soot)
for x in [25,110,192,292,376,461,536]:
 u=262+int((x-262)*.63)
 shape([(x-17,0),(x+16,0),(u+10,69),(u-11,69)],'110f18')
 ln([(x,0),(u,69)],'43212a',10)
 ln([(x+7,0),(u+5,69)],'74402f',2)
for x in range(0,W,97):b(7,x,56,98,20,walnut)
box(0,74,W,7,'180f1b');box(0,72,W,2,'985740')
for x in [111,208,306,402]:
 box(x,54,10,27,'241823')
 for y in [58,69]:box(x+4,y,2,2,'976340')
for x,y,u,v,sag in [(6,40,115,73,34),(2,53,113,74,44),(113,74,302,68,26),(113,74,214,74,18),(214,74,304,68,30),(300,63,534,22,42),(301,63,530,25,49),(403,68,535,122,33)]:
 cable(x,y,u,v,sag,2);cable(x,y-2,u,v-2,sag,1,'7e4532')
# Distinct adjacent wall shadow around the pendulum case.
shadow=Image.open(P/'clock.png').getchannel('A')
for dx,dy,blur,opacity in [(16,12,4,.30),(8,9,2,.31),(3,4,1,.47)]:
 q=Image.new('RGBA',a.size,'#26101d')
 q.putalpha(shadow.filter(ImageFilter.GaussianBlur(blur)).point(lambda f:int(f*opacity)))
 a.alpha_composite(q,(dx,dy))
save('attic',(.44+.73*pool(176,138,112,121)+.57*pool(349,137,94,112)+.16*pool(270,203,127,86))*(.72+.28*np.clip((Y-77)/33,0,1)))
start()
# Tangled mains cables, a cloth-covered battery amp and unsorted stacks under the desk.
for dx in [0,4,6]:
 cable(118+dx,234,154+dx,264,32+dx//2,2)
cable(189,232,226,257,19)
box(220,249,12,13,'915f45');box(222,251,9,9,'362027')
box(223,253,6,5,'190f1b')
box(108,270,43,23,'281d27');box(110,272,39,19,'82533a')
box(111,273,37,17,'201621')
for x in range(114,146,3):ln([(x,280),(x,287)],'543432')
for x in [115,120,126]:box(x,275,2,2,'be8854')
stack(111,270,37,2)
# Under-bed trunks maintain a dark shadow against the rug.
for x in [357,405,451]:crate(x,258,43,36)
box(349,289,144,8,'140e18')
# Narrow stair over bed. Each tread has a dark stringer, red runner and frayed gold nosing.
shape([(366,201),(560,52),(560,109),(417,226),(366,241)],'170f1a')
ln([(388,219),(560,80)],'704532',5)
ln([(393,213),(560,79)],'3e2229',7)
for i in range(-1,9):
 x=379+i*22;y=191-17*i
 if i%2==0:
  b(60,x+7,y-52,7,54,walnut)
  box(x+6,y-10,9,3,'301821')
  box(x+7,y-11,7,1,'c27b47')
 shape([(x,y),(x+24,y),(x+24,y+15),(x+14,y+20),(x,y+19)],'321a24')
 shape([(x,y),(x+12,y-7),(x+34,y-7),(x+23,y)],'af724c')
 shape([(x+4,y),(x+16,y-7),(x+31,y-7),(x+20,y)],'853032')
 box(x+3,y,18,13,'581f2a');box(x+4,y+2,2,11,'995039')
 box(x-1,y,26,4,'331923');box(x-2,y-1,26,2,'d19660')
 box(x+3,y-1,18,2,'a24433')
 box(x+3,y+1,18,1,'682130')
 box(x+4,y-1,1,2,'d29b54');box(x+18,y-1,1,2,'e8ac5e')
ln([(390,141),(560,10)],'180e1a',8)
ln([(390,139),(560,8)],'75402d',4)
ln([(390,137),(560,6)],'ac7147',1)
b(141,380,133,14,102,walnut)
b(59,379,124,16,17,gold)
box(378,145,18,4,'321828');box(379,145,17,1,'c48755')
# Piled scores under the stairs. A narrow shelf above them catches the window light.
b(208,465,158,81,116,soot)
for y in [157,209,265]:
 box(462,y,88,6,'2e1924');box(463,y,88,1,'a96843')
stack(431,221,37,5)
crate(473,255,79,43);crate(464,224,64,31);stack(473,224,42,4)
# Left side. Books spill forward over loose bundles and a forgotten telephone.
crate(17,257,67,57);crate(30,228,51,30);stack(37,228,44,5)
b(131,43,165,33,22,'100f1a 2c1f2a 593933 976348')
cable(60,178,35,191,20,2)
for x in range(0,28,6):
 cable(61+x,266,85+x,305,17,2)
# Intimate detail beside the empty seat. Amp lead runs back off the carpet.
cable(124,289,79,299,22,2)
cable(79,299,170,316,13,2)
ln([(170,316),(176,313)],'18121e',4)
ln([(176,313),(181,311)],'b8864f',2)
# Small touches of occlusion seat the books on the floor.
for (x,y,w) in [(225,294,40),(335,298,43)]:
 d.ellipse((x-w//2,y-4,x+w//2,y+1),'#24131b')
stack(218,293,21,2)
stack(322,297,28,4)
# A loose stave marker wedged into a book.
ln([(347,281),(354,284),(344,286)],'ae824f')
ln([(347,283),(351,284)],'dab576')
save('storage',.43+.53*pool(362,175,111,108)+.45*pool(147,244,129,131))
start()
# Looking in from the landing through dark doorposts. Shapes recede in overlapping planes.
shape([(0,0),(64,0),(83,355),(0,397)],'0f0c18')
shape([(0,0),(561,0),(561,33),(0,56)],'15101a')
ln([(0,58),(560,34)],'3c2025',7)
ln([(0,62),(560,38)],'6c3831',2)
for u in [0,37,484,521]:b(141,u,0,43,420,soot)
for x,side in [(77,1),(488,-1)]:
 box(x-6,0,15,420,'15101b')
 ln([(x+6*side,0),(x+6*side,420)],'63342f',3)
 ln([(x+4*side,0),(x+4*side,420)],'341d28',4)
 for y in [34,301]:
  box(x-12,y,26,19,'2d1923')
  box(x-12,y,26,3,'6d352a')
  box(x-13,y+14,28,2,'100c17')
# Cloth in the foreground catches a little warmth along its inside edge.
shape([(453,0),(560,0),(560,392),(460,363),(467,250),(479,176),(461,116)],'130f1c')
for i,c in enumerate(['421624','311221','251120','1d1020']):
 x=445+13*i
 shape([(x,0),(x+13,0),(x+30,126),(x+38,180),(x+20,308),(x+26,370),(x+9,364),(x+18,229),(x+28,181),(x+15,108)],c)
ln([(445,0),(458,100),(473,181),(463,232),(455,324)],'842d2e',3)
ln([(470,182),(501,195),(561,192)],'a06033',5)
ln([(470,186),(507,199),(560,197)],'402028',5)
for i in range(2):
 cable(67,0,217,0,67+i*8,3)
 cable(202,0,389,0,50+i*5,2)
# A near upholstered chair back, side table and old records frame the bottom edge.
b(205,-30,265,167,174,'090b17 181020 341a29 5c252e 903c34')
crate(423,340,134,89);stack(448,340,85,7)
b(61,494,193,56,95,soot)
shape([(14,381),(170,349),(249,372),(244,421),(0,421)],'110d19')
ln([(17,380),(170,349),(247,372)],'623231',5)
stack(118,357,69,4)
shape([(364,384),(470,379),(561,376),(561,420),(354,420)],'120e18')
ln([(365,384),(469,380)],'603029',3)
stack(385,385,65,5)
save('jamb')
