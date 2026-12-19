#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D fuel;
uniform float now,ratio;
const vec2 base=vec2(720.,540.);
const vec2 size=vec2(1440,1080);
float hash(vec2 p){
    vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
    vec2 a=floor(p),f=fract(p);
    f=f*f*(3.-2.*f);
    return mix(mix(hash(a),hash(a+vec2(1.,0.)),f.x),mix(hash(a+vec2(0.,1.)),hash(a+1.),f.x),f.y);
}
float sq(float a){return a*a;}
float mask(vec2 p,float lod){return textureLod(fuel,(base+(p-base)*ratio)/size,max(0.,lod+log2(ratio))).r;}
float front(vec2 p){
    // Ignite the upper petal first. Consumption travels down while the flames rise.
    float edge=(p.y-74.)+.076*abs(p.x-747.);
    float veins=38.*(noise(p/28.)-.5)+20.*(noise(p/10.)-.5)+11.*(hash(floor(p/6.))-.5);
    return (now-16.24)*158.-edge+veins;
}
void main(){
    vec2 pixel=base+(uv*size-base)/ratio;
    float src=mask(pixel,0.);
    if(now<16.11||pixel.y>552.||abs(pixel.x-720.)>362.){
        color=vec4(src,0.,0.,1.);return;
    }
    vec2 p=floor(pixel/4.)*4.+2.;
    float d=front(p);
    float visible=1.-smoothstep(5.,27.,d);
    float heat=exp(-sq((d+4.)/23.));
    float body=src*visible*(1.-.71*exp(-sq((d+26.)/23.)))+smoothstep(.02,.4,src)*heat;
    if(d>227.||d< -136.){
        color=vec4(body,0.,0.,1.);return;
    }
    // Only the heated part of this sprite can feed a flame. Trace down each plume
    // along a wind field and let the outer filaments separate as they lift.
    float t=now-16.24;
    vec2 flow=p*vec2(.026,.011)+vec2(.48*t,3.15*t);
    float rolling=noise(flow)*2.-1.;
    vec2 adv=flow+vec2(rolling*.76,rolling*.44);
    float v=.58*noise(adv*1.26)+.29*noise(adv*2.72+vec2(.15*t,t))+.13*noise(adv*6.5);
    float w=.75+v*.6;
    float total=0.,hot=0.;
    for(int i=0;i<21;i++){
        float h=float(i)*7.15;
        float side=rolling*13.+h*(.24*rolling+.16*sin(.024*p.x+4.2*t)-.09);
        vec2 q=p+vec2(side,h);
        float a=mask(q,2.65+h*.011);
        float dist=front(q);
        float strength=a*exp(-sq((dist-1.)/37.));
        total=max(total,strength*exp(-h/(56.*w)));
        hot+=strength*.1;
    }
    float jets=pow(total,.52)*1.15+v*1.20-.65;
    float tongue=smoothstep(.038,.16,jets)*(.19+.45*smoothstep(.14,.63,jets)+.23*smoothstep(.51,.82,jets));
    float edge=hot*smoothstep(.01,.092,total);
    float flame=(tongue+.25*edge)*smoothstep(.001,.035,total);
    flame*=smoothstep(-73.,39.,p.y)*smoothstep(16.22,16.47,now);
    float core=min(.99,max(body,flame)+.15*heat*src);
    color=vec4(core,flame,heat*src,1.);
}
