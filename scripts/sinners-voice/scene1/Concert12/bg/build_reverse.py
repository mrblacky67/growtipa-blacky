"""Reverse view from the apron into the audience standing area. Build using build_bg.py and GT assets."""
import build_bg as b
from build_bg import (Image,ImageOps,ImageDraw,DEST,W,H,N,rng,choice,rand,gt,rgbmap,
                      pos,rect,oval,line,tile,arc,poly,ramp,cast,blink,light,spot,emit,X,Y)
from math import sin,cos,pi
import numpy as np
rng.seed(41722)
glares=[]
def radiance(x,y,w,h,col):
    glares.append((x,y,w,h,col))
def lamp(x,y,big=1,warm=1):
    r=3+big*2
    rect(x-2,y-12,x+2,y-4,'190e1c')
    oval(x-r-1,y-r-1,x+r+1,y+r+1,'f37d30' if warm else '786a9d')
    if warm:
        oval(x-r+2,y-r+2,x+r-2,y+r-2,choice(['ffdf80','fff4bd','ffcd6a']))
        radiance(x,y,r*3.7,r*3.7,(79,33,4))
        radiance(x,y,r*7,r*7,(41,11,3))
    else:
        oval(x-r+2,y-r+2,x+r-2,y+r-2,'a2b6db')
        radiance(x,y,r*5,r*5,(33,39,53))
def lights(x,y,x2,y2,sag,count,scale=1):
    pts=arc(x,y,x2,y2,sag,'190f22',3 if scale==0 else 5)
    for i in range(count):
        u,v=pts[round((i+.5)*64/count)]
        lamp(u,v+12,scale,rand(1,12)!=1)
def stars():
    b.begin()
    cast(ramp(Y,[(-135,'0c0d22'),(36,'171737'),(217,'343565'),(370,'58416e'),(514,'b05b68'),(622,'fd9855'),(743,'331628')]),255)
    light([(1050,110,400,280,(0,10,28)),(340,312,290,260,(27,3,3))])
    for i in range(467):
        x=rand(-175,1617)
        y=rand(-124,474)
        col=choice(['59508b','545583','706491','8675a0','8b8fad','da9a8b'])
        blink(x,y,col)
        if rand(0,25)==0:
            line([(x-3,y),(x+3,y)],'daa6ad')
            line([(x,y-6),(x,y+6)],'dfacb5')
            blink(x,y,'fff1d3')
            radiance(x,y,16,16,(51,24,17))
    # A small, gently lit moon over the right skyline.
    moon=rgbmap(gt('moon'),[(0,'786f97'),(132,'7677a2'),(232,'c5bfd0'),(255,'eee2dc')])
    tile(moon,968,74,84,84)
    light([(1010,115,95,95,(34,31,24)),(1010,115,42,42,(34,25,16))])
    # Flows of soft violet clouds converging on the horizon.
    for xx,yy,w,h,k in [(-352,153,1021,86,33),(-72,268,804,94,29),(768,206,1200,119,22),(524,315,908,77,36)]:
        a=ImageOps.flip(gt('city_clouds3'))
        tmp=np.asarray(a.getchannel('A'),dtype='f')/255
        soft=np.minimum(1,np.sin(np.linspace(0,pi,a.width))*4)*np.linspace(1,0,a.height)[:,None]
        mask=Image.fromarray((tmp*k*soft).astype('uint8'))
        cloud=Image.new('RGBA',a.size,(242,128,171))
        cloud.putalpha(mask)
        tile(cloud,xx,yy,w,h)
    # Skyline from the Growtopia Superhero and City weather.
    for x,y,w,h,flip in [(-243,221,960,440,True),(401,313,786,332,False),(918,122,872,544,True)]:
        a=rgbmap(gt('su_skyline1'),[(0,'392748'),(68,'4d385d'),(112,'674569'),(160,'b86f73')])
        tile(a,x,y,w,h,flip)
    for x,y,w,h,flip in [(-178,144,789,532,True),(554,338,616,401,True),(872,194,836,552,False)]:
        a=rgbmap(gt('city_skyline'),[(0,'2b2246'),(17,'352445'),(170,'875376')])
        tile(a,x,y,w,h,flip)
    for x,top,wid in [(-53,350,81),(83,287,71),(244,410,136),(297,356,71),(387,481,74),(474,459,89),(540,505,86),(647,488,61),(773,537,144),(926,420,66),(1014,343,57),(1076,466,99),(1214,378,98),(1317,247,99),(1452,358,187)]:
        rect(x,top,x+wid,682,'17192e')
        rect(x,top,x+wid,top+6,'432942')
        rect(x+wid-19,top+5,x+wid,645,'16152b')
        rect(x+11,top-rand(4,24),x+wid-21,top,'201b33')
        rod=top-rand(26,81)
        rect(x+15,rod,x+17,top,'18172e')
        blink(x+15,rod,'f0684a')
        radiance(x+15,rod,15,16,(45,8,4))
        for xx in range(x+8,x+wid-13,15):
            for yy in range(top+16,676,22):
                if rand(0,5)<2:
                    rect(xx,yy,xx+rand(4,7),yy+6,choice(['513a58','76516a','c97253','664260','453759','4f4765']))
    # Distant broadcast mast.
    for x,y,size in [(399,190,308),(1158,262,244)]:
        for u in range(7):
            ya=y+u*size/7
            yb=y+(u+1)*size/7
            a,d=u*u*.56+3,(u+1)**2*.56+3
            line([(x-a,ya),(x+d,yb),(x-d,yb),(x+a,ya)],'261b35')
            for s in [-1,1]:line([(x+s*a,ya),(x+s*d,yb)],'16152a',5)
        rect(x-2,y-47,x+2,y,'19132a')
        rect(x-14,y+56,x+14,y+60,'21142c')
        for dx,dy in [(0,-48),(0,0),(-10,59),(11,59),(-16,156),(16,156)]:
            blink(x+dx,y+dy,'ff624c')
            radiance(x+dx,y+dy,13,15,(73,14,9))
    for j in range(183):
        x,y=rand(-180,1620),rand(534,623)
        r=rand(40,110)
        a=rgbmap(gt(192),[(0,'0f1224'),(75,'111429'),(135,'201833'),(222,'2d1d37')])
        tile(a,x-r//2,y,r,r)
    rect(-180,606,1620,712,'111126')
    light([(720,562,1352,93,(47,10,7)),(984,491,293,175,(27,7,3)),(321,537,256,122,(38,11,10))]+glares)
    glares.clear()
    b.layer.resize((1800,1350),N).save(DEST/'reverse_sky.png')
def paving():
    rect(-180,687,1620,1215,'130f23')
    col=np.asarray(b.layer,dtype='f')[:,:,:3].copy()
    floor=ramp(Y,[(687,'26192b'),(755,'322135'),(839,'2f2033'),(1009,'3d2532'),(1214,'5d2d32')])
    cast(np.where(Y[:,:,None]>=687,floor,col))
    levels=[687,699,714,733,761,802,856,936,1045,1194,1403]
    for i,(yt,yb) in enumerate(zip(levels,levels[1:])):
        line([(-180,yt),(1620,yt)],'181327')
        for j in range(-34,35):
            r=(j+.5*(i%2))*.73
            x1=720+(yt-640)*r
            x2=720+(yb-640)*r
            line([(x1,yt),(x2,yb)],'1b1224',3 if i<8 else 6)
            if rand(0,3)!=1:line([(x1+7,yt+3),(x1+rand(10,31),yt+3)],'53303c')
    for i in range(1358):
        x,y=rand(-180,1620),rand(689,1215)
        l=rand(2,round((y-602)/19))
        line([(x,y),(x+l,y)],choice(['221729','432736','2a192a','2a1d35','231327']))
    for x in [140,201,288,1248,1327]:
        for i in range(112):
            a=rand(-64,64)
            y=rand(783,1174-abs(a)*3)
            xb=x+a+(x-720)*(y-780)/1387
            line([(xb,y),(xb+rand(4,31),y)],choice(['714033','442135','683439','9c4c30','67463b']))
    for i in range(146):
        x,y=rand(-144,1546),rand(733,1215)
        sz=rand(2,9)
        c=choice(['ba6842','7c3837','8f3c42','544364','77394b','726694','603b4e','576590'])
        line([(x,y+sz),(x+sz,y+sz)],'181022',5)
        poly([(x,y),(x+sz,y-3),(x+sz-2,y+sz-3),(x-3,y+sz)],c)
    light([(710,1177,840,341,(28,7,2)),(182,902,204,329,(31,10,1)),(1272,906,215,241,(35,8,2))])
def rear_fence():
    for x in range(-180,1620,87):
        a=rgbmap(gt(4492),[(0,'111124'),(133,'39253c'),(208,'613546')])
        tile(a,x,595,87,93)
    for y in [592,675]:
        rect(-180,y,1620,y+8,'100f21')
        rect(-180,y,1620,y+2,'9c513e' if y<610 else '4c2738')
    for x in range(-168,1620,185):
        rect(x-4,586,x+5,699,'100d1d')
        rect(x-3,584,x+5,585,'df7441')
        rect(x-15,689,x+14,698,'120d1d')
        lights(x,585,x+185,585,30,6,0)
    for x in range(257,1460,240):
        rect(x-7,475,x+5,687,'141121')
        rect(x-2,474,x+1,657,'6d3738')
        rect(x-21,671,x+20,690,'12101d')
        lamp(x,468,2)
    for x in range(257,1370,240):
        lights(x,486,x+240,486,55,7,0)
    for x in [347,1085]:
        tile(rgbmap(gt(992),[(0,'100e1c'),(70,'3f2331'),(132,'b95325'),(189,'ffd371'),(254,'fff5cb')]),x-63,393,126,134)
        rect(x-5,512,x+5,713,'140e1d')
        rect(x-14,693,x+14,715,'18111e')
        radiance(x,425,84,94,(61,24,6))
        radiance(x,424,36,40,(77,37,5))
    light(glares)
    glares.clear()

def stall(x,w,y,flip):
    left=x
    right=x+w
    oval(x-80,748,right+81,825,'150e1e')
    rect(left,y+23,right,771,'431a28')
    rect(left+13,y+24,right-14,652,'5a2228')
    for j in range(x+19,right-19,19):
        rect(j,y+10,j+4,648,'3c1b27')
    for ry in (y+150,y+223):
        rect(x+20,ry-7,right-20,ry+5,'2b111d')
        rect(x+20,ry-7,right-20,ry-4,'a64c30')
        for xx in range(x+26,right-41,42):
            a=gt(choice([676,2734,2758,4256,968] if not flip else [2734,2734,676,6310]))
            a=Image.fromarray(np.clip(np.asarray(a,dtype='f')*[.71,.49,.43,1],0,255).astype('uint8'))
            tile(a,xx,ry-37,33,31)
    for xx in [x,x+w-14]:
        rect(xx,y+30,xx+14,781,'2d1524')
        rect(xx+4,y+29,xx+7,763,'894033')
    rect(x-9,632,right+11,786,'281524')
    for xx in range(x,right-35,49):
        a=rgbmap(gt(52),[(70,'251222'),(110,'4e2030'),(140,'662637')])
        tile(a,xx,645,49,123)
    for yy in (632,763):
        rect(x-17,yy,right+17,yy+19,'291322')
        rect(x-15,yy,right+14,yy+5,'9e4531')
    for j in range(10):
        a=x+j*w/10
        c=choice(['ba743e','b7824f']) if j%2 else ('953237' if not flip else '234961')
        poly([(a,y),(a+w*.1,y),(a+w*.1+7,y+47),(a-6,y+47)],c)
        rect(a-4,y+41,a+w*.1-5,y+67,c)
        rect(a-3,y+65,a+w*.1-6,y+68,'b87550')
    rect(x-11,y-9,right+9,y,'3a1625')
    rect(x-13,y-9,right+15,y-6,'e28a42')
    lights(x-5,y+68,x+w+3,y+69,26,9,1)
    xx=left+26 if flip else right-26
    tile(rgbmap(gt(1054),[(41,'50142a'),(67,'b63322'),(105,'ff6730'),(145,'ffac4a')]),xx-35,y+85,70,99)
    radiance(xx,y+136,54,66,(77,24,1))
    radiance(x+w/2,y+91,213,102,(44,15,2))
    for xx,yy,k in [(xx-18,702,376),(xx+48 if flip else xx-75,711,606)]:
        a=rgbmap(gt(k),[(60,'1d1021'),(84,'42202d'),(126,'763531'),(155,'8e5342'),(205,'87514f')])
        tile(a,xx,yy,94,94)
def stalls():
    for xx in [195,1278]:
        rect(xx-9,132,xx+7,765,'18101c')
        rect(xx-7,133,xx-4,458,'924033')
        for yy in (151,183,321):
            rect(xx-14,yy,xx+12,yy+6,'100f1c')
        lamp(xx,127,2)
    lights(-232,-12,195,157,107,8,2)
    lights(195,160,496,490,92,9,1)
    lights(1278,156,1649,-39,152,8,2)
    lights(978,485,1278,171,70,9,1)
    stall(-145,410,332,False)
    stall(1187,400,346,True)
    light(glares)
def run():
    stars()
    paving()
    rear_fence()
    stalls()
    assert b.layer.getchannel('A').getextrema()==(255,255)
    emit('reverse')
    b.plates['reverse'].crop((180,135,1620,1215)).resize((960,720),Image.Resampling.LANCZOS).save(DEST/'reverse_preview.png')
if __name__=='__main__':run()
