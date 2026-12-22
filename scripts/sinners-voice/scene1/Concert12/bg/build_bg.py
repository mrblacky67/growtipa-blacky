"""Batak Blyss • the star on the last night. Pixel backgrounds in active screen coordinates.
Run with Pillow, NumPy. Optional GT_PNG points to the extracted PNG collection.
The emitted RGBA elements have 180x135 extra pixels on ALL sides. Stack sky -> ground -> stage -> roof.
"""
from pathlib import Path
import json, math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageColor, ImageOps
from functools import lru_cache

BASE=Path(os.getenv('GT_PNG') or Path(__file__).resolve().parents[5] / 'assets' / 'Growtopia_Extracted_PNG').expanduser()
DEST=Path(__file__).resolve().parent
Q=3
W,H=600,450
N=Image.Resampling.NEAREST
X,Y=np.meshgrid(np.arange(W,dtype='f')*Q-180,np.arange(H,dtype='f')*Q-135)
rng=random.Random(71423)
rand,choice=rng.randint,rng.choice
def rgb(c):return ImageColor.getrgb('#'+c) if isinstance(c,str) else c
def pos(x,y):return round((x+180)/Q),round((y+135)/Q)
def begin():
    global layer,d
    layer=Image.new('RGBA',(W,H))
    d=ImageDraw.Draw(layer)
def rect(x1,y1,x2,y2,c):
    d.rectangle((pos(x1,y1),pos(x2,y2)),rgb(c))
def oval(x1,y1,x2,y2,c):
    d.ellipse((pos(x1,y1),pos(x2,y2)),rgb(c))
def poly(points,c):
    d.polygon([pos(x,y) for x,y in points],rgb(c))
def line(points,c,w=3):
    d.line([pos(x,y) for x,y in points],rgb(c),max(1,round(w/Q)))
def arc(x1,y1,x2,y2,sag,c,w=3):
    pts=[(x1+(x2-x1)*t,y1+(y2-y1)*t+4*sag*t*(1-t)) for t in np.linspace(0,1,65)]
    line(pts,c,w)
    return pts
def tile(a,x,y,w,h,flip=False):
    a=ImageOps.mirror(a) if flip else a
    layer.alpha_composite(a.resize((round(w/Q),round(h/Q)),N),pos(x,y))
def blend(x1,x2,t):return (1-t)*x1+t*x2
def ramp(y,pairs):
    lvl,colors=zip(*pairs)
    return np.stack([np.interp(y,lvl,channel) for channel in zip(*map(rgb,colors))],-1).astype('f')
def cast(colors,alph=None):
    a=Image.fromarray(np.clip(colors,0,255).astype('uint8'))
    a.putalpha(layer.getchannel('A') if alph is None else alph)
    layer.paste(a)
def spot(x,y,w,h):
    return np.exp(-((X-x)/w)**2-((Y-y)/h)**2)
def light(sources):
    vals=np.asarray(layer,dtype='f')[:,:,:3].copy()
    for x,y,w,h,c in sources:vals+=spot(x,y,w,h)[:,:,None]*np.array(c)
    cast(vals)
def rgbmap(a,colors,axis=None):
    vals=np.asarray(a,dtype='f')[:,:,:3]
    val=vals.mean(-1) if axis is None else vals[:,:,axis]
    out=Image.fromarray(ramp(val,colors).astype('uint8'))
    out.putalpha(a.getchannel('A'))
    return out
@lru_cache(None)
def gt(k):
    p=next((BASE/'02_items_all').glob('%05d_*'%k)) if isinstance(k,int) else BASE/'05_backgrounds_weather_and_scenes'/(k+'.png')
    a=Image.open(p).convert('RGBA')
    return a.resize((32,32),N) if isinstance(k,int) else a
plates={}
def emit(name):
    a=layer.resize((1800,1350),N)
    plates[name]=a
    a.save(DEST/(name+'.png'))
def blink(x,y,col='ffdb8c',big=0):
    rect(x-3,y-3,x+3,y+3,col) if big else rect(x,y,x,y,col)
    if big:rect(x,y,x,y,'fffad5')
def glowbulbs(points,gap,offset):
    for j,(x,y) in enumerate(points[4::gap]):
        rect(x,y,x,y+6,'341e39')
        blink(x,y+offset,choice(['ffc681','ffa964','ffc06d','e75d39']),1)
        skyshine.append((x,y+offset,17,18,(58,23,5)))
        skyshine.append((x,y+offset,34,43,(21,5,2)))

def sky():
    global skyshine
    begin()
    skyshine=[]
    cast(ramp(Y,[(-135,'100f23'),(40,'1a183b'),(205,'343365'),(367,'705178'),(495,'cf7968'),(697,'4f2a4e')]),255)
    light([(80,5,500,500,(0,8,16)),(1325,300,430,400,(17,-2,-7))])
    for i in range(335):
        x,y=rand(-180,1620),rand(-135,410)
        col=choice(['847ba3','56558e','646395','d7a086','aab5db'])
        blink(x,y,col)
        if rand(1,32)==1:
            line([(x-3,y),(x+3,y)],'ac95a9')
            line([(x,y-6),(x,y+6)],'ac95a9')
            blink(x,y,'ffefd3')
            skyshine.append((x,y,14,14,(56,31,10)))
    # Silhouettes of low clouds.
    for x,y,w,alpha in [(-510,214,940,65),(-305,250,765,41),(881,270,850,51),(1310,175,815,33)]:
        a=ImageOps.flip(gt('city_clouds2'))
        b=Image.new('RGBA',a.size,rgb('e9808c'))
        mask=np.asarray(a.getchannel('A'))/255
        f=np.linspace(0,1,a.height)[:,None]
        b.putalpha(Image.fromarray((mask*alpha*np.minimum(1,(1-f)*5)*np.minimum(1,np.sin(np.linspace(0,np.pi,a.width))*5)).astype('uint8')))
        tile(b,x,y,w,w/5)
    for i in range(28):
        x,y=rand(-200,1600),rand(175,335)
        line([(x,y),(x+rand(10,110),y)],choice(['70416c','66426b','68517f']))
    # GT city windows, muted far shore and closer dark roofs.
    for x,y,w,h in [(-125,231,520,346),(1040,275,640,386)]:
        a=rgbmap(gt('city_skyline'),[(0,'433455'),(25,'453658'),(170,'af6f76')])
        tile(a,x,y,w,h,x>0)
    for x,y,w,h in [(-351,205,620,425),(1266,264,540,363),(380,290,910,375)]:
        a=rgbmap(gt('city_skyline'),[(0,'201f39'),(5,'211e38'),(170,'9a6070')])
        tile(a,x,y,w,h,x>0)
    for x,height in [(-130,340),(-46,296),(27,438),(108,402),(190,477),(1200,450),(1300,397),(1391,379),(1452,297),(1545,431)]:
        w=rand(72,123)
        rect(x,height,x+w,690,'18192e')
        rect(x+9,height-rand(3,24),x+w-30,height,'18192e')
        rect(x+8,height-rand(16,54),x+9,height,'18192e')
        rect(x,height,x+w,height+3,'392941')
        for m in range(x+6,x+w-10,16):
            for n in range(height+16,590,19):
                if rand(0,5)==1:rect(m,n,m+rand(4,7),n+6,choice(['7c5569','484163','cb7c61','574057','433859']))
    for j in range(220):
        x,y=rand(-190,1620),rand(490,660)
        oval(x-32,y-30,x+50,y+50,'111429' if y>531 else '181832')
    rect(-180,580,1620,1215,'15132a')
    for x in range(-169,1630,14):
        y=rand(527,542)
        if rand(0,2)!=0:
            blink(x,y,choice(['c26a47','e8a762','8d414a','a14e46']))
            skyshine.append((x,y,14,11,(53,17,6)))
    for x in range(-166,1650,60):
        tile(rgbmap(gt(4492),[(0,'0e0f21'),(255,'34253d')]),x,547,60,60)
    for y in [543,600]:rect(-180,y,1620,y+3,'171023')
    for a,b,c,e,s in [(-234,-60,213,225,146),(1240,216,1680,15,104)]:
        arc(a,b-13,c,e-20,s*0.76,'121229')
        pts=arc(a,b,c,e,s,'0e1024',5)
        glowbulbs(pts,8,12)
    for a,b,c,e,s in [(-232,355,222,273,111),(1218,351,1640,185,104)]:
        pts=arc(a,b,c,e,s,'1c1528',3)
        glowbulbs(pts,6,10)
    light(skyshine+[(62,523,300,70,(50,11,2)),(1375,523,185,75,(39,10,3))])
    emit('sky')

def ground():
    begin()
    rect(-180,600,1620,1215,'161321')
    cast(ramp(Y,[(600,'34192c'),(687,'251a30'),(830,'342339'),(1050,'1c182c'),(1215,'131225')]))
    # Cobblestone paving converges on the shared vanishing point.
    levels=[600,618,639,666,699,740,791,854,938,1048,1195,1350]
    for i,(yt,yb) in enumerate(zip(levels,levels[1:])):
        line([(-180,yt),(1620,yt)],'151120')
        for j in range(-22,23):
            u=(j+(.5 if i%2 else 0))*.418
            x1=720+(yt-469)*u
            x2=720+(yb-469)*u
            line([(x1,yt),(x2,yb)],'151222',3 if i<8 else 6)
            if rand(0,2)<2:line([(x1+6,yt+3),(x1+rand(8,38),yt+3)],'483046')
            if rand(0,2)==1:line([(x2-8,yb-3),(x2-35,yb-3)],'39243a')
    for i in range(1830):
        x,y=rand(-180,1620),rand(612,1215)
        l=rand(0,int((y-570)/25))
        line([(x,y),(x+l,y)],choice(['211529','3c2538','24172c','2a1c36','141325']))
    # Patchy orange light and tiny horizontal reflections on paving stones.
    for x in [156,324,520,725,902,1110,1284]:
        for j in range(68):
            u=rand(-57,57)
            y=rand(748,1065-abs(u)*3)
            a=x+u+(x-720)*(y-758)/1790
            line([(a,y),(a+rand(2,21),y)],choice(['794036','472634','442335','4f2333','4f2933','562937']))
    for j in range(145):
        x,y=rand(-80,1530),rand(773,1195)
        if 607<x<866 and 823<y<1019:continue
        w,h=rand(4,13),rand(3,8)
        c=choice(['8d512f','99522c','933037','475070','804259','626795','623c4e','5c393f'])
        line([(x-3,y+h),(x+w,y+h)],'161220',5)
        poly([(x-3,y+h-3),(x,y),(x+w,y-2),(x+w-2,y+h-5)],c)
    light([(712,764,750,74,(-24,-17,-27)),(723,952,595,175,(42,8,-2)),(506,910,160,173,(19,5,-2)),(1479,798,200,283,(0,8,24)),(-17,812,247,244,(2,7,23)),(135,661,82,90,(30,7,1)),(1310,662,73,86,(31,7,1))])
    emit('ground')

def cable(points,c='100e1b',width=4):
    line(points,c,width)
    for (x,y),(x2,y2) in zip(points,points[1:]):
        if x2-x>18:line([(x+3,y-3),(x2-6,y2-3)],'653131')
def amp(x,y,w,h,flip,variant=0):
    # Dark hardware with narrow tungsten edge on the rim facing the stage.
    rect(x-3,y-3,x+w+3,y+h+3,'0b0b14')
    rect(x,y,x+w,y+h,'201727')
    rect(x+3,y,x+w-6,y+4,'61303a')
    rect(x+7,y+6,x+w-6,y+h-6,'100f1a')
    tile(rgbmap(gt(1730 if not variant else 1596),[(0,'0b0c14'),(14,'171427'),(23,'211b2c'),(41,'382738')]),x+6,y+5,w-11,h-11,flip)
    for i in (0,h-8):
        for j in (0,w-9):
            rect(x+j,y+i,x+j+9,y+i+6,'342538')
            rect(x+j+3,y+i,x+j+5,y+i+2,'855144')
    s=x if flip else x+w
    rect(s,y+6,s+1,y+h-9,'a34937')
    rect(s,y+9,s+1,y+24,'ef7b3e')
    if not variant:
        rect(x+w//2-10,y+h-12,x+w//2+10,y+h-8,'6b3a38')
        rect(x+w//2-6,y+h-12,x+w//2+4,y+h-12,'dd8846')
def ampstack(x,y,w,h,flip=False):
    oval(x-18,y-15,x+w+18,y+9,'160d1e')
    amp(x,y-h,w,h-6,flip)
    amp(x+6,y-2*h+5,w-12,h-7,flip,1)
    yy=y-2*h-14
    rect(x+8,yy-6,x+w-9,yy+17,'0c0a14')
    rect(x+10,yy-6,x+w-12,yy-4,'9f4836')
    rect(x+14,yy+3,x+w-15,yy+9,'613335')
    for u in range(x+18,x+w-21,9):rect(u,yy+4,u+3,yy+7,'191220')
    blink(x+20,yy+6,'ff6e28')
    blink(x+30,yy+6,'d45329')
def rail(x,y,x2,y2,w=16):
    line([(x,y),(x2,y2)],'0a0916',w)
    line([(x-2,y-2),(x2-2,y2-2)],'392338',w*.5)
    line([(x-3,y-3),(x2-3,y2-3)],'734042',3)
def support(x,y,end,w):
    for v in range(y,end-15,w):
        tile(rgbmap(gt(1728),[(65,'191323'),(130,'372038'),(190,'6f343c'),(220,'a64837')]),x,v,w,min(w,end-v))
    for xx in [x,x+w]:
        rail(xx,y,xx,end,10)
def deck():
    # Original worn board grain beneath the reflected stripes.
    poly([(250,609),(1190,609),(1258,716),(182,716)],'592839')
    for i,(yt,yb) in enumerate(zip([609,623,638,655,673,693],[623,638,655,673,693,714])):
        xt=round(251-(yt-609)*.64)
        xb=round(251-(yb-609)*.64)
        base=choice(['843f37','753439','964338','944136','803439'])
        poly([(xt,yt),(1440-xt,yt),(1440-xb,yb),(xb,yb)],base)
        for j in range(112):
            x=rand(xt,1392-xt)
            y=rand(yt+2,yb-4)
            n=min(rand(5,51),1440-x-xt)
            line([(x,y),(x+n,y)],choice(['9a4b37','773337','5c2833','b95837','8d4238']))
        line([(xt,yt),(1440-xt,yt)],'31142a')
        line([(xt+6,yt+3),(1440-xt-6,yt+3)],'be5c38')
        for j in range(rand(xt+15,xt+245),1390-xt,235):
            xx=j+(j-720)*.024
            line([(j,yt),(xx,yb)],'3f1c2a')
            blink(j+9,yt+8,'3b1b29')
            blink(j-9,yt+8,'421c27')
    for x in [185,1240]:
        sign=1 if x==185 else -1
        u=x if sign==1 else x+15
        line([(u,714),(u+65*sign,611)],'1c1120',8)
        line([(u+3,712),(u+65*sign+3,610)],'ba593d',3)
    # Layered plywood apron front, metal edge guard, bolts, inset dim marker lights.
    for l,r in [(153,212),(1228,1287)]:
        rect(l,706,r,729,'110c18')
        rect(l+3,711,r-3,714,'62303a')
    rect(184,714,1256,800,'100c18')
    rect(193,737,1247,786,'3b1a28')
    wood=rgbmap(gt(52),[(76,'170e1b'),(97,'241222'),(126,'3b1c28'),(151,'50232c')])
    for i in range(10):
        x=195+i*105
        tile(wood,x,737,105,52,i%3==0)
        rect(x,737,x+10,792,'130f1e')
        rect(x+3,738,x+4,788,'653339')
        for y in [746,778]:blink(x+6,y,'844339')
    rect(184,714,1256,731,'612333')
    rect(184,714,1256,720,'a53f32')
    rect(184,714,1256,716,'ffb44d')
    rect(184,732,1256,735,'20111e')
    for j in range(270):
        x=rand(187,1236)
        y=rand(717,729)
        line([(x,y),(x+rand(1,17),y)],choice(['743036','501f26','973032']))
    for x in [184,1241]:
        rect(x,713,x+15,798,'181524')
        rect(x+3,714,x+6,789,'583143')
        rect(x,713,x+15,716,'9f6c58')
        for y in (726,783):blink(x+10,y,'b66a4a')
    for x in range(249,1255,105):
        rect(x-24,738,x+24,748,'28101c')
        rect(x-13,739,x+13,742,'b84824')
        rect(x-9,740,x+9,741,'fc942d')
    for j in range(36):
        x=rand(206,1232)
        line([(x,713),(x+rand(2,21),713)],'eb6d36')
def stage():
    begin()
    pool=[]
    # Back of house, velvet folds based on the top of the Growtopia Theater Curtain.
    rect(218,75,1222,628,'100f1b')
    curtain=rgbmap(gt(1594).crop((0,0,32,10)),[(100,'140f20'),(135,'191127'),(170,'22132a'),(214,'2a172e')],0)
    for j in range(9):
        tile(curtain,225+j*110,158,111,465,j%2)
    for x in (233,1150):
        support(x,207,616,57)
    for i in range(14):
        a=rgbmap(gt(1728),[(80,'0e0a16'),(133,'241525'),(188,'391d27'),(216,'4e222d')])
        tile(a.transpose(Image.Transpose.ROTATE_90),249+i*67,548,67,46)
    for y in (544,591):
        rect(245,y,1194,y+7,'140d1a')
        rect(246,y+1,1195,y+2,'612936')
    for x in range(275,1170,23):
        if (x-275)%115==0:continue
        blink(x,551,'b54829')
    for x,sgn in [(256,1),(1184,-1)]:
        # Hanging rigging behind amplifiers.
        arc(x,247,x+sgn*99,245,115,'0e0b17',4)
        arc(x,227,x+sgn*55,221,140,'0e0b17',4)
        for j in range(4):
            xx=x+sgn*19
            yy=307+j*37
            rect(xx-15,yy-15,xx+15,yy+15,'0d0b17')
            oval(xx-8,yy-8,xx+8,yy+8,'a54128')
            oval(xx-6,yy-6,xx+6,yy+6,'ff9c34')
            blink(xx,yy,'fff1a2',1)
            pool.append((xx,yy,48,45,(48,11,2)))
    light([(718,585,488,155,(84,18,4)),(650,605,535,76,(94,26,0)),(520,226,110,220,(24,2,9)),(1000,281,184,225,(23,4,13)),(689,313,500,241,(7,5,16)),(242,457,165,235,(57,8,2)),(1180,450,146,230,(69,10,2))]+pool)
    layer.putalpha(Image.fromarray(np.where(Y<77+np.abs(X-720)*.286,0,np.asarray(layer.getchannel("A"))).astype("uint8")))
    deck()
    # Warm floor illumination, glancing off board tops.
    radiance=np.asarray(layer,dtype='f')[:,:,:3].copy()
    for x in (303,525,876,1124):
        radiance+=spot(x,612,85,84)[:,:,None]*(Y>=610)[:,:,None]*(118,60,11)
    for x in (406,686,1030):
        radiance+=spot(x,670,87,45)[:,:,None]*(Y>610)[:,:,None]*(49,23,14)
    for x in range(249,1255,105):
        radiance+=spot(x,746,40,26)[:,:,None]*(47,10,2)
    cast(radiance)
    # Cables trace real seams behind players' feet.
    for c in [[(254,635),(342,638),(400,641),(448,648),(487,661),(546,665),(633,666),(632,678),(591,678),(549,665)],[(1174,645),(1157,647),(1129,650),(1106,660),(1073,663),(970,657),(927,642),(892,638)],[(240,651),(342,657),(364,663),(360,672),(324,673),(300,667),(324,657)],[(1108,646),(997,639),(943,637),(887,639),(856,644),(818,643)]]:
        cable(c,'27101e',6)
    for x,flip in [(221,False),(1124,True)]:
        ampstack(x,653,95,90,flip)
    # Rear riser, top y=590..614.
    poly([(749,590),(921,590),(941,614),(729,614)],'883237')
    rect(728,615,942,642,'140d1a')
    rect(730,615,941,618,'cd6747')
    for x in range(743,941,48):
        rect(x,620,x+6,638,'392237')
        blink(x+3,626,'aa5840')
    for y in (590,601,612):line([(750,y),(922,y)],'422035')
    for x in (319,529,919,1121):
        rect(x-23,598,x+23,616,'150e1a')
        rect(x-17,595,x+17,602,'692031')
        oval(x-15,597,x+15,609,'ff6828')
        oval(x-12,598,x+12,603,'fffacc')
        light([(x,602,44,39,(84,22,1)),(x,602,123,103,(29,8,0))])
    emit('stage')

LENSES=[(311,276),(473,237),(612,211),(828,211),(968,237),(1129,276)]
def lens(x,y):
    # Actual GT Spotlight with the lens recast in ochre.
    a=gt(2646)
    body=rgbmap(a,[(0,'120b1a'),(41,'241526'),(57,'362337'),(86,'5a3143'),(126,'a44426'),(160,'f1822e'),(176,'ffd662'),(210,'fff1ab'),(255,'fffddd')])
    flip=x>720
    xx=x-25 if flip else x-44
    yy=y-38
    rect(x-6,yy-24,x+5,yy+4,'100c1a')
    rect(x-18,yy-14,x+16,yy-6,'301b2c')
    tile(body,xx,yy,69,69,flip)
    oval(x-8,y-11,x+8,y+11,'ffe181')
    blink(x,y,'fffce5',1)

def star(x,y):
    # Rounded five-point silhouette cut directly from the green inset of Card Block - Star.
    a=np.asarray(gt(1920))
    mask=Image.fromarray(np.where(a[:,:,1]>a[:,:,0]+np.int16(40),255,0).astype('uint8'))
    mask=mask.crop(mask.getbbox()).resize((35,35),N)
    px,py=pos(x-51,y-51)
    for r,c,offset in [(3,'231225',5),(2,'8b3a25',3),(2,'bd4c21',1),(1,'ffbc36',1),(0,'ffed7e',0)]:
        for dx in range(-r,r+1):
            for dy in range(-r,r+1):
                if dx**2+dy**2>r*r+1:continue
                b=Image.new('RGBA',mask.size,rgb(c))
                layer.paste(b,(px+dx,py+dy+offset),mask)
    c='fffcce'
    for da in range(5):
        t=math.pi*da*.4-math.pi*.5
        u,v=math.cos(t),math.sin(t)
        line([(x+u*13,y+v*13),(x+u*41,y+v*41)],'ffcc42',6)
        blink(x+u*38,y+v*38,c,1)
        blink(x+u*26,y+v*26,c,1)
    oval(x-15,y-15,x+15,y+15,'ffc23d')
    oval(x-11,y-11,x+11,y+11,c)
    blink(x,y,'ffffff',1)
    for xx,yy in [(x+57,y-32),(x-51,y+29)]:
        line([(xx-6,yy),(xx+6,yy)],'ffdb61')
        line([(xx,yy-9),(xx,yy+9)],'fff0af')
def roof():
    begin()
    glints=[]
    for flip in [False,True]:
        def side(x):return 1440-x if flip else x
        x=side(184)-21
        support(x,213,688,45)
        for i in [265,405,544,662]:
            rect(x-8,i,x+51,i+12,'100c18')
            rect(x-5,i,x+48,i+3,'733342')
            blink(x+39,i+6,'c96e46')
            blink(x+3,i+6,'a05e42')
        rect(x-11,664,x+55,705,'100c18')
        rect(x-8,667,x+50,672,'4a2738')
        rect(x-17,697,x+60,710,'110b14')
        rect(x-12,697,x+56,700,'583040')
        # Auxiliary hanging speaker line outside the supports.
        xh=side(126)
        for off in [-20,20]:line([(xh+off,212),(xh+off,297)],'0d0b15',5)
        for u in range(3):
            yy=297+u*58
            sx=xh-38
            rect(sx-4,yy-3,sx+69,yy+55,'0b0912')
            tile(rgbmap(gt(1596),[(0,'0c0a13'),(14,'171424'),(23,'231a2c'),(44,'4d2c3a')]),sx,yy,69,59,flip)
            rect(sx,yy,sx+61,yy+1,'653537')
            rect(sx+3,yy+51,sx+55,yy+53,'100b18')
            blink(sx+45,yy+48,'8d412e')
            xh+=(-4 if flip else 4)
        cable([(side(q),v) for q,v in [(154,230),(152,292),(155,431),(160,499),(175,547),(176,662),(169,690)]],width=5)
        line([(side(147),208),(side(147),156)],'181125',6)
        tile(rgbmap(gt(1884),[(0,'2a1728'),(64,'722436'),(94,'962439'),(153,'c16933')]),side(147)-(0 if flip else 81),126,85,87,not flip)
        # A tied back red velvet wing as a visual frame.
        drape=gt(1594)
        dx=side(221)-32
        for box,yy,hh in [((0,0,32,13),220,99),((0,13,32,17),319,16),((0,17,32,32),335,83)]:
            a=drape.crop(box)
            a=rgbmap(a,[(39,'240e1f'),(61,'470f22'),(74,'6f1027'),(86,'96172a'),(112,'b0542d'),(154,'df8834')])
            tile(a,dx,yy,69,hh,flip)
        for i in range(10):
            yy=258+35*i
            blink(side(175),yy,'ffa751',1)
            glints.append((side(175),yy,16,19,(50,13,1)))
        # Wiring crossing above the lamps and below the black triangular backing.
        arc(side(241),226,side(470),164,68,'0b0a14',6)
        arc(side(470),176,side(661),134,42,'0c0a17',5)
        arc(side(425),194,side(620),170,58,'110c1a',3)
        arc(side(610),163,720,144,44,'130e1c',5)
    # Wooden gable peaking above a stitched striped canopy. Deep bottom shadow protects the faces.
    poly([(88,239),(720,21),(1352,239),(1295,266),(719,126),(144,267)],'100a17')
    def top(x):return 22+.326*abs(x-720)
    def bottom(x):return 109+.235*abs(x-720)
    for i in range(22):
        l=104+i*56
        r=l+56
        x=l+28
        # Alternating crimson and sienna fabric, pleated against ribs.
        hi,mid,lo,hem=[('d25836','ae302c','73202d','df793b'),('97304a','771635','49132c','c35436')][i%2]
        if i>10:hi,mid,lo,hem=[('d25836','ae302c','73202d','df793b'),('97304a','771635','49132c','c35436')][(i+1)%2]
        t=top(x)
        low=bottom(x)
        poly([(l,top(l)),(r,top(r)),(r,bottom(r)+6),(x+12,low+16),(x-11,low+16),(l,bottom(l)+8)],lo)
        poly([(l+1,top(l)),(x+14,top(x+14)),(r-3,bottom(r)-4),(x+10,low+6),(x-5,low+9),(l,bottom(l)-5)],mid)
        line([(l+4,top(l+4)+3),(x-10,low-6)],hi,6)
        line([(x+18,top(x+18)+10),(r-3,bottom(r)-8)],lo,6)
        line([(l+5,bottom(l)-2),(x-6,low+10),(x+6,low+11),(r-4,bottom(r)-3)],hem,5)
        for j in range(16):
            xx=rand(l+5,r-8)
            yy=round(blend(top(xx),bottom(xx),rng.uniform(.14,.92)))
            line([(xx,yy),(xx+rand(0,3),yy+rand(0,4))],choice([mid,lo]))
        blink(x,low+16,'ffce65',1)
        glints.append((x,low+11,22,26,(55,16,1)))
    for side in [-1,1]:
        def xx(v):return 720+side*v
        for off,c,w in [(0,'200e22',19),(-5,'7c3644',6),(-7,'db6041',3),(6,'391525',5)]:
            line([(720,22+off),(xx(626),226+off)],c,w)
        for k in range(11):
            x=xx(k*56+19)
            blink(x,top(x)-3,'f8b761')
        for x1,x2,sag in [(213,415,47),(415,626,33)]:
            x1,x2=xx(720-x1),xx(720-x2)
            pts=arc(x1,bottom(x1)+3,x2,bottom(x2)+2,sag,'170f1e',4)
            for i in range(5,63,9):
                x,y=pts[i]
                p,q=pts[i+1]
                v=rand(16,30)
                colors=choice([('cb622c','8c301d'),('a92e3e','61112c'),('9d2742','5f1531'),('4c4e6e','20233f'),('c68339','a44826')])
                poly([(x-9,y-(q-y)*3),(x+9,y+(q-y)*3),(x+side*4,y+v)],colors[0])
                poly([(x+9,y+(q-y)*3),(x+3,y),(x+side*4,y+v)],colors[1])
                blink(x,y,'ffbc64')
    for x,y in LENSES:
        lens(x,y)
        glints.extend([(x,y,42,38,(65,21,2)),(x,y,81,94,(29,7,1))])
    # Chain and decorative bronze pendant.
    for x in [711,729]:
        line([(x,82),(x,178)],'180d1a',5)
        for yy in range(87,157,13):rect(x-1,yy,x+2,yy+4,'a94b2b')
    for y,w,c in [(58,6,'973640'),(72,9,'cc6633'),(82,17,'190f1d'),(86,14,'9b392c'),(91,17,'d26533'),(97,14,'5e2230'),(147,8,'7e2a2c'),(151,13,'cd6033')]:
        rect(720-w,y,720+w,y+6,c)
    star(720,207)
    light(glints+[(720,207,68,75,(59,21,2)),(720,180,150,126,(42,10,1)),(190,150,200,130,(0,3,21)),(1152,161,204,140,(9,1,14))])
    emit('roof')


def run():
    sky()
    ground()
    stage()
    roof()
    merged=plates['sky'].copy()
    for name in ('ground','stage','roof'):
        a=plates[name]
        assert a.size==(1800,1350)
        merged.alpha_composite(a)
    assert merged.getchannel('A').getextrema()==(255,255)
    active=merged.crop((180,135,1620,1215)).convert('RGB')
    active.save(DEST/'preview.png')
    active.resize((960,720),Image.Resampling.LANCZOS).save(DEST/'draft.png')
    meta={'overscan':[180,135], 'active':[1440,1080], 'star':[720,207], 'lenses':LENSES,'uplights':[[x,604] for x in (319,529,919,1121)], 'side_lights':[[x,307+37*j] for x in [275,1165] for j in range(4)],'drum_riser':[728,590,942,614],'boards':[184,610,1256,714], 'layers_back_to_front':list(plates)}
    (DEST/'layout.json').write_text(json.dumps(meta,indent=2))
if __name__=='__main__':run()
