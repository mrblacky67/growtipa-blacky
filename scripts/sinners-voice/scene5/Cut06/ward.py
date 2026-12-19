"""Quiet wing. Full-resolution GT cells, projected walls, glass and polished lino."""
from kinetic import *
from defocus import focus_layer,vs
from chart import camera as lastcam
from functools import lru_cache

@lru_cache(None)
def ink(h):return tuple(q/255 for q in rgb(h))
def col(h): return ink(h) if isinstance(h,str) else h
def r(x,y,w,h,c,op=1,a=0):draw('white',x,y,w,h,a,col(c),op)
def rect(x,y,w,h,c,op=1):r(x+w*.5,y+h*.5,w,h,c,op)
def ellipse(x,y,w,h,c,op=1,a=0):draw('disk',x,y,w,h,a,col(c),op)
def gleam(x,y,w,h,c='ffeed0',p=.3,ang=0):
    with shine():halo(x,y,w,h,col(c),p,ang)
def sprite(tag,im):
    texture(tag,im.resize((im.width*8,im.height*8),0))
def art(tag,name,colors=None):
    sprite(tag,ramp(cut(name),colors))
art('chair','Waiting Room Chair','172432 283b4e 50677a 849da2 bcd2ce')
art('watch','Wall Clock','182536 373f4c 908474 d6caae fffbe5')
art('ward','Hospital Wall')
art('ceramic','Tiled Hospital Wall','3a5362 4b737e 839da0 9aaead b3c1bb')
art('linen','Hospital Curtain','20374c 36596d 528588 7ca598 acbdb0')
art('bloom','Potted Daisy','242e43 466868 7b9787 e2ac6b fffce6')
art('glass','Hospital Window','4b728a 97b2ba c2e4e5 fff6d6')
art('entry','Hospital Door','263647 56747c 879a9a bdcbc8 f7e8be')
art('cot','Hospital Bed','203149 466073 759898 a1b9af c2d2c7 f7edd5')
art('ecg','Heart Monitor','1b2b36 344458 607278 7d9591 c5d7cf f5ecd4')
art('jar','Surgical Transfusion','21323c 466d7e 6a999d a5c5bd e5ede2')
art('blanket','Blanket Cape','294659 58808c 90b3b3 c4d8ce d9e3d9')
art('antiseptic','Surgical Antiseptic')
art('phone','Telephone','14283b 294051 68858d 9fbdc0 c1cabb')
art('wallbox','Surgical Block','657f8e 98afac b8c8c3 d6d3c9')
fx=mk('wardlight',vs.split('\n',1)[1])
fx.program['image'].value=4
buf=ctx.texture((SW,SH),3,dtype='f2')
buf.repeat_x=buf.repeat_y=False
plate=ctx.framebuffer([buf])
def optical(k,floor,mode):
    ctx.copy_framebuffer(plate,st.scene)
    buf.build_mipmaps(max_level=6)
    st.scene.use();buf.use(4)
    ctx.disable(gl.BLEND)
    fx.program['lens'].value=st.camx,st.camy,st.scale,floor
    fx.program['take'].value=k/15,mode,st.angle,0.
    fx.render(gl.TRIANGLE_STRIP,vertices=4)
    ctx.enable(gl.BLEND)
def cross(x,y,w,c):
    r(x,y,w,w*.36,c)
    r(x,y,w*.36,w,c)
def clock(x,y,w,k):
    halo(x+w*.015,y+w*.08,1.84*w,1.8*w,ink('233042'),.52)
    ellipse(x,y+5,1.06*w,w*1.06,'364657')
    draw('watch',x,y,w,w)
    for a,l,b,c in ((-.97,.25,.034,'283843'),(.61,.36,.024,'283843'),(k//15*pi/30+2.47,.406,.015,'a84943')):
        line(x,y,x+l*w*sin(a),y-l*w*cos(a),b*w,ink(c))
    ellipse(x,y,.09*w,.09*w,'41404b')
    gleam(x-w*.29,y-w*.32,.66*w,.66*w,'fff3ce',.26)
def curtain(x,y,w,h,t,shade=1,flare=True):
    # track, rings, moving folds
    r(x,y-17,w+34,12,'314953');r(x,y-21,w+34,3,'d3ddcc')
    for i in range(8):
        r(x-w*.45+i*w*.13,y-5,5,23,'658890')
    q=.013*sin(t*1.77)
    draw('linen',x+w*q,y+.5*h,w,h,-q*.43,c=shade)
    for i in range(6):
        u=x-w*.495+(i+.55)*w/6+w*q
        r(u,y+h*.48,3,h*.90,'d5f8de',.13)
        r(u-13,y+h*.49,5,h*.94,'1d3045',.092)
    r(x+w*q,y+h*.92,w,5,'153449',.38)
    if flare:gleam(x+w*.4,y+135,w*.48,h*1.24,'ebffda',.16)
def wall(f):
    rect(-1600,-1220,4900,2280,'a4b5b3')
    for q in range(-3,8):
        draw('ward',q*450,121,451,1060,c=(.726,.787,.848))
        r(q*450+223,120,3,1060,'728788',.58)
    for u in range(-6,14):
        draw('ceramic',u*232,f-143,232,284,c=(.76,.85,.93))
    for y,h,c in ((-304,15,'45606d'),(-294,7,'bbd1c1'),(-287,24,'758c91'),(-274,6,'405362'),(-240,9,'647782'),(-32,10,'3a5062'),(-16,24,'24374a'),(-3,5,'9aa7a5')):
        r(740,f+y,4270,h,c)
    for u in range(-3,7):
        m=148+u*382
        r(m,f-262,8,36,'31475b')
        ellipse(m,f-254,5,5,'c1d8cd')
def sign(x,y,w):
    halo(x,y,2.35*w,2.12*w,ink('203242'),.39)
    r(x+3,y+5,w+16,w+14,'354954')
    r(x,y,w+7,w+7,'8b9e99')
    r(x,y,w,w,(1.,.967,.89))
    cross(x,y,.66*w,'b3191d')
    gleam(x,y,3.02*w,2.86*w,'fff1bf',.11)
def windows(x,y,w,h,t):
    halo(x-18,y+54,w*1.58,h*1.4,ink('1f4353'),.35)
    r(x,y,w+38,h+39,'607683')
    r(x,y,w+24,h+20,'eaf3df')
    draw('glass',x,y,w,h,c=(1.01,1.065,1.045),op=1)
    l=x-w*.5
    b=y+h*.5
    rect(l+18,y-h*.5+16,w-36,h-35,(1.24,1.22,1.11),.66)
    for i in range(18):
        q=w/18;hh=57+67*sin(i*37.)**2
        r(l+q*(i+.5),b-hh*.5-20,q+1,hh,'96b4bf',.49)
        r(l+q*(i+.47),b-hh*.5-20,5,hh+42,'a3b2b7',.39)
    for i in (.33,.666):r(l+i*w,y,16,h,'6b838c');r(l+i*w+8,y,5,h,'fffce2')
    r(x,y-h*.112,w,13,'8ba3a1')
    r(x,b,w+70,26,'46576b');r(x,b-9,w+72,12,'eee6c9')
    for i in range(8):
        r(x,y-.5*h+13+i*26,w,19,'54727e',.68)
        r(x,y-.5*h+16+i*26,w,7,'a4b9b7')
    for xx in (-.42,.09,.29):
        r(x+w*xx,y-.5*h+105,3,205,'506470')
    gleam(x-w*.22,y+.07*h,w*1.32,h*1.81,'ffecc5',.23)
def doors(x,f):
    r(x,f-465,683,944,'4b6271')
    r(x,f-465,658,928,'9aacab')
    for d in (-1,1):
        u=x+d*158
        r(u,f-447,312,890,'66858b')
        draw('entry',u,f-498,d*310,740,c=(.8,.88,.9))
        r(u,f-617,239,319,'344f61')
        draw('glass',u,f-617,221,302,op=1,c=(1.34,1.36,1.29))
        r(u,f-619,198,268,'b5d6cc',.54)
        for a in range(6):r(u,f-746+15*a,199,7,'446471',.35)
        r(u,f-160,306,270,'728f95')
        r(u,f-95,276,143,'516975')
        r(u,f-143,275,4,'c0ccc8')
        r(u-d*107,f-350,29,151,'304955')
        r(u-d*109,f-352,15,136,'b5c3b7')
        r(u-d*93,f-356,5,131,'485c60')
    r(x,f-456,5,890,'eae3ba')
    r(x,f-6,620,7,'ffe5b4')
    gleam(x,f-6,920,108,'fff1c7',.53)
def chairs():
    for i in range(3):
        x=1120+i*253
        halo(x+31,706,470,84,ink('151f2e'),.76)
        draw('chair',x,594,234,250,c=(.72,.85,.95))
        r(x,516,164,5,'84acb5',.29)
        for dx in (-67,67):r(x+dx,713,29,13,'26323e')
def dust(k,high=1):
    t=k/15
    for j in range(90):
        x=660+1190*sin(12*j+.021*t)
        y=420+608*sin(35.17*j+.025*t)
        a=sin(j*3.8+t)
        sz=2.1+4.3*(.5+.5*sin(j*1.71))**4
        with shine():
            ellipse(x,y,sz,sz,'fff5c8',high*(.135+.16*a))
            if a>.39:halo(x,y,sz*7,sz*7,ink('ffe5b8'),.084*high)
def grade(k,cyan=False):
    st.grade=(.997,1.001,1.002,1.)
    st.vign=.74;st.expval=.985
    st.satval=.17;st.bloom=.87
    st.dream=.258 if cyan else .198
def corridor(k):
    begin()
    _,z0,x0,y0=lastcam(732)
    impact=max(0,k-5)
    follow=step(0,14,k)
    if k<47:
        z=z0+.018*follow+.032*step(8,46,k)
        x=x0+min(10,k)*1.5+58*ease(k/14)-35*step(12,47,k)
        y=y0-47*step(0,10,k)-34*step(12,47,k)
        if k>=5:
            y-=20*exp(-.41*impact)*cos(impact*1.64)
            x+=7*exp(-.40*impact)*sin(impact*1.23)
    else:
        v=step(47,80,k)
        z=1.82+.126*v
        x=272-30*v;y=913+15*v
    cx=656+(720-x)/z;cy=874+(540-y)/z
    setcam3(cx,cy,z,0,(cx-930)*.86,(cy-550)*.56,.38)
    t=k/15
    with focus_layer(2.95 if k<47 else 8.25):
        with depth(.56):
            wall(713);windows(2000,137,548,618,t)
            doors(146,713)
            r(505,234,57,951,'49646f');r(524,234,12,951,'adbbac')
            sign(1281,206,145)
            clock(773,96,142,k)
            for u in (934,968):draw('wallbox',u,324,31,48)
            r(1281,313,196,4,'496575')
        with depth(.78):chairs()
    optical(k,713,0)
    with depth(.72):
        gleam(103,116,896,960,'a8dcf4',.16)
        gleam(1725,64,1621,1316,'fff2cc',.29)
    halo(620,876,1430,84,ink('1e3441'),.51)
    halo(451,891,963,93,ink('254255'),.31)
    light(1395,67,.83,t,True)
    runner(732+k,656,874,16,(1.08,1.,.99))
    optical(k,902,1)
    contact(k+732,656,874,16)
    halo(751,886,911,41,ink('152435'),(.15+.28*step(2,6,k)))
    with depth(1.3):
        with focus_layer(10.5):
            curtain(-175,-292,272,1532,t,.44,False)
            curtain(1914,-335,305,1564,t,.57,False)
    if k>=51:
        q=step(51,79,k)
        halo(1751-665*q,815-24*q,1029,1360,ink('182c43'),.36*q,.26)
    dust(k)
    optical(k,713,2)
    grade(k,True)
    if 3<=k<=6:st.sweep=(.0015,.0039 if k<5 else .0024,0.,0.)
