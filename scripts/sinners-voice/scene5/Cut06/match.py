"""Scene 5. The centred title is drawn on the camera gate after shutter integration."""
from hospital import *
from script_title import Pen,DURATION
BLACK=30
GUITAR=87
WRITE=117
END=300
pen=Pen()
paper=ctx.texture((1440,1080),1)
paper.swizzle='RRRR'
paper.repeat_x=paper.repeat_y=False
paper.filter=gl.LINEAR,gl.LINEAR
st.texs['inked']=paper
glass=mk('window',vs.split('\n',1)[1])
glass.program['image'].value=4
def rays(k):
    ctx.copy_framebuffer(plate,st.scene)
    buf.build_mipmaps(max_level=4)
    st.scene.use();buf.use(4)
    ctx.disable(gl.BLEND)
    glass.program['lens'].value=st.camx,st.camy,st.scale,st.angle
    glass.program['time'].value=(k-GUITAR)/15.
    glass.program['title'].value=step(WRITE-12,WRITE+16,k)
    glass.render(gl.TRIANGLE_STRIP,vertices=4)
    ctx.enable(gl.BLEND)
def shot(k):
    if k<BLACK:
        begin((0.,0.,0.))
        st.grade=(0.,0.,0.,0.)
        return
    if k<GUITAR:
        console_shot(k-BLACK)
        return
    empty(k-BLACK)
    rays(k)
    if k<WRITE:return
    setcam3()
    mask,tip=pen.ink(k-WRITE+1)
    paper.write(mask.tobytes())
    draw('inked',720,540,1440*.972,1080*.972,c=(1.49,1.26,.933))
    if tip is not None:
        x,y,strength=tip
        x=720+.972*(x-720)
        y=540+.972*(y-540)
        with shine():
            halo(x,y,125,117,(1.,.62,.28),.165*strength)
            halo(x,y,44,32,(1.,.84,.54),.31*strength)
