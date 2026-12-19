"""Join the revised hands and the black interval at frame 1333 of the long edit."""
import subprocess as sp
from pathlib import Path
import imageio_ffmpeg as ff
F=Path('Final')
old=Path('../../scene4/Cut05')
scene4=Path('../../scene4/Cut06')
origin=old/'Final/Rushia - Scenes 3 and 4.mp4'
pic=Path('Study/Picture.mp4')
master=F/'Rushia - Ward - Cut 06.mp4'
part=scene4/'Final/Rushia - Run - Cut 06.mp4'
combined=F/'Rushia - Scenes 3 to 5.mp4'
test=F/'Run to Ward - Cut 06.mp4'
def run(*args):
    sp.run([ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
sound=['-ar','48000','-c:a','aac','-b:a','320k','-movflags','+faststart']
color=['-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def mux(shots,audio,out):
    path=Path('Study')/(out.stem+'.ffconcat')
    rows=['ffconcat version 1.0']
    for f,frames in shots:
        rows.extend(["file '"+f.resolve().as_posix()+"'",f'duration {frames/15:.8f}'])
    path.write_text(chr(10).join(rows)+chr(10),encoding='utf8')
    run('-f','concat','-safe','0','-i',path,'-i',audio,'-map','0:v:0','-map','1:a:0','-c:v','copy',*sound,out)
def preview():
    run('-ss','84','-i',combined,'-vf','scale=960:720:flags=lanczos','-c:v','libx264','-crf','17','-preset','fast','-threads','8',*color,*sound,test)
if __name__=='__main__':
    prefix=scene4/'Study/Prefix.mp4'
    assert prefix.exists()
    run4=[(prefix,713),(scene4/'Study/End.mp4',20)]
    ward=[(pic,300)]
    # Only the first 733 frames belong to this stand-alone chapter.
    # The remaining vocal tail is already in Ward.wav and Combined.wav.
    run('-i',old/'Final/Run.wav','-t',str(733/15),'-c:a','pcm_s24le','Study/Run733.wav')
    mux(run4,Path('Study/Run733.wav'),part)
    mux(ward,F/'Ward.wav',master)
    mux([(old/'Study/Link.mp4',600)]+run4+ward,F/'Combined.wav',combined)
    preview()
    run('-ss','5.8','-i',master,'-map','0:v','-an','-c:v','libx264','-preset','fast','-crf','15','-threads','6',*color,'-movflags','+faststart',F/'Sinners Voice - Guitar.mp4')
