#version 330
uniform sampler2D picture;
uniform float reveal;
in vec2 uv;
out vec4 color;

float sq(float x) { return x*x; }
vec3 readFrame(vec2 u, float level){
    return textureLod(picture,clamp(u,.001,.999),level).rgb;
}
vec3 diffuse(vec2 p,float level){
    vec2 d=vec2(1./1440.,1./1080.)*exp2(level)*.75;
    return .36*readFrame(p,level)+.16*(
        readFrame(p+d*vec2(1.,.43),level)+readFrame(p-d*vec2(1.,.43),level)
        +readFrame(p+d*vec2(-.43,1.),level)+readFrame(p-d*vec2(-.43,1.),level));
}
void main(){
    vec3 c=readFrame(uv,0.);
    vec3 through=diffuse(uv,5.1*reveal);
    float veil=exp(-.5*sq((uv.y-.5)/(.123+.22*reveal)));
    c=mix(c,through,smoothstep(0.,.85,reveal));
    c=mix(c,vec3(1.),veil*reveal*.936);
    color=vec4(c,1.);
}
