"""Blue hour / interior. GT tiles, furniture and avatar occupy separate planes."""
from ward import *
from PIL import ImageOps
DARK='101626 222c44 304666 45607c 6787a0'
WALL='222737 34465a 456673 829a9c a9b8ac'
GREEN='132339 1a3d4b 1b5d61 278471 52b58b 89deba'
BONE='323348 605065 946e6c d59f7c f9cf98 fff2d7'
for tag,name,pal in [
 ('tile','Tiled Hospital Wall','212c40 30465e 425770 5f8994 82959a'),
 ('plaster','Surgical Background','47566a 506379 5c727f'),
 ('stones','Surgical Block','252d41 334154 3b4a5d'),
 ('floor','Starship Floor Tile',DARK),
 ('block','Steel Block','283a50 3e5264 506278 617e8c'),
 ('steel','Steel Table',WALL),('strip','Steel Girder',DARK),
 ('vent','Air Vent',DARK),('gate','Hospital Door',None),
 ('blue','Hospital Window','365172 517298 79a3b6 b7e6eb'),
 ('panel','Glass Pane','1c385a 2a4873 4d90ae'),
 ('green','Hospital Curtain',GREEN),
 ('phone2','Telephone','0f1421 141a27 344054 576776 99a3a4'),
 ('op','Operating Theater Lamp',WALL),
 ('bench','Waiting Room Chair','14182b 211f38 323957 475c76 8198a4'),
 ('kit','Surgical Tool Bag','3b172d 762840 b04452 f39176 faf3d5'),
 ('lamp','Table Lamp','37243b 8c5655 b27052 f1af63 fff3bb'),
 ('whiteflower','Potted Daisy',None),('mint','Surgical Lab Kit',None),
 ('crystal','Surgical Transfusion',None),('shelf','Display Shelf',WALL),
 ('books','Loaded Bookshelf',DARK),('case','Military Radio',WALL),
 ('arm','Articulated Reading Lamp',WALL),('clockface','Wall Clock',None),
 ('lounge','Couch',DARK),('drinks','Vending Machine',None)]:
    art(tag,name,pal)

from source import item
sprite('rx',item('Ambulance').crop((1,11,9,19)))
def steel(x,y,w,h,c=1):
    draw('strip',x,y,w,h,c=c)
def highlight(x,y,w,h,c,intensity,a=0):
    with shine():halo(x,y,w,h,col(c),intensity,a)
def lamp(x,y,w,shade=1):
    draw('lamp',x,y,w,w,c=shade)
    highlight(x,y-w*.13,w*.95,w*.45,'ffd185',.18)
    highlight(x,y-w*.1,w*2.25,w*2.03,'fd962f',.24)
    highlight(x,y+w*.4,w*2.6,w*.42,'ffb451',.17)
def tilewall(y=774):
    for j in range(-2,10):
        x=j*292+128
        for u in range(3):
            draw('plaster',x,y-438-292*u,293,293)
        draw('tile',x,y-146,293,293)
        steel(x,y-293,293,21,(1.14,1.19,1.12))
        steel(x,y-4,293,33)
        if j%2==1:
            draw('vent',x-73,y-860,97,80,c=.82)
    r(871,y-276,3510,6,'98dedc',.33)
    halo(882,y-21,3770,262,ink('141526'),.52)
def tilefloor(y=774):
    for j in range(-2,10):
        x=j*286+137
        draw('block',x,y+69,287,138,c=(.82,.93,1.))
        draw('stones',x,y+282,286,286)
        steel(x,y+153,288,37)
        draw('tile',x,y+550,286,287,c=.52)
    r(830,y+134,3370,7,'97bed1',.67)
    r(830,y+178,3400,13,'15192d',.58)
    halo(812,y+342,4370,553,ink('0b101f'),.65)
    halo(840,y+5,3960,131,ink('111829'),.52)
def drape(x,top,w,h,k,c=1,side=1):
    # Retain the folds in the native curtain, including its eyelets.
    q=sin(k*.054+x*.023)*.008
    draw('green',x+q*w,top+h*.5,side*w,h,-q,c=c)
    steel(x,top-6,w+49,21)
    halo(x+side*w*.44,top+h*.5,.29*w,h*1.27,ink('08142b'),.42)
def timepiece(x,y,w,k):
    halo(x+11,y+11,w*1.65,w*1.68,ink('142030'),.69)
    draw('clockface',x,y,w,w,c=(.76,.78,.74))
    for u,d,b,c in ((-2.4,.236,.042,'20303b'),(.52,.36,.025,'242333'),(floor(k/15)*pi/30+2.17,.38,.016,'a34541')):
        line(x,y,x+w*d*sin(u),y-w*d*cos(u),w*b,ink(c))
    r(x,y,9,9,'202434')
def finishgrade(k):
    st.grade=(1.008,1.001,1.017,1.)
    st.expval=1.015;st.bloom=.75;st.vign=.75
    st.satval=.08;st.dream=.19


# The monitor and cot are both derived directly from tiles_page2.
def hardware():
    lcd=np.array(item('Heart Monitor'))
    pc=np.zeros((32,32),bool)
    for y in range(8,13):
        pc[y,y:y+14]=True
        lcd[y,y:y+14,:3]=[13,49,45] if y==8 else [11,41,44]
    # Keep instrument case, handset, orange and red buttons and console stand intact.
    sprite('console',Image.fromarray(lcd).crop((0,7,32,32)))
    # Inherit the exact stepped edge of the two native console switches.
    for key,j in [('amber',22),('alarm',26)]:
        a=np.zeros_like(lcd)
        b=lcd[14:16,j:j+4,:3].astype(float)
        m=(b[:,:,0]>1.22*b[:,:,1])
        mask=a[14:16,j:j+4]
        mask[m]=[255,255,255,255]
        sprite(key,Image.fromarray(a).crop((0,7,32,32)))
    bed=ImageOps.mirror(item('Hospital Bed'))
    sprite('cot32',bed.crop((0,9,32,32)))
    sprite('pill32',bed.crop((13,14,29,17)))
    sprite('mint32',bed.crop((0,17,25,22)))

hardware()
def trace(k):
    f=(k-8)%12
    gain=1.-step(36,44,k)
    for j in range(225):
        u=10.045+13.91*j/224.
        d=((u-11.75)/.166-42-f*2.875+17.25)%34.5-17.25
        h=(.34*exp(-((d+8)/2.1)**2)-.27*exp(-((d+2)/1.52)**2)
            +2.03*exp(-(d/1.24)**2)-.99*exp(-((d-2.15)/1.4)**2)+.52*exp(-((d-7)/2.8)**2))
        # Keep the extreme right shoulder inside the stair-step corner.
        if h>0:
            h*=step(10.35,11.88,u)*step(23.66,21.04,u)
        else:
            h*=step(10.87,12.34,u)*step(23.68,22.31,u)
        h=round(h*18)/18.*gain
        yield u-.093*h,10.79-h
def monitor(k):
    x,y=179,870
    p=13.9
    def at(u,v):return x+p*(u-16),y+p*(v-32)
    halo(x+20,y,528,51,ink('050818'),.94)
    draw('console',*at(16,19.5),32*p,25*p,c=(.735,.852,.895))
    for dx in (1,12,19,30):halo(*at(dx,32),84,16,ink('06091d'),.9)
    # Scroll the original signal across the whole stepped glass. Pixel row 10
    # runs from x=10 to x=24 in the 32-pixel monitor tile. Fade the excursion
    # to the baseline at the jambs without a gap between trace and bezel.
    for i,(xx,yy) in enumerate(trace(k)):
        color=(.30,1.07,.59)
        cur=at(xx,yy)
        if i:line(*last,*cur,p*.177,color)
        ellipse(*cur,.195*p,.195*p,color)
        last=cur
    flash=exp(-(((k-8+6)%12-6)/.7)**2) if k<39 else step(40,44,k)
    highlight(*at(17,10.72),359,130,'32e785',.155+flash*.043)
    alarm=k>=40
    with shine():
        draw('alarm' if alarm else 'amber',*at(16,19.5),32*p,25*p,c=(.81,.115,.037) if alarm else (.62,.453,.103),op=.89*flash)
    highlight(*at(28.5 if alarm else 23.5,15),89,71,'ff4633' if alarm else 'ffaf43',flash*.32)
    # Two blue cables run across the far side of the bed.
    for u in [0,1]:
        for i in range(22):
            def wire(j):
                j/=22.
                return 381+187*j,666+16*u+70*sin(j*pi)-41*j
            line(*wire(i),*wire(i+1),5,ink('27344e' if u else '182336'))

def wardback(k):
    tilewall(763)
    # GT night window, drapes drawn aside at both ends.
    with depth(.81):
        r(823,55,936,714,'233547')
        for i in range(3):
            x=528+294*i
            draw('blue',x,55,294,663,c=(.56,.69,.92))
            r(x,76,258,562,'182e5a',.38)
            # distant, defocused pin lights across the glass
            for m in range(13):
                u=x-108+18*m
                h=48+100*sin(43*m+i)**2
                r(u,341-h*.5,19,h,'243956',.63)
                if sin(11*m+i*4.31)>.2:
                    r(u,357-h,8,9,'ffcc98',.82)
                    highlight(u,357-h,53,52,'f48b45',.31)
        steel(823,387,922,28,(1.22,1.47,1.56))
        highlight(637,163,1014,660,'66baff',.24)
        for x in (602,882,1145):
            highlight(x,329,211,1247,'99d5ff',.12,.39)
    drape(343,-229,219,815,k,.91)
    drape(1273,-241,224,834,k,.76,-1)
    draw('vent',43,254,123,125,c=.89)
    draw('case',121,432,269,184,c=(.71,.7,.82))
    draw('steel',120,631,314,304,c=(.9,1.,1.1))
    timepiece(159,54,146,k)
    draw('steel',1384,643,355,302,c=.92)
    draw('books',1424,660,270,246,c=.84)
    halo(1312,483,231,46,ink('181022'),.75)
    lamp(1372,395,157,(.85,.69,.64))
    draw('whiteflower',1229,413,70,139,c=(.81,.83,.82))
    highlight(1387,394,496,512,'f99055',.15)
    draw('bench',1614,680,315,278)

def console_shot(k):
    begin()
    setcam3(194,591,4.05,0,-260,50,.19)
    with focus_layer(11.):
        with depth(.74):wardback(0)
    monitor(k)
    optical(0,867,2)
    finishgrade(0)
    st.expval=.93
# Overhead. All edges, folds, inlays and shadows sit on a shared grid.
sprite('petal',cut('Daisy'))
art('letter','Letter',BONE)
def bedframe():
    for j in range(-4,10):
        for i in range(-3,9):
            x,y=254*j+17,254*i+78
            draw('block',x,y,255,255,c=(.69,.82,1.) if (j+i)%2 else (.53,.71,.86))
    # Light falls from the far window across the unoccupied bed.
    halo(697,556,1498,2800,ink('0c0b21'),.86)
    for d in [-1,1]:
        x=720+375*d
        r(x,747,72,1466,'17283e')
        r(x,753,54,1451,'406374')
        r(x-6,732,21,1426,'699195')
        for i in range(5):
            r(x,134+i*261,67,37,'243444')
            r(x,126+i*261,68,11,'8caaa1')
    # Headboard follows the metal rail spacing of Hospital Bed.
    r(720,181,785,260,'293547')
    r(720,71,797,46,'667f88')
    r(720,58,783,11,'adc2b8')
    for i in range(13):
        r(355+i*61,172,26,189,'596f77')
    r(720,750,720,1184,'495a67')
    r(720,755,701,1183,'a9c0c6')
    r(720,755,663,1163,'d1d5c8')
    for d in [-1,1]:
        for j in range(2):
            r(720+d*(336-10*j),696,12,997,['849da5','c5cdcc'][j])
    # Pillow, stepped corners, inlaid stripes and rear piping.
    halo(733,318,934,461,ink('3c4b5d'),.89,-.029)
    for dx,dy,w,h,c in [(0,0,620,229,'708c9e'),(0,-12,589,250,'708c9e'),(-3,-13,620,196,'bacdd1'),(-3,-21,582,232,'cddad9'),(-7,-18,547,207,'e6e1d1')]:
        r(720+dx,321+dy,w,h,c)
    draw('pill32',717,301,591,197,c=(.91,.962,1.))
    for d in (-1,1):
        for j in range(3):
            r(720+d*(254-j*8),307,8,219,['839eb0','dae2d6','aec6c9'][j])
        for j in range(4):
            r(720+d*(266-11*j),237+j*13,26,14,'8199ae',.45)
    # Mint Hospital Bed blanket, shaded down the sides, folded back at the foot of the pillow.
    draw('mint32',720,893,730,957,c=(.74,.925,1.))
    for j in range(60):
        u=j/59
        x=366+j*12
        dy=round((12*sin(u*8.16)+4*cos(u*17.4))/6.)*6
        v=sin(u*pi)**.39
        c=mix((.17,.42,.417),(.418,.813,.676),.91*v+.053*cos(u*39)+.04*sin(u*15))
        r(x,914+dy*.5,12.4,954-dy,c)
        r(x,431+dy,12.4,19,'367371')
        r(x,463+dy,12.4,66,'479783')
        r(x,451+dy,12.4,60,'82cab3')
        r(x,431+dy,12.4,13,'bbdcca')
        r(x,470+dy,12.4,9,'579f92')
        if j in (2,4,55,57):r(x,945,12.4,896,'338475',.63)
    for d in [-1,1]:
        for j in range(8):
            r(720+d*(338-j*12),520+j*11,16,14,'3f8077',.66)
            r(720+d*(338-j*12),900-j*14,16,22,'3f8277',.49)
    r(720,1203,710,52,'396e74')
    r(720,1181,698,25,'88afa6')
    for i in range(12):r(395+i*60,1272,24,180,'506a78')

def things():
    # The same acoustic and daisy as the last running scene.
    x,y=721,656
    ang=-1.078
    w=775
    def tr(u,v):return pt(x,y,u,v,ang)
    halo(*tr(-188,42),693,539,ink('15172b'),.93,ang)
    halo(*tr(61,23),1081,186,ink('151b33'),.8,ang)
    with focus_layer(4.2):
        draw(('inst',0),x+20,y+31,w,c=(.055,.098,.148),op=.79,a=ang)
    for j in [17,10,4]:
        draw(('inst',0),x+j*.39,y+j,w,c=(.34,.32,.44),a=ang)
    draw(('inst',0),x,y,w,c=(.89,.761,.688),a=ang)
    # Rest the flower on the strings.
    fx,fy=775,533
    with focus_layer(4.2):
        draw('petal',fx+7,fy+15,152,228,.728,(.061,.063,.079),.86)
    draw('petal',fx+1,fy+6,152,228,.728,(.34,.14,.09),.83)
    draw('petal',fx,fy,152,228,.728,(1.08,1.04,1.01))
    highlight(fx+26,fy-43,202,206,'ffedc7',.061)

def handheld(t):
    # Pixel displacements at the delivery resolution. Slow breathing, then
    # a much lighter hand tremor. The phases never reset mid-take.
    dx=3.15*sin(2.16*t+.17)+1.29*sin(3.92*t+1.39)+.52*sin(7.35*t-.2)+.27*sin(10.64*t)
    dy=2.35*sin(1.78*t-.74)+1.49*sin(3.36*t+1.8)+.60*sin(6.31*t+.7)+.24*sin(11.7*t+1.6)
    a=.00087*sin(1.63*t-.47)+.00040*sin(3.76*t+.65)
    return dx,dy,a

def camera_pose(k,steady=False):
    # Linear traveller in world space, one uninterrupted view from macro to wide.
    # Inverse distance determines image scale, including the lateral parallax.
    u=(k-57.)/212.
    dx,dy,roll=(0.,0.,0.) if steady else handheld((k-57.)/15.)
    h=(1.-u)/1.99+u/.732
    a=-.033+roll
    x=720.
    y=656.
    # Apply the operator movement in camera axes; never transform the type.
    x-=h*(dx*cos(a)+dy*sin(a))
    y-=h*(dy*cos(a)-dx*sin(a))
    return x,y,1./h,a,0.,0.,.32

def exposure(k):
    begin()
    setcam3(*camera_pose(k))
    bedframe()
    things()
    optical(k,867,3)
    with depth(1.37):
        with focus_layer(11):
            drape(-238,-650,564,2710,k,.47)
            drape(1678,-650,564,2710,k,.56,-1)
    dust(k,.58)
    finishgrade(k)
    st.vign=.72;st.expval=.922;st.bloom=.63
    st.dream=.177
# Accumulate the moving set in linear light before the grain, lettering and bloom.
# Every subframe is a new projection of the complete set, including the curtains.
total=ctx.texture((SW,SH),3,dtype='f2')
accum=ctx.framebuffer([total])
addpass=ctx.vertex_array(ctx.program(vertex_shader=vs,fragment_shader="""#version 330
uniform sampler2D sourceImage;
uniform float weight;
out vec4 result;
void main(){result=vec4(texelFetch(sourceImage,ivec2(gl_FragCoord.xy),0).rgb*weight,1.);}
"""),[])
addpass.program['sourceImage'].value=5
def empty(k):
    accum.clear(0.,0.,0.,0.)
    # A 216-degree shutter sampled about the centre of the exposure.
    for lag in (-.24,-.12,0.,.12,.24):
        exposure(k+lag)
        accum.use()
        ctx.enable(gl.BLEND)
        ctx.blend_func=gl.ONE,gl.ONE
        st.canvas.use(5)
        addpass.program['weight'].value=.2
        addpass.render(gl.TRIANGLE_STRIP,vertices=4)
        ctx.blend_func=st.NORMAL_BLEND
    ctx.copy_framebuffer(st.scene,accum)
    st.scene.use()
    setcam3(*camera_pose(k))
def take(k):
    if k<57:console_shot(k)
    else:empty(k)
