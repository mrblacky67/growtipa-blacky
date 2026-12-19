#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D spline;
uniform vec4 cue;
void main(){
    float t=cue.x, onset=cue.y, lift=cue.z, live=cue.w;
    if(onset==0.) {color=vec4(0.,0.,0.,1.);return;}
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
        vec2 w=texture(spline,vec2(x+u*sigma/1440.,.5)).xy;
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
    color=vec4(vec3(clamp(c,0.,1.)),1.);
}
