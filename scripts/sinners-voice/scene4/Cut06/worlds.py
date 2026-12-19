from scenery import *
import airband as ab
ink=(.049,.033,.086);cherry=(1.27,.19,.16);milk=(1.245,1.163,.963)
def house(s):
 t=s.t;grand=s.name=='clock'
 if not grand:
    s.belt('home_mouldings',914,1516,1104,.37,(.69,.67,.84),.91)
    for i,x in s.passby(987,.46,334,618):
        draw('home_storage',x,527,795,632,0,(.69,.64,.73),.92,blur=.8)
 else:
    s.belt('field_back',805,2132,541,.16,ink,1.4)
    for i,x in s.passby(699,.173,130,596):
        sc=491+146*cos(i+t)
        draw('giant',x,367,sc,sc,.29*sin(t+i),(.92,.76,.58),.67,blur=1.4)
        for r in (.317*t,-1.35*t):
            line(x,367,x+.389*sc*sin(r),367-.389*sc*cos(r),sc*.025,ink)
        draw('disk',x,367,23,23,c=ink)
 for i,x in s.passby(839,.58,189,473):
    if i%2==1 or grand:
        y=462
        draw('white',x,y,286,712,c=(.126,.073,.136))
        draw('white',x,y,251,680,c=milk)
        draw('home_open',x+104,y,154,729,0,(.93,.69,.62))
        with shine():
            halo(x-39,y,562,956,milk,.68)
            halo(x-164,y,271,616,(1.,.57,.33),.59)
            draw('ray',x-127,626,633,582,.48,milk,.69)
    else:
        draw('home_manor',x,465,699,600,c=(.91,.78,.82),blur=.76)
    draw('home_clock',x+340,399,175,789,0,(1.09,.91,.74))
    with shine():halo(x+338,182,195,224,milk,.31)
    draw('white',x+380,834,901,72,c=(.18,.084,.107))
 for j,x in s.passby(754,.74,301,140):
    draw('column',x,347,107,984,c=(.28,.25,.28))
 for j,x in s.passby(197,.63,247,165):
    y=451+335*cos(t+j*4.1)
    draw('home_loose',x,y,177,98,j+.58*t,milk,.73)
def waters(s):
 t=s.t
 s.belt('jungle_hills2',895,1835,400,.098,(.031,.141,.228),1.6)
 s.belt('st_asec_back',814,1658,373,.236,(.028,.097,.163),1.1)
 for j,x in s.passby(1379,.112,108,1310):
    a=j*2+t*.57
    y=209+172*sin(a)
    draw('cut_orca',x,y,-1044,630,.14*cos(a),(.045,.116,.213),.91,blur=1.55)
    with shine():
        draw('ray',x+371,193,686,1440,.382,(.26,.96,1.),.34)
        halo(x+461,11,1851,563,(.09,.84,.99),.46)
 for j,x in s.passby(160,.32,56,196):
    a=j*2.30+t*1.13
    y=514+162*sin(a*.46)+111*sin(a*.3)
    draw('cut_koi',x,y,108+33*cos(a),56+21*cos(a),.41*sin(a),(.073,.219,.279),.86,blur=.91)
    with shine():halo(x+28,y,18,14,(.9,.58,.29),.83)
 for j,x in s.passby(387,.61,33,298):
    draw('cut_iron',x,709,389,217,c=(.026,.088,.138))
    with shine():halo(x,737,591,108,(.106,.995,1.23),.34)
def garden(s):
    dawn=s.name=='dawn'
    if s.name!='white':
        s.belt('hills2_monochrome',728,1789,386,.036,mix(s.top,s.bottom,.62),1.8,.84)
        s.belt('jungle_hills2',767,1631,223,.097,mix(s.top,s.bottom,.38),1.1)
    if s.name=='bloom':
        for j,x in s.passby(772,.149,181,476):
            draw('cut_island',x,427,581,566,.11*sin(s.t+j),(.301,.139,.247),.8,blur=1.42)
            draw('island',x,421,561,559,.11*sin(s.t+j),(.95,.78,.81),.66,blur=1.2)
    s.belt('field_back',782,1742,416,.281,ink,1.2,.9)
    s.belt('field_front',842,1126,130,.543,ink,.54)
    if s.name=='white':return
    if dawn:
        # The last white daisy is planted at the fall mark throughout the shot.
        gx=656+(position(755)-position(s.k))*16+661
        if s.l-320<gx<s.r+320:
            draw('flower',gx,721,259,310,.03*sin(s.t*2),(.98,.94,.92))
            with shine():
                halo(gx+9,642,458,346,milk,.125)
    # The flower bed ends at a fixed world marker. Existing flowers must
    # travel past the camera even after the runner enters the clearing.
    # Keep the roses on their original marks as the post crosses frame.
    depth=.64 if dawn else .42
    offset=12+(depth-.42)*position(681)*16
    for j,x in s.passby(114,depth,offset,364):
        if dawn and j>220:continue
        a=sin(234.12*j)
        w=178+166*a
        if j%5==0:w+=277
        draw('flower' if j%3 else 'rose',x,767-w*.5,w*.92,w,.13*sin(s.t+j)+.12*a,(.74,.54,.67),.85,blur=1.5)
    for j,x in s.passby(621,.205,401,432):
        a=sin(j*57.91+s.t*.873)
        draw('float_land'+str((4,3,1)[j%3]),x,178+a*129,183,170,.16*a,(.754,.61,.75),.89*(1.-step(690,709,s.k)),blur=.71)
    with shine():halo(889,660,3019,193,s.sun,.25*(1.-step(690,709,s.k)))
def scoreland(s):
    red=s.name=='scar';t=s.t
    if not red:
        for i in range(-4,12):
            v=140+i*104
            line(s.l,v,s.r,v,3,(.21,.128,.163),.26)
    for j,x in s.passby(629,.176,1,476):
        a=sin(t*.85+j)
        draw('cut_daisy',x,423,530,668,a*.21,(.153,.033,.091) if red else (.33,.16,.206),.52,blur=1.28)
    for j,x in s.passby(246,.435,71,375):
        d=232*cos(j*3.7)
        a=sin(7.61*j+t*.16)*.24
        y=439+d
        line(x,863,x+565*sin(a),y,15,ink)
        if j%3:
            warning(x+565*sin(a),y,118+66*sin(j*2.5),a,.7 if red else 0.,s.k)
        else:
            draw('cut_giant',x+565*sin(a),y,181,181,c=ink)
            draw('white',x+565*sin(a),y,131,27,a,cherry if red else milk)
    s.belt('field_front',869,1354,168,.71,ink)
    for j,x in s.passby(96,.65,7,159):
        a=sin(285.36*j)
        draw('cut_rose' if j%2 else 'cut_daisy',x,765-64*a,105+78*a,182+121*a,.26*a,ink)
def cosmos(s):
 t=s.t
 if s.name=='void':return
 for i,x in s.passby(709,.122,1,581):
    h=110+91*sin(5.93*i)
    y=314+262*sin(i+t*.27)
    draw('home_manor' if i%2 else 'home_clock',x,y,h*1.3 if i%2 else h*.5,h if i%2 else h*2.2,.75*sin(t*.4+i),(.77,.67,.94),.81,blur=.96)
 for j,x in s.passby(438,.286,22,285):
    y=572+175*cos(.61*t+j)
    draw('home_open',x,y,124,344,.88*sin(j*89+t*.59),(.86,.87,1.21))
    with shine():halo(x,y,274,446,(.82,.49,1.),.33)
 for m in range(6):
    y=761+19*m
    line(s.l,y,s.r,y,3,milk,.74)
def env(s):
    n=s.name
    if n in ('rain','blue','fire'):s.city()
    elif n in ('hall','clock'):house(s)
    elif n=='tide':waters(s)
    elif n in ('ink','scar'):scoreland(s)
    elif n in ('bloom','dawn','white'):garden(s)
    else:cosmos(s)
    ab.orbit(s)
def front(s):
    n=s.name;t=s.t;k=s.k
    if n in ('bloom','dawn','ink','scar','white'):
        for j,u in s.passby(146,1.13,87,441):
            a=sin(j*98.5+t*.32)
            h=218+142*a+(159 if j%4==0 else 0)
            if (n=='white' or (n=='dawn' and j>452)) and j%5:continue
            if n=='dawn' and j==452:h*=.78
            draw('cut_daisy' if n in ('ink','scar') or j%3==0 else 'flower',u,1212-h*.49,h*.87,h,.18*a,ink if n!='bloom' else (.47,.36,.44),.93,blur=2.69)
    ab.orbit(s,True)
    if n=='rain':
        for j in range(129):
            x=((j*1657.43-t*(739+195*sin(j)))%2545)-507
            y=((j*471.31+t*(1119+262*sin(j)))%1927)-442
            a=.4+.5*cos(j*17)
            line(x,y,x-17-9*a,y+40+28*a,1.58+1.2*a,s.sun,.125+.105*a)
    else:
        for j in range(83):
            a=sin(57.32*j)
            x=((j*933.4-t*(172+315*(a+1)))%2763)-682
            y=((j*178.7-t*(61+41*a))%2031)-580
            z=2+3*(a+1)**2
            c=(.32,.92,1.28) if n=='tide' else (cherry if n=='ink' else s.sun)
            if n=='tide':
                draw('disk',x,y,z,z,c=c,op=.42)
                draw('disk',x+.41,y+.59,z*.8,z*.8,c=(.16,.24,.36),op=.66)
            elif n in ('bloom','ink','dawn','white') and j%4==0:
                draw('head',x,y,z*3,z*1.9,t+j,c,.81)
            else:
                draw('white',x,y,z,z*.52,j+t,c,.58)
            if a>.47:
                with shine():halo(x,y,z*7,z*7,c,.22)
    # Small droplets scatter from the sole at each foot plant.
    if n in ('rain','fire','blue','dawn','tide','bloom') and k<727:
        phase=timing(k)%5
        for j in range(10):
            a=sin(123.54*j)
            u=656+16*(7.8-5.2*phase)+phase*(-24+25*a)
            y=875-(29+19*cos(j*12.6))*(phase-phase*phase/4.5)
            line(u,y,u-7,y+(phase-2)*6,3.7,s.sun,.68*max(0,1.-phase/4.2))
    if 737<=k<751:
        # The shoe, elbow and cheek displace a small fan of wet surface droplets.
        for j in range(31):
            age=k-737-j%3
            if age<0:continue
            side=1 if j%3 else -1
            span=6+j%7
            q=age/span
            if q>=1:continue
            v=78+103*(1+sin(44.2*j))
            u=656+side*((198 if side<0 else 309)+46*cos(13.7*j)+v*q)
            yy=874-(39+34*cos(j*3.9))*4*q*(1-q)
            line(u,yy,u+side*(4.+7*(1-q)),min(874,yy+10*q-4),2.+2.3*(1+sin(j)),s.sun,.76*(1-q))
    if k>709:
        gx=656+(position(755)-position(k))*16+661
        fall=step(710,759,k)
        with ab.ensemble():
            ab.airborne('note',gx+85+178*(1-fall),-92+884*fall,124,(-.24,2.6*(1-fall),.61+1.84*(1-fall)),(1.,.55,.13),s.sun,1.,t)
    if s.name!='ink':
        with shine():
            halo(s.sunx,434,1372,932,s.sun,.10)
            halo(706,827,2134,109,s.lit,.094)
# Short shutter on the moving scenery, before depth occlusion and grain.
import chart as edit
pan_pass=mk('pan',vs)
pan_pass.program['plate'].value=4
def shutter(k,z,x,y):
    n0,z0,x0,y0=edit.camera(k-1)
    # Remove changes of lens and framing from the motion estimate.
    if abs(z-z0)>.10 or abs(y-y0)>72 or abs(x-x0)>65:
        dx,dy=0.,0.
    else:
        dx,dy=x-x0,y-y0
    travel=(position(k)-position(k-1))*16*z
    fade=1.-step(723,732,k)
    ctx.copy_framebuffer(copy,st.scene)
    st.scene.use()
    plate.use(4)
    pan_pass.program['shift'].value=(min(19.,max(0.,.14*travel-.11*dx))*fade, -.115*dy*fade)
    ctx.disable(gl.BLEND)
    pan_pass.render(gl.TRIANGLE_STRIP,vertices=4)
    ctx.enable(gl.BLEND)
    # Only the small camera bob reaches the runner. Do not smear across cuts.
    st.sweep=(max(-3.1,min(3.1,dx*.137))*fade/1440.,max(-3.7,min(3.7,dy*.138))*fade/1080.,0.,0.)
def movie_frame(k,n,z,x,y):
    begin()
    s=Set(k,n,x,y,z)
    s.start()
    env(s)
    s.street()
    shutter(k,z,x,y)
    light(1044,74,1.07+.22*s.power,s.t,n not in ('scar','fire','hall','bloom','white'))
    mode=1
    if n in ('ink','scar') and k<659:mode=2
    if n=='void' and k<660:mode=2
    runner(k,656,874,16,s.tint,mode)
    s.street(True)
    contact(k,656,874,16)
    front(s)
    st.dream=.38 if n in ('rain','hall','ink','white') else .61
    st.expval=.965
    st.vign=.51 if n in ('ink','white') else .64
    st.bloom=1.02
    st.satval=.139 if n!='hall' else .44
    st.grade=(.986,.987,1.016,1.)
if __name__=='__main__':
    page=Image.new('RGB',(4*358,4*269))
    for j,n in enumerate(['rain','blue','fire','hall','tide','ink','scar','orbit','clock','bloom','dawn','white','fire','orbit','scar','tide']):
        k=(47,104,183,249,312,348,432,396,491,541,675,705,574,639,618,237)[j]
        movie_frame(k,n,(.86,.91,.74,.96)[j%4],616,810)
        page.paste(output(k).resize((358,269),1),(j%4*358,j//4*269))
    page.save('Study/worlds.jpg',quality=95,subsampling=0)
