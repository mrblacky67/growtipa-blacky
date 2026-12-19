from pathlib import Path
import cv2, subprocess as sp, imageio_ffmpeg as ff
from PIL import Image
d=Path('Final')
p=d/'Rushia - The Wall - Cut 06.mp4'
cap=cv2.VideoCapture(str(p))
assert cap.isOpened()
def board(name,keys,n,w):
 h=w*3//4
 im=Image.new('RGB',(n*(w+3)-3,(h+3)*(len(keys)//n)-3),'#121014')
 for j,k in enumerate(keys):
    cap.set(1,k)
    ok,r=cap.read();assert ok
    im.paste(Image.fromarray(r[:,:,::-1]).resize((w,h),1),(j%n*(w+3),j//n*(h+3)))
 im.save(d/(name+'.jpg'),quality=97,subsampling=0)
board('The Wall - Stills',[4,24,55,76,88,101,113,125,126,131,148,149,163,178,192,207,214,229,246,247,254,255,268,269,282,283,296,297,308,309,332,333,363,364,391,392,415,416,434,435,440,441,442,443,444,449],4,312)
board('Playing',[70,76,96,158,189,239],3,400)
board('Walking',[15,19,22,25,28,31,34,37,41],3,336)
board('Doorway and practice',[26,55],2,600)
board('Match cut',[125,126,148,149],2,552)
from timing import echoes
board('Back and forth',[k for _,b,*_ in echoes for k in (b-1,b)],4,288)
cap.release()
for start,duration,name in [(7,4,'Match cut'),(15,15,'Accelerando')]:
 sp.run([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-ss',str(start),'-i',str(d/'Rushia - Preview.mp4'),'-t',str(duration),'-c:v','libx264','-crf','15','-preset','fast','-threads','6','-c:a','aac','-b:a','192k','-movflags','+faststart',str(d/(name+'.mp4'))],check=True)
 v=cv2.VideoCapture(str(d/(name+'.mp4')))
 assert int(v.get(7))==15*duration
 print(name,v.get(7))
 v.release()

# Crop only for leg review. Repeat each original exposure twice at 15 fps.
path=d/'Walk - half speed.mp4'
sp.run([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-i',str(p),'-an','-vf','trim=start_frame=12:end_frame=48,setpts=2*(PTS-STARTPTS),crop=720:540:360:490,tpad=stop_mode=clone:stop_duration=0.1,fps=15','-frames:v','72','-c:v','libx264','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],check=True)
v=cv2.VideoCapture(str(path))
assert v.get(7)==72 and v.get(5)==15
v.release()
