from audience import *
import venue as v
import stage as st
import direction as dr
# The last struck chord lands on frame 720. Hard cuts are exposed on 15 Hz.
FPS=15
def cue(n):return round((48+n/tempo)*FPS)
def interp(a,b,u):return a+u*(b-a)
def mov(a,b,u):return tuple(interp(x,y,u) for x,y in zip(a,b))
def rampu(u):return .22*u+.78*sm(u)
def bump(t,c,w):return exp(-((t-c)/w)**2)
def performance(t,eye,aim,focal,roll=0,mode=0,off=(0,0)):
    # modes 1 reveal, 2 band only, 3 emptied stage, 4 aisle, 5 behind band
    lens(eye,aim,focal,roll,off)
    # Leave the wide stage sharp. Keep distant LED dots and the riser behind
    # the music gear from cutting into the defocused silhouettes in close-ups.
    with focus_layer(3.2 if v.focus_member in (1,2,3) else 0.):
        venue(t)
    if mode!=3:band(t)
    with focus_layer(4.6 if v.focus_member in (1,2,3) else 0.):
        edge(t)
    if mode not in (2,3):
        if eye[2]>5:barrier(t)
        crowd(t)
        if mode==1:barrier(t,True)
    if mode==3:rushrear(t)
    backlight(t)
    specks(t,.28+.78*v.vol,136,step(21.65,22.36,t)*(1-step(27.3,28.65,t)))
def closeband(t,i,z,center=(0,1.52),truck=0,bank=0,low=0,shift=(0,0),focus=4.88):
 _,x,y,zz,s,d=next(p for p in members if p[0]==i)
 xo=x+center[0];yo=y+center[1]
 # Choose the subject distance once per take. A zoom never changes that distance.
 dy=low
 eye=(xo+truck,yo+dy,zz+focus)
 dist=(focus**2+truck**2+dy**2)**.5
 f=z*dist*100
 v.focus_member=i
 performance(t,eye,(xo,yo,zz),f,bank,2,shift)
def pov(t,u):
    # Looking down at two healthy hands. Stage light falls over the paving.
    draw('asphalt',720,623-u*148,1740,1740,.14-.06*u,(.67,.51,.76),blur=2.1)
    with shine():
        halo(632,90,1781,1515,v.A,.39)
        halo(1355,633,1478,1370,v.B,.27)
        for n in range(4):
            halo(-100+440*n+u*378,330,128,2240,v.A,.079,.36)
    for j in range(22):
        x,y,z,p,q,k=dusts[94+j]
        draw('white',x*1472-16,y*1380-148-u*148,15+z*16,3+k*8,q*6,mix(v.A,sun,k),.195,blur=1.35)
    for j in range(68):
        x,y,z,p,q,k=dusts[j]
        draw('white',x*1630-60,y*1250-110+u*64,4+z*8,3+k*6,q*7,mix(v.A,sun,k),.35,blur=1.75)
    for d in (-1,1):
        rise=step(.01 if d<0 else .105,.48 if d<0 else .64,u)
        turn=step(.48,.89,u)
        # The actual 6x10 Growtopia sprite ends below the lens, with only the
        # original cuff visible. No lengthened wrist or added sleeve geometry.
        s=57+5*rise+2.4*d+4.3*turn
        x=720+d*(324-61*turn+15*sin(t*2.1+d))
        h=1112-(436 if d<0 else 392)*rise+12*sin(2.7*t+d)+28*turn*d
        a=d*(-.29-.29*rise+.37*turn)+.051*sin(t*2.7+d)
        h=max(h,1090-7.41*s*cos(a)+2.0*s*abs(sin(a)))
        tx,ty=pt(x,h,0,2.55*s,a)
        light(785,31,1.08,t,t>43.37)
        draw((0,3,0),tx,ty,-d*s*6,s*10,a+pi,(1.21,1.01,.94),kind=1)
        with shine():
            halo(x-d*.88*s,h-1.37*s,5.8*s,5.6*s,v.A,.217*rise)
            halo(x+1.3*d*s,h-.45*s,6.1*s,6.3*s,v.B,.131*rise)
    specks(t,.56,58)
def take(k):
 t=k/15
 begin();cues(t);v.focus_member=None
 st.bloom=.84;st.vign=.56;st.satval=.128
 ix=bisect.bisect_right(marks,k)-1
 start,end=marks[ix:ix+2];p=(k-start)/max(1,end-start-1);u=rampu(p)
 breathe=sin(3.6*t+.32*sin(1.1*t));jitter=(0,0)
 b=beat(t)
 if ix==0:
    # Over the barricade, then settle on stage.
    a=step(.055,.61,p)
    glide=step(.12,.91,p)
    eye=(.94-.90*glide,1.81+2.61*a,22.63-2.35*glide)
    performance(t,eye,(-.24+.21*glide,3.29+.17*a,.25),1483,0,1)
    st.defoc=2.54*(1-step(.04,.33,p))
    st.expval=.69+.31*step(.06,.45,p)
 elif ix==1:
    q=step(61,85,k)
    closeband(t,2,4.19+.20*q,(-.013-.075*q,1.623+.071*q),.61-.23*q,.004,-.33,jitter)
 elif ix==2:
    closeband(t,4,3.31,(.02+.104*u,1.25),.34-.60*u,.011,.45,(0,1.2*hit(t,2,1)),focus=5.79)
 elif ix==3:
    closeband(t,3,3.13+.08*u,(-.18-.058*u,1.39),-1.44+.42*u,-.019,-.59,jitter,focus=5.79)
 elif ix==4:
    # Drift between two rows. Let the foreground leave the frame before the reverse.
    walk=.08*p+.92*step(.025,.91,p)
    performance(t,mov((-.39,4.69,14.09),(2.16,4.14,14.58),walk),(-.17,3.21,1.09),1370,-.009,4)
 elif ix==5:
    # Fourteen frames on her sightline. Let the shoulders drift past at fixed scale.
    if k<209:
        side=sm((k-195)/13.)
        look=step(197,206,k)
        reverse(t,13.36,610+66*side,480-10*side,16 if k<201 else 22,-.012-.123*step(199,208,dr.held(k)),1,0,146*side-84,False,1.18)
    elif k<219:
        # A small slide along the strings, keeping the direction and focal length fixed.
        track=rampu((k-209)/9.)-.5
        closeband(t,3,7.24,(-.207+.028*track,.769-.005*track),-.67,0,-.16)
    else:
        # Drift slightly left and up as the player's gaze rises. Ease into a rest.
        track=step(222,248,k)-.5
        closeband(t,3,3.24,(-.255-.132*track,1.338+.073*track),-1.46,0,-.12,focus=5.79)
 elif ix==6:
    # She recognizes the riff. Let her eyes change before the chin lifts.
    q=step(256,284,k)
    face=dr.mark(k,(253,16),(260,18),(261,21),(263,18),(264,22),(279,19))
    nod=dr.curve(dr.held(k),(253,.04),(265,.023),(274,-.137),(285,-.116))
    reverse(t,27.2+1.7*q,654+68*q,498-23*q,face,nod,1,0,83*q-39,False,1.88)
 elif ix==7:
    q=step(.06,.84,p)
    closeband(t,2,4.16+.34*q,(.068+.025*q,1.698+.087*q),.46+.29*q,.003,-.22,jitter)
 elif ix==8:
    performance(t,mov((2.6,4.82,17.56),(1.23,4.25,16.64),u),(-.36,3.83,1.16),1393,.009,4,off=(0,7*hit(t,4)))
    st.flash=.133*exp(-p*16.)
 elif ix==9:
    closeband(t,1,3.6+.22*u,(.115+.126*u,1.215+.06*u),-1.21+.55*u,-.021,-.4,jitter)
 elif ix==10:
    closeband(t,2,4.33+.21*u,(-.091,1.67+.053*u),.74-.35*u,-.018,-.36,jitter)
 elif ix==11:
    closeband(t,1,6.98,(.21+.14*u,.821),-.52+.31*u,-.057,.23,jitter)
 elif ix==12:
    closeband(t,1,11.26,(-.33+.104*u,.644),.42-.19*u,-.046,0,jitter)
 elif ix==13:
    closeband(t,1,11.26,(.64+.167*u,.819),-.21+.32*u,-.086,-.06,jitter)
 elif ix==14:
    closeband(t,4,3.52+.09*u,(-.102,1.27),-.51+.43*u,.016,.19,(1,1.2*hit(t)))
 elif ix==15:
    q=step(508,537,k)
    face=dr.mark(k,(506,22),(515,19),(526,18),(527,21),(529,18),(530,16))
    reverse(t,35.45,768-71*q,489-12*q,face,-.122+.101*step(529,541,dr.held(k)),1,0,100*q,False,2)
 elif ix==16:
    closeband(t,1,5.54,(.14+.105*u,1.04),.68-.32*u,-.014,-.14,jitter)
 elif ix==17:
    down=step(574,591,dr.held(k))
    face=dr.mark(k,(564,16),(570,18),(571,21),(573,18),(574,17))
    reverse(t,27.87-.86*u,679+23*u,464-94*step(578,600,k),face,-.026+.228*down,1,step(582,601,k),70*u,False,2.2)
 elif ix==18:
    pov(t,u)
 elif ix==19:
    if k<701:
        dive=step(660,698,k)
        performance(t,mov((-1.42,8.36,22.8),(1.35,6.61,21.39),dive),(-.18,2.72,3.35),1364,-.006,4)
    else:
        # Last chord. The source goes out between 726 and 727 in identical framing.
        q=step(704,724,k)
        pose=dr.mark(k,(701,16),(706,22),(717,19),(724,18),(725,21),(733,18),(735,19))
        tilt=dr.curve(dr.held(k),(701,-.026),(709,-.04),(718,-.158),(722,-.14),
                      (725,-.099),(729,-.099),(736,-.063),(739,-.055))
        reverse(t,28.26+1.34*q,670+49*q,498-22*q,pose,tilt,1,0,59*q-32,k>=727,1.89)
        st.flash=.145*bump(t,48,.095)
 elif ix==20:
    if k<762:
        # A change of scale, then hold. The stage reflection exits her eyes.
        q=step(741,756,k)
        face=dr.mark(k,(740,19),(748,23),(752,20))
        reverse(t,82.8+1.1*q,661+38*q,577+12*q,face,-.073+.098*step(752,762,dr.held(k)),1,0,32+18*q,True,2.3)
    else:
        # A single small slide towards the soundbox follows the wrist.
        q=step(767,784,k)
        reverse(t,46.,1382+63*q,-181-35*q,17,.14,1,0,-11+33*q,True,1.89)
 else:
    q=step(791,817,k)
    pose=dr.mark(k,(790,17),(796,18),(797,21),(800,18),(801,16),(810,22),(818,16))
    tilt=dr.curve(dr.held(k),(790,.155),(801,.134),(814,-.101),(820,-.078),(824,-.08))
    reverse(t,16.4-.94*q,640-32*q,496+14*q,pose,tilt,1,0,46-97*q,True,1.07)
 # The night exposure follows the new edit from eyes to hand to wide.
 if k>=740:st.expval=1.-.06*step(741,762,k) if k<790 else .87
 if ix in (1,2,3,4,7,8,9,10,11,12,13,14,16):
    st.streak=.002*exp(-p*18)
    st.prism=(-.21,.06,.775+.051*sin(t*1.2),.33+.23*v.accent)
 if ix in (4,8,19):st.sweep=(.004*exp(-p*22),-.001*exp(-p*22),0.,0.)
 if ix==5 and k<209:st.defoc=2.92*(1-step(195,201,k))
 if ix==18:st.defoc=1.73*(1-step(.1,.41,p))
 fade=step(0,.54,t)
 st.grade=(1.,.986,1.,fade)
 st.jx,st.jy=dr.handheld(t,ix)

 return ix
marks=[0]+[cue(n) for n in [-136,-128,-124,-120,-108,-96,-88,-80,-76,-68,-60,-56,-52,-48,-44,-36,-32,-24,-12]]+[740,790,825]
def still(k):
 take(k);return output(k)
def test(numbers,n='tests',cols=4,w=345):
 h=w*3//4
 sheet=Image.new('RGB',(cols*w,(h+18)*ceil(len(numbers)/cols)),(20,19,29));dr=ImageDraw.Draw(sheet)
 for j,k in enumerate(numbers):
    im=still(k);x=j%cols*w;y=j//cols*(h+18)
    sheet.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
    dr.text((x+3,y+h+1),f'{k}     {k/15:.2f}s','#ffc48f')
 sheet.save(n+'.jpg',quality=96)
if __name__=='__main__':
 print(marks)
 test([(i+j)//2 for i,j in zip(marks,marks[1:])])
