"""A running splice is two complete exposures registered to the same stride."""
from worlds import *
import chart as ed

slide=mk('slide',vs)
plates=[ctx.texture((W,H),3,dtype='f1') for i in range(2)]
pair=[ctx.framebuffer([p]) for p in plates]
for j,a0 in enumerate(('srcA','srcB','prop')):slide.program[a0].value=4+j
def expose(k,n,z,x,y):
    movie_frame(k,n,z,x,y)
    st.finish(k)
def cross(k):
    a,b,r,shape,cut=ed.wipes[k]
    _,z,x,y=ed.camera(k)
    for name,fbo in zip((a,b),pair):
        expose(k,name,z,x,y)
        ctx.copy_framebuffer(fbo,frame)
    guitar=shape=='g0'
    tint=(1.15,.63,.44) if cut%3 else (.54,.73,1.2)
    tilt=.146 if cut in (66,277,411,521,661) else -.182 if cut in (146,341,456,631) else .34
    slope=tilt+.044*r if guitar else .086*sin(2.3*cut)
    sx=720.-(1470. if guitar else 990.)*r
    if guitar:
        setcam3()
        with ab.ensemble():
            size=2020 if cut in (66,201,341,456,557,631) else 2270
            center=458+88*sin(cut*2.4)
            ab.airborne('g0',sx+(540-center)*slope,center,size,(.02,.32+.29*r,-pi*.5+atan(slope)),(.65,.54,.66),tint,.70,k/15)
    frame.use()
    ctx.viewport=0,0,W,H
    ctx.disable(gl.BLEND)
    plates[0].use(4);plates[1].use(5);ab.buff.use(6)
    slide.program['gate'].value=(sx,slope,float(guitar),78.+19.*sin(3.*cut))
    slide.program['accent'].value=tint
    slide.render(gl.TRIANGLE_STRIP,vertices=4)
def raw():
    return frame.read(components=3,alignment=1)
def shot(k):
    if k in ed.wipes:cross(k)
    else:expose(k,*ed.camera(k))
    return raw()

# A fogged, warm paper print. The present-tense cuts into the solo stay violet.
yy,xx=np.mgrid[-1:1:270j,-1:1:360j].astype(np.float32)
edges=np.clip(.35*(xx*xx+yy*yy)**1.6,0,1)
def silver(data,k):
    a=np.frombuffer(data,'uint8').reshape(H,W,3)
    v=cv2.resize(a,(360,270),interpolation=cv2.INTER_AREA).astype('f')/255.
    lum=v@np.array([.28,.62,.10],'f')
    glow=cv2.GaussianBlur(np.maximum(0,lum-.38),(0,0),6.)
    glaze=cv2.GaussianBlur(lum,(0,0),13.)
    spill=edges*(.23+.13*sin(k*.28))+.13*glaze+.68*glow
    spill+=.12*np.exp(-((xx+.86+.07*sin(.19*k))**2)/.045)
    # Preserve the blacks around the pupils and instrument strings.
    strength=.70 if k-1 in ed.flash and k+1 in ed.flash else 1.
    spill=np.clip(spill*strength,0,.78)
    grey=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
    t=cv2.addWeighted(a,.19,cv2.cvtColor(grey,cv2.COLOR_GRAY2RGB),.81,0)
    lut=np.linspace(0,1,256,dtype='f')[:,None]
    lut=np.clip((lut**.83)*np.array([244.,239.,221.])+[37,31,29],0,255).astype('uint8')
    t=cv2.LUT(t,lut.reshape(256,1,3))
    mask=cv2.resize(spill,(W,H),interpolation=cv2.INTER_LINEAR)
    film=1.-(1.-t.astype('f')/255.)*(1.-mask[:,:,None])
    return np.clip(film*[255.,254.,248.],0,255).astype('uint8').tobytes()
