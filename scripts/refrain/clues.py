from theatre import *
# Print graphics. Only rank and suit markings on physical props, no titles or captions.
COL=[(.94,.17,.34),(.94,.21,.19),(.75,.32,1.),(.406,.37,.97),(.993,.665,.198),(.37,.473,.843),(.317,.794,.987),(.521,.17,.793),(.997,.48,.709),(.629,.893,.253)]
def black(t,p,which=0):
 d=1 if which==0 else -1
 setcam(598,346,1.16-.22*ease(p),d*(.128-.246*p))
 draw('paper',600,330,1960,1099,c=(.285,.196,.298))
 clock(600,338,892,t*1.43,.06,1.11)
 draw('blackborder',600,329,1332,696,-.13)
 for side in (1,-1):
    for q in range(3):
        card((q+which*3)%10,600+side*(332+140*q),368+242*sin(q*1.86+t),294,side*(.22+.21*q+sin(t)*.258),t*2+q,.87)
    draw('shadow',600+side*611,333,770,1272,c=.25,op=.885)
 ids=([5,9,3,4,7,6,8,1,2,0] if which==0 else [2,7,8,4,5,0,1,6,3,9])
 for q,i in enumerate(ids[:5]):
    x=172+207*q
    actor(i,x,341-59*sin(q*pi/4),5.07,t,1 if q<2 else -1,arm=1.33,shade=.828,mode=1,anchor=False,tilt=.077*(q-2),prop='card' if q%2 else None)
 draw('shadow',600,525,1867,840,op=.97)
 for q,i in enumerate(ids[5:9]):
    x=580+(-1 if q<2 else 1)*(462 if q in (0,3) else 276)
    side=1 if q<2 else -1
    y=659 if q in (0,3) else 612
    h=6.22 if q in (0,3) else 7.38
    actor(i,x,y,h,t,side,tilt=-side*.144,arm=1.13+sin(5*p),other=.51,nod=sin(p*4.82),shade=.875,mode=1,anchor=False)
 light(600,391,775,.56,'fff2db')
 i=ids[-1]
 actor(i,605,687,10.38,t,d,tilt=.082*d-.138*d*sm(p),arm=.72+1.08*ease(p),nod=.6*sin(6*p),prop='card',anchor=False,mode=4,shade=1.44)
 actor(i,600,686,10.38,t,d,tilt=.082*d-.138*d*sm(p),arm=.72+1.08*ease(p),nod=.6*sin(6*p),prop='card',anchor=False,shade=1.03)
 setcam()
 if which==1:
    strip(t,460+346*ease(p*1.1),-.117,1.18,1.,1.03)
    strip(t,163-298*ease(p),.13,1.21,.81)
 fx.ink=.421;fx.satval=.514;fx.vign=.934;fx.expval=.911;fx.bloom=.72
 fx.spot=(.0,.0,.94,1.08);fx.soft=.17
 particles(t,.91,0,.41,force=.9,burst=sm(.91*p),foil=True)
def triple(t,p,a,b,c):
 # Three oblique spotlight cuts in the same field.
 setcam(600,339,1.02+.162*sm(p),-.114+.12*sm(p))
 draw('paper',600,337,1703,1001,c=.37)
 for j,i in enumerate((a,b,c)):
    x=68+518*j+(p-.48)*(187 if j%2==0 else -195)
    draw('solid',x,364,442,1198,.154,c=.052)
    card(10,x,335,483,.154,.13,.86)
    actor(i,x,879,23,t,-1 if j==2 else 1,tilt=-.18+.19*j,mode=3,arm=.36+1.24*sm(p),other=.43,anchor=False,shade=.696+.154*bump(p-.4,.29))
 for x in [347,852]:draw('solid',x,360,16,1162,.154,c=.039)
 fx.ink=.4;fx.satval=.74;fx.expval=.77;fx.vign=.94
 fx.spot=(.119*sin(6*p),0.,1.01,1.69);fx.soft=.21
 particles(t,.53)
def table(t,p):
 # Perspective move into a clock dial with ten clues around the rim.
 setcam(600+166*(1.-ease(p*3)),318+52*p,1.276-.568*ease(2.82*p)+.044*sin(p*pi)+.156*sm(p),-.75+.499*ease(p*1.61)+.22*sm(p))
 draw('check',600,337,2442,None,.72,c=.778)
 draw('shadow',634,399,1412,1283,op=.96)
 draw('clock',600,336,877,None,-t*.285,.589)
 draw('shadow',600,336,1466,1424,op=.94)
 for j in range(10):
    th=j*pi/5+1.17*p
    radius=314+90*(1.-ease(2.52*p))
    x=600+sin(th)*radius;y=336-cos(th)*radius
    draw('shadow',x+13,y+20,276,280,th)
    card(j,x,y,112,th+.116*sin(5*j+p*4),rot=pi*(1.-step(.017*j,.2+.017*j,p)),c=1.06)
 draw('shadow',605,331,701,555)
 draw('note',600,337,415,None,.041,1.,op=step(.23,.42,p))
 draw('seal',600,337-199*sm(p),418,None,.091-.21*p,1.,op=1.-step(.23,.42,p))
 setcam()
 # A narrow diagonal sweep of light catches the seal.
 light(198+759*sm(p),315,244,.257,'fff2db',1796,-.49)
 fx.vign=1.01;fx.bloom=.37;fx.satval=.61;fx.expval=.954
 particles(t,.65,0,.87)
def dossier(t,p,i):
 d=1 if i%2==0 else -1
 x=600+d*(252+138*(1.-pop(1.2*p)))
 c=COL[i];punch=1-ease(3.3*p)
 setcam(600-36*d+73*p*d,332,1.0+.11*sm(p)+.14*punch,(-.12+.139*p)*d)
 draw('solid',600,337,1900,1304,c=tuple(ch*.362 for ch in c))
 draw('paper',600,348,1662,None,-.23*d,c=c,op=.89)
 draw('check',598-671*d,338,819,None,.5,c=c,op=.91)
 clock(600+346*d,288,882,t,.212*d,.631)
 draw('solid',600,135,2228,176,d*.134,c=.049)
 draw('solid',600,502,2228,143,-d*.238,c=.033)
 for j in range(8):
    draw('solid',600,383+14*j,2215,2,d*.12,c=.071)
    if j%2==0:draw('solid',600,551+9*j,2215,2,-d*.238,c=c)
 draw('shadow',600,331,1344,1333)
 # Scattered light from the actor's colour on the back of the card stock.
 draw('fff2db',600+d*247,281,838,994,c=tuple(v*1.7 for v in c),op=.64)
 for j in range(4):
    draw('solid',614+d*(371+82*j),344,18+6*j,1383,d*.56,c=c,op=.65)
 X=600-d*(275-24*sm(p))
 card(10,X-93*d,355,407,d*(.22-.08*p),.24,.81)
 card(i,X,342,384,d*(-.113+.186*p),pi*(1.-ease(3.68*p))+.081,c=.979)
 draw('shadow',x,352,1022,1062,op=.96)
 # The highlight sweeps across the suit, then onto the hand.
 light(X,82+504*ease(p*.88),445,.281,'fff2db',137,-.19*d)
 key(X-80*d,-76,1.51,t)
 h=13.66+2.26*sm(p)
 y=384+20.2*h
 sgn=-d
 g=(.32,1.46,.8,.75,1.07,.76,1.12,1.72,.19,1.43)[i]+(.8,.41,1.4,.65,-.51,1.51,.83,.63,.17,.59)[i]*pop(1.64*p)
 for off,mode,shade in [(18,4,.027),(8,4,1.49),(0,1,1.052)]:
    actor(i,x+d*off,y,h,t,sgn,tilt=d*(.152-.143*step(0.,.88,p)),mode=mode,arm=g,other=.26+(i%3)*.53*sm(p),nod=-.51+.96*ease(1.112*p),anchor=False,shade=shade,gust=1.16,expression=-1)
 setcam()
 draw('blackborder',600,337.5,1240,713,c=.81,op=.91)
 draw('star',x+70*d,89+41*sm(p),159*(1.09-p),None,p*.72,1.62,op=.86)
 fx.ink=.38;fx.satval=.06;fx.vign=.46;fx.expval=.963;fx.bloom=.41
 fx.streak=.121*punch;fx.flash=.16*punch
 particles(t,.72,-149*p*d,.41,(X,329),.72,p,True)
def circle(t,p):
 setcam(600-25*sm(p),339,1.038+.078*sm(p),.18-.31*sm(p))
 clock(600,334,829,t*1.54,.127,1.06)
 for j in range(10):
    th=j*pi/5+.45*p
    card(j,600+sin(th)*313,329-cos(th)*313,108,th,rot=p*6.28+2*j,c=.469)
 actor(0,629+18*sm(p),509,6.94,t,-1,tilt=-.06+.103*sm(p),arm=.71+1.47*sm(p),mode=2,anchor=False,prop='lock')
 fx.spot=(0.,0.,.397+.163*sm(p),1.)
 fx.soft=.185;fx.ink=.24;fx.satval=.51;fx.expval=.796
 particles(t,.614,-56,.9)
def iris(t,p):
 setcam(600+74*sm(p),335,1.28-.29*sm(p),.017)
 clock(600,337,1877,t,.66,.59)
 actor(6,550,1349,38.85,t,1,tilt=.04-.11*sm(p),anchor=False,nod=sin(5*p)*.34,expression=1 if p<.19 else 0)
 fx.spot=(0.,0.,1.076,5.85-2.38*sm(p))
 fx.soft=.15;fx.expval=.87;fx.satval=.39
 particles(t,.54,72)
def finale(t,p):
 # The same light that reveals the stolen lock extinguishes the iris.
 setcam(600,333,1.39-.394*ease(p*1.53),-.31+.38*sm(p))
 draw('check',600,332,1934,None,.57*t,c=.46)
 clock(600,337,924,t*1.4,.073,1.04)
 for j in range(10):
    a=j*.6283+.28+1.71*ease(p)
    card(j,600+sin(a)*329,337-cos(a)*329,162,a,rot=pi*sm(2*p),c=.82)
 draw('shadow',600,374,1003,914)
 draw('dl',600,337,184+43*sm(p),None,.29-.34*pop(1.5*p),c=.83)
 blade(527+126*sm(1.4*p),277,151+117*p,p*2,.68*(1-sm(p)))
 particles(t,1.,0,5*p,(600,340),.86,p,True)
 fx.spot=(0.,0.,1.41*(1.-step(.41,.96,p))+.002,1.)
 fx.soft=.086;fx.grade=(1.,1.,1.,1.-step(.79,.99,p))
 fx.vign=.79
