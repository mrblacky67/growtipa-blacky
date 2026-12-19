"""Texture cards and tiling materials for the tent stage. Render under scene light.
Pillow + NumPy; run here with the Growtopia asset collection configured in build_bg.py.
"""
from build_bg import gt,rgbmap,rgb,DEST,N
from PIL import Image,ImageDraw,ImageOps
import json,math
import numpy as np
import random
rng=random.Random(301934)
rand,choice=rng.randint,rng.choice
K=DEST/'kit'
K.mkdir(exist_ok=True)
cards={}
def canvas(w=64,h=64,c=None):
    global a,d
    a=Image.new('RGBA',(w,h),(0,0,0,0) if c is None else rgb(c))
    d=ImageDraw.Draw(a)
def rect(x,y,u,v,c):d.rectangle((x,y,u,v),rgb(c))
def oval(x,y,u,v,c):d.ellipse((x,y,u,v),rgb(c))
def line(points,c,w=1):d.line(points,rgb(c),w)
def poly(points,c):d.polygon(points,rgb(c))
def tex(name,f=2):
    img=a.resize((a.width*f,a.height*f),N)
    img.save(K/(name+'.png'))
    cards[name]=img
def overlay(img,x,y,w,h):a.alpha_composite(img.resize((w,h),N),(x,y))
def hardware():
    for isamp in (False,True):
        canvas()
        rect(1,1,62,62,'0e0d15')
        rect(2,1,61,2,'585362')
        rect(1,3,3,59,'363339')
        rect(60,3,61,59,'23202b')
        cols=[(0,'0c0c14'),(14,'1a1822'),(23,'272532'),(28,'33303b'),(41,'433c43')]
        overlay(rgbmap(gt(1730 if isamp else 1596),cols),3,11 if isamp else 2,58,49 if isamp else 58)
        if isamp:
            rect(5,4,58,10,'49332c')
            rect(7,5,55,6,'90634c')
            for x in range(14,54,6):
                oval(x-1,5,x+2,8,'13131c')
                rect(x,5,x+1,5,'b39569')
            rect(7,6,9,8,'bd3923')
            rect(8,6,8,7,'e7943e')
            rect(25,54,37,57,'433f47')
            rect(27,54,33,55,'867461')
        for x in [0,58]:
            for y in [0,59]:
                rect(x,y,x+5,y+4,'181620')
                rect(x+1,y+1,x+4,y+3,'443c44')
                rect(x+2,y+1,x+3,y+1,'736775')
        tex('amp' if isamp else 'speaker')
    canvas(48,96)
    for y in [0,48]:
        overlay(rgbmap(gt(1728),[(70,'151320'),(120,'302a34'),(185,'5f555d'),(220,'a18474')]),4,y,40,48)
    for x in [1,40]:
        rect(x,0,x+6,95,'100e16')
        rect(x+1,0,x+4,95,'4c4750')
        rect(x+1,0,x+1,95,'908176')
        rect(x+2,0,x+2,95,'675960')
    for y in [0,45,91]:
        rect(0,y,47,y+4,'1c1a21')
        rect(1,y,46,y+1,'716267')
        for x in [3,43]:
            rect(x,y+1,x+1,y+2,'be9f87')
    tex('truss')
    canvas()
    overlay(rgbmap(gt(2646),[(0,'161221'),(41,'24202c'),(57,'342e3a'),(86,'5a5057'),(126,'a44e2b'),(160,'d98830'),(176,'efb959'),(210,'ffdda0'),(255,'fffada')]),0,0,64,64)
    tex('spotlight')
    canvas()
    rect(24,1,38,10,'181620')
    rect(8,5,55,11,'36313c')
    rect(11,7,53,7,'69585a')
    for x in [6,51]:
        rect(x,7,x+5,36,'292330')
        rect(x+1,7,x+1,36,'6b5758')
    for r,c in [(25,'0d0d14'),(23,'37313b'),(21,'211b23'),(18,'50322f'),(16,'9a512b'),(14,'dd8a39'),(12,'f9bb65'),(9,'fedc96'),(6,'ffe8b1')]:
        oval(31-r,35-r,31+r,35+r,c)
    for x in [4,56]:
        oval(x-2,31,x+3,38,'5f5051')
        rect(x-1,33,x+1,35,'2d242a')
    tex('spotlight_front')
    canvas(32,32)
    rect(14,0,17,4,'17131d')
    rect(10,3,21,9,'211d21')
    rect(11,4,18,5,'5f4c40')
    for r,c in [(11,'613529'),(10,'c66d2e'),(8,'eea546'),(6,'ffd680'),(4,'ffedb3')]:
        oval(15-r,19-r,15+r,19+r,c)
    tex('bulb')
    canvas()
    t=np.asarray(gt(1920),dtype='int16')
    m=Image.fromarray(np.where(t[:,:,1]>t[:,:,0]+40,255,0).astype('uint8'))
    m=m.crop(m.getbbox()).resize((54,54),N)
    for r,c,v in [(4,'311c22',1),(3,'885026',1),(2,'df942e',0),(1,'f4b63e',0),(0,'fdd46c',0)]:
        fill=Image.new('RGBA',m.size,rgb(c))
        for i in range(-r,r+1):
            for j in range(-r,r+1):
                if i*i+j*j<=r*r:a.paste(fill,(5+i,5+j+v),m)
    for i in range(5):
        angle=math.pi*(i*.4-.5)
        cx,cy=math.cos(angle),math.sin(angle)
        line([(32,32),(32+cx*20,32+cy*20)],'e5a036',2)
        for r in [15,22]:
            x,y=round(32+r*cx),round(32+r*cy)
            oval(x-1,y-1,x+1,y+1,'fff3aa')
    oval(25,25,39,39,'f3ac35')
    oval(27,27,37,37,'fff1a6')
    tex('star')
def mod(col,s):
    return tuple(max(0,min(255,round(c*s))) for c in rgb(col))
def fringe():
    canvas(512,128)
    cols=['c58339','be4f26','994029','e5b770','b98135','cda06a','b86a2b','b54a44','d49734','c78f4e','a84632','e2bd87','d78242','d6a45a']
    for row in range(2):
        for x in range(-6,514,6 if row==0 else 5):
            h=rand(66,124) if row==0 else rand(29,111)
            w=rand(2,6)
            color=choice(cols)
            mult=rng.uniform(.34,.63) if row==0 else rng.uniform(.71,.99)
            drift=rand(-5,5)
            xx=x
            y=rand(-10,0)
            while y<h:
                length=min(rand(5,23),h-y)
                xx2=x+round(drift*(y+length)/h)+rand(-1,1)
                f=rng.uniform(.67,1.14)*mult
                poly([(xx,y),(xx+w,y),(xx2+w,y+length),(xx2,y+length)],mod(color,f))
                line([(xx,y),(xx2,y+length)],mod(color,f*1.26))
                if w>3:line([(xx+w,y),(xx2+w,y+length)],mod(color,f*.54))
                if rand(0,5)==0:line([(xx,y),(xx+w-1,y+1)],mod(color,f*1.58))
                y+=length
                xx=xx2
    rect(0,0,511,4,'201723')
    rect(0,0,511,0,'866153')
    tex('fringe')
    canvas(512,128)
    def sag(x):return 3+49*4*(x/512)*(1-x/512)
    line([(x,sag(x)) for x in range(513)],'21151c',3)
    for i,x in enumerate(range(21,510,36)):
        k=rand(38,69)
        p=x+rand(-8,8)
        y=sag(x)
        c=['ae342b','bd7735','3f5a68','d9ac65','a7453b','814058','be8735'][i%7]
        poly([(x-15,sag(x-15)+1),(x+14,sag(x+14)+1),(p,y+k)],c)
        poly([(x+14,sag(x+14)+1),(p,y+k),(x+4,y+1)],mod(c,.65))
        line([(x-13,sag(x-13)+3),(p-1,y+k-5)],mod(c,1.3))
        line([(x-14,sag(x-14)),(x+14,sag(x+14))],'775340',3)
    tex('pennants')
def barrier():
    canvas(192,96)
    for k in range(4):
        overlay(rgbmap(gt(4492),[(0,'15121d'),(128,'423a45'),(255,'85746b')]),48*k,11,48,74)
    for x in [3,93,183]:
        rect(x,6,x+5,91,'17141f')
        rect(x+1,6,x+3,88,'5e5357')
        rect(x+1,6,x+1,86,'938679')
        rect(x-3,89,x+8,95,'28232b')
        rect(x-3,89,x+8,90,'4d4549')
    for y in [2,80]:
        rect(0,y,191,y+9,'120f18')
        rect(0,y+1,191,y+6,'45414a')
        rect(0,y+1,191,y+2,'9e8f88')
        for x in [3,93,183]:
            rect(x,y-1,x+5,y+9,'282329')
            rect(x+1,y,x+3,y+1,'78706d')
    tex('barrier')
def wood():
    canvas(256,256,'633626')
    for i in range(8):
        y=i*32
        c=choice(['8d5335','9f6241','8c4f32','8c5235','9e6140','8c563c'])
        rect(0,y,255,y+31,c)
        for j in range(69):
            xx=rand(0,255)
            yy=rand(3,29)
            span=rand(6,131)
            hue=mod(c,rng.uniform(.8,1.17))
            phase=rng.uniform(0,6.28)
            for u in range(span):
                zz=yy+round(math.sin(u/15+phase)*rng.uniform(.7,1.4))
                q=(xx+u)%256
                rect(q,y+zz,q,y+zz,hue)
        for j in range(rand(1,3)):
            x=rand(16,232)
            v=y+rand(9,23)
            for r,f in [(12,.85),(10,1.1),(8,.93),(5,.7),(3,.52)]:
                oval(x-r,v-r//3,x+r,v+r//3,mod(c,f))
        rect(0,y+30,255,y+31,'321e1b')
        rect(0,y,255,y,'553025')
        rect(0,y+1,255,y+1,mod(c,1.22))
        x=rand(12,239)
        rect(x,y+1,x+1,y+29,'45261e')
        rect(x+2,y+1,x+2,y+29,mod(c,1.21))
        for dx in [-6,6]:
            for v in [6,24]:
                rect(x+dx,y+v,x+dx+1,y+v+1,'391e1b')
                rect(x+dx,y+v,x+dx,y+v,'7e594a')
    tex('boards')
def city():
    canvas(1024,256)
    for x,y,w,h in [(-98,1,537,254),(278,60,495,197),(625,-4,540,260)]:
        overlay(rgbmap(gt('su_skyline1'),[(0,'221c38'),(59,'3b2d4f'),(108,'523956'),(146,'775366')]),x,y,w,h)
    for x,y,w,h in [(-103,53,354,208),(200,90,319,182),(449,77,389,199),(807,47,343,221)]:
        overlay(rgbmap(gt('city_skyline'),[(0,'16162a'),(28,'27233c'),(170,'82515a')]),x,y,w,h)
    for x in range(-32,1048,32):
        y=rand(131,222)
        w=rand(27,52)
        c=choice(['13111e','10111f','191626','221928'])
        rect(x,y,x+w,255,c)
        rect(x+5,y-rand(4,15),x+21,y,c)
        if rand(0,1):
            top=y-rand(12,43)
            rect(x+10,top,x+10,y,c)
            rect(x+10,top,x+10,top,'b8504a')
        for i in range(x+3,x+w-3,7):
            for j in range(y+4,251,9):
                if rand(1,9)<3:rect(i,j,i+2,j+4,choice(['71434f','383250','4f394f','ab6642']))
    tex('city')
def main():
    hardware()
    fringe()
    barrier()
    wood()
    city()
    canopy()
    tarmac()
    twilight()
    festoon()
    (K/'geometry.json').write_text(json.dumps({name:img.size for name,img in cards.items()},indent=2))
    board=Image.new('RGB',(1050,955),'#312f42')
    d=ImageDraw.Draw(board)
    for j,(name,img) in enumerate(cards.items()):
        x=10+(j%4)*260
        y=10+(j//4)*187
        pic=img.copy()
        pic.thumbnail((244,152),N)
        board.paste(pic,(x,y),pic)
        d.text((x,y+154),name+' '+str(img.size),'white')
    board.save(DEST/'kit_preview.png')


def noise_field(width,height,fx,fy,seed):
    # Smooth periodic random field with a wrapped outer cell.
    val=np.random.default_rng(seed).uniform(-1,1,(fy,fx)).astype('float32')
    yy,xx=np.indices((height,width),dtype='float32')
    xx*=fx/width
    yy*=fy/height
    x=xx.astype(int);y=yy.astype(int)
    dx=xx-x;dy=yy-y
    dx=dx*dx*(3-2*dx);dy=dy*dy*(3-2*dy)
    return ((val[y,x]*(1-dx)+val[y,(x+1)%fx]*dx)*(1-dy)+
            (val[(y+1)%fy,x]*(1-dx)+val[(y+1)%fy,(x+1)%fx]*dx)*dy)
def canopy():
    # One full fabric run per UV span, warped along its tension creases. Vertical seams wrap at U=0.
    canvas(256,256)
    yy,xx=np.indices((256,256),dtype='float32')
    u,v=xx/256,yy/256
    distance=np.minimum(u,1-u)
    end=np.minimum(v,1-v)
    theta=2*np.pi*u
    val=.9+.14*np.sin(theta+.3)-.08*np.cos(theta*2-1)
    # Tension along the selvedge and cross creases under the steel rib clamps.
    val+=.065*noise_field(256,256,15,3,161)+.054*noise_field(256,256,7,3,311)
    val+=.035*noise_field(256,256,33,9,571)
    val+=.025*noise_field(256,256,11,17,21)
    for k in [1,2,3]:
        shift=.18*np.sin(v*2*np.pi+k*.6)+.3*np.cos(v*2*np.pi*2+k)
        val+=.086*np.sin(theta*(k*4)+shift)*np.exp(-6*distance)
        val+=.095*np.sin(end*20*k+distance*29*k+shift*2)*np.exp(-9*end-4*distance)
    val+=.04*np.random.default_rng(123).uniform(-1,1,(256,256))+.007*((xx+yy)%2)
    val-=.18*np.exp(-distance**2/.00056)
    for name,col,shadow,seam,thread in [('roof_canvas','883638','3c202d','a7463d','b77757'),('roof_navy','383245','151420','5f4551','776069')]:
        a.paste(Image.fromarray(np.clip(val[:,:,None]*np.array(rgb(col)),0,255).astype('uint8')))
        rect(0,0,1,255,shadow)
        rect(2,0,2,255,seam)
        rect(4,0,4,255,shadow)
        rect(251,0,252,255,shadow)
        rect(253,0,253,255,seam)
        for y in range(0,256,4):
            rect(3,y,3,y+1,thread)
            rect(254,y+2,254,y+3,thread)
        tex(name)
def tarmac():
    canvas(512,512)
    c=np.array((49,44,54))
    val=noise_field(512,512,6,6,331)*.085+noise_field(512,512,10,10,61)*.1
    val+=noise_field(512,512,24,24,63)*.055+noise_field(512,512,44,44,17)*.04
    val+=.033*noise_field(512,512,134,134,27)
    val+=np.random.default_rng(119).uniform(-.08,.08,(512,512))
    v=((1+val[:,:,None])*c).astype('uint8')
    a.paste(Image.fromarray(v))
    for i in range(1580):
        x,y=rand(1,507),rand(1,509)
        c=choice(['393343','302c36','2c2731','24202c','453b46','393039'])
        line([(x,y),(x+rand(0,3),y+rand(0,1))],c)
    for i in range(11):
        x,y=rand(60,440),rand(60,440)
        dx,dy=rand(-4,4),rand(-4,4)
        for j in range(rand(4,15)):
            u,v=x+dx+rand(-3,3),y+dy+rand(-3,3)
            if min(u,v)<3 or max(u,v)>510:break
            line([(x,y),(u,v)],'201d26')
            if rand(0,2)==1:line([(x+1,y+1),(u+1,v+1)],'47404b')
            x,y=u,v
    tex('asphalt_clean')
    for _ in range(69):
        x,y=rand(9,502),rand(7,504)
        dx,dy=rand(2,5),rand(-3,4)
        c=choice(['985444','b56835','aa8647','733e48','445876','71394a','bba67a'])
        line([(x+1,y+2),(x+dx,y+dy+2)],'16141e',3)
        line([(x,y),(x+dx,y+dy)],c,2)
        line([(x+dx-1,y+dy),(x+dx+1,y+dy-2)],mod(c,1.28))
    tex('asphalt')
def twilight():
    canvas(1024,512)
    yy,xx=np.indices((512,1024),dtype='float32')
    stops=[(0,'0a0917'),(89,'14122a'),(236,'262348'),(317,'423158'),(392,'75405a'),(439,'a0584e'),(512,'3b2038')]
    sky=np.stack([np.interp(yy,[s[0] for s in stops],ch) for ch in zip(*(rgb(c) for _,c in stops))],-1)
    cloud=(noise_field(1024,512,4,11,113)*.76+noise_field(1024,512,10,23,23)*.33+
           noise_field(1024,512,24,37,123)*.24+noise_field(1024,512,40,31,16)*.115+
           noise_field(1024,512,71,107,211)*.072)
    cloud*=np.exp(-((yy-341)/162)**2)
    # Dusky strata and soft reflected stage color below the cloud line.
    val=sky+np.round(cloud*8)[:,:,None]*np.array([2.25,1.36,1.69])
    val+=np.maximum(0,cloud-.16)[:,:,None]*np.array([12,1,0])
    val+=np.exp(-((xx-402)/301)**2-((yy-408)/88)**2)[:,:,None]*np.array([41,16,0])
    a.paste(Image.fromarray(np.clip(val,0,255).astype('uint8')))
    for j in range(927):
        x,y=rand(0,1023),rand(1,350)
        if cloud[y,x]>.29:continue
        b=np.array(a.getpixel((x,y))[:3])
        col=choice(['9384b0','b1acd5','e9cd9d','c59691','9c8294'])
        tint=rng.uniform(.08,.45)
        v=tuple(int(k) for k in np.clip(b*(1-tint)+np.asarray(rgb(col))*tint,0,255))
        rect(x,y,x,y,v)
        if rand(0,43)==1:
            line([(x-1,y),(x+1,y)],mod(col,.57))
            line([(x,y-2),(x,y+2)],mod(col,.57))
            rect(x,y,x,y,col)
    tex('twilight')
def festoon():
    canvas(512,128)
    def y(x):return round(3+85*4*(x/512)*(1-x/512))
    line([(x,y(x)) for x in range(513)],'190f1a',3)
    line([(x,y(x)-1) for x in range(513)],'453039')
    for x in range(17,509,32):
        rect(x-1,y(x),x+1,y(x)+9,'201721')
        overlay(cards['bulb'],x-10,y(x)+7,20,20)
    tex('festoon')
    canvas(512,128)
    for y0,y1,dy in [(0,5,31),(4,8,87),(7,3,50),(12,7,72),(1,10,106)]:
        pts=[(x,round(y0+(y1-y0)*x/512+dy*4*(x/512)*(1-x/512))) for x in range(513)]
        line(pts,'100e18',3)
        line([(x,y-1) for x,y in pts],'352837',1)
        for x in range(41,479,98):
            y=pts[x][1]
            rect(x-1,y-2,x+1,y+3,'0c0b16')
    tex('cables')

if __name__=='__main__':main()
