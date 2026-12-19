"""Single monochrome oscilloscope driven by Belle B. Stage petals appear only after the reveal."""
from perform import *
from score import VO
from scipy.ndimage import gaussian_filter1d
from scipy.signal import hilbert, resample_poly
import soundfile as sf
raw,r=sf.read('Audio/Belle B.mp3')
raw=raw.mean(1) if raw.ndim==2 else raw
# Compute the acoustic envelope, accent and vocal energy directly from the supplied file.
sample=resample_poly(raw,2000,r)
analytic=hilbert(sample)
rms=np.sqrt(gaussian_filter1d(sample**2,33))
level=np.clip(rms/.106,0,1.27)**.69
air=np.clip(gaussian_filter1d(abs(np.gradient(sample)),14)*16,0,1.15)
analytic/=np.maximum(.016,rms)
chron=np.arange(len(level))/2000.
grid=np.linspace(-.5,.5,1800)
signal=ctx.texture((1800,1),4,dtype='f4')
signal.repeat_x=False;signal.filter=gl.LINEAR,gl.LINEAR
scope=mk('echo','''
out vec2 uv;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 gl_Position=vec4(uv*2.-1.,0.,1.);
}''')
scope.program['spline'].value=4
def env(t):
 return float(np.interp(t,chron,level,left=0,right=0))
def update(k):
 t=(k-VO)/15
 live=env(t)
 a=sm(k/294)
 g=.61*a+.39*step(172,279,k)
 op=step(9,29,k)
 lift=step(285,300,k)
 x=grid
 def fetch(a,clip=level):
    return np.interp(a,chron,clip,left=0,right=0)
 # Speech advances at normal speed through the centre. Use the local
 # energy and its high frequency content to shape each crest.
 u=t+x*(1.37+.44*g)
 h=fetch(u)
 c=fetch(u,air)
 w=np.cos(x*pi)**1.36
 mag=(.09+.91*w)*(.44+.56*live)*(39+139*g)
 phase=x*(69+19*g)-t*4.27+1.82*np.sin(19*x+t*.81)
 voice=np.tanh(fetch(t+x*.111,analytic.real))*.135
 primary=mag*(h*(np.sin(phase)+.38*np.sin(phase*1.61+.75*t)+voice)+.25*c*np.sin(3.12*phase+.3*t))
 longwave=(11+32*g)*w*(.18+.71*h)*np.sin(27*x+2.02*t)
 body=gaussian_filter1d(primary,3.3)+longwave+1.45*w*np.sin(x*17+t*3)
 # Feed a single displacement and its local slope to the screen-space filter.
 body=gaussian_filter1d(body,1.3+5.8*g**2)
 body*=1.-.26*lift
 slope=np.gradient(body)*len(body)/W
 signal.write(np.stack([body,slope,h,c],1).astype('f').tobytes())
 signal.use(4)
 scope.program['cue'].value=(k/300.,op,lift,live)
 ctx.disable(gl.BLEND)
 frame.use()
 ctx.viewport=0,0,W,H
 scope.render(gl.TRIANGLE_STRIP,vertices=4)
rng=np.random.default_rng(5613)
specks=rng.random((195,6))
petals=rng.random((91,6))
# The daisy at the window supplies the shape and palette of the suspended petals.
flower=cut('Daisy')
petal=blank(14,14)
petal.alpha_composite(flower.crop((4,0,9,5)),(5,5))
texture('petal',petal.resize((196,196),0))
texture('flower',flower.crop((0,0,16,11)).resize((192,132),0))
texture('daisy',cut('Potted Daisy').resize((216,384),0))
def flowers(k,n,intensity,vortex=False):
 t=k/15
 for i,(x,y,z,ph,a,b) in enumerate(petals[:n]):
    u=2*pi*a+t*(.81+.83*ph)
    if vortex:
        theta=2*pi*x-.29*t*(.51+ph)
        rad=(.16+y*.86)*(595+35*cos(t+ph))
        X=720+rad*1.46*cos(theta)+sin(u)*28
        Y=540+rad*sin(theta)+55*sin(.56*u)
    else:
        X=(x*1790+37*sin(u)+t*(b-.56)*97)%1790-169
        Y=(y*1500+t*(38+87*z)-17*sin(u))%1500-201
    w=(6+z**3*27+91*z**26)*(1+.29*ph)
    blur=.69+z**10*3.23
    draw('petal',X,Y,w*2.1*(.24+.79*abs(sin(u))),w*1.85,u+.2*t,
        mix((.63,.76,1.43),(1.53,.74,.83),b),intensity*(.21+.76*ph),blur=blur)
    if z>.64:
        with shine():halo(X,Y,w*2.8,w*2.8,(1.,.43,.63),.17*intensity,u)

# Only the first eight concert frames share the white light of the waveform.
stage_image=ctx.texture((W,H),3,dtype='f1')
stage_image.repeat_x=stage_image.repeat_y=False
stage_image.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
current=ctx.framebuffer([stage_image])
opening=mk('reveal','''
out vec2 uv;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 gl_Position=vec4(uv*2.-1.,0.,1.);
}''')
opening.program['picture'].value=0
def reveal(k):
    ctx.copy_framebuffer(current,frame)
    stage_image.build_mipmaps(max_level=6)
    frame.use()
    ctx.viewport=0,0,W,H
    stage_image.use(0)
    opening.program['reveal'].value=(1-step(299,308,k))**1.36
    opening.render(gl.TRIANGLE_STRIP,vertices=4)
