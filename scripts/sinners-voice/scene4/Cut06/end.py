from splice import shot
from PIL import Image, ImageDraw
from pathlib import Path
import sys,subprocess as sp,imageio_ffmpeg as ff
START=713
STOP=733
def still(k):
    return Image.frombytes('RGB',(1440,1080),shot(k))
def main():
    a=Image.new('RGB',(1200,675))
    for j,k in enumerate(range(721,733)):
        im=still(k).resize((300,225),1)
        ImageDraw.Draw(im).text((6,6),str(k),fill='white',stroke_fill='black',stroke_width=1)
        a.paste(im,(j%4*300,j//4*225))
    a.save('Study/Turn.jpg',quality=95,subsampling=0)
    if '--check' in sys.argv:return
    # Keep frames 0..712 from the main run. The last 20 pictures use this cut's hand pose.
    sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-i','../Cut05/Study/Picture.mp4',
            '-map','0:v:0','-an','-c:v','copy','-frames:v',str(START),'Study/Prefix.mp4'],check=True)
    with sp.Popen([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1440x1080','-framerate','15','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','h264_nvenc','-preset','p6','-rc','vbr','-cq','13','-b:v','0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','Study/End.mp4'],stdin=sp.PIPE) as p:
        for k in range(START,STOP):
            im=still(k)
            p.stdin.write(im.tobytes())
        p.stdin.close()
        assert p.wait()==0
        im.save('Final/Last.png')
if __name__=='__main__':main()
