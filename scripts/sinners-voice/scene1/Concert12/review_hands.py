"""A local motion test and a 9.4-second reel with the original musical accents."""
from pathlib import Path
import subprocess as sp, numpy as np, imageio_ffmpeg as ff, cv2,sys
import soundfile as sf
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'Study')
from frames import sheets
sections=[(209,253),(350,389),(428,486)]
numbers=[k for a,b in sections for k in range(a,b)]
out=Path('Final')/'Hands.mp4'
def sound():
    src,sr=sf.read('Final/Mix.wav')
    assert sr==48000
    audio=[]
    for a,b in sections:
        signal=src[a*3200:b*3200].copy()
        ramp=np.linspace(0,1,288)[:,None]
        signal[:288]*=ramp
        signal[-288:]*=ramp[::-1]
        audio.append(signal)
    sf.write('Study/Hands.wav',np.concatenate(audio,axis=0),48000,subtype='PCM_24')
def encode():
    import film as f
    with sp.Popen([ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1440x1080','-framerate','15','-i','-','-i','Study/Hands.wav',
         '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','15','-b:v','0',
         '-g','30','-c:a','aac','-b:a','256k','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(out)],stdin=sp.PIPE) as enc:
        for k in numbers:
            f.take(k); f.finish(k)
            enc.stdin.write(f.frame.read(components=3,alignment=1))
        enc.stdin.close()
        assert enc.wait()==0
def check():
    v=cv2.VideoCapture(str(out))
    assert v.get(7)==len(numbers) and v.get(5)==15
    assert all(v.read()[0] for k in numbers)
    assert not v.read()[0]
    v.release()
    sheets(out,[[numbers.index(k) for k in [209,212,214,221,231,350,365,379,428,436,442,448,452,453,454,455,456,457,458,459,470,473,475,477,481]]],'Proof',234,5)
if __name__=='__main__':
    sound();encode();check()
