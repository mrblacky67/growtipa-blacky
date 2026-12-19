from cast import *
import cv2
import moderngl as gl,random,sys,subprocess,time,imageio_ffmpeg
from pathlib import Path
W,H=1440,1080
SW,SH=2160,1620
ctx=gl.create_standalone_context(require=330)
print(ctx.info['GL_RENDERER'],flush=True)
def mk(shader,vs):
 return ctx.vertex_array(ctx.program(vertex_shader='#version 330\n'+vs,fragment_shader=Path(shader+'.glsl').read_text()),[])
quad=mk('sprite','''
uniform vec4 rect;uniform vec4 fmt;
uniform vec2 wind;uniform float skew;
out vec2 uv;out vec2 scr;
void main(){
 uv=(wind.x>.001)?vec2(gl_VertexID/2,gl_VertexID%2):vec2(gl_VertexID%2,gl_VertexID/2);
 if(wind.x>.001)uv.x/=64.;
 vec2 a=(uv-.5)*rect.zw;
 a.x+=skew*(uv.y-.5);
 if(wind.x>.001){
    float l=clamp((.5-uv.x)*3.1,0.,1.), q=l*wind.x;
    float k=sin(wind.y-5.*l);
    a.x-=q*rect.z*(.284+.021*k);
    a.y-=rect.w*q*(.132+.043*k+.024*sin(wind.y*.67-l*2.1));
 }
 float t=fmt.z;
 vec2 p=mat2(cos(t),sin(t),-sin(t),cos(t))*a;
 float w=1.+fmt.w*(uv.x-.5);
 scr=(rect.xy+p/w)/vec2(1440.,1080.);
 gl_Position=vec4((scr*2.-1.)*w,0.,w);
}''')
post=mk('post','''
out vec2 uv;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 gl_Position=vec4(uv*2.-1.,0.,1.);
}''')
spill=ctx.vertex_array(ctx.program(vertex_shader='''#version 330
out vec2 uv;
void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}
''',fragment_shader=Path('spill.glsl').read_text()),[])
bright=ctx.texture((SW,SH),4,dtype='f2')
bright.repeat_x=bright.repeat_y=False
bright_frame=ctx.framebuffer([bright])
post.program['emulsion'].value=3
canvas=ctx.texture((SW,SH),3,dtype='f2');canvas.repeat_x=canvas.repeat_y=False
scene=ctx.framebuffer([canvas])
frame=ctx.framebuffer([ctx.texture((W,H),3,dtype='f1')])
noise=ctx.texture((1024,1024),3,np.random.default_rng(202).integers(0,256,(1024,1024,3),dtype='u1').tobytes())
qform,qrect,qcolor=[quad.program[k] for k in ('fmt','rect','tint')]
post.program['noiseMap'].value=1
# The straight-alpha shader writes premultiplied RGB to transparent layers.
# Preserve alpha coverage independently; glints add light without adding opacity.
NORMAL_BLEND=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA)
LIGHT_BLEND=(gl.SRC_ALPHA,gl.ONE,gl.ZERO,gl.ONE)
ctx.blend_func=NORMAL_BLEND
texs={}
def texture(k,img=None):
 if k in texs:return texs[k]
 if img is None:img=Image.open('plates/'+k+'.png').convert('RGBA')
 b=np.array(img)
 b[:,:,:3]=(b[:,:,:3].astype('f')*(b[:,:,3:]/255.)+.5).astype('u1')
 tex=ctx.texture(img.size,4,b.tobytes())
 tex.repeat_x=tex.repeat_y=False
 tex.build_mipmaps()
 tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
 texs[k]=tex
 return tex
normals={}
quad.program['details'].value=2
qbody=quad.program['bodypart']
def lighting_map(i,m,k,part):
    alpha=np.asarray(part)[:,:,3]
    a=np.pad((alpha>96).astype('uint8'),3)
    distance=cv2.distanceTransform(a,cv2.DIST_L2,5)
    phi=cv2.GaussianBlur(distance,(5,5),.92)
    sy,sx=np.gradient(phi)
    maps=[.5-sx[3:-3,3:-3]*.49,.5-sy[3:-3,3:-3]*.49]
    if k==2:
        facemask=uncovered[i,m]/255.
        maps.append(facemask)
        # Eyebrows and the eye line remain face. Project the fringe across the forehead.
        dark=np.zeros_like(facemask)
        for t in (1,2,3):dark+=.3333*(1.-np.roll(facemask,(t,t//2),axis=(0,1)))
        dark=cv2.GaussianBlur(dark,(3,3),.67)
        maps.append(dark)
    else:maps+=[np.zeros_like(alpha),np.zeros_like(alpha)]
    tex=ctx.texture(part.size,4,np.uint8(np.clip(np.stack(maps,2)*255,0,255)).tobytes())
    tex.repeat_x=tex.repeat_y=False
    normals[i,k,m]=tex

def sat(x):return min(1.,max(0.,x))
def sm(x):
 x=sat(x);return x*x*(3.-2.*x)
def step(a,b,x):return sm((x-a)/(b-a))
def ease(x):return 1.-(1.-sat(x))**3
def osc(x):return .5+.5*sin(x)
def setcam(x=720,y=540,z=1,a=0):
 global camx,camy,scale,ca,sa,angle
 camx=x;camy=y;scale=z;ca=cos(a);sa=sin(a);angle=a
from contextlib import contextmanager
def setcam3(x=720,y=540,z=1,roll=0,truck=0,lift=0,dolly=.5):
 global params
 params=(x,y,z,roll,truck,lift,dolly)
 setcam(x,y,z,roll)
@contextmanager
def depth(d):
 old=camx,camy,scale,angle
 x,y,z,a,tx,ty,push=params
 q=push*(1-1/z)
 m=z*(1-q)/(1-q*d)
 dx=(d-z/m)
 setcam(x+tx*dx,y+ty*dx,m,a)
 try:yield
 finally:setcam(*old)
def screen(x,y):
 u,v=x-camx,y-camy
 return 720+(ca*u-sa*v)*scale,540+(ca*v+sa*u)*scale
def draw(k,x,y,w,h=None,a=0,c=1,op=1,kind=0,blur=0,yaw=0,wind=None):
 if op<.002:return
 tex=texs[k]
 if h==None:h=abs(w)*tex.height/tex.width
 if type(c)!=tuple:c=(c,c,c)
 x-=camx;y-=camy
 x,y=720+(ca*x-sa*y)*scale,540+(ca*y+sa*x)*scale
 w*=scale;h*=scale
 if abs(x-720)>720+.8*(abs(w)+h) or abs(y-540)>540+.8*(abs(w)+h):return
 tex.use(0)
 if kind in (1,2):
    normals[k].use(2)
    qbody.value=float(k[1])
 qrect.value=x,y,w,h
 qform.value=kind,blur,a+angle,yaw
 qcolor.value=(*c,op)
 if wind:
    quad.program['wind'].value=wind
    quad.render(gl.TRIANGLE_STRIP,vertices=130)
    quad.program['wind'].value=(0.,0.)
 else:quad.render(gl.TRIANGLE_STRIP,vertices=4)
dream=0.
def begin(bg=(.016,.008,.022)):
 global dream
 dream=0.
 global hud,hudcolor,sweep,prism,grade,expval,satval,vign,bloom,spot,streak,defoc,jx,jy,ink,burn,soft,lite,flash
 scene.use();ctx.viewport=0,0,SW,SH;scene.clear(*bg);ctx.enable(gl.BLEND)
 hud=hudcolor=sweep=prism=(0.,0.,0.,0.)
 grade=(1.,1.,1.,1.)
 expval=1.;satval=.09;vign=.48;bloom=.59;spot=(0,0,2.2,1.)
 streak=defoc=jx=jy=ink=burn=flash=0.;soft=.15;lite=(0.,-.4,0.)
 setcam3()
 quad.program['slant'].value=0.
 quad.program['bounds'].value=(0.,0.,1.,1.)
 quad.program["keyLight"].value=566.,13.,1.,0.
def finish(i):
 ctx.disable(gl.BLEND)
 canvas.build_mipmaps(max_level=6);canvas.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
 bright_frame.use();ctx.viewport=0,0,SW,SH
 canvas.use(0);spill.render(gl.TRIANGLE_STRIP,vertices=4)
 bright.build_mipmaps(max_level=7);bright.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
 bright.use(3)
 frame.use();ctx.viewport=0,0,W,H
 canvas.use(0);noise.use(1)
 for k,v in [('tone',(expval,satval,vign,bloom)),('aperture',spot),('lens',(streak,defoc,jx,jy)),('screen',(ink,burn,soft,float(i))),('light',(*lite,flash))]:post.program[k].value=v
 post.program['dream'].value=dream
 post.program["hud"].value=hud
 post.program["hudcolor"].value=hudcolor
 post.program["grade"].value=grade
 post.program["prism"].value=prism
 post.program["sweep"].value=sweep
 post.render(gl.TRIANGLE_STRIP,vertices=4)
