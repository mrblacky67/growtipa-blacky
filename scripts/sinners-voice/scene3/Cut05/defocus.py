"""Camera-space defocus for overlapping, lit sprites at one distance.

Draw the full assembly first. Its RGBA layer carries premultiplied color,
including the lighting and contact shadows. Only then integrate across the
silhouette, so a tile edge cannot clip the blur of a cymbal, hand or string.
"""
from contextlib import contextmanager
from math import exp
import stage as st
from stage import gl,ctx,SW,SH,W,H

def _target(size):
    t=ctx.texture(size,4,dtype='f2')
    t.repeat_x=t.repeat_y=False
    t.filter=gl.LINEAR,gl.LINEAR
    return t,ctx.framebuffer([t])

layer,layer_fbo=_target((SW,SH))
across,across_fbo=_target((SW//2,SH//2))
soft,soft_fbo=_target((SW//2,SH//2))
vs='''#version 330
out vec2 uv;
void main(){
    uv=vec2(gl_VertexID%2,gl_VertexID/2);
    gl_Position=vec4(2.*uv-1.,0.,1.);
}'''
def _pass(body):
    return ctx.vertex_array(ctx.program(vertex_shader=vs,fragment_shader='''#version 330
    uniform sampler2D src;
    in vec2 uv;
    out vec4 rgba;
    '''+body),[])

blur=_pass('''
    uniform float lod;
    uniform vec2 strideUV;
    uniform float kernel[14];
    void main(){
        vec4 sum=textureLod(src,uv,lod)*kernel[0];
        for(int i=1;i<=13;i++){
            vec2 r=float(i)*strideUV;
            sum+=kernel[i]*(textureLod(src,uv-r,lod)+textureLod(src,uv+r,lod));
        }
        rgba=sum;
    }''')
over=_pass('void main(){ rgba=texture(src,uv); }')
weights=[exp(-.5*(i/4.)**2) for i in range(14)]
total=weights[0]+2*sum(weights[1:])
blur.program['kernel'].value=tuple(v/total for v in weights)
stride=blur.program['strideUV']
lod=blur.program['lod']

def _resolve(sigma):
    # A mip prefilter suppresses undersampling of thin strings at large radii.
    # Offsets are in delivery pixels, independent of sprite UV size or angle.
    ctx.disable(gl.BLEND)
    level=2 if sigma>=8.0 else 1
    layer.build_mipmaps(max_level=level)
    layer.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
    across_fbo.use()
    layer.use(0)
    lod.value=float(level)
    stride.value=(sigma/(4.*W),0.)
    blur.render(gl.TRIANGLE_STRIP,vertices=4)
    soft_fbo.use()
    across.use(0)
    lod.value=0.
    stride.value=(0.,sigma/(4.*H))
    blur.render(gl.TRIANGLE_STRIP,vertices=4)
    st.scene.use()
    ctx.enable(gl.BLEND)
    ctx.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    soft.use(0)
    over.render(gl.TRIANGLE_STRIP,vertices=4)

@contextmanager
def focus_layer(sigma):
    if sigma<=0:
        yield
        return
    layer_fbo.use()
    layer_fbo.clear(0.,0.,0.,0.)
    ctx.blend_func=st.NORMAL_BLEND
    try:
        yield
        _resolve(sigma)
    finally:
        st.scene.use()
        ctx.enable(gl.BLEND)
        ctx.blend_func=st.NORMAL_BLEND
