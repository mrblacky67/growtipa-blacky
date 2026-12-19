"""Parallax exports. Recover visible lamp glows as translucent layers above the existing opaque sky."""
import build_reverse as r
import build_bg as b
import numpy as np
from PIL import Image
from build_bg import DEST,N

def write(name,img):
    img.resize((1800,1350),N).save(DEST/(name+'.png'))

def over(prev,card):
    raw=np.asarray(b.layer,dtype='f')
    under=np.asarray(prev,dtype='f')[:,:,:3]
    coverage=np.asarray(card.getchannel("A"),dtype="f")[:,:,None]
    # Additive lamp halos encoded as conventional RGBA for ordinary blend shaders.
    target=raw[:,:,:3]
    relative=np.where(target>under,(target-under)/np.maximum(1,255-under),(under-target)/np.maximum(1,under))
    fraction=np.max(relative,axis=2,keepdims=True)
    alpha=np.maximum(coverage,np.ceil(fraction*255))
    halo=under+(target-under)*255/np.maximum(1,alpha)
    c=np.where(alpha>0,halo,0)
    return Image.fromarray(np.clip(np.round(np.concatenate([c,alpha],axis=2)),0,255).astype('uint8'))

def run():
    r.stars()
    merged=b.layer.copy()
    for name,render in [('reverse_ground',r.paving),('reverse_fence',r.rear_fence),('reverse_stalls',r.stalls)]:
        state=b.rng.getstate()
        glares=r.glares.copy()
        b.begin()
        render()
        matte=b.layer
        b.rng.setstate(state)
        r.glares[:]=glares
        b.begin()
        b.layer.paste(merged)
        render()
        card=over(merged,matte)
        write(name,card)
        merged.alpha_composite(card)
    original=Image.open(DEST/'reverse.png').resize(merged.size,N)
    delta=np.abs(np.array(original,dtype='i2')-np.array(merged,dtype='i2'))
    print('Max / average channel difference after re-stacking',delta.max(),delta.mean())
    assert delta.max()<4
if __name__=='__main__':run()
