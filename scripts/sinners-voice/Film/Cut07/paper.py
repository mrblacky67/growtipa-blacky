"""Render only the first 300 frames of Slipping. The concert reuses the old IDR at 300."""
import sys,math
from pathlib import Path
from math import sin,cos
import numpy as np,moderngl as gl
from PIL import Image
import captions
root=Path('../..')
sys.path.insert(0,str(root/'scene3/Cut05'))
from source import item
import voice
W,H=1440,1080
ctx=gl.create_standalone_context(require=330)
print(ctx.info['GL_RENDERER'],flush=True)
vs="""#version 330
out vec2 uv;
void main(){
    uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);
}"""
def shader(tag):
    prog=ctx.program(vertex_shader=vs,fragment_shader=Path(tag+'.glsl').read_text())
    return ctx.vertex_array(prog,[])
final=shader('silver')
layer=ctx.texture((W,H),3,dtype='f2')
layer.repeat_x=layer.repeat_y=False
stage=ctx.framebuffer([layer])
screen=ctx.framebuffer([ctx.texture((W,H),3)])
signal=ctx.texture((1800,1),2,dtype='f4')
signal.repeat_x=False
label=ctx.texture((W,224),4)
for i,name in enumerate(('flower','wave','type')):final.program[name].value=3+i
# Each native daisy petal has its own hinge at the central disk.
sprite=ctx.program(vertex_shader="""#version 330
uniform vec4 pivot;
uniform vec4 pose;
uniform vec2 lift;
uniform vec2 origin;
out vec2 uv;
out float shade;
void main(){
    int j=gl_VertexID%34; int row=gl_InstanceID;
    uv=vec2(float(j/2)/16.,float(row+j%2)/24.);
    vec2 c=(uv*vec2(16.,24.)-origin);
    float r=length(c);
    float z=sin(pose.y)*c.x+sin(pose.z)*c.y+lift.x*r*r*.058;
    c*=cos(pose.yz);
    c+=vec2(lift.y*c.y*c.y*.009,-lift.x*.024*r*r);
    c=mat2(cos(pose.x),sin(pose.x),-sin(pose.x),cos(pose.x))*c;
    float w=max(.68,1.-z*.0085);
    vec2 p=pivot.xy+c*pivot.z/w;
    shade=1.+.16*sin(pose.y-.75*pose.z)+.012*z;
    gl_Position=vec4((p/vec2(720.,540.)-1.)*w,0.,w);
}""",fragment_shader="""#version 330
in vec2 uv;
in float shade;
uniform vec4 hue;
uniform vec4 pose;
uniform vec4 pivot;
uniform sampler2D art;
uniform float tip;
out vec4 frag;
void main(){
    vec4 t=textureLod(art,uv,pose.w);
    if(t.a<.002 || 24.*uv.y<tip)discard;
    vec3 rgb=t.rgb/max(.001,t.a);
    float facet=1.-.048*step(fract((uv.x+.78*uv.y)*7.),.35)*pivot.w;
    frag=vec4(rgb*hue.rgb*facet*shade,t.a*hue.w);
}""")
quad=ctx.vertex_array(sprite,[])
a=item('Daisy')
native=np.asarray(a.crop(a.getbbox()))
def texture(a,mult=8):
    arr=np.repeat(np.repeat(a,mult,0),mult,1)
    tex=ctx.texture((arr.shape[1],arr.shape[0]),4,arr.tobytes())
    tex.repeat_x=tex.repeat_y=False
    tex.build_mipmaps()
    tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
    return tex
plant=native.copy()
y,x=np.indices(native.shape[:2])
leaf=(native[:,:,1]>native[:,:,0]*1.3)&(native[:,:,3]>64)
white=(native[:,:,2]>160)
gold=(native[:,:,2]<70)&~leaf&(native[:,:,3]>64)
# The original Daisy uses two source colours for each part.
for m,v in [(leaf,99),(leaf&(native[:,:,1]>204),132),(white,170),(white&(native[:,:,0]>224),232),
            (gold,92),(gold&(native[:,:,1]>210),138)]:
    plant[m]=[v,v,v,255]
def part(mask):
    z=plant.copy()
    z[~mask]=0
    return texture(z)
# Leaves hinge independently while the stem grows up from its lowest pixel.
left=leaf&(x<6)
right=leaf&(x>=9)&(y>13)&(y<18)
plant[15,8]=plant[15,7]
right[15,8]=True
stem=part(leaf&~left&~right)
disc=part(gold)
leaves=(part(left),part(right))
# Segment five blades by their authored sprite silhouettes.
zones=np.zeros_like(x)
zones[(x<7)&(y>=4)&(y<9)]=1
zones[(y<5)&(x<10)]=2
zones[(x>=10)&(y<=7)]=3
zones[(x>=10)&(y>=8)]=4
sections=[part(white&(zones==i)) for i in range(5)]
def draw(tex,x,y,s,angle=0,yaw=0,pitch=0,curl=0,bend=0,color=(1,1,1),alpha=1,lod=0,fold=0,origin=(8.9,6.93),tip=0.):
    if alpha<=0:return
    tex.use(0)
    sprite['origin'].value=origin
    sprite['tip'].value=tip
    sprite['pivot'].value=x,y,s,fold
    sprite['pose'].value=angle,yaw,pitch,lod
    sprite['hue'].value=*color,min(alpha,1.)
    sprite['lift'].value=curl,bend
    quad.render(gl.TRIANGLE_STRIP,vertices=34,instances=24)
def sm(u):u=min(1,max(0,u));return u*u*(3.-2.*u)
def step(a,b,t):return sm((t-a)/(b-a))

# Render paper and combustion separately so that the moving flame follows actual silhouette pixels.
combust=shader('flame')
burnt=ctx.texture((W,H),3,dtype='f2')
burnt.repeat_x=burnt.repeat_y=False
fire=ctx.framebuffer([burnt])
combust.program['fuel'].value=1

# Size is relative to Cut 04. The waveform and contact point stay in full-frame coordinates.
FLOWER_SCALE=.68
combust.program['ratio'].value=FLOWER_SCALE

def pose(t):
    # The base stays exactly at the node (720,540) with a one-pixel overlap.
    size=FLOWER_SCALE*(16.48+1.18*step(1.,5.18,t)+.56*step(5.2,13.,t))
    wilt=step(10.28,16.26,t)
    tilt=.042*sin(.83*t+.67)+.014+.127*wilt-.06*step(16.2,18.85,t)
    bend=.337*sin(1.38*t)-.43*wilt
    def offset(u,v):
        a,b=u-8.9,v-6.93
        a+=.009*bend*b*b
        return np.array([a*cos(tilt)-b*sin(tilt),a*sin(tilt)+b*cos(tilt)])*size
    pos=np.array([720.,540.95])-offset(10.,24.)
    return pos,size,tilt,bend,offset

def flower(t):
    (X,Y),s,tilt,bend,offset=pose(t)
    wilt=step(10.28,16.26,t)
    grow=step(.84,3.19,t)
    if grow<=0:return
    # Bud and foliage are separate anchored pieces of the native GT Daisy.
    for i,(u,v,sign,start) in enumerate([(6.21,17.52,1,1.95),(7.74,15.4,-1,2.16)]):
        f=step(start,start+.94,t)
        if not f:continue
        x,y=np.array([X,Y])+offset(u,v)
        a=tilt+sign*((1.-f)*1.36+.074*sin(t*1.76+.31*i)-.17*wilt)
        draw(leaves[i],x,y,s*f,a,alpha=step(0,.14,f),origin=(u,v))
    # Clip the existing rows from below. The pixel size never stretches.
    draw(stem,X,Y,s,tilt,bend=bend,color=(.987,)*3,tip=24.-15.*grow)
    bud=step(2.88,3.63,t)
    if not bud:return
    head=tilt+.072*sin(t*1.23)+.115+.214*wilt
    turn=.148*sin(t*.78)+.053
    # Keep the lower centre of the growing disk inside the uppermost visible stem cell.
    rootpoint=np.array([X,Y])+offset(9.50,24.-15.*grow+.13*bud)
    a,b=.60*cos(turn),1.98
    X,Y=rootpoint-s*bud*np.array([a*cos(head)-b*sin(head),a*sin(head)+b*cos(head)])/(1.-.0085*.6*sin(turn))
    for i in [2,1,3,4,0]:
        first=[3.94,3.64,3.34,3.54,3.83][i]
        opened=step(first,first+1.19,t)
        fold=1.-opened
        rotate=[2.49,1.07,.39,-1.01,-2.33][i]
        yaw=turn+sin(i*2.43)*.136+.043*cos(t*1.72+i)+fold*.19
        pitch=.10*cos(t*1.33+.34*i)+.102*wilt+fold*.13
        curl=.23*fold+.063*sin(1.29*t+2*i)+.12*wilt
        spin=head+rotate*fold+.024*sin(t*2.+i)+.12*sin(opened*math.pi)
        scale=(.34*bud+.66*opened)*(1.+.052*sin(math.pi*opened))
        light=.98-.096*wilt+.038*sin(t*.75+i)-.18*fold
        draw(sections[i],X,Y,s*scale,spin,yaw,pitch,curl,0,(light,)*3,bud,0,1)
    draw(disc,X,Y,s*bud,head,turn,alpha=bud)

# Each ember starts on a real flower pixel, at the time the front reaches that pixel.
rng=np.random.default_rng(20123)
sparks=[]
pixels=np.argwhere(plant[:,:,3]>128)
for j in range(254):
    v,u=pixels[rng.integers(0,len(pixels))]+rng.random(2)
    when=16.24+v*.114
    for _ in range(2):
        pos,s,tilt,bend,offset=pose(when)
        x0,y0=pos+offset(u,v)
        px,py=720.+(x0-720.)/FLOWER_SCALE,540.+(y0-540.)/FLOWER_SCALE
        when=16.24+(py-74.+.076*abs(px-747.))/158.
    sparks.append((x0,y0,when+rng.uniform(-.08,.12),*rng.random(7)))
spark=texture(np.array([[[255,255,255,255]]],np.uint8))
def ash(t):
    if t<16.16:return
    ctx.enable(gl.BLEND)
    ctx.blend_func=gl.SRC_ALPHA,gl.ONE
    for x0,y0,start,a,b,c,d,e,f,g in sparks:
        age=t-start
        span=.51+1.12*g
        if age<0 or age>span:continue
        u=age/span
        x=x0+FLOWER_SCALE*((a-.37)*age*176+sin(age*6+b*6.3)*u*23.)
        y=y0-FLOWER_SCALE*((62+122*d)*age+68*age*age)
        alpha=(1.-step(19.36,19.97,t))*step(0,.13,u)*(1.-step(.34,1.,u))*(.61+.44*c)*(.74+.26*sin(f*31+t*16))
        sz=(2.3+4.84*e*e)/20.
        draw(spark,x,y,sz,.21+g*3.2+age*(b-.5)*9.,.97*sin(t*5+c),alpha=alpha,origin=(8.,12.))
    ctx.disable(gl.BLEND)

def render(k):
    t=k/15
    stage.use()
    stage.clear(0.,0.,0.,1.)
    ctx.enable(gl.BLEND)
    ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
    flower(t)
    ctx.disable(gl.BLEND)
    layer.build_mipmaps(max_level=6)
    layer.use(1)
    fire.use()
    combust.program['now'].value=t
    combust.render(gl.TRIANGLE_STRIP,vertices=4)
    ash(t)
    burnt.build_mipmaps(max_level=6)
    data,cue=voice.update(k)
    signal.write(data)
    screen.use()
    burnt.use(3);signal.use(4);label.use(5)
    j,a=captions.cue(k)
    if j>=0:label.write(captions.glyph(j).tobytes())
    final.program['cue'].value=cue
    final.program['opacity'].value=a
    final.render(gl.TRIANGLE_STRIP,vertices=4)
    return screen.read(components=3,alignment=1)

def proof(ks,name,cols=3,width=400):
    height=width*3//4
    page=Image.new('RGB',(width*cols,height*math.ceil(len(ks)/cols)))
    for n,k in enumerate(ks):
        im=Image.frombytes('RGB',(W,H),render(k))
        page.paste(im.resize((width,height),1),((n%cols)*width,n//cols*height))
    page.save('Study/'+name+'.jpg',quality=96)
if __name__=='__main__':
    proof([18,24,33,42,47,55,64,72,97,137,175,215],'Growth')
    proof([244,248,252,256,260,264,268,272,276,280,284,289],'Ash')
    proof([247,254,261,268,275,282],'Fire',width=480)
