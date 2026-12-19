"""Cut and rehousing the GT Drumkit, Flashlight and Olde Timey Radio on a pixel grid."""
from palette import *
def make_mic():
    # Radio grille, dark chrome rim, GT flashlight barrel and a small wrap around the ferrule.
    out=blank(22,52)
    barrel=ramp(cut('Flashlight').crop((0,2,5,5)).transpose(Image.Transpose.ROTATE_270),
        '0e0d1b 222035 5f627b 878a96').resize((10,29),0)
    out.alpha_composite(barrel,(6,19))
    grille=ramp(native('Olde Timey Radio').crop((10,8,13,15)),
        '27273d 424254 66697a a6a9af')
    c=ImageDraw.Draw(out)
    for y in range(21):
        side=[7,5,4,3,2,2,1,1,1,1,1,1,1,1,1,2,2,3,4,5,6][y]
        for x in range(side,22-side):
            nx=(x-10.5)/10;ny=(y-10)/10
            key=max(0,1.-((nx+.41)**2+(ny+.47)**2)*.54)
            g=grille.getpixel((x%3,y%7))[0]
            l=(.29+.71*key)*(.96+.08*sin(y*1.3))*(.75+.29*((x+y)%2))
            col=np.array([124,138,159])*(.67+g/290)*l
            if x==side or x==21-side or y in (0,20):col=(28,25,40)
            elif x<=side+2 and y<12 or y==1:col=(206,202,184)
            elif y==9:col=(37,34,50)
            elif y==10:col=np.array([188,193,195])*(.38+.62*key)
            elif y==11:col=(39,36,53)
            c.point((x,y),tuple(map(int,col)))
    for y,w,tint in [(20,6,'#201c2b'),(21,6,'#ad9a85'),(22,6,'#282334'),(24,5,'#823646'),(25,5,'#471822'),(46,5,'#141222'),(47,4,'#937968'),(48,3,'#241b2d'),(49,2,'#100e1d'),(50,2,'#292435')]:
        c.line((11-w,y,10+w,y),tint)
    c.line((8,26,8,43),'#646478')
    c.line((7,26,7,43),'#3c3853')
    c.line((10,27,10,30),'#24202c')
    # Let the barrel protrude a little beyond the clenched sprite hand.
    long=blank(22,60)
    long.alpha_composite(out.crop((0,0,22,26)))
    long.alpha_composite(out.crop((0,26,22,46)).resize((22,28),0),(0,26))
    long.alpha_composite(out.crop((0,46,22,52)),(0,54))
    return long
def kit():
    src=native("Drumkit")
    core=src.crop((0,17,32,32));a=np.asarray(core).copy()
    a[0:3,22:,:]=0
    a[0:2,19:22]=0
    rgbv=a[:,:,:3].astype(float)
    shell=np.array(ramp(Image.fromarray(a),'100f20 34172d 592033 91373b dc8265 f7ca89'))
    # Leave the GT badge printed on a dark, slightly convex bass head.
    for y,x in zip(*np.where(a[:,:,3]>100)):
        r=hypot((x-15.5)/7,(y-7.2)/7.2)
        if r<1.02:
            R,G,B=rgbv[y,x]
            if G>R*1.12 and R<100:color=np.array([222,201,167])
            elif G>R*1.12:color=np.array([78,62,74])
            elif R>160 and B>105:color=np.array([47,44,62])*(1.06+.25*cos(x*.42+y*.17)-r*.42)
            else:color=np.array([171,125,94])*(.41+R/440)
            shell[y,x,:3]=color.astype('uint8')
        elif y>=10 or (x==29 and y<3):
            shell[y,x,:3]=np.array([157,153,163])*(.3+.5*rgbv[y,x].mean()/255)
        elif y<10:
            shell[y,x,:3]=np.array([152,64,71])*(.34+.73*rgbv[y,x,0]/255)
    body=Image.fromarray(shell).resize((128,60),0)
    d=ImageDraw.Draw(body)
    # Chrome rims and lugs are part of the shell and follow the same stage lighting.
    for x1,x2,y,h in [(0,39,0,39),(87,123,12,31)]:
        for dy in (0,h-4):
            d.rectangle((x1,y+dy,x2,y+dy+4),'#18162a')
            d.line((x1,y+dy+1,x2,y+dy+1),'#bea788',2)
            d.line((x1+7,y+dy+1,x1+15,y+dy+1),'#ffefbc')
        for i in (4,17,31):
            d.rectangle((x1+i,y+4,x1+i+2,y+h-5),'#27172a')
            d.line((x1+i,y+6,x1+i,y+h-9),'#968591')
            d.rectangle((x1+i-1,y+6,x1+i+3,y+9),'#d6a974')
    for n in range(10):
        x,y=round(63+27*cos(n*pi/5)),round(30+27*sin(n*pi/5))
        d.rectangle((x-1,y-1,x+1,y+1),'#cab49a')
    d.ellipse((34,1,92,59),outline='#957560',width=2)
    d.ellipse((37,4,89,56),outline='#18182a',width=1)
    cym=ramp(src.crop((22,7,31,11)), '221935 704127 b57938 ffee99')
    cym=cym.resize((45,15),0)
    dc=ImageDraw.Draw(cym)
    dc.line((13,3,35,3),'#f7da9f',2);dc.rectangle((20,0,23,4),'#302138')
    # The small tilted tom is on its own pivot.
    tom=body.crop((0,0,39,39)).resize((46,27),0)
    d=ImageDraw.Draw(tom)
    d.rectangle((0,0,45,4),'#ccb194')
    d.line((2,2,44,2),'#f2d3ac')
    d.line((0,25,45,25),'#665563')
    return body,cym,tom
