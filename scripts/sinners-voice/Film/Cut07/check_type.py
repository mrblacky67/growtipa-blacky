"""Compare the English subtitle cues with the rendered text masks."""
from pathlib import Path
import cv2,numpy as np
from assemble import film,clips,captions as c
def check():
    blocks=Path('VO - English.srt').read_text(encoding='utf-8-sig').strip().split('\n\n')
    assert len(blocks)==len(c.cues)==11
    for j,(a,b,text) in enumerate(c.cues):
        assert blocks[j].splitlines()==[str(j+1),f'{c.clock(1290+a)} --> {c.clock(1290+b)}',text]
    assert c.regular.getname()==('Montserrat','Regular') and c.italic.getname()==('Montserrat','Italic')
    assert c.italic.size==c.regular.size==38*c.SS
    for j,(_,_,text) in enumerate(c.cues):
        assert ''.join(ch for f,ch,_ in c.layout(j) if f is c.italic)==c.emphasis.get(j,'')
    for path,start in [(film,1290),(clips[0],0)]:
        cap=cv2.VideoCapture(str(path));ratio=cap.get(3)/1440
        rows=[]; scores=[]
        for j,(a,b,text) in enumerate(c.cues):
            cap.set(1,start+(a+b)//2)
            ok,x=cap.read();assert ok
            region=x[round(876*ratio):round(984*ratio),:,0].astype('f')
            ink=c.glyph(j)[47:155].astype('f')
            pattern=cv2.GaussianBlur(ink[:,:,0]*ink[:,:,3]/255.,(5,5),.75)
            if ratio!=1.: pattern=cv2.resize(pattern,region.shape[::-1],interpolation=cv2.INTER_AREA)
            scores.append(float(np.corrcoef(pattern.ravel(),region.ravel())[0,1]))
            if j in c.emphasis:rows.append(region)
        cap.release()
        print(path, 'all 11 cues, minimum text correlation',round(min(scores),4))
        assert min(scores)>.96
        if start==0:cv2.imwrite('Study/Decoded.png',np.vstack(rows).astype('uint8')[:,150:-150])
    print('Same cue timing and wording. Montserrat Regular and Italic at 38 px. Emphasis verified on five cues.')
if __name__=='__main__':check()
