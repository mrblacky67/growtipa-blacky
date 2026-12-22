from items import *
from PIL import ImageColor
from math import *
def rgb(s):return ImageColor.getrgb('#'+s) if type(s)==str else s
def col(c,k):return tuple(min(255,max(0,round(x*k))) for x in rgb(c))
def fill(w,h=None,c=None):return Image.new('RGBA',(w,h or w),c)
def mix(a,b,k):return tuple(int(x*(1-k)+y*k) for x,y in zip(rgb(a),rgb(b)))
def shade(im,lo,mid,hi):
 a=np.array(im)
 l=a[:,:,:3].astype(float).mean(-1);x=l[a[:,:,3]>100]
 v=np.clip((l-x.min())/(x.max()-x.min()+.001),0,1)[:,:,None]
 if x.max()-x.min()<10:v=.56*np.ones_like(v)
 p,q,f=map(lambda z:np.float32(rgb(z)),[lo,mid,hi])
 a[:,:,:3]=np.uint8(np.where(v>.53,q+(f-q)*(v-.53)/.47,p+(q-p)*v/.53))
 return Image.fromarray(a)
def wear(i):return gt.wcell(*gt.wear('hair',opts[i]))
# Hair, hat, face, top, hair colour, textile, pin, skin
people=[
 (13,0,41,30,'e6d6c9','3a263e','f53367','efbc98'),
 (24,4,None,39,'a73746','7a1c39','ffce80','edb492'),
 (20,None,None,36,'bf8fe3','572a6d','e295ff','e8b699'),
 (10,7,40,31,'332845','242437','9586e3','b97455'),
 (15,9,42,38,'d49b5c','9f8060','60c6c8','e1a57a'),
 (26,2,None,35,'44446c','253346','fab45b','ad6c50'),
 (21,None,None,33,'b4d1d7','265467','4ddadf','e6b493'),
 (27,None,43,30,'543650','35273a','edc95b','d38a67'),
 (11,1,None,37,'9b4044','ab5470','ee9395','efc8ab'),
 (17,None,40,31,'a6c572','3f544d','c0ef74','c68755')]
uncovered={}
@functools.lru_cache(None)
def avatar(i,m=0):
 h,hat,g,shirt,hc,coat,gem,skin=people[i]
 coat,gem,skin,hc=map(rgb,(coat,gem,skin,hc))
 look=gt.Look(skin,hair=opts[h],pants='Black Pants',shirt=opts[shirt],feet='Brown Shoes')
 body,arm,*_=gt._body_parts(look)
 # Local origin (16, 16). Each part pivots independently in motion.
 head=fill(64);bodytex=fill(64);tail=fill(64)
 def put(layer,a,x=0,y=0):layer.alpha_composite(a,(x+16,y+16))
 def polygon(dst,points,color): ImageDraw.Draw(dst).polygon([(x+16,y+16) for x,y in points],rgb(color))
 def box(dst,x,y,u,v,c):ImageDraw.Draw(dst).rectangle((16+x,16+y,16+u,16+v),rgb(c))
 # shadow under collar, lapels, shoes under hem
 for j in range(2):
    s=look.feet
    put(bodytex,shade(gt.wcell(s[0],s[1],s[2]+j),'110d1a','443346','b38b73'),(-2 if j==0 else 2),0)
 put(bodytex,body.crop((0,16,32,29)),0,16)
 put(bodytex,shade(wear(54),'19121d','282337','584862'))
 put(bodytex,shade(wear(shirt),col(coat,.47),coat,mix(coat,'fff5da',.68)))
 if i in (2,6,8):
    # Shorten the train and preserve the two shoes beneath the hem.
    bodytex.paste((0,0,0,0),(16,41,48,49))
    for j in range(2):
        ss=look.feet
        put(bodytex,shade(gt.wcell(ss[0],ss[1],ss[2]+j),'170e1c','473546','c2966f'),(-2 if j==0 else 2),0)
    for k in (7,19):
        box(bodytex,k,27,k+5,29,'49394b')
        box(bodytex,k,29,k+5,29,'93715a')
    polygon(bodytex,[(8,22),(23,22),(26,26),(28,27),(27,28),(4,28),(4,27)],col(coat,.86))
    for k in range(6,27,4):polygon(bodytex,[(k,27),(k+1,27),(int(k*.56+7),23)],col(coat,1.46))
    box(bodytex,4,27,27,27,mix(gem,'211f2d',.25))
 polygon(bodytex,[(10,16),(23,16),(17,24)],'f2ddbf')
 polygon(bodytex,[(9,15),(15,17),(17,25),(8,19)],col(coat,1.43))
 polygon(bodytex,[(23,15),(19,17),(17,25),(25,18)],col(coat,1.68))
 for dx in [-1,1]:polygon(bodytex,[(17,18),(17+5*dx,16),(17+5*dx,20)],col(gem,.71))
 box(bodytex,16,17,18,19,gem);box(bodytex,17,17,18,17,'ffebb6')
 for y in (21,23,25):box(bodytex,17,y,17,y,'ecc380')
 # cape from real GT cape with extended coattails
 put(tail,shade(wear(51),col(coat,.4),col(coat,.81),gem),-3,0)
 polygon(tail,[(10,16),(5,16),(-3,25),(-9,28),(-6,29),(6,31),(13,26)],col(coat,.69))
 polygon(tail,[(5,17),(-5,28),(-8,28),(0,29)],col(gem,.71))
 polygon(tail,[(7,17),(0,29),(6,27)],col(coat,1.29))
 # textured face, hair and rim
 face=np.asarray(body.crop((0,0,32,16))).copy()
 y,x=np.indices((16,32))
 face[:,:,:3]=np.clip(face[:,:,:3]*(.76+.24*x[:,:,None]/22+.06*y[:,:,None]/15-.23*(y[:,:,None]<5)-.089*(x[:,:,None]<9)),0,255)
 put(head,Image.fromarray(face))
 uncovered[i,m]=np.array(head)
 hair=shade(wear(h),mix('100e20',hc,.2),hc,mix(hc,'fff1c5',.70))
 if h in (10,11,13,20):
    polygon(head,[(7,0),(12,5),(9,18),(1,20),(3,17),(-1,18),(2,6)],col(hc,.61))
    polygon(head,[(5,4),(5,16),(1,18)],col(hc,.98))
 for x in (10,20):
    if m==1:
        box(head,x,6,x+5,7,'2a1720');box(head,x+1,7,x+4,8,col(skin,.63))
    else:
        high=5 if i in (0,3,5,7,9) and m!=3 else 4
        box(head,x,high,x+5,8,'ffebcf')
        dx=0 if m==4 else 2 if m in (5,6) else 3
        box(head,x+dx,high,x+dx+2,8,'261c28')
        box(head,x+dx,7,x+dx+1,8,col(gem,.79))
        box(head,x+dx+1,high,x+dx+2,6,'160f20')
        box(head,x+dx,high+1,x+dx,high+1,'fff9e8')
        box(head,x-1,high-1,x+5,high-1,'391f29')
        box(head,x,high-2,x+3,high-2,col(hc,.42))
    if i in (1,2,6,8):box(head,x,9,x+2,9,mix(skin,'a84251',.51))
 box(head,18,10,19,10,col(skin,.72))
 if m==5:
    box(head,17,11,20,14,'3d1827')
    box(head,18,14,19,14,'c46e68')
 elif m==6:
    box(head,15,12,21,13,'471d29')
    box(head,16,12,20,12,'fff6d5')
    box(head,16,14,20,14,'7e3538')
 elif m in (2,3):
    box(head,16,12,20,13+int(m==3),'4c232b')
    box(head,17,13+int(m==3),19,13+int(m==3),'de756a')
 elif i in (0,1,4,7,9):
    box(head,16,13,20,13,'42222b');box(head,21,12,21,12,'42222b')
 else:box(head,16,13,20,13,'43212c')
 if g!=None:put(head,wear(g),0,1)
 if h==21:
    # Complete the open back of the bun sprite and bridge the temple to the cheek.
    polygon(head,[(3,-10),(26,-10),(28,0),(27,12),(25,12),(25,1),(8,2),(8,16),(2,18),(4,12)],col(hc,.63))
    polygon(head,[(6,-10),(26,-9),(26,1),(20,1),(17,3),(14,1),(9,1),(9,9),(6,13)],hc)
    polygon(head,[(1,-6),(6,-8),(7,11),(4,15),(0,15),(2,12)],col(hc,.78))
 put(head,hair,0,-16)
 if h==21:
    polygon(head,[(6,-10),(23,-10),(25,-5),(25,-1),(23,-2),(23,1),(20,-1),(17,2),(16,-1),(13,1),(12,-2),(9,2)],col(hc,1.035))
    polygon(head,[(9,-10),(14,-10),(11,-6),(10,-2)],col(hc,1.17))
    polygon(head,[(18,-10),(21,-10),(20,-6),(17,-3)],col(hc,1.16))
    polygon(head,[(23,-9),(26,-5),(25,1),(24,-3)],col(hc,.83))
    polygon(head,[(7,-7),(10,-3),(9,8),(8,12),(6,14),(7,8)],col(hc,.91))
    box(head,7,10,8,11,'dfba66')
    polygon(head,[(26,2),(28,2),(28,10),(26,12)],col(hc,.76))
    box(head,27,4,27,9,col(hc,.88))
 if hat!=None:
    hhat=shade(wear(hat),col(coat,.38),col(coat,.95),mix(coat,'bca5a0',.46))
    put(head,hhat,0,-20 if hat!=0 else -20)
    if hat==0:
        box(head,6,-16,25,-16,'ad8669');box(head,8,-15,9,-9,'553e51')
    if hat in (0,7,2):
        box(head,5,-7,26,-6,col(gem,.86));box(head,6,-7,14,-7,mix(gem,'ffeecf',.36))
 if i in (0,2,3,5,6,8):
    x,y=6,(-6 if hat!=None else 0)
    polygon(head,[(x,y),(x-5,y-5),(x-5,y-1),(x-4,y+1),(x-6,y+3),(x,y+2),(x+4,y+3),(x+3,y)],col(gem,.66))
    box(head,x-2,y-1,x+1,y+1,gem);box(head,x-1,y-1,x,y,'fff4d6')
    if i in (0,3,5):
       polygon(head,[(x,y-1),(-2,-10),(0,-13),(4,-10),(6,-6)],'f5ddb2')
       polygon(head,[(x,y-1),(2,-10),(5,-7)],'bf7b55')
 if i==6:
    # Keep brows, temples and face registered. Lower the crown and both buns 8 native pixels.
    crown=head.crop((16,0,48,19)).resize((32,11),Image.Resampling.NEAREST)
    head.paste((0,0,0,0),(16,0,48,19))
    head.alpha_composite(crown,(16,8))
    box(head,5,-4,7,-3,'b4d1d7')
    box(head,13,-4,16,-4,'d5ecee')
    box(head,4,1,5,2,'ffdfa5')
 if i in (0,3,4,5,8):
    box(head,6,11,7,14,'f2b955');box(head,6,14,7,15,gem)
 # sleeve and cuff at native scale
 a=np.array(arm)
 for y in range(7):a[y,:,:3]=col(coat,[.68,.94,1.28,1.09,.86,.78,.55][y]) if y!=6 else mix(gem,'ffebca',.6)
 arm2=Image.fromarray(a)
 uncovered[i,m]=np.uint8(np.all(np.array(head)==uncovered[i,m],axis=2)&(np.array(head)[:,:,3]>180))*255
 return tail,bodytex,head,arm2
def flat(i,m=0):
 t,b,h,a=avatar(i,m)
 c=fill(64);c.alpha_composite(t)
 c.alpha_composite(a,(37,32))  # right-facing, far arm
 c.alpha_composite(b);c.alpha_composite(h)
 c.alpha_composite(a,(21,32))
 return c.crop((2,0,62,50))
if __name__=='__main__':
 out=Image.new('RGB',(1400,500),'#29232b')
 for i in range(10):
    a=flat(i).resize((300,250),0);out.paste(a,(i%5*280-10,i//5*250),a)
 out.save('Cast.png')
