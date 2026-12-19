"""Render the runner, with moving recollections cut from the three prior masters."""
from worlds import *
import splice
import chart as ed
import imageio_ffmpeg as ff
from pathlib import Path
import subprocess as sp
out=Path('Final')
three=Path('../../scene3/Cut05/Final')
old={1:Path('../../scene1/Concert12/Final/Rushia - The Concert.mp4'),2:Path('../../scene2/Cut06/Final/Rushia - The Wall - Cut 06.mp4'),3:three/'Rushia - Slipping - Cut 05.mp4'}
decoder=None
pos=(-1,-1)
def recall(scene,source):
    global decoder,pos
    if pos!=(scene,source):
        if decoder is not None:decoder.release()
        decoder=cv2.VideoCapture(str(old[scene]))
        decoder.set(1,source)
    ok,img=decoder.read()
    assert ok and img.shape==(1080,1440,3),(scene,source)
    pos=scene,source+1
    return cv2.cvtColor(img,cv2.COLOR_BGR2RGB).tobytes()
# The end of Scene 3 stays entirely in the room and the concert.
black=bytes(W*H*3)
def get(k):
    if k>=ed.BLACK:return black
    if k<ed.VOCAL:
        with Image.open('Study/Blink/%02d.png'%k) as p:return p.tobytes()
    if k in ed.flash:return splice.silver(recall(*ed.flash[k]),k)
    return splice.shot(k)
def sheet(ks,dest,cols=5,w=275):
    h=int(w*.75)
    page=Image.new('RGB',(w*cols,h*int(ceil(len(ks)/cols))))
    for i,k in enumerate(ks):
        p=Image.frombytes('RGB',(1440,1080),get(k)).resize((w,h),1)
        ImageDraw.Draw(p).text((3,3),str(k),fill='white',stroke_fill='black',stroke_width=1)
        page.paste(p,(w*(i%cols),h*(i//cols)))
    page.save('Study/'+dest+'.jpg',quality=95,subsampling=0)
def write(path,ks,master=True,take=get):
    args=[ff.get_ffmpeg_exe(),'-y','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','1440x1080','-framerate','15','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','15' if master else '18','-b:v','0','-g','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(path)]
    with sp.Popen(args,stdin=sp.PIPE) as proc:
        try:
            for k in ks:
                proc.stdin.write(take(k))
                if k%120==0:print('frame',k,flush=True)
        finally:
            proc.stdin.close()
            if proc.wait():raise IOError('encoder failed')
if __name__=='__main__':
    if '--test' in sys.argv:
        sheet([0,4,13,32,52,70,82,97,110,129,145,155,165,188,209,231,259,290,319,328,345,363,372,394,407,426,437,463,499,511,542,573,589,608,624,652,664,682,704,719,726,728,730,732,733],'tests')
        write('Study/Stride.mp4',range(101,161),False)
    else:
        sp.run([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-i',str(old[3]),'-map','0:v:0','-c:v','copy','-an','Study/Link.mp4'],check=True)
        write('Study/Picture.mp4',range(ed.N))
