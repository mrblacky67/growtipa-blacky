#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D image;
uniform vec4 lens;
uniform float time;
uniform float title;
float sq(float t){return t*t;}
float gaussian(float x,float w){return exp(-sq(x/w));}
float ellipse(vec2 d,vec2 r){vec2 q=d/r;return exp(-dot(q,q));}
float slit(float x,float m,float halfw,float feather){
    return 1.-smoothstep(halfw-feather,halfw+feather,abs(x-m));
}
float iris(vec2 p,float r){
    vec2 a=abs(p);
    float d=max(max(a.x,a.y),.7071*(a.x+a.y));
    return 1.-smoothstep(.60*r,1.24*r,d);
}
void main(){
    vec2 dim=vec2(1440.,1080.);
    vec2 q=uv*dim;
    vec2 center=dim*.5;
    float t=time;
    float progress=t/14.133333;
    float z=lens.z;
    float an=lens.w;
    mat2 rot=mat2(cos(an),sin(an),-sin(an),cos(an));
    vec2 diff=rot*(vec2(720.,656.)-lens.xy)*z;
    vec2 sun=vec2(1130.+101.*z,119.-97.*z)+diff*1.16;
    // A long source just outside the headboard. Reveal it with the pullback.
    vec2 dir=q-sun;
    float age=max(dir.y,0.);
    float shoulder=1.+age/1590.;

    float u=(dir.x+.60*dir.y)/shoulder + 4.*sin(t*.61);
    float bars=.44*slit(u,-248.,84.,52.)+.76*slit(u,-100.,34.,23.)+
               .97*slit(u,13.,63.,42.)+.59*slit(u,158.,36.,28.)+
               .35*slit(u,254.,22.,15.);
    float threads=.11*slit(u,-154.,9.,8.)+.15*slit(u,-68.,6.,6.)+
                  .11*slit(u,87.,17.,14.)+.14*slit(u,193.,5.,5.);
    float noise=.87+.08*sin(.061*u+.7*t)+.05*cos(.112*u-.37*t);
    float envelope=exp(-age/830.)*smoothstep(-110.,100.,dir.y+55.)*gaussian(dir.x+.6*dir.y,548.);
    float fine=.21*slit(u,-20.,14.,12.)+.23*slit(u,69.,9.,8.)+.24*slit(u,141.,13.,12.)+
              .20*slit(u,-203.,13.,12.)+.21*slit(u,240.,21.,17.)+.18*slit(u,-304.,7.,6.);
    float rays=(.84*bars*noise+threads+fine)*envelope;
    float back=.78+progress*.22+.09*sin(t*.69+.92);
    float arc=gaussian((t-6.6),1.29);
    float gain=(.85+.42*arc+.13*sin(.94*t))*smoothstep(-135.,49.,sun.y);
    vec3 radiance=back*(vec3(.42,.491,.62)*rays+vec3(.056,.081,.10)*envelope);
    // High spill and a thin horizontal flare from the same window opening.
    radiance+=vec3(.61,.63,.63)*ellipse(dir,vec2(252.,214.))*(.24+gain*.36);
    float lineY=dir.y+dir.x*.019;
    float streak=gaussian(lineY,2.4)*gaussian(dir.x,479.)+.53*gaussian(lineY,10.2)*gaussian(dir.x,327.);
    vec3 flare=vec3(.48,.64,.92)*streak*.77;
    flare+=vec3(1.17,.96,.76)*ellipse(dir,vec2(76.,38.));
    flare+=vec3(.54,.42,.38)*ellipse(dir,vec2(105.,73.));
    // Out-of-focus internal reflections across the optical centre.
    vec2 axis=center-sun;
    vec2 a=q-(center+.68*axis);
    vec2 b=q-(center+.88*axis);
    vec2 c=q-(center+1.115*axis);
    flare+=vec3(.05,.17,.21)*iris(a,25.)+vec3(.16,.088,.032)*iris(b,61.);
    flare+=vec3(.04,.08,.16)*iris(c,127.)+vec3(.05,.10,.10)*iris(a-vec2(33.,-29.),9.);
    float ring=length(c);
    flare+=vec3(.08,.15,.19)*gaussian(ring-136.,10.)+vec3(.14,.057,.019)*gaussian(ring-148.,13.);
    flare*=gain;
    // Lower contrast behind the pen as it writes, preserving detail in the strings.
    float field=exp(-pow(abs(q.x-720.)/633.,4.)-sq((q.y-543.)/252.));
    vec2 bloom=center+rot*((vec2(807.,495.)-lens.xy)*z);
    float poolPetal=ellipse(q-bloom,z*vec2(69.,70.));
    float dimmer=title*field*(1.-.37*poolPetal);
    vec3 base=textureLod(image,uv,0.).rgb;
    vec3 soft=textureLod(image,uv,2.94).rgb;
    vec3 col=mix(base,soft,dimmer*.61);
    col+=radiance+flare;
    col=mix(col,col*vec3(.234,.244,.334)+vec3(.022,.021,.051),dimmer);
    col+=vec3(.1,.142,.206)*rays;
    frag=vec4(col,1.);
}
