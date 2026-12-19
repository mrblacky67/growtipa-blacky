from measure_song import read_audio
from pathlib import Path
from PIL import Image
import cv2,wave
import subprocess as sp, imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
for name in ['Mix.wav','Band.wav','Venue.wav']:
 with wave.open('Final/'+name,'rb') as t:assert t.getnframes()==55*48000 and t.getnchannels()==2
for name,w,h in [('Rushia - The Concert.mp4',1440,1080),('Rushia - Preview.mp4',960,720)]:
 p='Final/'+name
 v=cv2.VideoCapture(p)
 assert v.get(cv2.CAP_PROP_FPS)==15 and v.get(cv2.CAP_PROP_FRAME_COUNT)==825
 for i in range(825):
    ok,fr=v.read();assert ok
 assert not v.read()[0]
 assert fr.shape==(h,w,3)
 v.release()
 s=sp.run([ff,'-hide_banner','-i',p,'-t','0.1','-f','null','-'],capture_output=True,check=True).stderr.decode('utf8','ignore')
 assert 'Duration: 00:00:55.00' in s
 assert '48000 Hz, stereo' in s
 a=read_audio(p)
 assert abs(len(a)-55*48000)<1024
 print(name, '825 frames, 55.00 s, 15 fps,',w,h,'audio samples',len(a))
 if w==1440:
    Image.fromarray(fr[:,:,::-1].copy()).resize((640,480)).save('Final/Last.jpg',quality=96)
