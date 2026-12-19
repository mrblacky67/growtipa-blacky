from venue import *
import venue as v
# The lanes leave an uninterrupted line of sight through row 3.
rng=random.Random(986)
fans=[]
for row in range(8):
 for n in range(-9,10):
    x=n*1.76+(.81 if row%2==0 else 0)+rng.uniform(-.2,.2)
    z=5.54+1.51*row+rng.uniform(-.28,.28)
    if row==3 and n==0:continue
    if row==3 and n==-1:x-=.36
    if row in (4,5) and abs(x)<1.82:x+=(1 if x>0 else -1)*1.21
    if row in (4,5) and (abs(n)>1 and abs(x)<3.9):continue
    fans.append((row,rng.randrange(5,len(looks)),x,z,rng.uniform(.041,.055),rng.random(),rng.random(),rng.random(),rng.random()))
# A staggered pair in the aisle. Rushia is drawn in the same depth order.
fans.extend([(4,21,.19,11.47,.043,.35,.6,.66,.27),(5,14,-.39,13.07,.048,.46,.86,.57,.49)])
fans.append((3,0,0.,10.07,.052,0.,0.,0.,0.))
fans.sort(key=lambda q:q[3])
dusts=np.random.default_rng(67).random((192,6))
def fansprite(i,x,y,s,t,d,j,r,ph,cc,bl,op=1,front=False,leaving=False):
 # The two arms finish the gesture at different times.
 a=.058*sin(3.4*t+ph*7)+d*.03
 y-=j*s
 def body():
    draw(('fan',i,0 if front else 15),x,y-24*s,48*s*d,48*s,a,cc,op,11,bl)
 if front:body()
 for side in (-1,1):
    k=side*d
    raisehand=min(1.05,max(0,r-.105)*(.91+.09*side))
    rot=-k*(.1+(2.46+.236*sin(t*6+ph*3+side))*raisehand)
    if leaving:rot=side*.65*sin(12*t+ph*9)
    ax,ay=pt(x,y-24*s,s*k*(7.8 if front else 6.31),s*11,a)
    # arm follows the shoulder pivot, with a clenched fist at the end
    dx=-sin(rot);dy=cos(rot)
    l=(10.2+3.6*raisehand)*s
    draw(('arm',i),ax+dx*l*.4,ay+dy*l*.4,5.7*s,l,rot,cc,op,11,bl)
    if r>.84 and side>0 and ph<.7 and not leaving:
        X=ax+.82*dx*l;Y=ay+.82*dy*l
        c=mix(v.A,v.B,ph);color=mix(c,(1,1,1),.42)
        # A raised glowstick projects beyond the silhouette, with a short native sleeve.
        line(X,Y,X+dx*s*13.8,Y+dy*s*13.8,2.13*s,color,.96*op,bl)
        with shine():halo(X+dx*s*6,Y+dy*s*6,8*s,27*s,c,.68*op,rot)
 if not front:body()
def drift(t,ph,k1,k2):
 delta=t-48.4
 start=ph*1.96+k2*.52
 p=step(start,start+3.1+k1*1.9,delta)
 return p,1-step(.39,.92,p)
def crowd(t,offset=0):
 if t>=55.6:return
 for row,i,x,z,s,ph,k1,k2,k3 in fans:
    if i==0:
        continue
    if z>T0()-.62 or (row>=1 and abs(x)<1.38):continue
    p,op=drift(t,ph,k1,k2)
    if op<.01:continue
    sign=1 if x>.23 else -1
    x+=sign*p*(6.9+5.8*k2)
    if t>49:z+=p*2
    if z>T0()-.69:continue
    ax,ay,m=locate(x,0,z);sz=s*m
    if ax<-26*sz or ax>1440+26*sz or ay-49*sz>1080 or m>1170:continue
    live=v.show
    u=(beat(t)*(1 if k1>.9 else .5)+.23*ph+.99*floor(k3*2.5)+.1*sin(ph*6+t))%1
    j=(max(0,sin(pi*u))**1.46)*(1.6+6.2*k2)*live*(.6+.4*sin(t*3.5*k3+ph*6))
    r=(1.03+.36*sin(t*2+ph*4)+k2*.21)*live*(k3>.33)
    if p>.008:j=abs(sin(t*13+ph*6))*1.67
    brightness=(.71-.042*row)*(.97+.15*sin(k3*6+t))*(.77+.2*live)
    c=mult(mix((.43,.44,.7),mix((.94,.76,.82),v.A,.32),v.vol),brightness)
    bl=max(0,min(4.,(m-178)*.008))
    if ay<1110:shadow(ax,ay,m*s,op)
    fansprite(i,ax,ay,sz,t,sign,j,r,ph,c,bl,op,False,p>.008)
def T0():return v.T[2]
def specks(t,power=1,num=104,confetti=0):
 with shine():
    for j,(x,y,z,p,q,k) in enumerate(dusts[:num]):
        X=((x+.008*t*(z+.2)+.003*sin(t*1.17+p*15))%1)*1660-110
        Y=((y+(.021+q*.04)*t-.031*sin(.28*t+z*6))%1)*1320-120
        w=1.6+4.*z**3+32*k**36
        c=mix(sun,v.A,.7)
        if j%4==0:c=mix(v.B,(1,.84,.63),.54)
        a=(.06+.42*p)*power*(.58+.42*osc(t*2.38+p*40))
        if w>13:a*=.49
        draw('glow' if w<14 else 'disk',X,Y,w*2,w*2,0,c,a,blur=2.8 if w>13 else 0)
 if confetti:
    for j,(x,y,z,p,q,k) in enumerate(dusts):
        dt=t-21.68-p*1.20
        if dt<0:continue
        X=((x+.044*(k-.57)*dt+.015*sin(dt*2+q*5))%1)*1720-140
        Y=-80-350*y+dt*(106+z*130)+29*cos(t*3+k*5)
        w=3+z**3*14
        draw('white',X,Y,w,abs(sin(t*7+p*32))*w*.47+.6,t*3+x*11,mix((1.22,.85,.58),v.B,k),.78*confetti,blur=max(0.,z-.65)*6)
def backlight(t):
 # Warm scatter in haze, brighter when a lamp grazes the lens.
 with shine():
    for sign in [-1,1]:
        x,y,m=locate(sign*4.98,4.05,-1.93)
        a=.22+.23*osc(t*2.+.9*sign)+.24*v.accent
        halo(x,y,m*9,m*7,v.A,.52*a*v.vol)
        halo(x,y,m*13,14,v.A,.21*a*v.vol)
    halo(695,1061,2130,560,mix(v.A,v.B,.53),.154*v.show)
def rushrear(t):
 x,y,m=locate(0,0,10.07)
 s=m*.052
 shadow(x,y,s)
 if v.closing:
    with shine():
        halo(x+19,y-m*.09,7.2*m,2.*m,sun,.19*v.closing)
        halo(x,y-m*1.04,5.35*m,5.22*m,warm,.11*v.closing)
 light(x+188,y-300,1.16,t,v.closing>0)
 person(0,x,y,s,t,0,1,-.04+.032*sin(t*1.74),.014*sin(t*1.05),0,mix((.68,.64,.81),(.83,.59,.55),v.vol),back=True)
def barrier(t,opening=False):
 z=17.23 if opening else 4.53
 y=1.36 if opening else 1.06
 panel('barrier',0,y*.5,z,37,y,(.24,.21,.30),1,(16,1),3.6 if opening else .64)
 panel('white',0,y,z,37,.028,mix((.25,.16,.17),v.A,.32*v.vol),blur=3.2 if opening else .2)
def depth_zoom(ratio,delta):
    # A physical push plus a modest focal length increase. Distances in initial camera units.
    lens=ratio**.45
    distance=lens/ratio
    return lens*(1+delta)/max(.28,distance+delta)
def reverse(t,sc,ex,ey,face,tilt=0,look=1,hand=0,travel=0,empty=False,fx=0):
 # All the layers track the same eye target, lens, camera travel and focus distance.
 ratio=sc/12.48
 strength=0.76 if not empty else 0.42
 def plate(delta):
    z=1.017*depth_zoom(ratio,delta)
    x=ex+(720-620)*z+travel*(delta/(1+delta))*.67
    y=ey+(535-479)*z
    return x,y,z
 for delta,k,focus in [(6.5,'sky',2.5),(.42,'ground',.65),(1.46,'fence',1.48),(1.18,'stalls',1.19)]:
    x,y,z=plate(delta)
    draw('reverse_'+k,x,y,1800*z,1350*z,0,(.25,.31,.49) if empty else (.8,.69,.89),blur=focus+fx*.78)
 with shine():
    for n in range(32):
        # Out-of-focus bulbs stay registered to their light string in world space.
        x,y,z=plate(1.18 if n%2 else 1.46)
        a=65*n-280
        xx=x+(a-720)*z
        yy=y+(-117-80*cos((a-710)*.006)+57*sin(11.6*n))*z
        w=(26+37*osc(n*8.2))*(1+.13*fx)*z
        draw('disk',xx,yy,w,w,.0,sun,.023 if empty else .134,blur=3.54)
        halo(xx,yy,w*2.,w*2.,warm,.032 if empty else .153)
    halo(1213,234,1280,1190,v.B,.33*v.vol)
    halo(105,475,1264,1032,v.A,.26*v.vol)
 def others(front=False):
    if empty:return
    for row,i,x,z,s,p,a,h,k in reversed(fans):
        if i==0 or (front and row>2) or (not front and row<3):continue
        dist=z-10.07
        dep=1+dist*.056*ratio**.55
        if dep<.28:continue
        ss=s/.052*sc*.90/dep
        ax=ex-x*ss/.052+(1-1/dep)*travel*.7
        if ax<-20*ss or ax>1440+20*ss:continue
        if front and abs(x)<2.47:continue
        if not front and row==3 and abs(ax-ex)<28*sc:continue
        ay=ey+26.5*ss+sc*(5.2-5.2/dep)+2.6*ss*k
        # Preserve the negative space over the head, without removing side silhouettes.
        if not front and row>=4:
            mask=1.-step(7,24,abs(ax-ex)/sc)
            ay+=mask*ss*(5 if i!=21 else 9)
        if ay<1080:shadow(ax,ay,ss,.62)
        j=max(0,sin(pi*((beat(t)*.5+p*.38+k*8)%1)))**1.75*(2+7.3*a)*v.show
        alpha=1
        bright=.59 if not front else .26
        # Keep the near arms clear of Rushia, including a full head tilt.
        spread=step(44,50,(abs(ax-ex)-19*sc)/ss) if front else 1.
        fansprite(i,ax,ay,ss,t,-1 if p<.55 else 1,j,(.85+.48*sin(t*1.73+p*12))*v.show*(h>.4)*spread,p,mult(mix(v.A,(.87,.78,1),.68),bright),min(4.6,1.15+abs(dist)*.53+fx*.3),alpha,True)
 others()
 with shine():
    halo(ex-3*sc,ey,sc*57,sc*48,v.A,.26*v.show)
    halo(ex-10*sc,ey+6*sc,sc*39,sc*41,v.B,.23*v.show)
 light(ex+480*look,ey-337,1.02+v.vol*.41,t,empty or (12.6<t<16.6))
 sunlit=mix((.72,.62,.88),mix((1.,.9,.92),v.A,.168),.93 if not empty else .15)
 x=ex-3.4*sc*look
 y=ey+26.7*sc+.15*sc*sin(t*2.)
 if y<1120:shadow(x,y,sc)
 person(0,x,y,sc,t,face,look,tilt,0,0,sunlit,hands=hand)
 others(True)
 if not empty and sc<24:
    # Very near shoulders form a dark moving frame around the stationary listener.
    for q in (-1,1):
        ss=12.48*depth_zoom(ratio,-.21)*(2.05+q*.23)
        ax=ex+q*12.48*depth_zoom(ratio,-.21)*43-.72*travel
        ay=ey+ss*(50.5+sin(t*4.6+q)*1.7)
        fansprite(10 if q<0 else 23,ax,ay,ss,t,q,0,0,.32,(.32,.29,.47),5.55,1,True)
 with shine():
    halo(ex+look*sc*11,ey-9*sc,20*sc,24*sc,v.A,.24*v.vol)
    halo(1439,266,1348,1210,v.A,.21*v.show)
    if not empty:halo(45,721,928,1301,v.B,.174*v.show)
 specks(t,.48 if empty else .92,112)
