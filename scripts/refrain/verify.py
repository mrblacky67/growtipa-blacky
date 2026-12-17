from pathlib import Path
import numpy as np,cv2,subprocess as sp, imageio_ffmpeg as iio
from PIL import Image
import sys
ff=iio.get_ffmpeg_exe()
src='Midnight Heist - Refrain.mp4'
small='Refrain - Preview.mp4'
def call(*args):
    sp.run([ff,'-loglevel','error','-nostdin','-y','-xerror',*args],check=True)
if 'check' not in sys.argv:
    call('-i',src,'-vf','scale=1280:720:flags=lanczos','-vcodec','h264_nvenc','-preset','p5','-rc','vbr','-cq','20','-b:v','4300k','-maxrate','6900k','-bufsize','11700k','-c:a','aac','-b:a','224k','-movflags','faststart',small)
    call('-ss','0.5','-i',src,'-frames:v','1','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24','Aula.png')
    call('-ss','28.50','-i',src,'-frames:v','1','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24','Refrain.png')
    print('Created preview and stills',flush=True)
for path,w,h in [(small,1280,720),(src,1920,1080)]:
 v=cv2.VideoCapture(path)
 assert [v.get(k) for k in [3,4,5,7]]==[w,h,24,720]
 j=0;motion=[];previous=None;avg=[]
 while True:
    ok,a=v.read()
    if not ok:break
    reduced=cv2.resize(a,(160,90),interpolation=cv2.INTER_AREA)
    if previous is not None:motion.append(cv2.absdiff(previous,reduced).mean())
    if path==small and j in (12,35,56,80,86,96,125,163,200,253,277,309,321,340,345,354,377,391,410,446,485,527,571,638,666,688,694,698,707,715):
        cv2.imwrite('approved'+str(j)+'.jpg',a,[1,93])
    avg.append(round(reduced.mean(),1));previous=reduced;j+=1
 v.release()
 assert j==720
 au=np.frombuffer(sp.check_output([ff,'-v','error','-xerror','-i',path,'-vn','-ar','48000','-ac','2','-f','f32le','-']),'<f').reshape(-1,2)
 assert abs(len(au)-1440000)<1024
 print(path,j,w,h,'24fps',Path(path).stat().st_size,'identical frames',np.where(np.array(motion)<.04),'audio samples',len(au),'peak',abs(au).max(),'black frames',np.where(np.array(avg)<1),'white frames',np.where(np.array(avg)>249),flush=True)
