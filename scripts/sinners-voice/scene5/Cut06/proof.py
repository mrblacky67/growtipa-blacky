import ward as w
from PIL import Image,ImageDraw
import sys
def sheet(ks,call,name,cols=4,width=318):
    height=width*3//4
    p=Image.new('RGB',(width*cols,height*((len(ks)+cols-1)//cols)))
    for j,k in enumerate(ks):
        if k<0:im=Image.open('../../scene4/Cut06/Final/Last.png')
        else:
            call(k)
            im=w.output(k)
        q=im.resize((width,height),1)
        ImageDraw.Draw(q).text((3,2),str(k),stroke_width=1,stroke_fill='black')
        p.paste(q,(j%cols*width,j//cols*height))
    p.save('Study/'+name+'.jpg',quality=96,subsampling=0)
if __name__=='__main__':
    sheet([-1,0,1,2,3,4,5,7,11,17,31,46,47,57,67,79],w.corridor,'floor')
