"""Caption cues are zero-based 15 fps frame ranges in Scene 3."""
import os
from pathlib import Path
from PIL import ImageFont,Image,ImageDraw
import numpy as np
from functools import lru_cache
cues=[
  (5,22,"You keep watering"),
  (22,49,"a flower made of paper,"),
  (50,73,"waiting for it to bloom"),
  (73,99,"like the ones outside your window."),
  (101,123,"And every night,"),
  (123,148,"the rain falls kinder"),
  (148,183,"on everyone’s garden but yours."),
  (197,222,"So you water it again."),
  (224,243,"And again."),
  (244,270,"As if the soil could forget"),
  (270,297,"what it was never meant to grow."),
]
def text(j):return cues[j][2]
def clock(f):
    sec,ms=divmod(round(f*1000/15),1000)
    h,sec=divmod(sec,3600)
    m,s=divmod(sec,60)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
def srt(path,start=0):
    Path(path).write_text(''.join(f'{j+1}\n{clock(a+start)} --> {clock(b+start)}\n{text(j)}\n\n' for j,(a,b,*_) in enumerate(cues)).rstrip()+chr(10),encoding='utf-8',newline='\n')
# Text for the SRT stays plain. Apply emphasis only on the rendered image.
emphasis={1:'paper,',2:'bloom',6:'yours.',8:'again.',10:'grow.'}
SS=4
SIZE=38
TRACK=.76*SS
BASELINE=115*SS
INK='#e6e6e6'
regular,italic=[ImageFont.truetype(os.path.join(os.getenv('GT_FONTS','C:/Windows/Fonts'),'Montserrat-'+style+'.ttf'),SIZE*SS)
                for style in ('Regular','Italic')]

def layout(j):
    line=text(j)
    end=emphasis.get(j,'')
    assert line.endswith(end)
    result=[]
    for i,ch in enumerate(line):
        face=italic if i>=len(line)-len(end) else regular
        advance=face.getlength(ch)
        if i+1<len(line):
            advance=face.getlength(line[i:i+2])-face.getlength(line[i+1])+TRACK
        result.append((face,ch,advance))
    return result

@lru_cache(None)
def glyph(j):
    out=Image.new('RGBA',(1440*SS,224*SS))
    d=ImageDraw.Draw(out)
    letters=layout(j)
    width=sum(step for _,_,step in letters)
    assert width<1160*SS
    x=(out.width-width)/2
    for face,ch,step in letters:
        d.text((x,BASELINE),ch,font=face,fill=INK,anchor='ls')
        x+=step
    return np.asarray(out.resize((1440,224),1))

def cue(k):
    for j,(a,b,_) in enumerate(cues):
        if a<=k<b:
            # A shared baseline and unbroken opacity across a continuous phrase.
            fade_in=1 if j and cues[j-1][1]==a else min(1.,(k-a+1)/3)
            fade_out=1 if j+1<len(cues) and cues[j+1][0]==b else min(1.,(b-k)/2)
            return j,min(fade_in,fade_out)
    return -1,0.
