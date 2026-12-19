"""Side-on sprint in native GT pixels. World velocity = 5.2 pixels/exposure."""
from perform import *
from dataclasses import dataclass
def add(k,part,layer=3):
    texture((0,layer,k),part.resize((part.width*10,part.height*10),0))
    lighting_map(0,k,layer,part)
body=avatar(0,17)[1]
shirt=body.crop((0,0,64,45))
for u in (22,41):shirt.putpixel((u,44),(0,0,0,0))
# Continue the scarf behind the chin. The jaw and torso rock on different
# pivots. Extend only within the existing shoulder line, using shadowed
# checkers sampled from the same scarf, and close the notch at the collar.
for u in range(23,42):
    for v in range(26,33):
        if shirt.getpixel((u,v))[3]>128:continue
        if u>=40 and v<28:continue
        r,g,b,alpha=body.getpixel((u,32+((v+1)%2)))
        w=.37 if v<30 else .53
        shirt.putpixel((u,v),(round(w*r),round(w*g),round(w*b),255))
add('hem',shirt)
for i in range(2):add('boot'+str(i),body.crop((22+12*i,45,32+11*i,48)))
add('denim',body.crop((28,42,33,44)))
add('run_arm',avatar(0,17)[3])
add('hairtail',avatar(0,17)[0],0)
def interp(arr,p):
    p%=len(arr)
    i=floor(p)
    return arr[i]+(arr[(i+1)%len(arr)]-arr[i])*(p-i)
# The toe and heel sweep around the ankle. Key poses are contact, recoil,
# pass, take-off, flight, then the opposite contact on beat five.
xkeys=(7.8,2.6,-2.6,-7.8,-11.85,-13.13,-10.3,-3.6,3.6,8.92)
air=(0,0,0,0,2.72,4.1,3.89,2.68,2.12,1.19)
pitch=(-.115,0,.0,.32,.54,.64,.51,.21,-.083,-.19)
def timing(k):
    # The forefoot catches at 726. The body slides through the landing.
    if k<666:return (k-1.)
    if k<=726:return 665.+(k-666)*.75
    x=min(1.,(k-726)/16.)
    return 710.+6.*(2*x-x*x)
def position(k):return 5.2*timing(k)
def limb(k,a,b,w,s,tint,style,extra=1.65):
    dx=b[0]-a[0];dy=b[1]-a[1]
    d=hypot(dx,dy)
    draw((0,3,k),(a[0]+b[0])*.5,(a[1]+b[1])*.5,s*w,d+extra*s,atan2(-dx,dy),tint,kind=style)
def shoe(i,k):
    p=timing(k)+5*i
    stop=step(737,755,k)
    x=interp(xkeys,p)*(1-stop)+(5.-10.*i)*stop
    a=interp(pitch,p)*(1-stop)
    lift=interp(air,p)*(1-stop)
    w=9.25 if i==0 else 8.65
    h=3.23
    y=-lift-(abs(sin(a))*w+cos(a)*h)*.5
    return x,y,a,w,h,lift
def facepose(k):
    face=24
    for f,j in [(0,21),(1,18),(2,19),(13,24),(34,19),(62,22),(72,19),(89,24),(120,19),
        (143,17),(161,19),(194,22),(223,19),(238,24),(266,19),(289,24),(304,20),(323,19),
        (349,22),(363,19),(393,24),(420,19),(451,23),(467,19),(510,24),(542,19),(577,20),
        (598,19),(656,24),(668,21),(680,18),(681,19),(694,22),(719,16),(733,17),(749,18),(752,21),(763,18),(764,17)]:
        if k>=f:face=j
    for f in (26,94,151,176,241,298,352,410,489,531,585,626,641,658,709):
        if f<=k<f+3:return (18,21,18)[k-f]
    return face
def runner(k,x,y,s,tint,mode=1,hold=None):
    # x,y is the floor contact directly below the pelvis. Screen-space hair,
    # jacket, gaze and fists pivot about distinct sockets on the same body.
    p=timing(k)
    stop=step(726,737,k)
    fall=step(726,738,k)
    hit=max(0.,k-737)
    bounce=exp(-.34*hit)*sin(hit*1.16)
    breath=step(744,762,k)*(.5+.5*sin((k-745)*.224))
    cyc=p*pi*.2
    rate=1-stop
    high=rate*interp((.02,.81,.48,-.64,-1.85),p)
    roll=rate*(.17+.036*cos(cyc+.16)+.028*sin(2*cyc-.8))+.056+.075*step(739,756,k)
    lean=roll+.037*sin(.078*k)
    h=-1.68+1.11*high+.19*sin(.77*k)+stop*1.15
    lean=lean*(1-fall)+fall*(1.395-.081*bounce-.018*breath)
    h=h*(1-fall)+fall*(-1.08-1.37*bounce-.28*breath)-3.6*sin(fall*pi)
    def joint(u,v):
        return pt(x,y+(h-7.6)*s,u*s,(v+7.6)*s,lean)
    def xy(u,v):return (x+u*s,y+v*s)
    hx,hy=joint(.42,-16.47+.17*sin(cyc-.22))
    nod=.035*sin(.14*k)+.035*sin(2*cyc-.59)+.063*cos(.073*k)-.185*step(46,78,k)+.182*step(103,136,k)
    nod+=.081*step(288,323,k)-.194*step(333,381,k)+.161*step(495,521,k)
    nod-=.188*step(658,689,k)
    nod+=.342*step(711,756,k)
    theta=lean*.50+nod
    theta=theta*(1-fall)+fall*(1.43-.052*bounce-.012*breath)
    if k>726:
        hx+=s*1.98*fall
        hy+=s*fall*(-1.2+.39*breath)
    face=facepose(k) if hold==None else hold
    if k>=727:face=19 if k<733 else 18 if k<735 else 21 if k<758 else 18 if k<761 else 17
    if k>726:
        # Measure the silhouette after rotation so the cheek meets the plane.
        fy0,fx0=np.where(np.asarray(avatar(0,face)[2])[:,:,3]>127)
        edge=max((fx0-31)*sin(theta)+(fy0-31)*cos(theta))
        plane=y-s*(edge+.09)
        hy=min(hy,plane)
        if k>=736:hy=hy*(1-step(736,737,k))+(plane-s*(1.7*max(0,bounce)+.16*breath))*step(736,737,k)
    # Hair streams independently from the pin, the outer ends lagging the jaw.
    tail=theta+.21*rate+.073*sin(2*cyc-1.5)*rate
    tail-=fall*.116
    cx,cy=pt(hx,hy,-9*s,-9*s,theta)
    tx,ty=pt(cx,cy,9*s,9*s,tail)
    draw((0,0,'hairtail'),tx,ty,64*s,64*s,tail,mult(tint,.86),kind=mode)
    def arm_at(i):
        # One native 6 x 10 sleeve/hand sprite. Its only transform relative
        # to the shoulder is a rotation. Both shoulders follow the torso.
        c=cos(cyc+i*pi-.16)
        a=lean*.62-.14+1.13*c
        shoulder=joint(-5.87+12.86*i,-13.9)
        if k>726:
            # After the last swing, the closest hand plants under the weight,
            # then trails across the street as she skids to a stop.
            u=(-5.87+12.86*i)*(1-fall)+(4.68-1.41*i)*fall
            shoulder=joint(u,-13.9+1.82*fall)
            if i:
                brace=step(726,733,k)
                a=a*(1-brace)+brace*(-1.15+.08*bounce)
            else:
                a=float(np.interp(k,(726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,743,746),
                                   (1.13,.98,.61,.18,-.28,-.68,-.78,-.55,-.24,.18,.71,1.08,1.16,1.28,1.39,1.44,1.49,1.515)))
                # Measure the lowest occupied pixel corner, including the
                # tapered last row. A small depth offset puts it on the near side.
                foot=max(9.39*cos(a)+2*abs(sin(a)),8.39*cos(a)+3*abs(sin(a)))
                plant=step(731,734,k)
                shoulder=(shoulder[0]+s*(1.3*plant-2.3*step(736,743,k)),
                          shoulder[1]*(1-plant)+(y-s*(foot-1.31))*plant)
        center=pt(*shoulder,0,4.39*s,a)
        col=mult(tint,.76 if i else 1.)
        draw((0,3,'run_arm'),*center,6*s,10*s,a,col,kind=mode)
    arm_at(1)
    for i in (1,0):
        bx,by,a,w,bh,lift=shoe(i,k)
        if k>726:
            follow=step(726,735+i,k)
            bx=bx*(1-follow)+(-12.9-3.7*i)*follow
            a=a*(1-follow)+(.98+.31*i-.64*step(735,743,k))*follow
            lift=(1-follow)*lift+(4.8+2*i)*sin(pi*step(727,742+i,k))+.21*follow
            by=-lift-(abs(sin(a))*w+cos(a)*bh)*.5
        ankle=pt(*xy(bx,by),-1.3*s,-.86*s,a)
        hip=xy((-1.35 if i else 1.35)+bx*.23,-7.4+h)
        knee=xy(bx*.58+1.3+lift*.36,(-7.4+h+by)*.5-.25)
        if k>726:
            hip=tuple(a*(1-fall)+b*fall for a,b in zip(hip,xy(-1.,-8.-1.1*i)))
            knee=tuple(a*(1-fall)+b*fall for a,b in zip(knee,xy(-7.-i*2,-3.1-1.1*i-.5*lift)))
        c=mult(tint,.86 if not i else .55)
        limb('denim',hip,knee,5.69,s,c,mode,2.22)
        limb('denim',knee,ankle,5.31,s,c,mode,1.6)
        draw((0,3,'boot'+str(i)),*xy(bx,by),w*s,bh*s,a,c,kind=mode)
    draw((0,3,'hem'),*joint(0,-25.5),64*s,45*s,lean,tint,kind=mode)
    draw((0,2,face),hx,hy,64*s,64*s,theta,tint,kind=mode)
    arm_at(0)
def contact(k,x,y,s,weight=1.):
    halo(x,y+s*.32,42*s,4.1*s,(.01,.008,.03),.72*weight)
    if k>726:
        weight*=step(726,737,k)
        halo(x+4*s,y+s*.3,62*s,5.9*s,(.014,.007,.033),.85*weight)
        halo(x+14*s,y,33*s,2.9*s,(.007,.005,.022),.95*weight)
        halo(x+(7.-10.*step(734,741,k))*s,y+1.57*s,16*s,1.61*s,(.006,.004,.013),.91*step(733,735,k))
        return
    for j in (0,1):
        u,v,a,w,h,lift=shoe(j,k)
        halo(x+u*s,y+.12*s,(18+lift)*s,(1.56+lift*.5)*s,(.007,.005,.022),.95*exp(-lift*.74)*weight)
if __name__=='__main__':
    page=Image.new('RGB',(1280,2*240))
    for j in range(10):
        k=121+j
        begin((.22,.21,.29))
        draw('white',720,954,1440,147,c=(.096,.09,.129))
        light(1150,120,.89,k/15,True)
        contact(k,675,880,20)
        runner(k,675,880,20,(1.09,1.02,1.06))
        page.paste(output(k).resize((320,240),1).crop((32,0,288,240)),(j%5*256,j//5*240))
    page.save('Study/stride-test.png')
