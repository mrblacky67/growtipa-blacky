"""Midnight Heist, one 16:9 picture. All cue times are 24 fps frame numbers."""
from clues import *
from bisect import bisect_right
marks=[0,22,45,71,89,113,135,158,167,179,225,250,269,315,327,339,350,360,372,384,395,406,417,428,452,472,494,530,552,577,589,608,630,661,675,700,720]
profile=[4,3,2,5,7,9,6,1,0,8]
def compose(f):
 ix=bisect_right(marks,f)-1
 start,end=marks[ix:ix+2];n=end-start;local=f-start;p=local/n
 t=f/24
 begin()
 if start==0:grouping(f,p,0)
 elif start==22:grouping(f,p,1)
 elif start==45:line(t,p,[4,7,6],0)
 elif start==71:face(t,p,0,'lock',1,throw=True)
 elif start==89:wheel(t,p)
 elif start==113:black(t,p,1)
 elif start==135:black(t,p)
 elif start==158:triple(t,p,5,6,8)
 elif start==167:triple(t,p,1,7,3)
 elif start==179:grouping(f,p,3)
 elif start==225:line(t,p,[8,2,9],1)
 elif start==250:line(t,p,[9,4,7],0)
 elif start==269:table(t,p)
 elif start<428:dossier(t,p,profile[marks.index(start)-marks.index(315)])
 elif start==428:black(t,p)
 elif start==452:black(t,p,1)
 elif start==472:grouping(f,p,2)
 elif start==494:line(t,p,[8,2,6],1)
 elif start==530:line(t,p,[6,5,4],0)
 elif start==552:line(t,p,[4,8,1],1)
 elif start==577:face(t,p,1,None,-1)
 elif start==589:black(t,p,1)
 elif start==608:black(t,p)
 elif start==630:circle(t,p)
 elif start==661:iris(t,p)
 elif start==675:face(t,p,6,'lock',1,throw=True)
 elif start==700:finale(t,p)
 if start in (0,113,315,428,494,589,675,700):
    fx.flash+=.497*bump(local,1.67)
    fx.burn+=.357*bump(local,4.56)
 if end in (113,315,428,494,589,675,700):fx.flash+=.494*bump(end-f,1.61)
 if start<315 or start>=428:
    if start not in (630,661):
        fx.streak+=.149*bump(local,2.05)+.124*bump(end-f,1.85)
        fx.defoc+=1.67*bump(local,2.41)
    if start in (22,71,179,225,250,472,552):fx.burn+=.49*bump(local,3.17)
    if start==269:fx.spot=(0,0,.25+1.21*ease(p*2.86),1.)
 fx.jx=.00045*sin(f*1.38)
 fx.jy=.00049*cos(f*1.791)
 finish(int(f+.49))
def render(i,n=1):
 # Integrate shutter samples in a separate GPU buffer. Do not sample across cuts.
 k=bisect_right(marks,i)-1
 a,b=marks[k:k+2];start=a
 for sample in range(n):
    f=min(b-.002,max(a,i+(sample-(n-1)*.5)*(.166 if start in (45,71,225,250,494,530,552) else .26)/n))
    compose(f)
    ctx.copy_framebuffer(keep[sample],frame)
 combine.use();ctx.viewport=0,0,W,H
 for j in range(3):keep[min(j,n-1)].color_attachments[0].use(j)
 blend.render(gl.TRIANGLE_STRIP,vertices=4)
 return combine.read(components=3,alignment=1)
def layer():return ctx.framebuffer([ctx.texture((W,H),3,dtype='f1')])
keep=[layer() for _ in range(3)]
combine=layer()
blend=mk('shutter','''out vec2 uv;
void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}''')
for n,id in enumerate(('a','b','c')):blend.program[id].value=n
def movie():
 cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-s','1920x1080','-r','24','-i','-','-i','Mix.wav','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','h264_nvenc','-preset','p6','-rc','vbr','-cq','16','-b:v','0','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-movflags','+faststart','Midnight Heist - Refrain.mp4']
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE);tm=time.monotonic()
 for i in range(F):
    proc.stdin.write(render(i,3))
    if i%48==0:print(i,'/',F,round(time.monotonic()-tm,2),flush=True)
 proc.stdin.close();assert proc.wait()==0
 print('Master complete',F,round(time.monotonic()-tm,2),flush=True)
if __name__=='__main__':
 if 'movie' in sys.argv:movie()
 else:
    for j in sys.argv[1:]:
        a=Image.frombytes('RGB',(W,H),render(int(j),3))
        a.resize((960,540),1).save('look'+j+'.jpg',quality=95)
