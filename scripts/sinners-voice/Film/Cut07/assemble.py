"""Assemble the five production cuts without importing an older movie or AAC mix."""
import numpy as np
import soundfile as sf
from pathlib import Path
import subprocess as sp
import imageio_ffmpeg
import captions
ff=imageio_ffmpeg.get_ffmpeg_exe()
root=Path('../..')
study=Path('Study')
chapters=study/'Chapters.txt'
stereo=Path('Sinners Voice - Stereo.wav')
film=Path('Sinners Voice - Cut 07 EN.mp4')
small=Path('Sinners Voice - Preview EN.mp4')
clips=[Path('VO - Bloom EN.mp4')]
first=root/'scene1/Concert12/Final'
second=root/'scene2/Cut06/Final'
ward=Path('../../scene5/Cut06/Study')
run4=Path('../../scene4/Cut06/Study')
starts=[0,840,1290,1890,2623,2923]
names=['The Concert','The Wall','Slipping','Run','Ward']
shots=[(study/'V1.mp4',825),(study/'Black.mp4',15),(study/'V2.mp4',450),
       (study/'Bloom.mp4',300),(study/'Stage.mp4',300),
       (run4/'Prefix.mp4',713),(run4/'End.mp4',20),(ward/'Picture.mp4',300)]
color=['-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
def run(*args):
    sp.run([ff,'-loglevel','error','-y',*map(str,args)],check=True)
def concat(name,parts):
    path=study/(name+'.ffconcat')
    rows=['ffconcat version 1.0']
    for p,n in parts:
        assert p.exists(),p
        rows+=["file '"+p.resolve().as_posix()+"'",f'duration {n/15:.9f}']
    path.write_text('\n'.join(rows)+'\n',encoding='utf8')
    return ['-f','concat','-safe','0','-i',path]
def prepare():
    study.mkdir(exist_ok=True)
    for name, src in [('V1',first/'Rushia - The Concert.mp4'),
                      ('V2',second/'Rushia - The Wall - Cut 06.mp4')]:
        run('-i',src,'-map','0:v:0','-an','-c:v','copy',study/(name+'.mp4'))
    run('-f','lavfi','-i','color=black:s=1440x1080:r=15','-frames:v','15',
        '-c:v','libx264','-crf','12','-g','30',*color,study/'Black.mp4')
    # Frame 300 is a keyframe. The new paper flower replaces the first 20 seconds.
    run('-ss','20','-i',root/'scene4/Cut05/Study/Link.mp4','-map','0:v:0',
        '-an','-c:v','copy',study/'Stage.mp4')
    parts=[(first/'Mix.wav',825),(second/'Mix.wav',450),
           (root/'scene5/Cut06/Final/Combined.wav',1633)]
    with sf.SoundFile(stereo,'w',48000,2,subtype='PCM_24') as out:
        for i,(path,frames) in enumerate(parts):
            samples,rate=sf.read(path,dtype='float32')
            assert samples.shape==(frames*3200,2) and rate==48000,path
            if i==0:
                samples[-288:]*=np.linspace(1,0,288)[:,None]
            out.write(samples)
            if i==0:
                out.write(np.zeros((48000,2),np.float32))
        assert out.tell()==starts[-1]*3200
    rows=[';FFMETADATA1',"title=Sinner's Voice"]
    for i,name in enumerate(names):
        rows+=['[CHAPTER]','TIMEBASE=1/15',f'START={starts[i]}',f'END={starts[i+1]}',f'title={i+1}. {name}']
    chapters.write_text(chr(10).join(rows)+chr(10),encoding='utf8')

def main():
    prepare()
    captions.srt('VO - English.srt',1290)
    run(*concat('Master',shots),'-i',stereo,'-i',chapters,'-map','0:v:0','-map','1:a:0',
        '-map_metadata','2','-map_chapters','2','-c:v','copy','-c:a','aac','-ar',48000,
        '-b:a','320k','-movflags','+faststart',film)
    print('Master',film.stat().st_size,flush=True)
    for i,out in enumerate(clips):
        insert=study/'Bloom.mp4'
        sequence=concat('Review'+str(i),[(insert,300),(study/'Stage.mp4',300)])
        run(*sequence,'-ss','86','-i',stereo,'-t','22','-map','0:v:0','-map','1:a:0','-map_chapters','-1',
            '-vf','scale=960:720:flags=lanczos','-c:v','libx264','-crf','15','-preset','fast','-threads','8',
            '-g','30',*color,'-c:a','aac','-b:a','320k','-movflags','+faststart',out)
        print(out,out.stat().st_size,flush=True)
    run('-i',film,'-map','0:v:0','-map','0:a:0','-map_metadata','0','-map_chapters','0',
        '-vf','scale=960:720:flags=lanczos','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr',
        '-cq','19','-b:v','0','-maxrate','5500k','-bufsize','11M','-g','30',*color,'-c:a','copy','-movflags','+faststart',small)
    print('Preview',small.stat().st_size,flush=True)
if __name__=='__main__':main()
