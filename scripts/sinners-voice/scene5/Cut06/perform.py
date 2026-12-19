from stage import *
import fretwork
import stage as st
# Screen-space puppet units correspond to the native pixel grid, with the heels at y=0.
tempo=185/60
def beat(t):return (t-48)*tempo
def hit(t,n=1,shift=0):
 b=(beat(t)-shift)/n
 return exp(-((b-round(b))*n/.209)**2)
def mult(c,k):return tuple(x*k for x in c)
def mix(a,b,u):return tuple(x+(y-x)*u for x,y in zip(a,b))
def pt(x,y,dx,dy,a):
 return x+cos(a)*dx-sin(a)*dy,y+sin(a)*dx+cos(a)*dy
def line(x,y,u,v,w,c,op=1,bl=0,k='white'):
 if bl>2 and k=='white':
    spread=4*2**(bl-1.25)
    draw(k,(x+u)*.5,(y+v)*.5,hypot(u-x,v-y)+spread,w+spread,atan2(v-y,u-x),c,op,kind=15,blur=bl)
 else:draw(k,(x+u)*.5,(y+v)*.5,hypot(u-x,v-y),w,atan2(v-y,u-x),c,op,blur=bl)
@contextmanager
def shine():
 ctx.blend_func=st.LIGHT_BLEND
 try:yield
 finally:ctx.blend_func=st.NORMAL_BLEND
def halo(x,y,w,h,c,k=1,a=0):
 draw('glow',x,y,w,h,a,c,k)
def masked(arr):
 a=np.ones((*arr.shape,4),dtype=np.uint8)*255;a[:,:,3]=np.clip(arr*255,0,255)
 return Image.fromarray(a)
def setup():
 texture('white',Image.new('RGBA',(4,4),'white'))
 y,x=np.mgrid[-1:1:256j,-1:1:256j]
 texture('glow',masked(np.maximum(0,(np.exp(-5.4*(x*x+y*y))-.004))))
 texture('disk',masked(np.clip((.94-np.hypot(x,y))*40,0,1)))
 texture('ray',masked(np.maximum(0,1-x*x/np.maximum(.0001,(y+1.18)**2*.189))**2*np.maximum(0,1-y)**1.35*.39*(1-np.exp(-16*(y+1)))))
 for i in range(len(looks)):
    for j in (range(25 if i==0 else 20 if i==2 else 16) if i<5 else (0,15)):
        parts=avatar(i,j)
        if i<5:
            for k,im in enumerate(parts):
                if j and k!=2 and (k!=1 or j!=15):continue
                piece=im.resize((im.width*8,im.height*8),0)
                if k==2 and j!=15:
                    # Subpixel stage reflection clipped to the dark GT pupil.
                    pix=np.asarray(im)
                    iris=(np.all(pix[:,:,:3]==[18,23,36],axis=2)|np.all(pix[:,:,:3]==[30,17,39],axis=2))&(uncovered[i,j]>140)
                    dr=ImageDraw.Draw(piece)
                    for off in (28,36):
                        yy,xx=np.where(iris[19:24,off:off+7])
                        if len(xx)<2:continue
                        x0,y0=8*(off+min(xx)),8*(19+min(yy))
                        x1,y1=8*(off+max(xx)+1)-1,8*(19+max(yy)+1)-1
                        if x1-x0<12:continue
                        dr.rectangle((x0+1,y1-2,x1-2,y1),(53,72,99,255))
                        g=x1-6 if i==0 or i==1 else x0+2
                        dr.rectangle((g,y0+1,g+4,y0+5),(229,242,255,255))
                texture((i,k,j),piece);lighting_map(i,j,k,im)
        if j in (0,15):
            b=parts[0];b.alpha_composite(parts[1]);b.alpha_composite(parts[2])
            texture(('fan',i,j),b.crop((8,0,56,48)).resize((192,192),0))
            if j==0:texture(('arm',i),parts[3].resize((24,40),0))
 for i in (0,1,3):
    name={0:'Mariachi Guitar',1:'Electric Guitar',3:'Bass Guitar'}[i]
    img=cut(name);w,h=img.size
    a=np.array(img);a[(a[:,:,3]<120)]=0
    pal=['170e1b 692b26 b16138 ffd692','0a0d20 122046 225493 29aed0 d7f6ee','160b22 431530 931738 eba375 ffdcca']
    u=ramp(Image.fromarray(a),pal[[0,1,3].index(i)]).resize((w*16,h*16),0)
    dr=ImageDraw.Draw(u)
    y=111 if i!=0 else 105
    x1=145 if i==1 else 118;x2=425 if i==1 else 431
    if i==1:
        dr.polygon([(185,76),(214,76),(236,89),(224,132),(194,147),(179,140),(183,89)],fill='#d9ecdc')
        for x in [142,188]:dr.rectangle((x-5,87,x+7,137),'#21172a');dr.rectangle((x-3,89,x,133),'#e8b574')
        dr.rectangle((117,92,128,134),'#f8c77c')
    dr.rectangle((225,y-16,x2,y+15),'#25172b')
    for k in range(11):
        x2a=int(229+10*k+0.84*k*k)
        dr.rectangle((x2a,y-15,x2a+2,y+14),'#a59789')
        if k in (2,5,8):dr.rectangle((x2a-9,y-2,x2a-5,y+2),'#efc273')
    for k in range(4 if i==3 else 6):
        yy=y-11+int(22*k/(3 if i==3 else 5))
        dr.line((x1-22,yy,x2,yy),fill='#ffedc7',width=2 if i==3 else 1)
    texture(('inst',i),u)
    texture(('fi',i),parts[3].resize((72,120),0))
 import backline
 for name,image in zip(('kit','cymbal','tom','vocal_mic'),(*backline.kit(),backline.make_mic())):
    texture(name,image.resize((image.width*5,image.height*5),0))
 for i in (0,1,2,3,4):
    # The clenched fist keeps its native volume throughout the stroke. Only the
    # sleeve points back to the shoulder, behind the toms and shell hardware.
    src=wardrobe(i)[2]
    regions=[('wrist',(0,0,6,6)),('fist',(0,5,6,10))]
    if i in (0,1,3):
        regions=[('wrist',(0,0,6,5)),('fist',(0,5,6,10)),('thumb',(1,7,4,10)),('grasp',(0,4,6,10))]
    for part,box in regions:
        im=src.crop(box)
        texture((i,3,part),im.resize((im.width*12,im.height*12),0))
        lighting_map(i,part,3,im)
 texture('hand',wardrobe(0)[2].crop((0,4,6,10)).resize((96,96),0))
setup()
def arm(i,origin,goal,s,cc,bl=0):
 x,y=origin;u,v=goal
 a=atan2(y-v,x-u)+pi/2
 length=hypot(u-x,v-y)
 d=max(length+2.25*s,7.2*s)
 x,y=pt(u,v,0,2.4*s-d*.5,a)
 draw((i,3,0),x,y,5.85*s,d,a,cc,kind=1,blur=bl)
def guitar_hands(i,b,energy,p,inst,ax,ay,rot,gw,s,d,cc,bl,q=None,empty=False):
    # Keep the cuff and the fist at native proportions in the instrument's frame.
    q=q or fretwork.chart(i,b,energy)
    neck=q.neck
    def segment(start,end,width,tint):
        x0,y0=start; x1,y1=end
        length=hypot(x1-x0,y1-y0)
        ang=atan2(x0-x1,y1-y0)
        draw((i,3,'wrist'),(x0+x1)*.5,(y0+y1)*.5,d*width*s,length+1.36*s,ang,tint,kind=1,blur=bl)
    def grip(point,angle,width,height):
        draw((i,3,'fist'),*point,d*s*width,s*height,angle,cc,kind=1,blur=bl)
    # Fretting arm reaches UNDER the fingerboard. The elbow follows only
    # part of the slide. The strings occlude the back of the hand and thumb.
    fa=rot+pi+d*q.angle
    palm=inst(q.grip,neck+.85+.145*q.release)
    cuff=pt(*palm,0,-2.37*s,fa)
    # In the folded GT stance most of the forearm is foreshortened.
    # Follow the fist with a small delay, keeping the sleeve under the neck.
    elbow=p(6.08+.43*(q.grip-6.)-.20*q.trailing,-7.20+.27*q.release)
    muted=mult(cc,.87)
    segment(p(6.41,-13.1),elbow,5.24,muted)
    segment(elbow,cuff,5.07,cc)
    if not empty:
       draw((i,3,'thumb'),*inst(q.grip-.56,neck-.82+.16*q.release),
            1.85*d*s,1.92*s,rot+d*.078,muted,kind=1,blur=bl)
       draw(('inst',i),ax-.19*s,ay+.91*s,gw,None,rot,cc,.49,13,bl+3.23)
       draw(('inst',i),ax,ay,gw,None,rot,mult(cc,.867 if i==0 else 1.02),kind=12,blur=bl)
       # All reflections and contact shadows go below the fingers.
       with shine():halo(*inst(2.9+4*sin((b/tempo+48)*3.4),-.23),s*8,.53*s,(1,.78,.49),.39*energy,rot)
       halo(*inst(q.grip,neck+.67),7.4*s,4.87*s,(.032,.012,.051),.79-.18*q.release,rot)
    draw((i,3,'grasp'),*pt(*palm,0,-.416*s,fa),4.91*s*d,5.00*s,fa,cc,kind=1,blur=bl)
    # The pick's exposed tip passes the strings at the beat. Solve backwards
    # to the hand instead of drawing the pick on top of the knuckles.
    pa=rot+d*q.wrist
    tip=inst(q.pick_x,q.pick_y)
    hand=pt(*tip,0,-2.68*s,pa)
    wrist=pt(*hand,0,-1.71*s,pa)
    if i==0:
        # A single GT sleeve clears the outline of the upper bout.
        # Keep the cuff behind the hand and align the palm along its reach.
        top=p(-9.84,-15.84)
        pa=atan2(top[0]-tip[0],tip[1]-top[1])
        hand=pt(*tip,0,-2.46*s,pa)
        wrist=pt(*hand,0,-1.24*s,pa)
        halo(*pt(*hand,0,-2.2*s,pa),9.32*s,8.9*s,(.032,.012,.051),.65,pa)
        segment(top,wrist,6.53,cc)
    else:
        shoulder=p(-9.25+.14*sin(pi*b),-13.63+.25*sin(2*pi*b-.86))
        segment(shoulder,wrist,5.72,cc)
    halo(hand[0]+.19*s,hand[1]+.63*s,8.63*s,6.42*s,(.032,.012,.051),.63,pa)
    if not empty:draw('white',*pt(*tip,0,-.75*s,pa),s*1.11,s*1.5,pa,(1.15,.752,.35))
    grip(hand,pa,5.39,4.50)

def singing_lift(k):
    # One arc through the note and the edit. A changing beat envelope used
    # to reset the arm to its rest pose at frame 68.
    return (.13+.64*step(14,28,k)-.67*step(30,43,k)+.56*step(43,56,k)
            +.32*step(57,78,k)-.88*step(87,110,k)+.68*step(117,130,k)
            -.59*step(132,148,k)+.81*step(149,170,k)-.88*step(177,194,k))

def mic_hand(shoulder,grip,s,cc,bl,ma):
    # Shorten only the sleeve, so the fist follows the handle even at zero reach.
    x,y=shoulder;gx,gy=grip
    r=hypot(gx-x,gy-y)
    if r>1.2*s:
        a=atan2(x-gx,gy-y)
        draw((2,3,'wrist'),(x+gx)*.5,(y+gy)*.5,5.6*s,r+1.44*s,a,cc,kind=1,blur=bl)
    draw((2,3,'fist'),gx,gy,5.62*s,4.74*s,.60*ma-.11,cc,kind=1,blur=bl)

def mic(x,y,s,angle,c,bl):
    # Pivot about the grille, with the cable exiting at the handle base.
    u,v=pt(x,y,0,4.22*s,angle)
    draw('vocal_mic',u+.55*s,v+.74*s,s*4.73,None,angle,c,.54,13,bl+2.87)
    draw('vocal_mic',u,v,s*4.73,None,angle,c,1,12,bl)
def shadow(x,y,s,op=1):
 halo(x,y+1,50*s,5*s,(.019,.009,.048),op*.88)
 halo(x,y+1,32*s,2.7*s,(.009,.003,.018),op)
def rollstick(b,side):
    # One hand keeps time on the closed hats, the other answers on the drum.
    # Right and left use independent contact times. Keep lengths constant.
    if side==1:
        clock=b
        tipx,tipy=17.75,-19.94
        baseangle=-.11
        length=8.84
    else:
        clock=(b+1.)*.5
        tipx,tipy=-3.28,-16.99
        baseangle=.189
        length=8.82
    phase=clock-floor(clock)
    up=step(.02,.51,phase)*(1.-step(.55,1,phase))
    bounce=(sin(pi*phase)**1.33)
    if side==1:
        up*=.91+.09*sin(pi*b/2)
    # Hand follows the impact less than the tip. Rebound moves up and away.
    angle=baseangle-(.76 if side>0 else .46)*up
    handx=tipx-length*cos(baseangle)+side*(.38*up+.25*bounce)
    handy=tipy-length*sin(baseangle)-1.12*bounce
    return (handx,handy),angle,length,up
def person(i,x,y,s,t,face=0,d=1,nod=0,lean=0,energy=0,cc=(1,1,1),bl=0,hands=0,back=False,strap=True):
 # Lean moves the neck while the heels remain fixed.
 b=beat(t);r=b*pi
 mode=i if i!=0 else -1
 def p(u,v):return pt(x,y,s*d*u,s*v,lean*d)
 def drawp(k,j,x1,y1,w,h,a):
    draw((i,k,j),x1,y1,w*s*d,h*s,a,cc,kind=1,blur=bl)
 a=lean*d
 if i==0 and strap and not back:
    touch=step(769,784,t*15)*(1.-step(802,823,t*15))
    gx,gy=p(-13.9-1.18*touch,-20.3-.41*touch)
    draw(('inst',0),gx,gy,d*39*s,None,(-1.84-.084*touch)*d,cc,kind=12,blur=bl)
 if i==4:
    y-=s*4.75
 hx,hy=p(0,-16+.26*sin(t*3+i)+energy*.44*sin(r))
 # The hair and the jaw turn about the base of the neck together.
 th=a+d*nod
 nx,ny=pt(hx,hy,0,0,th)
 if back:
    # Order from the camera: back-mounted guitar, hair, jacket, then arms.
    left=p(-6.65,-13.5)
    right=p(6.65,-13.5)
    if i==2:
        wave=step(21.98,22.63,t)*(1.-step(22.96,23.63,t))
        arm(i,left,p(-7.7,-8.1),s,cc,bl)
        grip=p(13.86+.81*wave,-17.1-3.87*wave)
        ma=.92+.17*wave
        mx,my=pt(*grip,0,-6.3*s,ma)
        end=pt(mx,my,0,10.1*s,ma)
        last=end
        for k in range(1,17):
            amt=k/16
            tx,ty=p(17.6,-.12)
            nxt=(end[0]+(tx-end[0])*amt**2.4,end[1]+(ty-end[1])*(2*amt-amt*amt))
            line(*last,*nxt,.27*s,(.046,.021,.066),1,bl)
            last=nxt
        mic(mx,my,s,ma,cc,bl)
        arm(i,right,grip,s,cc,bl)
    elif i in (1,3):
        arm(i,left,p(-8.47,-7.54),s,cc,bl)
        arm(i,right,p(10.21,-10.7),s,cc,bl)
    else:
        arm(i,left,p(-7.08,-8.08),s,cc,bl)
        arm(i,right,p(7.08,-8.08),s,cc,bl)
 drawp(0,0,nx,ny,64,64,th)
 drawp(1,15 if back else 0,*p(0,-16),64,64,a)
 drawp(2,15 if back else face,nx,ny,64,64,th)

 left=p(-8.25,-13.4);right=p(8.4,-13.5)
 if back:
    # From stage rear or behind Rushia, both arms are on the far side.
    # The body and hair have already hidden the inner portions.
    if i==0 and strap:
        draw(('inst',0),*p(-4,-21.3),d*41*s,None,-2.07*d,cc,kind=12,blur=bl)
    return
 if mode in (1,3):
    g=-.164-.038*energy*sin(pi*b*.5+.43)-.025*energy*hit(t,8)
    bass_insert=i==3 and 209<=round(t*15)<253
    if bass_insert:
        # Keep the lower horn off the deck and the neck below the chin.
        g=-.172-.049*energy*sin(pi*b*.5+.43)-.027*energy*hit(t,8)
    szg=.928 if i==1 else .956
    ax,ay=p(2.1,(-10.21 if i==1 else -11.10)+.31*energy*sin(r))
    rot=max(-.223,min(.223,a+g*d))
    def inst(u,v):return pt(ax,ay,d*u*s*szg,v*s*szg,rot)
    # The strap enters behind the guitar body.
    line(*p(7,-15),*p(-6,-9),1.65*s,(.119,.069,.128))
    gw=d*s*szg*(35.5 if i==1 else 35.8)
    guitar_hands(i,b,energy,p,inst,ax,ay,rot,gw,s,d,cc,bl)
 elif mode==2:
    f=energy*osc(t*4.3)
    rest=step(21.75,22.51,t)*(1-step(25.3,26.0,t))+step(31.2,32.47,t)
    k=round(t*15)
    rest+=.72*step(180,194,k)*(1.-step(206,216,k))
    # Follow the jaw during a belt. Rotate the grip toward the hip between lines.
    mx,my=pt(hx,hy,d*(6.72+2.51*rest+.26*f)*s,(-2.32+.41*f+6.21*rest)*s,th)
    ma=(-.78-.1*f+.91*rest)*d+.14*nod
    end=pt(mx,my,0,10.12*s,ma)
    cable=p(16.4,-.13)
    last=end
    for n in range(1,19):
        j=n/18
        now=(end[0]+(cable[0]-end[0])*j**2.3+1.14*d*s*sin(j*pi),
             end[1]+(cable[1]-end[1])*(1-(1-j)**1.61))
        line(*last,*now,.31*s,(.054,.031,.079),1,bl)
        last=now
    mic(mx,my,s,ma,cc,bl)
    grip=pt(mx,my,0,6.33*s,ma)
    halo(*grip,9*s,7*s,(.051,.016,.044),.78,ma)
    if k<195:
        mic_hand(right,grip,s,cc,bl,ma)
        swing=1.51*singing_lift(k)-.108
        arm(i,left,p(-8.25+7.51*sin(swing),-13.4+7.51*cos(swing)),s,cc,bl)
    else:
        arm(i,right,grip,s,cc,bl)
        lev=step(.14,.71,f)
        arm(i,left,p(-9+9.8*lev,-6.-6.35*lev),s,cc,bl)
 elif mode==4:
    # Kit fixed to the riser. The avatar can lean without taking the stands with them.
    y+=s*4.75
    def kitpt(u,v):return (x+u*s,y+v*s)
    strokes={}
    for side in (-1,1):
        (u,w),angle,length,up=rollstick(b,side)
        hu,hv=kitpt(u,w)
        strokes[side]=(hu,hv,angle,length,up)
        elbow=kitpt(side*(8.55+.55*up),-13.9)
        # The cuff joins the hand at the base of the knuckles.
        u1,v1=elbow
        theta=atan2(u1-hu,hv-v1)
        sz=hypot(hu-u1,hv-v1)
        draw((i,3,'wrist'),(u1+hu)*.5,(v1+hv)*.5,5.35*s,sz+1.1*s,theta,mult(cc,.89),kind=1,blur=bl)
    def hardware(x1,y1,x2,y2,thick=.55):
        line(*kitpt(x1,y1),*kitpt(x2,y2),s*(thick+.45),(.081,.059,.11),1,bl)
        line(*kitpt(x1-.05,y1),*kitpt(x2-.05,y2),s*thick,mult(cc,.74),1,bl)
    halo(x,y,54*s,4.33*s,(.012,.007,.021),.96)
    for side in (-1,1):
        cx=side*18.2
        cy=-21.86 if side==-1 else -19.8
        hardware(cx,cy-1.21,cx,-1.)
        for h in (-1,1):hardware(cx,-3.83,cx+3.06*h,-.24,.36)
        halo(x+cx*s,y,9*s,1.46*s,(.019,.006,.049),.93)
        jig=hit(t,1 if side==1 else 8)*energy
        twist=.213 if side<0 else -.009
        draw('cymbal',*kitpt(cx,cy),side*s*12.5,None,twist+.188*jig,cc,kind=12,blur=bl)
        if side>0:
            draw('cymbal',*kitpt(cx,cy+1.06),s*11.16,None,-.04,mult(cc,.72),kind=12,blur=bl)
    # The kick and toms sit in front of the legs. Stick tips meet either head on alternating beats.
    draw('kit',*kitpt(0,-8.51),36.3*s,None,0,cc,kind=12,blur=bl)
    halo(x,y-13.2*s,22*s,4.6*s,(.034,.011,.034),.66)
    for side in (-1,1):
        halo(x+11.9*side*s,y-3*s,11*s,4*s,(.009,.006,.021),.52)
        draw('tom',*kitpt(side*5.21,-14.37),side*9.96*s,None,-side*.112,mult(cc,.86),kind=12,blur=bl)
    for side in (-1,1):
        hu,hv,theta,length,up=strokes[side]
        tip=pt(hu,hv,length*s,0,theta)
        tail=pt(hu,hv,-3.05*s,0,theta)
        halo(hu,hv+1.9*s,7.6*s,5.5*s,(.033,.009,.042),.47)
        line(*tail,*tip,.93*s,(.211,.089,.058),1,bl)
        line(tail[0],tail[1]-.16*s,tip[0],tip[1]-.16*s,.55*s,mix(cc,(1.,.672,.325),.69),1,bl)
        draw('disk',*tip,1.06*s,.93*s,theta,(1.04,.747,.44),1,0,bl)
        # Draw actual GT fists at the grip. Only about one tile of cuff is visible.
        draw((i,3,'fist'),hu,hv,4.96*s*side,4.24*s,.31*theta-.08*side,mult(cc,1.23),kind=1,blur=bl)
 else:
    if i==0 and t>=740/15:
        k=t*15
        reach=step(764,779,k)*(1-step(802,822,k))
        lift=step(787,801,k)*(1-step(804,821,k))
        palm=p(-8.5-6.27*reach,-7.38-1.92*reach-1.12*sin(pi*reach))
        halo(palm[0]-.42*s,palm[1]+.73*s,9.5*s,7.7*s,(.018,.007,.052),.64*reach)
        arm(i,left,palm,s,cc,bl)
        arm(i,right,p(8.5-6.84*lift,-7.91-4.13*lift),s,cc,bl)
    else:
        arm(i,left,p(-8.5+hands*8,-8-hands*4.3),s,cc,bl)
        arm(i,right,p(8.5+hands*6,-8-hands*6.7),s,cc,bl)

def light(x,y,power,t,cool=False):quad.program['keyLight'].value=x,y,power,(1 if cool else -1)*(1+t)
def output(idx=0):
 finish(idx)
 return Image.frombytes('RGB',(W,H),frame.read(components=3,alignment=1))
if __name__=='__main__':
 begin((.094,.062,.139))
 for j in range(2):
    for k in range(5):
        x=161+279*k;y=486+j*496;s=7.38 if k==0 else 7.41
        light(x-225,90,.87,4)
        with shine():halo(x-45,y-205,490,700,(.49,.145,.082),.52)
        shadow(x,y,s)
        person(k,x,y,s,4.8+j*.8,[0,13,6,10,11][k] if not j else [11,5,10,4,5][k],nod=[-.09,.12,.062,.06,0][k]+.1*j,lean=.03,energy=.51,hands=j)
 output().save('Cast.png')
