from stage import *
import stage as fx
from functools import lru_cache
fps=24
F=720
amp=np.load('syllables.npy')
def pop(p,w=.21):
 return 1-exp(-sat(p)*7.)*cos(sat(p)*7.+w)
def bump(x,w):return exp(-(x/w)**2)
def tint(c):return tuple(v/255. for v in rgb(c))
def light(x,y,w,opacity=.4,id='ffbd76',h=None,roll=0):
 draw(id,x,y,w,h or w,roll,1.,opacity)
def key(x,y,k,t):
 quad.program['keyLight'].value=x,y,k,t
def blade(x,y,w,t,k=1):
 light(x,y,w*1.7,k*.53,'92eeff')
 draw('star',x,y,w,None,t,1.62,k)
 draw('star',x,y,w*.69,None,-.6*t,1.44,k*.63)
floor=mk('floor','''out vec2 uv;
void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);
gl_Position=vec4(uv*2.-1.,0.,1.);}''')
class Camera:
 def __init__(self,distance,pitch,yaw,roll,aimY=105,aimX=0,focal=1050,center=344):
    self.a=(distance,pitch,aimY,focal)
    self.b=(yaw,roll,aimX,center)
 def project(self,x,y,z):
    d,p,h,f=self.a
    a,r,u,v=self.b
    dx=cos(a)*(x-u)-sin(a)*z
    dz=sin(a)*(x-u)+cos(a)*z
    k=f/max(45,d+dz*cos(p)+(h-y)*sin(p))
    return (600+dx*k,v+((h-y)*cos(p)-dz*sin(p))*k,k)
 def ground(self,t,ring=0):
    for j,(name,token) in enumerate([('tiles','check'),('dial','clock'),('arch','hall')]):
        texs[token].use(j);floor.program[name].value=j
    for name,value in [('eye',self.a),('aim',self.b),('mood',(ring,t,0.,0.))]:
        floor.program[name].value=value
    floor.render(gl.TRIANGLE_STRIP,vertices=4)
 def bank(self):
    _,r,_,v=self.b
    setcam(600-sin(r)*(337.5-v),v+cos(r)*(337.5-v),1,r)
points=ctx.buffer(reserve=4096*32,dynamic=True)
spark=ctx.vertex_array(ctx.program(vertex_shader=Path('spark.vert').read_text(),fragment_shader=Path('spark.frag').read_text()),[(points,'4f 4f/i','position','options')])
rng=np.random.default_rng(23301)
cloud=rng.random((730,8))
jewels=rng.random((274,8))
def particles(t,density=.83,delta=0.,swirl=0.,origin=(600,295),force=0.,burst=0.,foil=False):
 a,b,c,d,e,g,h,l=cloud.T
 depth=.08+d**4*1.9
 x=((a*1730+39*t*depth+delta*depth+34*np.sin(2*t+e*45))%1730)-242
 y=(b*991-t*(21+56*g)*depth+28*np.cos(t*1.07+c*21))%991-154
 radius=np.hypot(x-origin[0],y-origin[1])
 theta=np.exp(-(radius/600.)**2)*swirl
 xx=origin[0]+np.cos(theta)*(x-origin[0])-np.sin(theta)*(y-origin[1])
 yy=origin[1]+np.sin(theta)*(x-origin[0])+np.cos(theta)*(y-origin[1])
 z=(.78+3.5*l**5)*(depth*.41+.68)
 kind=np.where(depth>1.36,-1.,np.where(h>.971,1.,0.))
 z*=np.where(kind<0,6.53,np.where(kind==1,4.65,1.))
 opacity=np.where(kind<0,.14,.69)*(.52+.48*np.sin(t*(1.18+3*g)+a*34)**2)
 opacity*=density*(.36+.76*np.exp(-((x-597)/354)**2))
 out=np.stack((xx,yy,z,z*(.68+.34*h),e*4+.64*t,kind,c,opacity),axis=1)
 if force>0:
    a,b,c,d,e,g,h,l=jewels.T
    r=48+burst*(240+810*b)*force
    phi=a*6.28318+burst*.29*(e-.5)
    x=origin[0]+r*np.cos(phi)
    y=origin[1]+r*.79*np.sin(phi)+134*burst**2
    size=(.53+d**2*5.4)*(1.-burst*.47)
    k=np.where(e>.82,1.,np.where((g>.7)&foil,2.,0.))
    w=size*np.where(k==1,5.,np.where(k==2,1.7,1.))
    pa=np.stack((x,y,w,w*np.where(k==1,1.,np.where(k==2,2.,.63+(1.-burst)*2.)),phi+pi/2+burst*h,k,h,(.19+.8*l)*(1.-sm(burst))),axis=1)
    out=np.vstack((out,pa))
 points.write(np.float32(out).tobytes());spark.render(gl.TRIANGLE_STRIP,vertices=4,instances=len(out))
def contact(i,x,y,s,flip,hit,fade=1.,tilt=0):
 # Foreshorten a cast shadow away from the key. Sole positions do not depend on head or shoulder motion.
 dd=atan2((x-hit)*.59,249.)
 length=25.4*s
 draw(('projected',i),x+sin(dd)*length*.41,y+cos(dd)*length*.41,s*72*flip,length,-dd,c=.24,op=.64*fade)
 draw(('projected',i),x,y+13*s,63*s*flip,30*s,0,c=(.95,.58,.67),op=.21*fade,blur=1.3)
 draw('shadow',x,y+.45*s,43*s,8.8*s,op=.89*fade)
 for xx in [-6.8,7.4]:
    draw('shadow',x+xx*flip*s,y+s*.062,21*s,3.48*s,c=.12,op=fade)
def actor(i,x,y,s,t,flip=1,tilt=0,arm=0,other=.2,nod=0,look=0,vocal=True,prop=None,shade=1.,mode=1,soft=0,blink=0,anchor=True,alpha=1.,gust=0,stretch=1,expression=-1,release=0.,aim=(600,320)):
 # hands and held objects transform together about a shared end joint
 ph=t*2*pi*128/60
 u=ph+.57*i
 body=sin(u*.5)*.26+.43*sin(.5*u-.43)+.19*sin(1.21*t+.6*i)
 drop=.55*sin(u-.64)+.17*sin(u*2.0-.87)
 hx=flip*(body+.65*tilt);hy=.65*drop
 a=tilt+flip*(.064*sin(.5*u+.6)+.17*nod+.017*drop)
 def loc(dx,dy):
    if anchor:return x+s*(dx*flip+.4*hx),y+s*(dy+hy)
    return x+s*(dx*flip*cos(tilt)-dy*sin(tilt)+hx),y+s*(dx*flip*sin(tilt)+dy*cos(tilt)+hy)
 def layer(k,m,cx,cy,w,h,angle=0,kshade=1):
    draw((i,k,m),cx,cy,w*flip*s,h*s,angle,c=shade*kshade,op=alpha,kind=mode,blur=soft)
 ang0=0 if anchor else tilt
 # coattails follow one beat behind a shoulder turn
 capeA=ang0+flip*(.086+.073*sin(.5*u-.72)+.27*gust)
 layer(0,0,*loc(-.22,-16.05),64,64,capeA,.83)
 def armature(side,r,held):
    r=side*r
    pivotX,pivotY=loc(7.79*side,-14.37)
    theta=ang0-r*flip
    length=stretch*(1.+.055*sin(u-.41))
    def stepTo(h):
        return pivotX-sin(theta)*s*h*length,pivotY+cos(theta)*s*h*length
    ax,ay=stepTo(4.);gx,gy=stepTo(7.9)
    ex,ey=stepTo(12.5)
    if held=='lock':
        # The optical target is in the same local space as the animated wrist.
        u0=release
        ex=ex*(1-u0)+aim[0]*u0
        ey=ey*(1-u0)+aim[1]*u0-137*4*u0*(1-u0)
        size=s*11.9*(1-u0)+235*u0
        light(ex,ey,size*2.32,.29+.28*u0,'92eeff')
        spin=.14*flip+.099*sin(t*2)+pi*2*u0
        draw('dl',ex,ey,size*(.15+.85*abs(cos(2*pi*u0))),size,spin,.83,alpha,blur=soft,yaw=.254*sin(2*pi*u0))
    if held=='card':card(i,ex,ey,s*10.8,theta+.95*side*flip,rot=.35*sin(4*t),c=1.,op=alpha,blur=soft)
    layer(3,0,ax,ay,6.,10*length,theta,1.)
    if held=='lock':
        blade(ex-size*.212,ey-size*.292,size*.75,t,.41+.36*osc(u))
    return ex,ey
 # Positive local X follows the facing direction, including mirrored shots.
 grip=armature(1,arm+.093*sin(.5*u-.32),prop)
 layer(1,0,x if anchor else loc(0,-16)[0],y-16*s if anchor else loc(0,-16)[1],64,64,ang0)
 dx,dy=loc(0,-15.32)
 lip=float(amp[min(F-1,int(t*24+.5))])*(1. if not anchor or i==0 else .638+.334*osc(i*3.02+ph*.44))
 if expression<0:
    m=(0 if lip<.18 else 2 if lip<.51 else 5 if lip<.74 else 6) if vocal else 0
    if look<-.4 and m==0:m=4
    if ((t+i*.37)%2.89<.086 or blink>.4) and expression<0:m=1
 else:m=expression
 # pivot below mouth, rotate about collar without detaching from the neck
 layer(2,m,dx+.68*s*sin(a)+hx*.56*s,dy-.60*s*(1.-cos(a)),64,64,a,1.026)
 armature(-1,other+.088*sin(u*.5+1.),None)
 return grip
def falling(t,depth=1,n=16,shake=0,off=0,spread=1.,dim=1.):
 for j in range(n):
    a,b,c,d,e,l,g,h=cloud[j+81*depth]
    z=([.23,.58,1.6][depth])*(.5+.79*b)
    x=-270+(a*1730+z*(92*t+off)+67*sin(2.71*t+7*b))%1730
    y=-201+(c*1120+z*(208*t+shake)+46*sin(t*2.+d*19))%1120
    w=(33+e**2*55)*z*spread
    alpha=.4+.6*g
    if depth>0:alpha*=1.-.995*step(120,267,x)*step(1084,954,x)*step(0,117,y)*step(649,517,y)
    card(j%10,x,y,w,t*(1.25+2*l)+d*43,t*(2.2+g*3.6)+14*b,c=(.33+.61*h)*dim,op=alpha,blur=[1.52,.72,2.26][depth])
