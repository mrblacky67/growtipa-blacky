from cast import *
import cv2
import moderngl as gl,random,sys,subprocess,time,imageio_ffmpeg
from pathlib import Path
W,H=1920,1080
SW,SH=2880,1620
ctx=gl.create_standalone_context(require=330)
print(ctx.info['GL_RENDERER'],flush=True)
def mk(shader,vs):
 return ctx.vertex_array(ctx.program(vertex_shader='#version 330\n'+vs,fragment_shader=Path(shader+'.glsl').read_text()),[])
quad=mk('sprite','''
uniform vec4 rect;uniform vec4 fmt;
out vec2 uv;out vec2 scr;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 vec2 a=(uv-.5)*rect.zw;
 float t=fmt.z;
 vec2 p=mat2(cos(t),sin(t),-sin(t),cos(t))*a;
 float w=1.+fmt.w*(uv.x-.5);
 scr=(rect.xy+p/w)/vec2(1200.,675.);
 gl_Position=vec4((scr*2.-1.)*w,0.,w);
}''')
post=mk('post','''
out vec2 uv;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 gl_Position=vec4(uv*2.-1.,0.,1.);
}''')
canvas=ctx.texture((SW,SH),3,dtype='f2');canvas.repeat_x=canvas.repeat_y=False
scene=ctx.framebuffer([canvas])
frame=ctx.framebuffer([ctx.texture((W,H),3,dtype='f1')])
noise=ctx.texture((1024,1024),3,np.random.default_rng(202).integers(0,256,(1024,1024,3),dtype='u1').tobytes())
qform,qrect,qcolor=[quad.program[k] for k in ('fmt','rect','tint')]
post.program['noiseMap'].value=1
ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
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
        for t in (1,2,3,4):dark+=.25*(1.-np.roll(facemask,(t,t//2),axis=(0,1)))
        dark=cv2.GaussianBlur(dark,(3,3),.67)
        maps.append(dark)
    else:maps+=[np.zeros_like(alpha),np.zeros_like(alpha)]
    tex=ctx.texture(part.size,4,np.uint8(np.clip(np.stack(maps,2)*255,0,255)).tobytes())
    tex.repeat_x=tex.repeat_y=False
    normals[i,k,m]=tex
for i in range(10):
 for j in range(7):
    for k,a in enumerate(avatar(i,j)):
        if j and k!=2:continue
        lighting_map(i,j,k,a)
        a=a.resize((a.width*5,a.height*5),0)
        texture((i,k,j),a)
for i in range(10):
 alpha=flat(i).getchannel('A').resize((240,200),0).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 silhouette=fill(320,238,'#130917')
 mask=Image.new('L',silhouette.size,0);mask.paste(alpha,(40,8));silhouette.putalpha(mask.filter(ImageFilter.GaussianBlur(6.)))
 texture(('projected',i),silhouette)
for p in Path('plates').glob('*.png'):texture(p.stem)
def sat(x):return min(1.,max(0.,x))
def sm(x):
 x=sat(x);return x*x*(3.-2.*x)
def step(a,b,x):return sm((x-a)/(b-a))
def ease(x):return 1.-(1.-sat(x))**3
def osc(x):return .5+.5*sin(x)
def setcam(x=600,y=337.5,z=1,a=0):
 global camx,camy,scale,ca,sa,angle
 camx=x;camy=y;scale=z;ca=cos(a);sa=sin(a);angle=a
def draw(k,x,y,w,h=None,a=0,c=1,op=1,kind=0,blur=0,yaw=0):
 if op<.002:return
 tex=texs[k]
 if h==None:h=abs(w)*tex.height/tex.width
 if type(c)!=tuple:c=(c,c,c)
 x-=camx;y-=camy
 x,y=600+(ca*x-sa*y)*scale,337.5+(ca*y+sa*x)*scale
 w*=scale;h*=scale
 if abs(x-600)>600+.8*(abs(w)+h) or abs(y-337)>338+.8*(abs(w)+h):return
 tex.use(0)
 if kind==1:
    normals[k].use(2)
    qbody.value=float(k[1])
 qrect.value=x,y,w,h
 qform.value=kind,blur,a+angle,yaw
 qcolor.value=(*c,op)
 quad.render(gl.TRIANGLE_STRIP,vertices=4)
def begin(bg=(.016,.008,.022)):
 global grade,expval,satval,vign,bloom,spot,streak,defoc,jx,jy,ink,burn,soft,lite,flash
 scene.use();ctx.viewport=0,0,SW,SH;scene.clear(*bg);ctx.enable(gl.BLEND)
 grade=(1.,1.,1.,1.)
 expval=1.;satval=.29;vign=.63;bloom=.58;spot=(0,0,2.2,1.)
 streak=defoc=jx=jy=ink=burn=flash=0.;soft=.15;lite=(0.,-.4,0.)
 setcam()
 quad.program["keyLight"].value=566.,13.,1.,0.
def finish(i):
 ctx.disable(gl.BLEND)
 frame.use();ctx.viewport=0,0,W,H
 canvas.build_mipmaps(max_level=6);canvas.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
 canvas.use(0);noise.use(1)
 for k,v in [('tone',(expval,satval,vign,bloom)),('aperture',spot),('lens',(streak,defoc,jx,jy)),('screen',(ink,burn,soft,float(i))),('light',(*lite,flash))]:post.program[k].value=v
 post.program["grade"].value=grade
 post.render(gl.TRIANGLE_STRIP,vertices=4)
def card(i,x,y,w,a=0,rot=0,c=1,op=1,blur=0):
 # Turning about the card's vertical axis swaps front and back at 90 degrees.
 sc=cos(rot)
 width=w*max(.009,abs(sc))
 draw('card'+str(i if sc>=0 else 10),x,y,width,w*1.446,a,c*(.7+.3*abs(sc)),op,0,blur,sin(rot)*.42)
def clock(x,y,w,t,ang=0,c=1,b=0):
 draw('clock',x,y,w,None,ang,c,blur=b)
 for j,theta in [(0,t*.52+ang+1.4),(1,t*1.68+ang-1.81)]:
    s=w*(.39+j*.16)
    draw('needle',x+sin(theta)*s*.181,y-cos(theta)*s*.181,s*.15,s,theta,c,blur=b)
def shine(x,y,w,t,gold=True,k=1):
 draw('ffbd76' if gold else '92eeff',x,y,w,op=k)
 draw('star',x,y,w*.51,None,t,c=1.8,op=k)
