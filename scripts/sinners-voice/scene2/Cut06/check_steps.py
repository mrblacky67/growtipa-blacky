"""Isolate each rendered leg before door occlusion, then measure actual silhouette overlap."""
from walk import *
from entrance import dragged
def mask(k,name):
    x,y,s,g,phase,swing,lean,p,legs,coat=gait_at(k)
    begin((0,0,0));setcam(x,g-16,10.)
    if name=='coat':
        torso(coat,s,1.,True)
    else:leg(legs[name[0]],s,name[1],True)
    raw=np.frombuffer(scene.read(components=1,alignment=1,dtype='f1'),np.uint8).reshape(st.SH,st.SW)
    return raw[388:1140,296:1864]>127
def check():
    overlap=[];frames=[]
    for k in range(22,72):
        x,y,s,g,phase,swing,lean,p,legs,coat=gait_at(k)
        assert abs(min(a.lift for a in legs))<1e-5
        layer=mask(k,'coat')
        for n,a in enumerate(legs):
            boot=mask(k,(n,'boot'));fabric=mask(k,(n,'cuff'))
            overlap.append([np.sum(boot&fabric),np.sum(layer&fabric)])
            assert min(overlap[-1])>450,(k,n,overlap[-1])
            assert cv2.connectedComponents((boot|fabric|layer).astype('uint8'))[0]==2,(k,n)
            low=a.boot[1]+.5*(a.w*abs(sin(a.angle))+a.h*cos(a.angle))
            assert abs(low+a.lift-g)<1e-4
        if 31<=k<=46:
            begin((.87,.85,.79));setcam(x,g-20,11)
            dragged(k)
            q=output(k).crop((96,404,1344,946)).resize((304,132),1)
            ImageDraw.Draw(q).text((6,4),str(k),stroke_width=1,stroke_fill='black')
            frames.append(q)
    page=Image.new('RGB',(4*304,4*132))
    for j,q in enumerate(frames):page.paste(q,(304*(j%4),132*(j//4)))
    page.save('Study/Soles.jpg',quality=95)
    print('50 poses / 100 legs; minimum raster overlaps, cuff to boot and cuff to skirt',np.min(overlap,axis=0))
if __name__=='__main__':check()
