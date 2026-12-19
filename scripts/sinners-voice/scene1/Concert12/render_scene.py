"""From the Scene 1 directory run python render_scene.py with a local Final/Mix.wav."""
from pathlib import Path
import subprocess as sp,time,sys
import imageio_ffmpeg
import film as f
from PIL import Image
ff=imageio_ffmpeg.get_ffmpeg_exe()
out=Path("Final")
movie=out/'Rushia - The Concert.mp4'
preview=out/'Rushia - Preview.mp4'
common=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-metadata','title=Rushia | The Concert - Cut 12']
def master(cpu=False):
    out.mkdir(exist_ok=True)
    assert f.marks[-1]==825 and f.FPS==15
    opts=['-c:v','libx264','-threads','7','-preset','fast','-crf','14'] if cpu else ['-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','15','-b:v','0']
    cmd=[ff,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1440x1080','-framerate','15','-i','pipe:0','-i',str(out/'Mix.wav'),'-map','0:v:0','-map','1:a:0','-t','55','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p']+opts+['-g','30','-c:a','aac','-b:a','320k']+common+[str(movie)]
    start=time.monotonic()
    with sp.Popen(cmd,stdin=sp.PIPE) as w:
        try:
            for k in range(55*f.FPS):
                f.take(k);f.finish(k)
                raw=f.frame.read(components=3,alignment=1)
                w.stdin.write(raw)
                if k in (16,38,49,67,68,90,108,124,144,155,165,202,212,225,241,267,340,362,366,367,378,436,453,467,476,484,528,644,668,708,720,723,726,727,735,740,753,765,782,791,806,824):
                    Image.frombytes('RGB',(1440,1080),raw).save(out/('Frame %03d.jpg'%k),quality=97,subsampling=0)
                if k%90==0:print(k,round(time.monotonic()-start,2),'s',flush=True)
        finally:
            w.stdin.close()
            if w.wait():raise RuntimeError('FFmpeg failed')
    print('825 frames',round(time.monotonic()-start,2),'s',flush=True)
def small():
    sp.run([ff,'-hide_banner','-loglevel','error','-y','-i',str(movie),'-vf','scale=960:720:flags=lanczos','-c:v','libx264','-preset','fast','-threads','7','-crf','18','-maxrate','2900k','-bufsize','5800k','-g','30','-c:a','aac','-b:a','192k']+common+[str(preview)],check=True)
if __name__=='__main__':
    if '--preview-only' not in sys.argv:
        try:master('--cpu' in sys.argv)
        except (BrokenPipeError,RuntimeError):
            if '--cpu' in sys.argv:raise
            master(True)
    small()
