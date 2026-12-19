"""QA on decoded pictures and PCM nearest the match, not on the renderer."""
from deliver import *
from meter import track
import cv2,numpy as np
from PIL import Image, ImageDraw
def frame(file,i):
    c=cv2.VideoCapture(str(file))
    c.set(1,i)
    ok,img=c.read()
    assert ok
    c.release()
    return img
def audit(file,total,w=1440):
    c=cv2.VideoCapture(str(file))
    assert int(c.get(7))==total and (c.get(3),c.get(4),c.get(5))==(w,w*.75,15)
    c.release()
    audio=track(file)
    print(file,'frames',total,'audio',len(audio)/48000,'peak',np.max(abs(audio)))
    assert 0<=len(audio)-total*3200<=1024
    assert np.max(abs(audio))<1
def mae(a,b):return np.mean(cv2.absdiff(a,b))
def compare():
    # All encoded streams carry the same 13 final hand poses, with no held frame.
    paths=[(combined,1320),(part,720),(scene4/'Study/End.mp4',7)]
    for k in [0,3,8,11,12]:
        a,b,c=[frame(path,i+k) for path,i in paths]
        assert max(mae(a,c),mae(a,b))<.5
    assert mae(frame(combined,1312),frame(origin,1312))<.5
    assert mae(frame(combined,1333),frame(master,0))<.5
    assert mae(frame(combined,1632),frame(master,299))<.5
    # Monitor left bezel, top right corner and function keys. The waveform and
    # light are deliberately excluded. Compare a neighborhood around each feature.
    src=cv2.VideoCapture(str(master))
    src.set(1,30)
    err=[]
    marks=[(100,274,196,165),(924,215,198,125),(483,628,226,165)]
    for k in range(57):
        ok,f=src.read()
        assert ok
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
        if not k: ref=g.copy()
        for x,y,w,h in marks:
            z=cv2.matchTemplate(g[y-6:y+h+6,x-6:x+w+6],ref[y:y+h,x:x+w],cv2.TM_CCOEFF_NORMED)
            err.append(cv2.minMaxLoc(z)[3])
    src.release()
    print('57 frames, monitor anchor matches',set(err))
    assert set(err)=={(6,6)}
    src=cv2.VideoCapture(str(test)); s=[]; still={}
    seq=[72,73,103,111,147,160,190,213,237,266,309,372]
    while True:
        ok,im=src.read()
        if not ok:break
        k=len(s)
        if k in seq:still[k]=Image.fromarray(im[:,:,::-1])
        s.append(im.mean())
    src.release()
    assert len(s)==373
    assert np.where(np.array(s)<1)[0].tolist()==list(range(73,103))
    print('Preview black frames',len([q for q in s if q<1]))
    canvas=Image.new('RGB',(1152,1152))
    for j,k in enumerate(seq):
        canvas.paste(still[k].resize((384,288),1),((j%3)*384,(j//3)*288))
    canvas.save(F/'Review.jpg',quality=95,subsampling=0)
    for k,st in [(38,'Pulse'),(78,'Flatline'),(94,'Daisy'),(120,'Guitar'),(299,'Title')]:
        cv2.imwrite(str(F/(st+'.jpg')),frame(master,k),[cv2.IMWRITE_JPEG_QUALITY,97])
if __name__=='__main__':
    audit(master,300);audit(part,733);audit(combined,1633);audit(test,373,960)
    compare()
    import re
    for path,n in [(combined,1633),(master,300),(test,373),(F/'Sinners Voice - Guitar.mp4',213)]:
        a=sp.run([ff.get_ffmpeg_exe(),'-hide_banner','-i',str(path),'-an','-vf','showinfo','-f','null','-'],stderr=sp.PIPE,text=True)
        times=np.array([int(j) for j in re.findall(r' n:\s*\d+ pts:\s*(\d+)',a.stderr)])
        print(path.name,len(times),np.unique(np.diff(times)))
        assert len(times)==n and len(np.unique(np.diff(times)))==1
    src=cv2.VideoCapture(str(master))
    blacks,coverage=[],[]
    # Only score the ivory ink core within the new title matte. The untreated wood also has warm midtones.
    alpha=cv2.imread(str(F/"Sinners Voice - Transparent.png"),-1)[318:762,128:1312,3]
    for k in range(300):
        ok,im=src.read()
        assert ok
        if im.max()<4:blacks.append(k)
        if 30<=k<=86:
            # Check each endpoint and require a connected trace across the glass.
            g=im[:,:,1].astype(float)
            for x in (314,1098):
                strip=g[421:526,x:x+17]
                assert strip.max(0).min()>151
                assert (strip.argmax(0).max()-strip.argmax(0).min())<12
            stroke=(g[335:560,315:1115]>164).astype('uint8')
            n,lab,stats,centroids=cv2.connectedComponentsWithStats(stroke,8)
            assert n>1 and stats[1:,cv2.CC_STAT_WIDTH].max()==800, (k,stats)
        if k>=87:
            for edge in [im[:,0:12],im[:,-12:]]:assert np.mean(edge)>4.0
        if k>=110:
            b,g,r=cv2.split(im[318:762,128:1312])
            coverage.append(((r>234)&(g>217)&(alpha>120)).sum())
    src.release()
    print('Master black count:',len(blacks),'title coverage',coverage[::18])
    assert blacks==list(range(30))
    assert max(coverage[:7])<50 and min(coverage[-32:])>24000
    assert np.all(np.diff(coverage[7:80:9])>0)
    print('Checked ends on every monitor exposure')
