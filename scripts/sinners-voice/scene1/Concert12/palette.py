"""Native Growtopia cell compositing. No drawn face, costume or replacement character geometry."""
from source import *
from math import *
from functools import lru_cache
from PIL import ImageColor
blank=lambda w=64,h=64:Image.new('RGBA',(w,h))
def rgb(s):return ImageColor.getrgb('#'+s) if isinstance(s,str) else s
def ramp(im,colors):
 if not colors:return im
 ar=np.array(im);v=ar[:,:,:3].astype('f').mean(2);empty=ar[:,:,3]<64
 if empty.all():return im
 x0,x1=v[~empty].min(),v[~empty].max()
 for k,steps in enumerate(zip(*[rgb(a) for a in colors.split()])):
    ar[:,:,k]=np.interp(v,np.linspace(x0,max(x1,x0+.01),len(steps)),steps)
 return Image.fromarray(ar)
@lru_cache(None)
def native(n):
 t=gt._items()[n];s=t['texture'].split('.')[0]
 return gt.cell(s,t['tex_x'],t['tex_y']) if s.startswith('player') else item(n)
@lru_cache(None)
def cut(n):return native(n).crop(native(n).getbbox())
def pin(p,n,x,y,w,h,colors='',flip=False):
 q=ramp(cut(n),colors).resize((w,h),0)
 p.alpha_composite(ImageOps.mirror(q) if flip else q,(x,y))
