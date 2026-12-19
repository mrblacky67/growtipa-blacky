"""QA from actual encoded files including match-cut pairs and final release."""
from pathlib import Path
import subprocess as sp
import cv2, numpy as np, imageio_ffmpeg as ff, soundfile as sf
from scipy.signal import resample_poly
from measure_song import read_audio
from score import N,FPS,room_spans
from PIL import Image, ImageDraw
d=Path('Final')
master=d/'Rushia - Slipping - Cut 05.mp4'
small=d/'Rushia - Preview.mp4'
picks=[0,37,117,185,238,279,299,300,311,324,352,378,426,427,430,445,465,466,470,506,562,579,595,599]
pairs=[f for a,b in room_spans for f in (a-1,a)]
end=[556,561,568,575,578,582,585,589,592,594,596,599]
enter=[0,14,36,92,127,180,230,265,291,299,300,308]
frames={}
def inspect(src,w,h):
    v=cv2.VideoCapture(str(src))
    assert abs(v.get(cv2.CAP_PROP_FPS)-FPS)<.0001
    count=0
    black=[]
    while True:
        ok,img=v.read()
        if not ok:break
        assert img.shape==(h,w,3)
        if img.max()<9:black.append(count)
        if count<300:
            probe=img[::6,::6].astype('int16')
            assert np.abs(probe[:,:,0]-probe[:,:,2]).max()<=3
        if src==master and count in set(picks+pairs+end+enter):
            frames[count]=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
        count+=1
    v.release()
    assert count==N and frames[599].getextrema()[0][1]>150
    a=read_audio(src)
    peak=abs(resample_poly(a,4,1,axis=0)).max()
    print(src,w,h,count,FPS,round(len(a)/48000,4),'4x peak',round(float(peak),4),'black frames',black[:10],flush=True)
    assert np.std(a[-7000:])>.05
    assert abs(len(a)-48000*N/FPS)<=1024 and peak<1.
    assert all(k in black for k in range(10)) and not any(13<k<N for k in black)
def sheet(ks,cols,w,name):
    h=w*3//4
    out=Image.new('RGB',(w*cols,h*((len(ks)+cols-1)//cols)),(8,9,14))
    dr=ImageDraw.Draw(out)
    for i,k in enumerate(ks):
        x=i%cols*w;y=i//cols*h
        out.paste(frames[k].resize((w,h),Image.Resampling.LANCZOS),(x,y))
        dr.text((x+5,y+4),str(k),fill='white',stroke_width=1,stroke_fill='black')
    out.save(d/name,quality=94,subsampling=0)
def main():
    inspect(master,1440,1080)
    inspect(small,960,720)
    sheet(picks,4,304,'Contact.jpg')
    sheet(pairs,4,308,'Match.jpg')
    sheet(end,4,310,'Last cuts.jpg')
    sheet(enter,4,310,'Waveform.jpg')
    mix,rate=sf.read(d/'Mix.wav')
    assert rate==48000 and mix.shape==(48000*N//FPS,2)
    for stem in ('Voice','Inside','Room','Illusion'):
        mix-=sf.read(d/(stem+'.wav'))[0]
    print('Bus residual',np.abs(mix).max(),flush=True)
    assert np.abs(mix).max()<1e-6
    sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-ss','17','-i',str(small),'-t','23','-c:v','libx264','-crf','16','-preset','fast','-threads','6','-c:a','aac','-b:a','256k','-movflags','+faststart',str(d/'Match cuts.mp4')],check=True)
if __name__=='__main__':main()
