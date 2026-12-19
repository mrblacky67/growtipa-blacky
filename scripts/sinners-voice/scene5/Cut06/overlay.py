"""Export the same pen mask in straight alpha for editorial reuse."""
import numpy as np,cv2
from script_title import Pen
from deliver import F,sp,ff
out=F/'Sinners Voice - Alpha.mov'
cmd=[ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-s','1440x1080','-framerate','15','-pix_fmt','rgba','-i','pipe:0','-an','-c:v','prores_ks','-threads','6','-profile:v','4','-pix_fmt','yuva444p10le','-alpha_bits','16','-vendor','apl0',str(out)]
pen=Pen()
src=np.full((1080,1440,4),[255,244,218,0],dtype='uint8')
with sp.Popen(cmd,stdin=sp.PIPE) as p:
    for k in range(213):
        mask,_=pen.ink(k-29)
        src[:,:,3]=mask
        p.stdin.write(src.tobytes())
    p.stdin.close()
    assert p.wait()==0
cv2.imwrite(str(F/'Sinners Voice - Transparent.png'),cv2.cvtColor(src,cv2.COLOR_RGBA2BGRA))
for f in [1,64,212]:
    alpha=sp.check_output([ff.get_ffmpeg_exe(),'-loglevel','error','-ss',str(f/15),'-i',str(out),'-frames:v','1','-vf','alphaextract','-f','rawvideo','-pix_fmt','gray','-'])
    x=np.frombuffer(alpha,np.uint8)
    print(f,len(x),x.min(),x.max(),(x>100).sum())
    assert len(x)==1440*1080 and x.min()==0 and (x.max()<5 if f<30 else x.max()>=249)
