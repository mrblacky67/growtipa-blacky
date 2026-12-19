"""Losslessly join the encoded shots. Encode the two full mixes only once."""
from pathlib import Path
import imageio_ffmpeg as ff, subprocess as sp
import cv2 as cv,numpy as np
from meter import track
from scipy.signal import resample_poly
from PIL import Image,ImageDraw
from chart import *
d=Path('Final')
prev=Path('Study/Link.mp4')
part=d/'Rushia - Run - Cut 05.mp4'
both=d/'Rushia - Scenes 3 and 4.mp4'
film=d/'Preview - Scenes 3 and 4.mp4'
clip=d/'Blink to Run.mp4'
solo=d/'Preview - Run.mp4'
def ffmpeg(*args):
    sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y',*map(str,args)],check=True)
def mux(inputs,wav,path,title):
    ffmpeg(*inputs,'-i',d/wav,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-ar',48000,'-movflags','+faststart','-metadata','title='+title,path)
def pack():
    picture=Path('Study/Picture.mp4')
    edit=Path('Study/join.ffconcat')
    edit.write_text("ffconcat version 1.0\nfile '"+prev.resolve().as_posix()+"'\nduration 40.0\nfile '"+picture.resolve().as_posix()+"'\n",encoding='utf8')
    mux(['-i',picture],'Run.wav',part,'Rushia | Scene 4 - Run')
    mux(['-f','concat','-safe','0','-i',edit],'Slipping into Run.wav',both,'Rushia | Slipping into Run')
    ffmpeg('-i',both,'-vf','scale=960:720:flags=lanczos','-c:v','libx264','-threads','7','-preset','fast','-crf',17,'-maxrate','5500k','-bufsize','11000k','-g',15,'-keyint_min',15,'-sc_threshold',0,'-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',film)
    extracts()
def extracts():
    for t,length,file in [(36,24,clip),(40,52.8,solo),(76,16.8,d/'Sprint and fall.mp4')]:
        ffmpeg('-ss',t,'-i',both,'-t',length,'-vf','scale=960:720:flags=lanczos','-c:v','libx264','-preset','fast','-threads','7','-crf',17,'-maxrate','5500k','-bufsize','11000k','-g',15,'-c:a','aac','-b:a','256k','-movflags','+faststart',file)
def sheet(frames,ks,target,cols=4,w=326):
    h=w*3//4
    page=Image.new('RGB',(w*cols,h*((len(ks)+cols-1)//cols)))
    for j,k in enumerate(ks):
        q=frames[k].resize((w,h),Image.Resampling.LANCZOS)
        dr=ImageDraw.Draw(q)
        dr.text((6,4),f'{k//15:02d} + {k%15:02d}',fill='white',stroke_width=1,stroke_fill='black')
        page.paste(q,(j%cols*w,j//cols*h))
    page.save(d/target,quality=95,subsampling=0)
def check():
    bridge=[572,580,585,590,601,608,616,622,625,631,635,639,644,647,650,652,655,659,660,671]
    choice=[1,8,25,31,44,47,55,59,60,69,82,125,148,171,191,201,219,225,231,232,260,282,311,323,346,365,395,416,470,500,538,564,577,611,628,658,669,696,722,732]
    at=[712,718,722,724,725,726,727,728,729,730,731,732]+list(range(118,128))
    sel=set(bridge+[k+600 for k in choice+at+list(range(0,BLACK,14))])
    frames={}
    # Check for one complete frame at every time stamp and for clipped audio.
    for file,count,w in [(both,1392,1440),(film,1392,960),(part,792,1440),(clip,360,960),(solo,792,960),(d/'Sprint and fall.mp4',252,960)]:
        src=cv.VideoCapture(str(file))
        assert src.get(5)==15
        empty=[];i=0
        while True:
            ok,img=src.read()
            if not ok:break
            assert img.shape[:2]==(w*3//4,w)
            if float(img[::8,::8].max())<9:empty.append(i)
            if file==both and i in sel:
                frames[i]=Image.fromarray(cv.cvtColor(img,cv.COLOR_BGR2RGB))
            if file==part and i+600 in frames:
                assert np.array_equal(img[::17,::17,::-1],np.asarray(frames[i+600])[::17,::17]),i
            i+=1
        src.release()
        a=track(file);peak=max(np.max(abs(resample_poly(a[j:j+480000],4,1,axis=0))) for j in range(0,len(a),480000))
        print(file,i,'frames',len(a)/48000,'audio seconds',round(float(peak),4),'4x peak',len(empty),'black frames',flush=True)
        assert i==count and abs(len(a)-count*3200)<=1024 and peak<1
        stop={both:600+BLACK,film:600+BLACK,part:BLACK,solo:BLACK,clip:360,d/'Sprint and fall.mp4':BLACK-36*15}[file]
        assert [q for q in empty if q>=14 or count!=1392]==list(range(stop,count)),(file,stop,empty)
        assert not any(q<stop for q in empty if count!=1392 or q>=12)
    sheet(frames,bridge,'Blink.jpg')
    f={i-600:img for i,img in frames.items() if i>=600}
    f[BLACK-1].save(d/'Match pose.png')
    sheet(f,at[:12],'Fall.jpg',4,320)
    sheet(f,at[12:],'Stride.jpg',5,280)
    sheet(f,choice,'Run.jpg',4,306)
    sheet(f,list(range(0,BLACK,14)),'Review.jpg',7,183)
    assert len(flash)>0
if __name__=='__main__':
    pack()
    check()
