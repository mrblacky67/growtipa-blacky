from perform import *
import direction as dr
from defocus import focus_layer
import stage as st
import bisect
# world space x right y up z toward audience. Independent optical axis and focal length.
for p in Path('../../scene1/Concert12/bg/kit').glob('*.png'):
 texture(p.stem,Image.open(p).convert('RGBA'))
for p in Path('../../scene1/Concert12/bg').glob('reverse_*.png'):
 if 'preview' not in p.stem:texture(p.stem,Image.open(p).convert('RGBA'))
def unit(v):return v/np.linalg.norm(v)
def lens(eye,target,mm,roll=0,off=(0,0)):
 global f,ox,oy,T,axes
 f=mm
 ox,oy=720+off[0],540+off[1]
 T=np.array(eye,float)
 fw=unit(np.array(target)-T)
 rt=unit(np.cross(fw,[0,1,0]))
 dn=np.cross(fw,rt)
 axes=np.stack([rt*cos(roll)-dn*sin(roll),rt*sin(roll)+dn*cos(roll),fw])
 # translate world-space mesh vertices into homogeneous clip coordinates.
 a=np.array([[2*mm/1440,0,ox/720-1],[0,2*mm/1080,oy/540-1],[0,0,1]])@axes
 b=np.column_stack((a,-a@T))
 mesh.program['mat'].write(b.T.astype('f').tobytes())
def project(p):
 X,Y,Z=axes@(np.array(p)-T)
 return ox+X*f/max(.01,Z),oy+Y*f/max(.01,Z),f/max(.01,Z)
def locate(x,y,z):return project((x,y,z))
mesh=ctx.vertex_array(ctx.program(vertex_shader="""#version 330
uniform mat4x3 mat;
uniform vec3 A,B,C,D;
uniform vec2 tiling;
out vec2 coord;
out float distancev;
void main(){
 vec3 p=gl_VertexID==0?A:gl_VertexID==1?B:gl_VertexID==2?C:D;
 vec3 h=mat*vec4(p,1.);
 coord=vec2(gl_VertexID%2,gl_VertexID/2)*tiling;
 distancev=h.z;
 gl_Position=vec4(h.xy,h.z-.18,h.z);
}""",fragment_shader="""#version 330
uniform sampler2D tex;
uniform vec4 col;
uniform vec2 info;
in vec2 coord;
in float distancev;
out vec4 frag;
void main(){
 vec4 t=texture(tex,fract(coord),info.x);
 vec3 c=t.rgb/max(.002,t.a);
 c*=col.rgb;
 float g=info.y;
 if(g==1.){
   float grain=dot(c,vec3(.3,.6,.1));
   float refl=sin(50.*coord.y+.2*sin(coord.x*10.));
   c+=vec3(.11,.032,.025)*smoothstep(.14,.6,grain)*(.57+.43*refl);
 }
 frag=vec4(c,t.a*col.a);
}"""),[])
U=[mesh.program[k] for k in ('A','B','C','D','col','tiling','info')]
def quad3(key,A,B,C,D,c=(1,1,1),op=1,tile=(1,1),blur=0,kind=0):
 if op<=.002:return
 texs[key].use(0)
 for u,v in zip(U,(A,B,C,D,(*c,op),tile,(blur,kind))):u.value=v
 mesh.render(gl.TRIANGLE_STRIP,vertices=4)
def panel(k,x,y,z,w,h,c=(1,1,1),op=1,tile=(1,1),blur=0):
 xa=x-w*.5;xb=x+w*.5;ya=y+h*.5;yb=y-h*.5
 quad3(k,(xa,ya,z),(xb,ya,z),(xa,yb,z),(xb,yb,z),c,op,tile,blur)
def flat(k,x,y,z,w,h,c=(1,1,1),op=1,tile=(1,1),kind=0):
 xa=x-w*.5;xb=x+w*.5;za=z-h*.5;zb=z+h*.5
 quad3(k,(xa,y,za),(xb,y,za),(xa,y,zb),(xb,y,zb),c,op,tile,0,kind)
def beam3(k,p,q,w,col,op=1,blur=0):
 x,y,z=project(p);u,v,s=project(q)
 if z>2200 or s>2200:return
 draw(k,(x+u)*.5,(y+v)*.5,w*(z+s)/2,hypot(u-x,v-y),atan2(x-u,v-y),col,op,blur=blur)
def fog(p,r,c,level=.4,aspect=1):
 x,y,z=project(p)
 if z<2200:halo(x,y,r*z,r*z*aspect,c,level)
def flare(p,r,c,level=1,streak=.62):
 x,y,z=project(p)
 if z>1600:return
 a=z*r
 if x< -3*a or x>1440+3*a or y<-3*a or y>1080+3*a:return
 halo(x,y,a*4,a*4,c,.54*level)
 halo(x,y,a*1.1,a*1.1,mix(c,(1.5,1.4,1.2),.54),1.55*level)
 halo(x,y,a*5,a*.062,c,streak*.56*level)
 if streak>.68:halo(x,y,a*.09,a*3.1,c,streak*.55*level,.52)
warm=(1.26,.395,.091);sun=(1.23,.726,.306);wine=(1.02,.083,.135);ice=(.12,.57,1.25);iris=(.59,.188,1.18);rose=(1.18,.102,.415)
def cues(t):
 global A,B,show,vol,accent,b,closing
 b=beat(t)
 closing=float(round(t*15)>=727)
 show=(.37+.63*step(0,1.53,t))*(1-closing)
 h=hit(t,2)
 accent=.65*h+.35*hit(t)
 vol=show*(.83+.17*accent)
 A,B=warm,wine
 for x,a,c in [(4.84,sun,warm),(9,rose,iris),(12.9,iris,ice),(16.75,warm,rose),(21.71,ice,iris),(25.91,sun,wine),(31.11,rose,iris),(34.95,ice,iris),(40.21,warm,wine),(43.46,iris,ice),(47.74,sun,warm)]:
    u=step(x-.2,x+.4,t)
    A=mix(A,a,u);B=mix(B,c,u)
def sky(t):
 draw('twilight',720-25*T[0],451,3700,1720,0,(.63,.72,.96))
 panel('city',0,1.88,-18,74,11,(.67,.73,1.02),1,(2,1),1.0)
 panel('city',5,.1,-11,53,8.3,(.55,.54,.79),1,(2,1),.45)
 flat('asphalt',0,0,4,67,68,(.72,.65,1.07),1,(8,8))
 for i in (-1,1):
    panel('festoon',i*12.7,5.7,0,11,2)
    panel('pennants',i*11,6,1.1,11,1.36,(.73,.51,.65))
    panel('truss',i*10.9,3.7,.91,.48,7.4,(.53,.62,.91),1,(1,8))
    panel('barrier',i*12,1,-2,11,2,(.45,.44,.76),1,(3,1))
    panel('truss',i*11.02,7.21,1.,1.55,.27,(.57,.47,.61),1,(3,1))
    for j in range(3):
        p=(i*(10.6+j*.42),7.2,1)
        panel('spotlight_front',*p,.48,.48)
        with shine():
            beam3('ray',p,(i*(7+6*sin(t*.74+j)),0,7+5*j),3.3,[A,B,A][j],.42*vol)
            flare(p,.72,A,.78*show)
def rigline(p,q,w,c):
 a=np.array(p);b=np.array(q);v=b-a
 s=np.array([-v[1],v[0],0]);s=.5*w*unit(s)
 quad3('white',a+s,b+s,a-s,b-s,c)
def led(t):
 # Illuminated panels behind the soloist. Animated abstract ribbons made of dots.
 panel('white',0,4.11,-3.68,14.8,6.15,(.043,.031,.083))
 panel('white',0,4.12,-3.63,7.90,4.97,(.022,.017,.043))
 vid.program['tn'].value=(t,beat(t),show,accent)
 vid.program['light0'].value=A;vid.program['light1'].value=B
 vid.program['mat'].write(mesh.program['mat'].read())
 vid.render(gl.TRIANGLE_STRIP,vertices=4)
vid=ctx.vertex_array(ctx.program(vertex_shader="""#version 330
uniform mat4x3 mat;
out vec2 uv;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 vec3 h=mat*vec4((uv.x-.5)*7.68,4.12+(.5-uv.y)*4.72,-3.6,1.);
 gl_Position=vec4(h.xy,h.z-.18,h.z);
}""",fragment_shader="""#version 330
uniform vec4 tn;uniform vec3 light0,light1;
in vec2 uv;out vec4 col;
void main(){
 float t=tn.x;
 vec2 p=(uv-.5)*vec2(1.63,1.);
 vec2 u=floor(p*94.)/94.;
 float r=length(u-vec2(.15*sin(.8*t),.09*cos(t)));
 float a=atan(u.y,u.x);
 float w=sin(13.*r-t*2.4+sin(a*3.+t)*1.5+cos(7.*u.y+t*.9));
 float bar=sin(u.y*16.+t*2.1+3.*sin(t*.7+u.x*6.));
 float v=.085+.16*pow(max(0.,w),4.)+.15*smoothstep(.54,.8,bar);
 float bloom=smoothstep(.1,.26,r)*(1.-smoothstep(.32,.55,r));
 float petal=abs(cos(3.0*a+.28*t+.44*cos(t*1.06+r*8.)));
 float daisy=exp(-abs(r-.38*petal)*85.)+.53*exp(-abs(r-.35*petal)*34.);
 v+=bloom*(daisy+.25*petal*petal)+.65*exp(-abs(r-.18)*57.);
 float dots=1.-.48*smoothstep(.2,.51,length(fract(p*94.)-.5));
 float f=clamp(.22+.67*smoothstep(.08,.4,r)+.19*tn.w,0.,1.);
 vec3 c=mix(light1,light0,.5+.5*sin(4.*a+3.*r+t*.63));
 col=vec4(vec3(.037,.026,.066)+tn.z*c*v*f*dots,1.);
}"""),[])
def venue(t,bl=0):
 sky(t)
 cool=(.22,.24,.36)
 dull=mix((.26,.31,.48),(.95,.75,.77),vol)
 led(t)
 # pitched canvas projects in depth. A second line of tassels recedes into the stage.
 for side in (-1,1):
    x=7.75*side
    quad3('roof_navy',(x,6.67,-3.65),(x,6.67,3.07),(x,1.35,-3.65),(x,1.35,3.07),mult(dull,.61))
    quad3('roof_canvas',(0,9,-3.75),(x,6.67,-3.75),(0,9,3.13),(x,6.67,3.13),mix((.15,.18,.32),(.90,.56,.43),vol),tile=(2,2))
    for z in [-3.42,-1.35,1.04,3.07]:
        rigline((0,9,z),(x,6.67,z),.11,(.103,.051,.082))
        if z in (-1.35,3.07):
            quad3('fringe',(0,8.99,z),(x,6.66,z),(0,7.88,z),(x,5.58,z),dull,tile=(2,1))
    for a1 in (4.18,6.49):
        panel('truss',a1*side,4.16,-2.8,.34,5.95,dull,1,(1,8))
    for yy in [2.53,3.97,5.41,6.66]:
        panel('white',5.35*side,yy,-2.65,2.25,.07,(.26,.168,.188))
    for k in range(3):
        for j in range(3):
            pos=(side*(4.62+.73*j),2.84+k*1.42,-2.48)
            panel('spotlight_front',*pos,.57,.57,mult(dull,.83))
            color=A if not (j+k)%3 else mix(A,B,.3+.48*osc(t*1.41+k))
            brightness=vol*(.44+.84*osc(k*.7+j*1.4+t*3.2)+.58*accent)
            with shine():
                flare(pos,.64,color,brightness,.77 if j==1 else .37)
                if j==1:
                    q=(side*(.5+3.35*sin(t*.99+k)),1.92+k*.56,2.03)
                    beam3('ray',pos,q,2.25,color,brightness*.39)
    for j in range(3):
        x1=side*(1.75+1.82*j)
        y1=8.1-.30*abs(x1)
        p=(x1,y1,1.2)
        panel('spotlight',*p,-side*.82,.82,dull)
        with shine():
            color=[A,B,mix(A,B,.38)][j]
            dest=(x1+sin(t*1.46+side*j)*2.3-1.28*side,1.23,.3)
            beam3('ray',p,dest,3.45,color,vol*.4)
            flare(p,.48,color,.69*vol,.7)
 # Reusable, small pendant. Critical when the rig powers down.
 panel('white',0,8.47,3.12,.032,1.17,(.1,.041,.071))
 panel('star',0,7.68,3.14,.82,.82,mix((1.2,.87,.53),(.31,.27,.35),closing))
 with shine():flare((0,7.68,3.14),.72,sun,(.59+accent*.24)*(1-closing),.76)

 flat('boards',0,1.35,-.16,15.6,7.12,mix(cool,(1.08,.73,.61),vol),tile=(3,2),kind=1)
 panel('roof_navy',0,.675,3.41,15.6,1.35,(.61,.48,.6),1,(4,1))
 panel('white',0,1.321,3.43,15.6,.057,mix((.172,.102,.152),(.98,.47,.24),vol))
 panel('truss',0,.93,3.42,15.5,.62,mult(dull,.68),1,(16,1))
 with shine():
    for xx in [-4.74,0,4.68]:
        flat('glow',xx,1.36,.21,6.72,6.08,mix(A,sun,.5),.67*vol)
        flat('glow',xx,0,9,6.7,13.1,mix(A,B,float(xx>0)),.43*vol)
    for side in [-1,1]:
        fog((side*4.72,3.9,-1.16),9.4,A,.265*vol)
        fog((side*2.22,1.83,1.16),6.,B,.46*vol,.84)
def edge(t):
 for side in [-1,1]:
    c=mix((.26,.27,.46),(.95,.69,.73),vol)
    x=side*7.5
    panel('truss',x,3.43,3.02,.53,6.91,c,1,(1,6))
    for j in range(4):
        panel('speaker',7.02*side,2.05+1.22*j,2.77,1.25,1.27,c)
    for j in [5.61]:
        panel('amp',j*side,1.655,3.12,1.05,.53,c)
        panel('white',j*side,1.969,3.12,1.07,.04,mult(A,.76*vol+.12))
    with shine():
        for j in range(3):
            p=(side*(1.97+1.66*j),1.42,3.26)
            fog(p,1.37,A,.35*vol,.4)
            flare(p,.26,A,.65*vol)
        fog((5.2*side,2.18,2.08),6.4,B,.22*vol)
def pose(t,i):
 e=show*(.62+.38*osc(beat(t)*pi/4))
 a=pi*beat(t)+i*.52
 face=[0,13,6,10,11][i]
 if i==2:
    # Phrasing at the foreground vocal cuts. Sustain notes through the jaw hold.
    k=round(t*15)
    face=6 if t<21.9 or 26.08<t<31.04 else (11 if cos(t*1.56)<.35 else 5)
    for lo,hi,keys in (
        (0,58,[(0,17),(4,6),(7,8),(9,18),(13,6),(15,17),(17,5),(20,7),(22,19),(24,16),(26,3),
               (28,8),(29,16),(31,3),(33,5),(34,6),(36,5),(37,3),(40,16),(41,8),
               (42,16),(45,17),(48,6),(51,17),(54,8),(55,2),(57,7)]),
        (58,97,[(58,7),(60,2),(61,3),(65,2),(66,3),(69,6),(73,3),(76,7),(80,2),(81,3),(84,6),(92,7),(94,2),(95,3)]),
        (97,195,[(97,18),(100,3),(103,16),(106,17),(109,8),(112,18),(115,8),
                 (117,16),(120,3),(123,16),(125,5),(126,18),(131,6),(133,8),
                 (134,7),(136,3),(138,16),(139,17),(141,8),(142,17),(145,8),
                 (146,6),(148,18),(151,17),(152,18),(155,6),(158,17),(160,8),
                 (162,5),(164,16),(165,3),(168,8),(169,17),(172,5),(173,3),
                 (177,16),(179,5),(181,11),(193,5)]),
        (219,253,[(219,7),(221,2),(222,7),(225,2),(226,7),(229,3),(232,5),(233,6),(237,5),(239,3),(242,6),(246,3),(249,6),(251,5)]),
        (292,331,[(292,3),(296,2),(297,7),(299,2),(300,7),(302,3),(303,6),(308,2),(309,7),(311,2),(312,7),(314,2),(315,3),(317,5),(318,3),(320,5),(321,6),(327,5)]),
        (389,428,[(389,5),(393,3),(395,7),(398,6),(419,7),(424,6)])):
        if lo<=k<hi:face=next(q for f,q in reversed(keys) if f<=k)
    if 20.9<t<21.1 or 25.4<t<26.:face=2
 if i==1:
    face=5 if sin(t*2.65)>.68 else 13
 if i!=2 and (t+i*1.82)%4.17<.115:face=5
 k=round(t*15)
 # Pose spacing is independent of the mouth and the drumstick contact clock.
 h=dr.held(k+i)-i
 bn=beat(h/15.)
 flick=(1.-step(.08,.49,(bn/2)%1))*step(.0,.07,(bn/2)%1)
 nod=.063+.038*sin(h*.123+i)+e*(.058*sin(bn*pi*.5-.36*i)+.023*flick)
 lean=.031*sin(pi*bn*.5+.73*i)*e-.021*cos(.98*t+i)
 if i==2:
    nod=dr.vocal(h)+.016*sin(t*2.72)
    lean=.026*sin(2.42*t+.4)+.15*dr.vocal(h-2)
 elif i==1:
    nod+=.062*e-.11*step(353,367,k)+.09*step(378,387,k)
    if 351<=k<389:face=11 if k<362 else 5 if k<364 else 0
 elif i==4:
    nod=.097+.071*sin(bn*pi-.47)*e
    lean=.015*cos(bn*pi*.5+.7)
 elif i==3 and 209<=k<253:
    face=11 if k<230 else (5 if k<232 else 1)
    nod=.126+.023*cos((bn+.11)*pi)-.154*step(232,241,h)+.023*step(242,251,h)
    lean=.014*sin(pi*bn*.5+.32)
 return face,nod,lean,e
members=[(4,1.51,1.82,-1.33,.058,-1),(3,3.83,1.35,.41,.066,-1),(1,-3.54,1.35,.84,.069,1),(2,-.43,1.35,1.78,.069,1)]
focus_member=None
def band(t):
 for i,x,y,z,sc,d in members:
    if focus_member==4 and i!=4:continue
    u,v,m=locate(x,y,z);s=sc*m
    if m>1880 or not (-28*s<u<1440+28*s):continue
    face,nod,lean,e=pose(t,i)
    cc=mix((.27,.25,.41),mix((1.03,.89,.85),A,.23),min(1,vol+.13))
    sigma=0. if focus_member in (None,i) else 9.8
    if focus_member==3 and 209<=round(t*15)<253 and i!=3:
        cc=mult(cc,.63)
        sigma=12.6
    # Resolve after the last piece, in the original back-to-front order.
    with focus_layer(sigma):
        flat('glow',x,y+.008,z,3.4,.81,(.018,.007,.05),.92)
        shadow(u,v,s)
        light(u+(320 if i in (1,4) else -310),v-44*s,.81+vol*.4,t,12.97<t<16.75 or 21.72<t<25.9 or 35<t<40)
        person(i,u,v,s,t,face,d,nod,lean,e,cc,0)
def debug(t=3):
 begin();cues(t);lens((1.02,4.3,20.6),(0,3.58,.25),1490)
 venue(t);band(t);edge(t)
 im=output();im.resize((920,690)).save('stage-test.jpg',quality=96)
if __name__=='__main__':debug()
