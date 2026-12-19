"""Rebuild the stereo soundtrack and isolated stems at 48 kHz from local audio inputs."""
from measure_song import path,read_audio,sf,np,Path
from scipy import signal,ndimage
import os
fs=48000
N=60*fs
t=np.arange(N,dtype='f')/fs
r=np.random.default_rng(706)
song=Path(os.environ.get('SONG',path))
root=Path(os.environ.get('GT_SFX','D:/edit/asset/sfx/sfx'))
gt=Path(os.environ.get('GT_CROWD','Audio'))
def rms(a):return np.sqrt(np.mean(a**2)+1e-12)
def level(a,db):return a*(10**(db/20)/rms(a))
def filt(a,f,mode='lowpass',order=2):return signal.sosfilt(signal.butter(order,f,btype=mode,fs=fs,output='sos'),a,axis=0).astype('f')
def shape(points):
 return np.interp(t,*zip(*points)).astype('f')[:,None]
def pan(n):return np.array([np.sqrt(1.-n),np.sqrt(1+n)],dtype='f')
def put(out,src,at,gain=1,place=0):
 i=int(at*fs);end=min(N,i+len(src))
 if end<=max(0,i):return
 src=src[max(0,-i):end-i]
 if src.ndim==1:src=src[:,None]
 out[max(0,i):end]+=src*pan(place)*gain
def get(f,duration,offset=0,rate=1):
 p=next(root.rglob(f+'*.mp3'))
 a=read_audio(p)[int(offset*fs):int(fs*(offset+duration*rate))]
 if rate!=1:a=signal.resample_poly(a,100,round(100*rate),axis=0).astype('f')
 env=np.clip(np.minimum(np.arange(len(a)),np.arange(len(a))[::-1])/1950,0,1).astype('f')
 return a*env[:,None]
def venue(a,decay=1.54):
 wet=np.zeros_like(a)
 for i in (0,1):
    n=int(fs*decay*1.36)
    v=filt(r.standard_normal(n),[140,6400],'bandpass')
    v*=np.exp(-6.908*np.arange(n)/(decay*fs))
    v[:1940+150*i]=0
    for ms,g in [(37,1),(72,.75),(135,.31),(187,.23)]:
        v[ms*48+int(r.integers(-350,350))]+=g*6.
    v/=np.sqrt((v*v).sum())
    wet[:,i]=signal.oaconvolve(a[:,i]*.66+a[:,1-i]*.34,v)[:N]
 return wet
def applause():
 claps=np.zeros((N,2),dtype='f')
 for start,length,amp in [(-.27,5,.44),(8.27,4.64,.23),(21.6,4.92,.43),(31,2.61,.24),(44,8.0,1.)]:
    for i in range(68):
        pace=r.uniform(.205,.431)
        offset=r.uniform(0,1.5)
        at=start+offset
        p=r.uniform(-.94,.94)
        stop=start+length*r.uniform(.64,1.)
        n=r.integers(1550,3240)
        x=np.arange(n)/fs
        sound=r.standard_normal(n)*np.exp(-x*r.uniform(84,177))
        sound=filt(sound,[r.uniform(690,1340),r.uniform(4100,9200)],'bandpass')
        sound+=.56*np.sin(x*r.uniform(5500,8200))*np.exp(-x*232)
        sound+=.42*np.roll(sound,155)
        while at<stop:
            put(claps,sound,at,amp*r.uniform(.24,1.)*(1.26 if at>=48.1 else .53),p)
            at+=pace+r.normal(0,.032)
 return level(claps+.78*venue(claps,1.07),-38.8)
def people():
 bed=read_audio(gt/'mv_amb_crowd.wav').mean(1)
 walla=np.zeros((N,2),'f')
 for a in [-.75,.3,.83,-.26]:
    at=r.uniform(-5,0)
    while at<56:
        l=r.integers(282000,361000)
        x=signal.resample_poly(bed[:l],100,int(r.integers(92,116)))
        ramp=np.clip(np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/36000,0,1)
        put(walla,x*ramp,at,1.,a)
        at+=len(x)/fs-.67
 # diffuse crowd with rising vowels, distant in the sides
 cheer=np.zeros_like(walla)
 for start,dur in [(-.89,6.6),(7.39,6.65),(20.,6.5),(30.74,6.7),(42.9,6.2),(47.85,4.33)]:
    for j in range(167):
        at=start+r.uniform(0,dur*.66)
        n=int(fs*r.uniform(.47,1.86))
        x=np.linspace(0,1,n)
        h=r.uniform(176,546)*(.71+.35*np.sin(x*np.pi)+.16*x+.007*np.sin(x*27))
        phase=np.cumsum(h*2*np.pi/fs)
        a=(np.sin(phase)+.5*np.sin(2*phase)+.24*np.sin(3*phase)+.14*np.sin(4*phase))
        a*=np.sin(np.pi*x)**1.34
        put(cheer,a,at,r.uniform(.29,1.1),r.uniform(-.98,.98))
 cheer=filt(cheer,[210,2660],'bandpass')
 air=filt(r.standard_normal((N,2)),[320,4700],'bandpass')
 density=ndimage.gaussian_filter1d((cheer[:,0]**2).reshape(-1,480).mean(1),14)**.5
 air*=np.repeat(density,480)[:,None]
 calls=level(cheer,-40)+level(air,-36.8)
 calls=calls*.71+venue(calls)*.79
 focus=shape([(0,.6),(.49,1.32),(2.17,.77),(3.87,.39),(9,.74),(11.9,.98),(13,.6),(15.52,.015),(18.95,.008),(19.57,.23),(21.7,.56),(22.07,1.28),(23.4,.61),(26,.28),(31.74,.76),(33.9,.25),(37.62,.12),(40.1,.02),(43.78,.01),(44.45,.63),(47.7,.64),(48.3,1.32),(49.45,.97),(50.7,.56),(52.61,.1),(53.69,0)])
 chatter=level(filt(walla,[200,3400],'bandpass'),-35.2)
 return (calls+applause())*focus + chatter*shape([(0,.63),(3,.35),(13,.46),(15,0),(21,0),(22,.38),(33,.35),(36,.02),(45,.16),(48,.33),(49.67,1.17),(51.4,.77),(53.6,.023),(54.82,0)])
def fol():
 fx=np.zeros((N,2),'f')
 for at,spd,p,db in [(38.02,.78,-.21,-39),(40.45,1.06,.19,-37),(41.43,1.23,-.32,-43.2),(54.21,.81,-.05,-39.5)]:
    put(fx,level(get('clothing ruffle',1.23,.019,spd),db),at,1,p)
 air=np.zeros_like(fx)
 put(air,level(filt(get('ambience-gentle-wind',18,6),[94,5700],'bandpass'),-42),42)
 put(air,level(filt(get('ambience-crickets-light',14,4),[670,7200],'bandpass'),-48),46)
 air*=shape([(0,0),(47,0),(48.45,.18),(48.49,.51),(49.77,.61),(52,.92),(56,1.),(59,.69),(60,0)])
 return fx+.23*venue(fx,1.14)+air
def track():
 src=read_audio(song)[round(188.42*fs):][:N]
 a=np.zeros((N,2),'f')
 a[:len(src)]=src
 a*=shape([(0,0),(.24,.079),(.67,.25),(1.23,.87),(1.8,1.),(12.6,1.),(15.6,.82),(18.84,.82),(19.46,1.),(33,1.),(34,.86),(36.2,1.),(37.58,.92),(40.17,.68),(43.8,.68),(44.58,.99),(47.9,.99),(48.05,1.),(48.7,.94),(49,0)])
 pov=shape([(0,.96),(.75,.91),(1.66,0),(12.5,0),(15.67,.35),(18.6,.35),(19.5,0),(37.86,0),(40.7,.62),(43.91,.56),(44.66,0)])
 wet=venue(a,1.83)
 # Open the top end over the barrier. Recede into the observer's point of view.
 a=a*(1-pov)+filt(a,2030)*pov
 a+=wet*(.13+.18*pov+shape([(0,0),(47.88,0),(48.46,.22),(51.27,.05)]))
 return level(a,-15.46)
if __name__=='__main__':
 a=track()
 # An abrupt acoustic perspective change. 8 ms release to avoid an audible click.
 cut=727/15.
 b=people()*shape([(0,1),(cut-.008,1),(cut,0),(60,0)])+fol()
 a*=shape([(0,1),(cut-.013,1),(cut+.006,0)])
 out=a+b
 gain=10**(-1.28/20)/np.maximum(.001,ndimage.maximum_filter1d(np.max(abs(out),1),size=2235))
 gain=np.minimum(1.,ndimage.gaussian_filter1d(np.minimum(1.,gain)[::48],6).repeat(48))
 gain*=shape([(0,0),(.063,1),(59.51,1),(59.987,0)])[:,0]
 d=Path('Final');d.mkdir(exist_ok=True)
 for name,pcm in [('Mix',out),('Venue',b),('Band',a)]:
    x=pcm*gain[:,None]
    print(name,'peak / RMS',20*np.log10([np.max(abs(x)),rms(x)]))
    sf.write(d/(name+'.wav'),x[:55*fs],fs,subtype='PCM_24')
