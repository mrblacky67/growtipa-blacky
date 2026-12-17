from decor import *
INK='#2c1822';PAPER='#ffe7c4';BROWN='#975a38'
def lines(a,x,y,w,h,c=INK):
 d=pen(a)
 for yy in range(y,y+h,10):
    if R.random()<.08:continue
    xx=x
    while xx<x+w-10:
        z=R.randint(8,55)
        end=min(xx+z,x+w)
        d.line((xx,yy,end,yy),c,R.randint(1,4))
        for u in range(xx,end,5):d.line((u,yy-3,u+1,yy+R.randrange(1,4)),c,2)
        xx+=z+5
def paper():
 a=fill(1890,1510,'#edd7b9');d=pen(a)
 for x in (21,41,1849,1869,370,750,1130,1510):d.line((x,34,x,1476),INK,3)
 for j in range(5):
    x=j*380+70
    lines(a,x,115,264,1240,'#976f5d')
 for y in [125,142,330,366,1310,1323,1344,55,1441]:
    d.rectangle((55,y,1835,y+4),INK)
 for x in (82,1808):poly(d,x,238,25,59,INK)
 d.rectangle((121,168,1769,300),PAPER)
 for i in range(92):
    dot(d,156+i*17,230,3,INK)
 # The lock and laurel crest are the masthead
 for x in (695,1195):
    for dir in (-1,1):
        for j in range(17):poly(d,x+dir*j*9,235+sin(j*.35)*16,8,18,BROWN,4,.8*dir)
 add(a,shade(item('Diamond Lock'),'1b1018','70362a','e2b782'),945,234,119,nearest=True)
 for x,y in [(166,570),(1380,880),(540,1110)]:
    d.ellipse((x-132,y-132,x+132,y+132),PAPER,outline=BROWN,width=6)
    add(a,shade(item('Wall Clock'),'361623','91644d','ddac7d'),x,y,231,nearest=True)
 save(grain(a,12),'paper')
def printpic(i):
 a=flat(i)
 b=np.array(a);gray=(b[:,:,:3]@[.27,.6,.13]).clip(0,255)
 v=np.clip((gray-40)/165,0,1)[:,:,None]
 b[:,:,:3]=np.uint8(np.array([37,19,34])+v*[216,214,186])
 return Image.fromarray(b)
def cards():
 # Suit markings are diegetic playing-card pips
 for i in range(11):
    w,h=600,868
    m=fill(w,h);d=pen(m)
    d.rounded_rectangle((4,4,w-4,h-4),29,'#e9cba3' if i!=10 else INK,outline='#a77b5e',width=6)
    if i==10:
        a=checker(480,720,52,True)
        a=a.rotate(41,resample=2,expand=True)
        u,v=a.width//2,a.height//2
        m.alpha_composite(a.crop((u-236,v-366,u+236,v+366)),(64,68))
        dot(d,300,434,162,'#221323');dot(d,300,434,156,'#f3d49a');dot(d,300,434,150,'#210f1c')
        add(m,shade(item('Diamond Lock'),'2d1620','bf854a','fff0d8'),300,433,180,nearest=True)
    else:
        accent=('#81233b' if i%2==0 else '#221521')
        d.rounded_rectangle((44,44,556,824),12,'#fce9d1')
        d.ellipse((82,141,518,727),accent,outline=BROWN,width=7)
        for j in range(160):
            t=j*pi/80;d.line((300+117*sin(t),435+144*cos(t),300+212*sin(t),435+284*cos(t)),'#b78259',2)
        for rad in [157,164,169,178,186]:
            d.ellipse((300-rad,434-rad*1.3,300+rad,434+rad*1.3),outline='#dbaa78',width=3)
        f=printpic(i)
        add(m,f,300,454,594,nearest=True)
        for xx,yy,ang in [(97,137,0),(503,731,180)]:
            piece=fill(88,135);txt(pen(piece),44,44,74,('A','K','Q','J','10','9','8','7','6','5')[i],accent,'BOD_B.TTF')
            suit=item('Card Block - '+['Heart','Spade','Diamond','Club'][i%4]).crop((4,3,28,29))
            mx=np.array(suit.convert('L'));su=fill(24,26,accent);su.putalpha(Image.fromarray(np.uint8((mx<181)*255)))
            add(piece,su,44,102,53,52,nearest=True);add(m,piece,xx,yy,88,135,ang)
        for yy in [88,780]:
            d.line((194,yy,406,yy),BROWN,2)
            poly(d,300,yy,15,12,accent)
    m.alpha_composite(frame(w,h,'#f9d89e' if i==10 else INK,17,.67))
    save(grain(m,8),'card'+str(i))
def tape():
 m=fill(1940,100,'#f9d59b');d=pen(m)
 for x in range(0,2110,388):
    for j in range(7):
        u=x+19*j
        d.polygon([(u-55,0),(u-44,0),(u+11,100),(u,100)],INK)
    for u in (171,326):
        d.line((x+u-31,38,x+u+32,38),INK,5);d.line((x+u-31,60,x+u+32,60),INK,4)
    add(m,shade(item('Diamond Lock'),'25111d','381c20','895338'),x+250,50,75,nearest=True)
 for y in (4,94):d.line((0,y,1940,y),INK,4)
 save(grain(m,10),'tape')
def ship():
 m=fill(1900,600);d=pen(m)
 d.polygon([(5,379),(1860,379),(1774,528),(149,543),(50,497)],'#311c27',outline=INK,width=6)
 for j in range(7):
    y=342-j*36;l=42+j*68;r=1828-j*94
    d.rectangle((l,y,r,y+35),PAPER,INK,4)
    d.rectangle((l-10,y-5,r+9,y+6),PAPER,INK,3)
    for x in range(l+13,r-16,22):d.rectangle((x,y+11,x+14,y+27),INK if R.random()<.77 else BROWN)
    for x in range(l,r,115):d.line((x,y,x,y+34),BROWN,2)
 for i in range(2):
    x=483+724*i
    d.polygon([(x,128),(x-69,4),(x+57,4),(x+113,128)],BROWN,outline=INK,width=7)
    for dx in (22,29,34,42):d.line((x-54,dx,x+65,dx),INK,4)
 for j in range(12):
    x=348+95*j
    d.rounded_rectangle((x,308,x+84,338),12,'#d0a06b',INK,5)
 for j in range(86):
    for y in (410,437):dot(d,91+19*j,y,6,PAPER)
 d.line((72,461,1812,461),'#eda56c',6)
 for y in range(521,588,3):
    for j in range(17):
        x=R.randint(37,1690);d.line((x,y,x+R.randrange(8,141),y),INK,2)
 save(grain(m),'ship')
 a=fill(1300,740,PAPER);d=pen(a)
 a.alpha_composite(frame(1300,740,BROWN,18,1.25))
 for x in (285,1015):lines(a,x-174,123,348,502,'#75422e')
 for r in range(8):
    d.ellipse((463+r*5,143+r*4,837-r*5,597-r*4),PAPER,BROWN,2)
 add(a,shade(item('Diamond Lock'),'210f1e','743a36','d39567'),650,366,234,nearest=True)
 for x in [290,1010]:
    d.rectangle((x-91,276,x+91,464),PAPER)
    add(a,printpic(3 if x>500 else 0),x,370,206,nearest=True)
 save(grain(a),'note')
 a=fill(1300,740,'#f5dcc3');d=pen(a)
 for q in [[(0,0),(648,431),(1300,0)],[(0,740),(650,271),(1300,740)],[(0,0),(648,446),(1300,0)]]:
    d.polygon(q,'#e7c5a4',outline='#613a31',width=4)
 for r,c in [(123,'#4c0f1e'),(118,'#af3033'),(103,'#70202b'),(93,'#b53f3d'),(87,'#66152d')]:dot(d,650,432,r,c)
 add(a,shade(item('Diamond Lock'),'381a25','ba4148','eaa568'),650,430,124,nearest=True)
 save(grain(a),'seal')
def deck():
 m=fill(2300,1180,'#100e26');d=pen(m)
 for y in range(420,1180):
    d.line((0,y,2300,y),mix('100e26','957270',min(1.,(y-420)/484)),1)
 for _ in range(780):
    dot(d,R.randrange(2300),R.randrange(780),R.random()*2.1,'#fff0c8')
 for y in range(890,1180):
    d.line((0,y,2300,y),'#291a33',1)
    for j in range(24):
        x=R.randint(0,2240);d.line((x,y,x+R.randint(4,80),y),R.choice(['#302438','#665356','#796270']),1)
 dot(d,1690,375,195,'#ecd0a1');glow(m,1690,375,550,'#ffeac7',.46)
 for x in range(80,2300,405):
    d.line((x,692,x,1180),'#251426',24);dot(d,x,666,45,'#fff6d6')
    glow(m,x,666,366,'#ffad55',.83)
 for y in (760,830,1005,1146):
    d.line((0,y,2300,y),'#291928',43);d.line((0,y-20,2300,y-20),'#c68b60',7)
 save(grain(m),'deck')
 a=fill(2100,1100,'#241621');d=pen(a)
 for x in range(0,2110,99):
    d.line((x,0,x,1100),'#683a2e',5)
    for y in range(12,1100,133):dot(d,x+11,y,4,'#ae7151')
 for r,c in [(0,'#110f1a'),(14,'#b07649'),(24,'#392431'),(40,'#18131d'),(63,'#bc8b6b'),(75,'#301b25')]:
    d.rounded_rectangle((505+r,25+r,1595-r,1075-r),radius=174,fill=c)
 d.rounded_rectangle((601,120,1499,980),radius=101,fill=(0,0,0,0))
 save(a,'frame')
if __name__=='__main__':paper();cards();tape();ship();deck()
