from cast import *
import random,cv2
from PIL import ImageEnhance,ImageChops
cv2.setNumThreads(3)
R=random.Random(97)
dest=Path('plates');dest.mkdir(exist_ok=True)
def save(im,n):im.save(dest/(str(n)+'.png'),compress_level=2)
def add(im,src,x,y,w,h=None,angle=0,nearest=False):
 a=src.resize((int(w),int(h or w*src.height/src.width)),0 if nearest else 1)
 if angle:a=a.rotate(angle,resample=2,expand=True)
 im.alpha_composite(a,(int(x-a.width/2),int(y-a.height/2)))
def pen(c):return ImageDraw.Draw(c)
def poly(d,x,y,w,h,c,n=4,a=0):
 d.polygon([(x+w*sin(t*2*pi/n+a),y+h*cos(t*2*pi/n+a)) for t in range(n)],c)
def dot(d,x,y,s,c):
 d.ellipse((x-s,y-s,x+s,y+s),c)
def spoke(d,x,y,r,rr,t,c,w=1):
 d.line((x+r*sin(t),y-r*cos(t),x+rr*sin(t),y-rr*cos(t)),c,w)
def grain(a,g=9):
 b=np.array(a);b[:,:,:3]=np.clip(b[:,:,:3]+np.random.default_rng(51).normal(0.,g,(*b.shape[:2],1)).astype(np.int16),0,255);return Image.fromarray(b)
def glow(im,x,y,r,c,alpha=.8,v=1,pow=2.5):
 w,h=int(r),int(r*v)
 u=np.linspace(-1,1,2*w,dtype='f');z=np.linspace(-1,1,2*h,dtype='f')
 a=fill(w*2,h*2,c)
 a.putalpha(Image.fromarray(np.uint8(alpha*255*np.clip(1.-(u[None,:]**2+z[:,None]**2),0.,1.)**pow)))
 im.alpha_composite(a,(int(x-w),int(y-h)))
def font(s,n='BOD_R.TTF'):
 try: return ImageFont.truetype('C:/Windows/Fonts/'+n,int(s))
 except OSError: return ImageFont.truetype(os.environ.get('GT_FONT','DejaVuSerif.ttf'),int(s))
def txt(d,x,y,s,msg,c,f='BOD_R.TTF',ang='mm'):d.text((x,y),msg,font=font(s,f),fill=c,anchor=ang)
def motif(im,x,y,u,v,k=1,c='#a77b55'):
 d=pen(im)
 def coord(m,n):return (x+u*k*m,y+v*k*n)
 for j in range(2):
    def loc(a,b):return coord(a,b) if j==0 else coord(b,a)
    for span,s in [(112,17),(70,13),(47,9)]:
        d.line([loc(i*span/60,4+13*(sin(i/60*pi*1.8)+1.)+11*i/60) for i in range(61)],c,max(1,round(2*k)))
        d.line([loc(span-2+.95*s*cos(i/9)*exp(-i/52),21+s*sin(i/9)*exp(-i/52)) for i in range(69)],c,max(1,round(2*k)))
        d.polygon([loc(span,5),loc(span+13,0),loc(span+24,4),loc(span+13,7)],c)
    for i in range(5):
        d.polygon([loc(8+i*9,6),loc(2+i*9,16+i*6),loc(13+i*9,9)],c)
 d.polygon([coord(1,1),coord(3,24),coord(17,17),coord(24,3)],c)
 dot(d,*coord(44,44),4*k,c)
def frame(w,h,clr='#cc9456',margin=20,scale=1):
 a=fill(w,h);d=pen(a)
 for b,t in [(0,4),(7,1),(13,2),(18,1)]:
    n=margin+b;d.rounded_rectangle((n,n,w-n,h-n),radius=9,outline=clr,width=t)
 for xx in [1,-1]:
    for yy in [1,-1]:motif(a,margin+22 if xx==1 else w-margin-22,margin+22 if yy==1 else h-margin-22,xx,yy,scale,clr)
 for y in (margin+10,h-margin-10):
    poly(d,w/2,y,30,9,clr)
    for dx in [-1,1]:
        for j in range(1,5):poly(d,w/2+dx*(26+j*12),y,5,4,clr)
 return a
def checker(w,h,s=96,flat=False):
 y,x=np.indices((h,w),dtype='f')
 if not flat:
    f=1+(y/h)*2.8
    u=(x-w/2)/s/f
    v=(y/h)/f*36
 else:u=x/s;v=y/s
 a=((u//1+v//1)%2)[...,None]
 c=(1.-a)*[42,28,38]+a*[237,207,186]
 c*=np.where(((u%1)<.012)|((v%1)<.012),.54,1)[...,None]
 c*=(.78+.21*np.cos((x/w-.5)*5)+.05*np.sin(u*7.)+.038*np.sin(v*27.))[...,None]
 return grain(Image.fromarray(np.uint8(np.clip(c,0,255))).convert('RGBA'),7)
def clock():
 a=fill(1500);d=pen(a);x=y=750
 for rad,c in [(745,'#412534'),(741,'#cca275'),(733,'#382034'),(726,'#95654f'),(710,'#2a1721'),(698,'#ce9b6d'),(692,'#271e20'),(686,'#e7bc88'),(663,'#341f23'),(658,'#f4dbad'),(480,'#341e20'),(475,'#eac490'),(466,'#5b3b38'),(460,'#f5dcb9')]:dot(d,x,y,rad,c)
 for j in range(360):
    t=j*pi/180
    spoke(d,x,y,693,709,t,'#ebc894',3)
    spoke(d,x,y,654,634 if j%6 else 615,t,'#352125',2 if j%6 else 6)
    if j%6==0:
        dot(d,x+676*sin(t),y-676*cos(t),5,'#754432')
        spoke(d,x,y,462,442 if j%30 else 403,t,'#46272a',4)
        spoke(d,x,y,135,435,t,'#b6795e',1)
 for j,s in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):
    t=j*pi/6
    p=fill(260,150);txt(pen(p),130,82,143,s,'#30191d','BOD_CR.TTF')
    add(a,p,x+554*sin(t),y-554*cos(t),260,150,-j*30)
    poly(d,x+428*sin(t),y-428*cos(t),14,35,'#4f2f31',4,-t)
 for j in range(54):
    t=j*pi/27
    p=[(750+cos(q*.05+t)*(104+q*1.35),750+sin(q*.05+t)*(104+q*1.35)) for q in range(235)]
    d.line(p,'#b08062',2)
 for r in (410,400,198,189,135,93,80):d.ellipse((750-r,750-r,750+r,750+r),outline='#643634',width=3)
 dot(d,750,750,66,'#321a21');dot(d,750,750,47,'#a36844');dot(d,750,750,40,'#301c23')
 glow(a,664,419,1070,'#fff2e0',.46)
 save(grain(a,6),'clock')
 p=fill(140,1050);d=pen(p)
 d.polygon([(70,0),(102,198),(75,167),(87,625),(105,690),(81,696),(86,956),(70,1034),(54,956),(59,696),(35,690),(53,625),(65,167),(38,198)],'#291422')
 poly(d,70,315,66,105,'#210f1b');poly(d,70,315,36,65,'#bd8962');poly(d,70,315,28,47,'#2c1822')
 for j in [715,853]:dot(d,70,j,55,'#2c1621');dot(d,70,j,41,'#d49962');dot(d,70,j,24,'#422333')
 d.line((70,49,70,560),'#ffcca0',2)
 save(p,'needle')
def hall():
 a=fill(2600,1450,'#1c101a');d=pen(a)
 for j in range(0,2600,32):
    d.line((j,0,j,1450),'#321a29',3);d.line((j+8,0,j+8,1450),'#0d0913',4)
 for y in [340,805,1040,1120,1230,1360]:
    d.rectangle((0,y,2600,y+34),'#1b1019')
    for j in [0,5,19,22,33]:d.line((0,y+j,2600,y+j),'#805038',2)
 for x in (220,610,1990,2380):
    for offset,colr in [(42,'#8a533e'),(37,'#291924'),(26,'#512c24'),(19,'#130e15'),(6,'#a46e50'),(0,'#fff4d9')]:
        r=108+offset;y=520
        dot(d,x,y,r,colr)
        d.rectangle((x-r,y,x+r,1000+offset),colr)
    for y in (524,685,843):d.line((x-110,y,x+110,y),'#4d2c2c',13)
    for j in (-1,1,0):d.line((x+j*56,436,x+j*56,1000),'#4a2c30',9)
    for j in range(17):
        d.arc((x-190+j*10,525-j*11,x-10+j*10,700-j*11),203,345,'#674539',4)
    for s in (-1,1):
        xx=x+s*168;d.rectangle((xx-29,136,xx+29,1110),'#23111b')
        for k in [-24,-18,18,24]:d.line((xx+k,131,xx+k,1110),'#794538',4)
        for y in [370,390,959,1060]:d.rectangle((xx-39,y,xx+39,y+26),'#77463a')
    glow(a,x,667,405,'#ffc289',.45,1.9)
 for x in [855,1745,66,2534]:
    d.line((x,0,x,510),'#c7996c',5)
    add(a,shade(item('Castle Chandelier'),'37212c','ba7840','ffe8ae'),x,520,240,240,nearest=True)
    for dx in [-97,-48,0,48,97]:
        glow(a,x+dx,483+abs(dx)*.31,79,'#ffe7b0',.76)
 for y in (1082,1110):
    d.line((0,y,2600,y),'#d2a57b',6)
 for x in range(0,2600,48):
    d.line((x,1085,x,1390),'#6b3f35',10)
    poly(d,x,1190,20,80,'#7e5042')
 curtain=shade(item('Theater Curtain'),'130c16','621e32','d9975d')
 for x in [64,2536]:
    add(a,curtain,x,380,370,1320,nearest=True)
 glow(a,1250,430,990,'#ffbd84',.47,1.33)
 glow(a,1300,70,800,'#fff5df',.74,1.65)
 save(grain(a),'hall')
 floor=checker(2700,1000,67);glow(floor,1340,20,1235,'#ffdbc6',.48,.92)
 save(floor,'floor');save(checker(1800,1800,98,True),'check')
def extras():
 for c in ['#ffbd76','#fff2db','#fa745b','#92eeff']:
    a=fill(500);glow(a,250,250,244,c,.36);glow(a,250,250,142,c,.55);glow(a,250,250,42,'#fff8e8',.76)
    save(a,c[1:])
 a=fill(256);glow(a,128,128,126,'#100a13',.98);save(a,'shadow')
 for i in range(3):
    a=fill(1600,1000);d=pen(a)
    for j in range([578,100,44][i]):
        x=R.randrange(75,1525);y=R.randrange(70,930);r=R.uniform(.35,[2.4,6,23][i])
        dot(d,x,y,r,(255,223,183,R.randint(26,168)))
        if i==1 and j%5==1:
            poly(d,x,y,r*.5,r*3,'#ffe2b1');poly(d,x,y,r*3,r*.5,'#fff4d9')
    save(a.filter(ImageFilter.GaussianBlur([.36,1.3,7.3][i])),'dust'+str(i))
 a=fill(512);d=pen(a)
 for j in range(16):
    r=249 if j%4==0 else R.randint(66,146)
    t=j*pi/8
    d.polygon([(249,249),(256+8*cos(t),256+8*sin(t)),(256+r*sin(t),256-r*cos(t)),(256-8*cos(t),256-8*sin(t))],'#fffce2')
 glow(a,256,256,152,'#fff2b1',.92);save(a,'star')
 save(item('Diamond Lock').resize((256,256),0),'dl')
 save(frame(1840,930,'#efc591',16,1.75),'border')
 save(frame(1750,844,'#3c1928',10,1.38),'blackborder')
 save(fill(8,8,'white'),'solid')
if __name__=='__main__':clock();hall();extras()
