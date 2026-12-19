"""Closed meshes extruded from the alpha contours of the user's musical items."""
from kinetic import *
from contextlib import contextmanager
from defocus import focus_layer
from scipy.spatial.transform import Rotation
target=ctx.framebuffer([ctx.texture((SW,SH),4,dtype='f2')],ctx.depth_renderbuffer((SW,SH)))
buff=target.color_attachments[0]
buff.repeat_x=buff.repeat_y=False
prog=ctx.program(vertex_shader="""#version 330
in vec3 vertex,normal;
in vec2 uv0;
uniform mat3 rot;
uniform vec4 gate;
out vec3 N,V;
out vec2 st;
void main(){
    vec3 p=rot*vertex;
    float dist=1.-p.z*.33;
    vec2 xy=(gate.xy+p.xy*gate.z/dist)/vec2(1440.,1080.);
    gl_Position=vec4((xy*2.-1.)*dist,(gate.w-p.z*.18)*dist,dist);
    V=p;N=rot*normal;st=uv0;
}""",fragment_shader="""#version 330
uniform sampler2D albedo;
uniform vec3 dye,rim;
uniform vec4 lighting;
in vec2 st;
in vec3 V,N;
out vec4 color;
void main(){
    vec3 L=normalize(vec3(.68,-.87,.89));
    float d=max(0.,dot(N,L));
    float side=1.-abs(N.z);
    vec3 face=texture(albedo,st).rgb;
    float stripe=pow(.5+.5*cos(18.*V.y+6.*V.x+lighting.y+N.x*5.),8.);
    vec3 coat=mix(face,vec3(1.),lighting.x);
    float edge=pow(clamp(1.-abs(N.z),0.,1.),2.);
    vec3 refl=vec3(.33,.51,.91)*(.29+.47*max(0.,-N.x))+.075;
    vec3 outc=coat*dye*mix(refl,vec3(1.18,1.12,1.03),d);
    float spec=pow(max(0.,dot(N,normalize(L+vec3(0,0,1)))),11.);
    outc+=rim*(.43*spec+edge*(.065+.35*d)+stripe*(.06+.14*d));
    if(st.x<0.)outc=(.12+.68*d)*dye*vec3(.99,.65,.43)+rim*(.095+.17*stripe);
    color=vec4(mix(outc*lighting.z,rim*.4,lighting.w),1.);
}""")
combine=ctx.vertex_array(ctx.program(vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",fragment_shader="""#version 330
in vec2 uv;uniform sampler2D tex;out vec4 c;
void main(){c=texture(tex,uv);}"""),[])
meshes={}
def solid(label,mask,thick,tex,white):
    h,w=mask.shape
    m=max(w,h)
    data=[]
    def quad(a,b,c,d,n,face=False):
        for x,y,z in [a,b,c,a,c,d]:
            data.append(((x-w*.5)/m,(y-h*.5)/m,z,*n,x/w if face else -1,y/h))
    t=thick*.5
    # Merge horizontal runs on the two faces to keep the native fret markings.
    for y,row in enumerate(mask):
        spans=np.where(np.diff(np.r_[0,row,0])!=0)[0]
        for x,u in spans.reshape(-1,2):
            for z,sign in ((t,1),(-t,-1)):
                quad((x,y,z),(u,y,z),(u,y+1,z),(x,y+1,z),(0,0,sign),True)
        for x in np.where(row)[0]:
            for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                if 0<=x+dx<w and 0<=y+dy<h and mask[y+dy,x+dx]:continue
                a=x+max(dx,0);b=y+max(dy,0)
                u=a+abs(dy);v=b+abs(dx)
                quad((a,b,t),(u,v,t),(u,v,-t),(a,b,-t),(dx,dy,0))
    vb=ctx.buffer(np.array(data,'f').tobytes())
    meshes[label]=ctx.vertex_array(prog,[(vb,'3f 3f 2f','vertex','normal','uv0')]),tex,white
def prepare():
    a=np.asarray(native('Sheet Music: Piano Note'))
    mask=(a[:,:,0]<80)&(a[:,:,3]>80)
    mask=mask[3:29,4:29].copy()
    mask[0:6,22:]=False;mask[2:4,21]=True
    mask[7:18,11]=True
    solid('note',mask,.154,texs['white'],1.)
    duo=np.zeros((28,36),bool)
    duo[:,:14]=np.pad(mask[:,0:14],((2,0),(0,0)))
    duo[:-2,20:34]=mask[:,0:14]
    for x in range(11,34):
        y=round((34-x)*.13)
        duo[y:y+5,x]=True
    solid('duo',duo,.138,texs['white'],1.)
    for i in [0,1,3]:
        tex=texs[('inst',i)]
        im=Image.frombytes('RGBA',tex.size,tex.read())
        a=np.asarray(im.resize((96,round(96*im.height/im.width)),0))
        solid('g'+str(i),a[:,:,3]>110,.093,tex,0.)
prepare()
@contextmanager
def ensemble(sigma=0):
    target.use()
    target.clear(0,0,0,0,depth=1.)
    ctx.disable(gl.BLEND);ctx.enable(gl.DEPTH_TEST)
    try:yield
    finally:
        ctx.disable(gl.DEPTH_TEST)
        ctx.enable(gl.BLEND)
        st.scene.use()
        with focus_layer(sigma):
            ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
            buff.use(0);combine.render(gl.TRIANGLE_STRIP,vertices=4)
            ctx.blend_func=st.NORMAL_BLEND
def airborne(name,x,y,size,angles,tint,rim,light,t,depth=0.,fog=.0):
    x,y=screen(x,y)
    size*=st.scale
    if x<-.85*size or x>1440+.85*size or y<-.85*size or y>1080+.85*size:return
    vao,tex,blank=meshes[name]
    tex.use(0)
    rot=Rotation.from_euler('xyz',angles).as_matrix()
    prog['rot'].write(rot.T.astype('f').tobytes())
    prog['gate'].value=(x,y,size,depth)
    prog['dye'].value=tint;prog['rim'].value=rim
    prog['lighting'].value=(blank,t*2.2,light,fog)
    vao.render(gl.TRIANGLES)
def orbit(s,front=False):
    t=s.t;k=s.k
    ivory=(1.36,1.05,.67)
    cool=(.42,1.04,1.45)
    coral=(1.4,.24,.19)
    black=(.105,.051,.129)
    brass=(1.38,.64,.24)
    ink=s.name in ('ink','white')
    abyss=s.name in ('tide','blue','rain')
    bold=s.name in ('orbit','clock','fire','scar','tide','bloom')
    if front:
        if k>=661 or k<46:return
        # Heavy pieces skim the bottom or upper corner of the lens. Avoid the eyes.
        with ensemble(3.75):
            for j,v in s.passby(2168,1.37,873,815):
                hi=j%3==0
                y=(88 if hi else 972)+80*cos(t*4+j)
                a=sin(j*2.7+t)
                name='g0' if j%4==1 and bold else ('duo' if j%2 else 'note')
                size=880 if name=='g0' else 335
                airborne(name,v,y,size,(.44,1.15*sin(.8*t+j),-.32+a*.42),black if ink else (.41,.21,.28),s.lit,.58,t)
        return
    if k>=661:return
    # One continuous staff carries the melody, wrapping behind the runner.
    amp=110 if not bold else 195
    def ribbon(x):
        return 368+amp*sin(.0053*x+.96*t)+103*cos(.0031*x-.54*t)
    if k>=46 and s.name not in ('hall','void'):
        for x in range(int(s.l)-20,int(s.r)+30,42):
            for m in range(-2,3):
                y=m*19
                line(x,ribbon(x)+y,x+42,ribbon(x+42)+y,2.45,black if ink else s.sun,.56 if ink else .35)
        with ensemble(1.15):
            for j,x in s.passby(154,.39,105,246):
                a=t*2.31+j*3.53
                y=ribbon(x)+17*((j*3)%5-2)
                tint=black if ink else (cool if abyss else (ivory,coral,ivory,brass)[j%4])
                airborne('duo' if j%4==2 else 'note',x,y,77+41*cos(j*1.76)+17*s.power,
                    (.28*sin(a),a*.63,-.28+.35*cos(.92*a)),tint,s.sun,1.,t,.07,.04)
    if k<25:return
    with ensemble(.58):
        # Guitars circle the city on a slower, separate orbit to the notes.
        for j,x in s.passby(1490 if bold else 2017,.222,555,833):
            a=1.08*t+j*2.36
            y=(339 if s.name!='hall' else 262)+153*sin(.83*a)
            d=(868 if bold else 547)*(1.+.176*sin(a))
            col=(.05,.046,.13) if ink else (1.39,1.14,1.12)
            airborne('g'+str([0,3,0,1][j%4]),x,y,d,(.43*cos(.7*a),.98*sin(.77*a),-.74+.44*sin(a)+j%2*3.14),
                       col,black if ink else s.sun,1.08,t,.41,.065)
        if bold or k>=117:
            for j,x in s.passby(468,.58,421,279):
                a=.86*t+2.98*j
                y=485+267*sin(a*1.42)+40*cos(a*2.2)
                tint=black if ink else ((cool,ivory,coral)[j%3] if abyss else (ivory,brass,coral)[j%3])
                airborne('duo' if j%2 else 'note',x,y,162+61*sin(a*2)+36*s.power,
                    (.44*cos(a),2.7*t+j*3.41,-.57*sin(a*1.6)),tint,black if ink else s.sun,1.,t,-.24)
