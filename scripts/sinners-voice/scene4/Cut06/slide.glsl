#version 330
uniform sampler2D srcA,srcB,prop;
uniform vec4 gate;
uniform vec3 accent;
in vec2 uv;out vec4 frag;
void main(){
    vec2 dim=vec2(1440.,1080.);
    vec2 p=dim*uv;
    float seam=gate.x-(p.y-540.)*gate.y;
    float d=p.x-seam;
    vec3 a=texture(srcA,uv).rgb,b=texture(srcB,uv).rgb;
    vec3 bg=mix(a,b,smoothstep(-4.,4.,d));
    vec4 obj=vec4(0.);
    float halo=0.;
    if(gate.z>0.){
        // Spread samples in the direction of travel. Keep alpha premultiplied.
        for(int i=-8;i<=8;i++){
            float u=float(i)/8.;
            vec2 dv=vec2(23.*u,3.1*sin(4.*float(i)))/dim;
            obj+=texture(prop,uv+dv)/17.;
        }
        halo=.03*exp(-abs(d-70.)/88.);
    }else{
        float w=gate.w;
        float y=mod(p.y+gate.x*.024,334.);
        float bolt=length(vec2(abs(d)-w*.65,abs(y-167.)-119.));
        float collar=(1.-smoothstep(11.,15.,abs(y-167.)));
        float metal=smoothstep(-w,w,d);
        vec3 tint=mix(vec3(.035,.031,.069),vec3(.085,.067,.107),metal);
        tint+=accent*(.092*exp(-abs(d-.67*w)/13.)+.22*exp(-abs(d-.94*w)/5.));
        tint*=1.-.35*(1.-smoothstep(4.,12.,abs(d+w*.65)));
        tint+=vec3(.075,.061,.054)*collar;
        tint+=accent*.19*(1.-smoothstep(3.,10.,bolt));
        tint+=accent*.5*(1.-smoothstep(3.,9.,abs(d+w*.82)))*(1.-smoothstep(56.,62.,abs(y-167.)));
        float alpha=1.-smoothstep(w-15.,w+14.,abs(d)-9.*collar);
        obj=vec4(tint*alpha,alpha);
        halo=.094*exp(-abs(d+w)/41.);
    }
    vec3 v=bg*(1.-.20*exp(-abs(d)/175.));
    vec3 col=v*(1.-obj.a)+obj.rgb+accent*halo;
    frag=vec4(col,1.);
}
