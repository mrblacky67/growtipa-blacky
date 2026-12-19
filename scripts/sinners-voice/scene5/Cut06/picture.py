"""Render at 15 fps on the local GPU. Run from scene5/Cut06."""
import sys,subprocess as sp
from pathlib import Path
import imageio_ffmpeg as ff
import match as b
from proof import sheet
N=b.END
BLACKFRAME=bytes(1440*1080*3)
def rgb(k):
    if k<b.BLACK:return BLACKFRAME
    b.shot(k)
    b.st.finish(k)
    return b.frame.read(components=3,alignment=1)
def encode(path,ks):
    args=[ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1440x1080','-framerate','15','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','14','-b:v','0','-g','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(path)]
    with sp.Popen(args,stdin=sp.PIPE) as proc:
        try:
            for k in ks:
                proc.stdin.write(rgb(k))
                if k%45==0: print('picture',k,flush=True)
        finally:
            proc.stdin.close()
            if proc.wait():raise IOError('encode')
if __name__=='__main__':
    for d in ['Study','Final']:Path(d).mkdir(exist_ok=True)
    if '--proof' in sys.argv:
        sheet([-1,0,29,30,38,50,74,86,87,119,120,182,200,230,256,299],b.shot,'Continuity',4,348)
        encode('Study/Motion.mp4',[*range(86,123),*range(150,186),*range(249,270)])
    else: encode('Study/Picture.mp4',range(N))
