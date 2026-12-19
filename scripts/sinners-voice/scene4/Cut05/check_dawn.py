"""Project the sun over the entire closing shot and check the delivered clip."""
from deliver import d, both, ffmpeg, cv, np
from chart import camera, N, BLACK, FPS
from scenery import Set

def check():
    disk=[]
    for k in range(677,BLACK):
        _,z,x,y=camera(k)
        sky=Set(k,'dawn',x,y,z)
        m=z/min(1.12,z**.6)
        disk.append((sky.radius*m, y-408*z+(sky.suny-466)*m))
    delta=np.abs(np.diff(disk,axis=0))
    print('Radius change at 710 (px)',delta[710-678,0],'peak',delta[:,0].max())
    assert delta[:,0].max()<2.5 and delta[:,1].max()<25
    start=44*FPS
    clip=d/'Dawn.mp4'
    ffmpeg('-ss',84,'-i',both,'-vf','scale=960:720:flags=lanczos','-c:v','libx264',
           '-preset','fast','-crf',16,'-threads',6,'-c:a','aac','-b:a','256k','-movflags','+faststart',clip)
    cap=cv.VideoCapture(str(clip))
    assert cap.get(5)==FPS
    for k in range(start,N):
        ok,img=cap.read()
        assert ok and img.shape[:2]==(720,960) and (img.max()<=8)==(k>=BLACK),k
    assert not cap.read()[0]
    cap.release()
    print('Verified first black frame and 132 frames of the ending.')
if __name__=='__main__':check()
