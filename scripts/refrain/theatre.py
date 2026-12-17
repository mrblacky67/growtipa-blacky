from motion import *
blue=[(.21,.11,.34),(.36,.13,.21),(.15,.12,.30),(.117,.105,.168)]
def background(t,x=600,y=0,k=1,detail=0,lightness=1.,ring=False):
 if ring:
    for sign in [-1,1]:
        clock(600+sign*584-(x-600)*.22,196,642,t*sign*.82,.27*sign,.249,1.65)
        clock(600+sign*404,32,883,-t*.48,-.23*sign,.185,2.16)
    light(600,232,982,.51,'ffbd76',801)
 else:
    draw('hall',x,y+204,1667*k,878*k,c=(.445*lightness,.366*lightness,.512*lightness),blur=1.39+detail)
    clock(x,y+91,682*k,t*.87,0,.612*lightness,1.14+detail)
    for d in (-1,1):
        light(x+d*469*k,y+170,349,.298,'ffbd76',512)
        draw('shadow',x+d*379*k,502,708,622,op=.81)
    light(x,y-35,1123,.513,'fff2db',984)
 for d in (-1,1):
    for j in range(3):
        angle=(.43+j*.14)*d+.056*sin(t*1.8)
        light(x-217*angle,y+120,100+68*j,.086,'fff2db',1004,angle)
 light(x,y+25,762,.59,'ffbd76',1188,.2)
def strip(t,y=614,ang=-.18,s=1,c=.73,blur=0):
 draw('tape',612+93*sin(t*2.21),y,1910*s,79*s,ang,c,1.,blur=blur)
def lineup(ring=False):
 # (actor, x, depth, native scale), gap around the lead is reserved for the outstretched hand.
 return [(5,-490,181,4.29),(6,-297,265,4.44),(7,-96,339,4.49),(9,146,272,4.24),(3,399,192,4.61),
         (8,-399,-104,4.41),(2,-213,-117,4.52),(0,-20,-219,5.27),(4,204,-109,4.43),(1,392,-103,4.38)]
def grouping(f,p,style):
 t=f/24;ring=style==2
 if style==0:
    cam=Camera(1470-229*ease(p),.358+.095*p,-.096+.168*p,-.105+.161*sm(p),108,13-39*sm(p),1055,356)
 elif style==1:
    cam=Camera(1271+178*p,.695-.192*ease(p),.145-.32*sm(p),.144-.247*p,89,18-43*p,1151,342)
 elif style==2:
    cam=Camera(2280-929*ease(p),.421+.114*p,.23-.49*p,-.063+.27*p,110,-13,1087,307)
 elif style==3:
    cam=Camera(1180+178*p,.595-.155*ease(p),-.219+.379*p,-.179+.292*p,86,41-65*p,1110,345)
 else:
    cam=Camera(1458-238*ease(p),.48-.076*p,.018+.028*sin(t),.015*sin(t),98,0,1030,377)
 cam.bank()
 xx=600-cam.b[0]*553
 background(t,xx,0,1.09 if not ring else 1,0,.86,ring)
 if style==4:clock(600,260,841,t,0,1.07)
 if style in (1,3):
    strip(t,93,.087,.78,.53,1.41)
    strip(-t,113,-.135,.72,.38,1.55)
 cam.ground(t,ring)
 falling(t,0,n=27,off=-105*p)
 key(xx,-85,1.07,t)
 players=lineup(ring)
 for row in range(2):
    group=players[row*5:row*5+5]
    for i,x,z,s in group:
        x1,y1,k=cam.project(x,0,z)
        contact(i,x1,y1,s*k,-1 if x>0 else 1,xx,.97)
    for i,x,z,s in group:
        x1,y1,k=cam.project(x,0,z)
        delay=-.15*(abs(x)/390)+.01*(i%3)
        respond=sm((p+delay)*2.35)
        anim=sin(2.21*t+.754*i)
        arm=.18+.16*(i%3)+respond*(.73+.84*anim)+.28*bump(p-.26-delay,.18)
        if i==0:arm=1.04+.59*respond+.28*sin(t*3.16)
        actor(i,x1,y1,s*k,t,-1 if x>0 else 1,0,arm,.28+.53*osc(4*t+i),nod=.64*anim-.48*respond,look=anim,prop=('lock' if f<90 else 'card') if i==0 else ('card' if i in (1,5,7) else None),shade=(.787 if row==0 else .964),soft=1.09 if row==0 else .23,gust=.8*anim)
    if row==0:
        light(xx,157,834,.45,'ffbd76',510)
        falling(t,1,n=6,off=-491*p)
 light(xx,0,532,.38,'fff2db',701)
 fx.lite=((xx-600)/674,-.457,.248)
 fx.satval=.34;fx.vign=.88;fx.bloom=.59;fx.expval=.94
 if style==4:
    fx.spot=(.0,.0,.977,1.19);fx.soft=.26;fx.ink=.494;fx.satval=.58
 if style==2:
    fx.spot=(0,0,.25+1.081*ease(1.82*p),1.);fx.soft=.33
 setcam()
 if style==0:strip(t,741-262*sm((p-.62)/.38),-.277,1.56,.35,2.81)
 if style==1:strip(t,485+306*ease(p*2.1),-.17,1.43,.48,2.11)
 falling(t,2,11,off=-375*p,dim=.8)
 particles(t,.97,-289*p,sin(t)*.36,force=1. if style==3 else 0.,burst=sm(p*1.14),foil=True)
def line(t,sec,ids,tempo=1):
 n=len(ids)
 # A fast traverse at the sides, briefly settle when the singer reaches the middle.
 q=(.13*sm(sec)+.87*sec)*(n-1)
 q-=.115*sin(2*pi*q)
 roll=.145*sin(3.55*sec-.9)
 setcam(600,355,1.04+.156*osc(sec*5.16-1.),roll)
 bgx=689-236*sec
 background(t,bgx,47,1.44,1.47,.75)
 draw('floor',600,614,2000,445,c=.59,blur=1.93)
 for k in range(6):
    i=(k*3+6)%10
    x=96+249*k-195*sec
    contact(i,x,488,4.8,1,bgx,.7)
    actor(i,x,488,4.8,t,1 if x<570 else -1,nod=sin(t*3+k)*.5,arm=1.1,shade=.487,soft=2.8)
 light(bgx,176,979,.76,'ffbd76',841)
 light(bgx,47,776,.64,'fff2db')
 falling(t,0,n=32,off=-533*q)
 key(bgx,2,1.28,t)
 for j,i in enumerate(ids):
    d=j-q
    if abs(d)>2.35:continue
    x=599+582*d
    turn=1.54*d
    side=-1 if (j+tempo)%2 else 1
    h=12.64+1.51*bump(d,.73)+1.51*osc(i*1.1)
    y=380+h*19.82-66*osc(t*4.76+j*1.2)
    tilt=-.231*tanh(d)+.083*side*cos(t*3.63+j*.73)
    arm=.29+1.24*bump(d-.08,.54)+.48*sin(t*4+i)
    actor(i,x,y,h,t,side,tilt,arm,.68+.53*sin(t*2.48+j),nod=sin(4.22*t+.46*i)-.67*tanh(d),look=turn,prop='card' if i in (8,4,5) else 'lock' if i==0 else None,soft=max(.0,(abs(d)-.45)*2.8),anchor=False,gust=.74,stretch=1.13)
 setcam()
 falling(t,1,n=13,off=-382*q)
 falling(t,2,n=9,off=-398*q)
 fx.vign=.77;fx.expval=.946;fx.bloom=.563;fx.satval=.282
 fx.lite=((bgx-600)/671,-.41,.246)
 particles(t,.83,-436*q,.39,force=.79,burst=sm(sec*1.41))
def wheel(t,p):
 setcam(600,337,1.49-.61*ease(1.51*p)+.16*p,.386-.517*sm(p))
 clock(600,337,931,t*.73,.1,1.07)
 for j in range(10):
    th=j*pi/5+.68*p-.071
    x=600+sin(th)*324;y=337-cos(th)*324
    actor(j,x,y,3.86,t,1,th+pi,arm=.9,other=.51,anchor=False,shade=.891)
    card(j,600+sin(th)*337,337-cos(th)*337,95,th+.095,rot=j*.71+p*4.91,c=.87)
 draw('dl',600,337,117,None,-.18+.45*p,.74)
 blade(630,301,90,t)
 fx.ink=.51;fx.vign=.87;fx.satval=.53
 fx.spot=(0,0,.47+.227*ease(p*2.3),1.)
 fx.soft=.23;fx.expval=.919
 particles(t,.7,0,p*1.91,force=1,burst=.77*p)
def face(t,p,i,prop='card',di=1,clip=False,throw=False):
 setcam(600+68*di*(.5-p),339,1.02+.11*ease(p),-.163*di+.26*p*di)
 background(t,600-240*di,16,1.42,2.23,.686)
 falling(t,0,n=21)
 key(600-428*di,0,1.25,t)
 h=16.17+1.62*sm(p)+1.17*bump(p-.27,.11)
 x=533+di*(-58+61*ease(1.36*p))
 rel=step(.565,1.,p) if throw else 0.
 x-=di*223*rel
 movement=.52+1.19*pop(p)+.21*sin(7*p)-.62*bump(.419-p,.118)+.936*bump(p-.66,.13)-.94*step(.72,.94,p)
 actor(i,x,340+h*20.2,h,t,di,.196*di*(.39-p),arm=movement,other=.63,nod=sin(4.68*p)*.69,look=1 if p>.44 else -1,prop=prop,anchor=False,gust=1.14,stretch=1.1,release=rel,aim=(652.,340.))
 fx.vign=.853;fx.satval=.251;fx.expval=.926
 if clip:
    fx.ink=.57;fx.spot=(0,0,1.05,1.38)
 setcam()
 particles(t,.82,-176*p,.36,(914 if throw else 276,324),force=.87,burst=sm(p*1.5),foil=True)
 if rel>.002:particles(t,.27,0,.85,(909-285*rel,228-79*sin(rel*pi)),.65,rel,False)
