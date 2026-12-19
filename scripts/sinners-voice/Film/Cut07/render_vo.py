"""Render the 20-second English voiceover with the centred waveform."""
from pathlib import Path
import paper
import imageio_ffmpeg
import subprocess as sp
from contextlib import contextmanager
study=Path("Study")
study.mkdir(exist_ok=True)
@contextmanager
def encoder(name):
    out=study/(name+'.mp4')
    proc=sp.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
                   '-s','1440x1080','-framerate','15','-i','pipe:0','-vf',
                   'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
                   '-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','14','-b:v','0',
                   '-g','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
                   '-movflags','+faststart',str(out)],stdin=sp.PIPE)
    try:
        yield proc.stdin
    finally:
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('Error encoding '+name)
def render():
    with encoder('Bloom') as f:
        for k in range(300):
            f.write(paper.render(k))
            if k%60==59:print(k+1,'/300',flush=True)
if __name__=='__main__':render()
