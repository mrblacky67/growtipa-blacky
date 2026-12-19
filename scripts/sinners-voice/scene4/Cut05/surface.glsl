#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate;
uniform vec4 gate;
uniform vec4 params; // road, depth wetness, light, frame
uniform vec3 base,lit;
float hash(vec2 p){
 vec3 p3=fract(vec3(p.xyx)*.1031);
 p3+=dot(p3,p3.yzx+33.33);
 return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
void main(){
    vec2 px=uv*vec2(1440.,1080.);
    float z=gate.z;
    float y=(px.y-gate.y)/z;
    if(y< -117. || (params.w>.5 && y<0.))discard;
    float dz=1.+y/482.;
    float x=(px.x-gate.x)/z;
    float u=x/dz+gate.w;
    float v=y/dz;
    vec2 st=vec2(u,v*3.91);
    float grain=noise(st/2.9);
    float water=noise(st/vec2(89.,49.))*.55+.29*noise(st/vec2(13.,26.))+.16*grain;
    float wet=smoothstep(.31,.73,water)*params.y;
    float tile=mod(floor(v/52.),2.)*.5;
    float seam=smoothstep(.475,.5,abs(fract(u/226.+tile)-.5));
    float horizon=smoothstep(.455,.5,abs(fract(v/52.)-.5));
    float a=(1.-.46*max(seam,horizon))*(.88+.18*grain+.32*noise(floor(vec2(u/226.+tile,v/52.))));
    if(params.x>1.5)a=.76+.31*water;
    float arc=exp(-abs(y+50.)/123.);
    vec3 c=base*(a+.36*grain+.09)+lit*arc*(.065+.38*wet)*params.z;
    if(params.x==1.){
        float mark=step(.25,fract(u/455.))*(1.-smoothstep(5.,8.,abs(v-55.)));
        c=mix(c,lit,.61*mark*(.43+.63*grain));
    }
    if(params.x==3.){
        float stripe=1.-smoothstep(1.,2.35,abs(mod(v+8.,16.)-8.));
        c=mix(c,lit,.69*stripe);
    }
    if(y>=0.){
        float wiggle=(water-.5)*(.7+.083*y);
        vec2 refl=vec2(px.x+wiggle*2.,gate.y-y*z*.87+wiggle);
        vec3 image=textureLod(plate,clamp(refl/vec2(1440,1080),.001,.999),1.65+min(y*.017,2.4)).rgb;
        c=mix(c,image,clamp((.17+.61*wet)*exp(-y/240.)*params.y,0.,.77));
    }
    color=vec4(c, smoothstep(-117.,-78.,y));
}
