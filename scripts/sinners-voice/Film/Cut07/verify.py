"""Check the monochrome insert, subtitle regions, five cuts, PCM length and AAC packet identity."""
from assemble import *
import cv2,re,numpy as np
def packetlist(path,stream):
    out=sp.check_output([ff,'-loglevel','error','-i',str(path),'-map','0:'+stream+':0','-c','copy','-f','framehash','-'],text=True)
    return [line for line in out.splitlines() if line.startswith('0,')]
def check(path,frames,w):
    cap=cv2.VideoCapture(str(path))
    assert (cap.get(3),cap.get(4),cap.get(5),cap.get(7))==(w,w*.75,15,frames)
    cap.release()
    report=sp.run([ff,'-hide_banner','-nostats','-xerror','-i',str(path),'-vf','showinfo=checksum=0',
         '-map','0:v:0','-map','0:a:0','-f','null','-'],check=True,stderr=sp.PIPE,text=True).stderr
    stamps=[int(p) for p in re.findall(r' n:\s*\d+ pts:\s*(\d+)',report)]
    assert len(stamps)==frames and stamps[0]==0 and np.all(np.diff(stamps)==1024)
    if frames>330:
        ch=[float(k) for k in re.findall(r'Chapter #0:\d+: start ([\d.]+),',report.split('Stream mapping:')[0])]
        assert len(ch)==5 and np.allclose(ch,np.array(starts[:-1])/15,atol=.0001)
    print(path,'full decode OK',frames,'frames',flush=True)
def mono(path,off):
    cap=cv2.VideoCapture(str(path))
    cap.set(1,off)
    ids=[(a+b)//2 for a,b,_ in captions.cues]
    spread=0
    for k in range(300):
        ok,x=cap.read()
        assert ok
        r,g,b=cv2.split(x)
        spread=max(spread,int(cv2.norm(r,g,cv2.NORM_INF)),int(cv2.norm(r,b,cv2.NORM_INF)))
        if k in ids:
            assert np.sum(r[round(len(r)*.82):round(len(r)*.91)]>150)>80
        if 30<=k<=226:
            # Check that the stem and waveform meet on the central scanline.
            h,w=r.shape
            p=r[h//2-1:h//2+1,w//2-6:w//2+6]
            assert p.max()>125,(path,k,p.max())
            above=r[h//2-10:h//2,w//2-10:w//2+10]
            assert above.max(axis=1).min()>33,(path,k,above.max(axis=1).min())
        if 60<=k<=198:
            assert np.max(r[:len(r)//4,:int(r.shape[1]*.27)])<9
    cap.release()
    print(path,'chroma spread',spread,'all English cues visible',flush=True)
    assert spread<=4
def checkMotion():
    from PIL import Image
    heights=[]; fronts=[]
    import paper
    for k in [20,30,42,56,75,247,254,261,268,275,282]:
        paper.render(k)
        rgb=np.frombuffer(paper.fire.read(components=3,dtype='f4'),np.float32).reshape(1080,1440,3)
        if k<100:
            ys=np.where(rgb[:,:,0]>.15)[0]
            heights.append(int(540-ys.min()))
        else:
            emissive=rgb[:,:,1]
            fronts.append(round(float(np.average(np.arange(1080),weights=emissive.sum(1))),1))
    assert min(np.diff(heights))>10 and abs(heights[-1]/423-.68)<.02,heights
    assert min(np.diff(fronts))>10,fronts
    print('Height from the baseline in px:',heights,'flame centre y from top:',fronts,flush=True)
    cap=cv2.VideoCapture(str(film))
    page=Image.new('RGB',(1200,1200))
    for n,k in enumerate([31,63,86,115,171,215,236,249,257,267,279,312]):
        cap.set(1,1290+k)
        ok,im=cap.read()
        assert ok
        page.paste(Image.fromarray(im[:,:,::-1]).resize((400,300),1),(n%3*400,n//3*300))
    cap.release()
    page.save('Study/Master.jpg',quality=95)
def main():
    audio=packetlist(film,'a')
    assert len(audio)>9000 and packetlist(small,'a')==audio
    with sf.SoundFile(stereo) as pcm:
        assert pcm.samplerate==48000 and len(pcm)==2923*3200 and pcm.channels==2
        pcm.seek(825*3200)
        assert not np.any(pcm.read(15*3200))
    master=cv2.VideoCapture(str(film))
    offset=0
    for path,count in shots:
        part=cv2.VideoCapture(str(path))
        assert part.get(7)==count,(path,part.get(7),count)
        for k in [0,count//2,count-1]:
            master.set(1,offset+k)
            part.set(1,k)
            a,x=master.read()
            b,y=part.read()
            assert a and b and np.array_equal(x,y),(path,k)
        part.release()
        offset+=count
    assert offset==2923
    master.release()
    print('All eight picture segments matched at start, middle and end. Audio and silence OK.',flush=True)
    for f in (film,*clips):mono(f,1290 if f==film else 0)
    for f in clips:check(f,330,960)
    checkMotion()
    check(film,2923,1440)
    check(small,2923,960)
if __name__=='__main__':main()
