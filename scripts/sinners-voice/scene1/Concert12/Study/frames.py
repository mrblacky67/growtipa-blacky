import numpy as np, cv2 as c
from pathlib import Path
def sheets(movie,photos,out,w,cols):
 frames={k for lst in photos for k in lst}
 d={}
 v=c.VideoCapture(str(movie))
 for i in range(max(frames)+1):
    if not v.grab():raise ValueError(i)
    if i in frames:d[i]=v.retrieve()[1]
 for j,lst in enumerate(photos):
    h=w*3//4
    canvas=np.full(((h+16)*((len(lst)+cols-1)//cols),cols*w,3),16,dtype=np.uint8)
    for a,k in enumerate(lst):
        x,y=a%cols*w,a//cols*(h+16)
        canvas[y:y+h,x:x+w]=c.resize(d[k],(w,h),interpolation=c.INTER_AREA)
        c.putText(canvas,str(k),(x+6,y+h+13),c.FONT_HERSHEY_SIMPLEX,.45,(200,209,227),1,c.LINE_AA)
    c.imwrite('Study/'+out+str(j)+'.jpg',canvas,[1,95])
 v.release()
if __name__=='__main__':
    sheets('Final/Rushia - Preview.mp4',[list(range(467,486))+[218],list(range(209,219))+list(range(428,448,2)),list(range(448,467))+[365]],'poses',248,5)
