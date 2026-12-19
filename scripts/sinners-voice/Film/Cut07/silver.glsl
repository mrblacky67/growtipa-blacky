#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D wave;
uniform vec4 cue;
uniform sampler2D flower, type;
uniform float opacity;
float trace(){
    float t=cue.x, onset=cue.y, lift=cue.z, live=cue.w;
    if(onset==0.) return 0.;
    float x=uv.x, y=(uv.y-.5)*1080.;
    float thickness=.78+1.87*t+15.*pow(t,3.4)+7.2*pow(t,6.);
    float sigma=.34+.42*t+12.4*pow(t,3.)+14.*pow(t,6.)+26.*lift;
    // Integrate across the moving curve. Correct for steep sections so
    // consonants have the same apparent line weight as quiet vowels.
    float light=0., den=0.;
    float fade=smoothstep(.02,.86,onset);
    float gate=1.-smoothstep(.12+.40*fade,.22+.38*fade,abs(x-.5));
    float spread=1.+.16*live*t;
    for(int i=-16;i<=16;i++){
        float u=float(i)*.1875;
        float weight=exp(-.5*u*u);
        vec2 w=texture(wave,vec2(x+u*sigma/1440.,.5)).xy;
        float dist=abs(y-w.x);
        float radius=thickness*sqrt(1.+min(5.,w.y*w.y))*spread;
        float line=1.-smoothstep(max(0.,radius-.92*sigma-.40),radius+1.44*sigma+.40,dist);
        float mist=exp(-.5*pow(dist/(radius*.72+1.66*sigma),2.));
        light+=weight*mix(line,mist,.08+.87*smoothstep(.06,.9,t));
        den+=weight;
    }
    float a=light/den;
    float air=exp(-.5*pow(abs(y)/(18.+129.*pow(t,3.4)),2.));
    float glow=.114*pow(t,2.4)*air;
    float bleach=pow(lift,3.)*exp(-.5*pow(abs(y)/(87.+242.*lift),2.));
    float c=onset*gate*(a*(1.+.043*t)+glow);
    c+=bleach*.91*(1.-clamp(c,0.,1.));
    return clamp(c,0.,1.);
}
float energy(float lod){return textureLod(flower,uv,max(lod-.53,0.)).r;}
// Premultiplied coverage blur confined to the type texture, in master pixels.
vec2 lettering(vec2 q){
    const float sigma=.75;
    vec2 accum=vec2(0.);
    float weight=0.;
    for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){
        vec2 off=vec2(i,j);
        float w=exp(-dot(off,off)/(.0001+2.*sigma*sigma));
        vec2 s=textureLod(type,q+off/vec2(1440.,224.),0.).ra;
        accum+=w*s.y*vec2(s.x,1.);
        weight+=w;
    }
    return accum/weight;
}
void main(){
    vec2 p=uv*vec2(1440.,1080.);
    float src=energy(0.);
    float burning=smoothstep(16.23,16.82,cue.x*20.);
    float fire=textureLod(flower,uv,3.27).g;
    float rim=.09*energy(2.3)+.105*energy(3.4)+.103*energy(4.9)+.24*fire+.143*burning*energy(5.6);
    float ink=clamp(src+(1.-src)*rim,0.,1.);
    float tone=mix(ink,1.,trace());
    // Let the shading behind the last phrase dissolve through the final whiteout.
    float shade=exp(-pow(abs(p.y-928.)/125.,2.)-pow(abs(p.x-720.)/575.,2.));
    float protect=smoothstep(.88,.986,cue.x)*(1.-smoothstep(295.,299.,cue.x*300.));
    tone*=1.-shade*protect*.95;
    if(opacity>0.){
        vec2 q=vec2(uv.x,(p.y-829.)/224.);

        if(q.y>0.&&q.y<1.){
            vec2 sub=lettering(q);
            tone+=opacity*(sub.x-sub.y*tone);
        }
    }
    color=vec4(vec3(tone),1.);
}
