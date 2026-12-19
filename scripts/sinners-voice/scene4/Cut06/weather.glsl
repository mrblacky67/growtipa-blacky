#version 330
in vec2 uv;
out vec4 color;
uniform vec4 camera; // subject, zoom, travelled pixels
uniform vec4 light; // sun
uniform vec4 clock; // k, clouds, stars, sea
uniform vec3 top,bottom,sun;
float hash(vec2 p){
    vec3 p3=fract(vec3(p.xyx)*.1031);
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
    vec2 i=floor(p), f=fract(p);f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float fb(vec2 p){
    float value=0.,a=.5;
    for(int i=0;i<6;i++){
        value+=a*noise(p);
        p=mat2(1.92,-.49,.49,1.92)*p+3.1;
        a*=.52;
    }
    return value;
}
void main(){
    float time=clock.x/15.;
    float z=camera.z;
    vec2 p=(uv*vec2(1440,1080)-camera.xy)/z+vec2(656,874);
    vec2 sky=vec2(656.,466.)+(p-vec2(656.,466.))*min(1.12,pow(z,.6));
    vec2 dir=sky-light.xy;
    float r=length(dir)/light.z;
    float horizon=smoothstep(-180.,690.,sky.y);
    vec3 c=mix(top,bottom,horizon);
    vec2 q=sky+vec2(camera.w*.0075,0);
    float a=fb(q/vec2(480,154)+vec2(time*.046,1.9));
    float cloud=smoothstep(.44,.83,a);
    c+=cloud*mix(bottom,sun,.38)*clock.y*.31;
    c+=sun*(.52*exp(-r*.86)+.089*exp(-r*.21))*light.w;
    if(clock.z>.01){
        vec2 pos=q*.053;
        float rnd=hash(floor(pos));
        float star=length(fract(pos)-.22-.58*vec2(hash(floor(pos)+.2),hash(floor(pos)+.4)));
        float glitter=pow(rnd,15.)*(.55+.45*cos(time*1.83+rnd*790.));
        c+=(vec3(.72,.87,1.)*glitter*(exp(-star*50.)*1.67+exp(-star*12.)*.17))*clock.z;
    }
    if(clock.w==1.){
        float caustic=fb(vec2(q.x/192.+q.y/480.,q.y/913.-time*.108));
        float ray=pow(caustic,3.)*max(0.,1.-sky.y/1224.);
        c+=ray*sun*2.1;
    }
    if(light.w>0.){
        float sunmask=1.-smoothstep(.99,1.005,r);
        vec3 corona=sun*(.28*exp(-abs(1.-r)*12.)+.44*exp(-abs(1.-r)*55.))*light.w;
        vec3 disc=sun*(.94+.31*horizon+.19*fb(q*.009));
        if(clock.w==2.)disc=top*.68+sun*.106*pow(min(1.,r),9.);
        c=mix(c,disc,sunmask);
        c+=corona;
    }
    float vapour=fb(vec2((sky.x+camera.w*.021)/226.,sky.y/76.+.05*time));
    float v=smoothstep(.52,.86,vapour*.68+.42*a)*clock.y;
    c=mix(c,mix(bottom*.68,top,.5)+.43*sun*exp(-r*.88),v*.83);
    color=vec4(c,1.);
}
