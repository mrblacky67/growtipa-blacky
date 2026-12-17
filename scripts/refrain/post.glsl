#version 330
in vec2 uv;uniform sampler2D frame,noiseMap;
uniform vec4 grade;
uniform vec4 tone,aperture,lens,screen,light;
out vec4 color;
float sq(float z){return z*z;}
float luma(vec3 c){return dot(c,vec3(.26,.615,.125));}
vec3 readshot(vec2 q,float b){return textureLod(frame,q,b).rgb;}
void main(){
 vec2 v=(uv-.5)*vec2(1.7777778,1.);
 vec2 p=uv+lens.zw;
 float r=length(v);
 float z=lens.x;float b=.52+lens.y;
 vec2 u=p-.5;
 p+=.014*u*r*r;
 vec3 c=readshot(p,b);
 if(abs(z)>.0001){
    for(int i=1;i<8;i++)c+=readshot(p-u*(float(i)*z/7.),b+.57);
    c*=.125;
 }
 float fringe=.0014*(.23+r)+abs(z)*.045;
 c.r=mix(c.r,readshot(p+fringe*u,b).r,.47);
 c.b=mix(c.b,readshot(p-fringe*u,b).b,.46);
 vec3 veil=readshot(p,4.95),high=readshot(p,3.3);
 c+=max(vec3(0.),veil-.45)*vec3(.42,.26,.215)*tone.w;
 c+=max(vec3(0.),high-.59)*vec3(.58,.36,.28)*tone.w;
 float l=luma(c);
 c=mix(c,vec3(l),tone.y);
 c*=vec3(1.06,.981,.983)*tone.x;
 c+=vec3(.06,.048,.117)*max(0.,.405-l);
 c+=vec3(.045,.037,.02)*min(.75,l);
 c+=light.z*vec3(1.,.71,.47)*exp(-sq((v.x-light.x)/.55)-sq((v.y-light.y)/.9));
 if(screen.x>0.){
    vec2 q=gl_FragCoord.xy;
    float pat=sin(q.x*1.32+q.y*.39)*cos(q.y*1.32-q.x*.39);
    float a=luma(c);
    vec3 ink=mix(vec3(.055,.027,.064),vec3(.996,.918,.85),smoothstep(.074,.754,a+pat*.176));
    c=mix(c,ink,screen.x);
 }
 float shade=1.-smoothstep(.29,1.29,r)*tone.z;
 c*=shade;
 float ir=length((v-aperture.xy)*vec2(1.,aperture.w));
 c*=1.-smoothstep(aperture.z*(1.-screen.z),aperture.z+.013,ir);
 float flicker=screen.w;
 vec2 q=(gl_FragCoord.xy+vec2(173,89)*flicker)/1024.;
 vec3 n=texture(noiseMap,q).rgb-.5;
 float leak=screen.y;
 c+=vec3(1.,.375,.078)*leak*max(0.,1.-length(v-vec2(-.54,.09))*.65);
 c+=vec3(1.65,1.26,.93)*light.w;
 c*=grade.rgb;
 c+=vec3(.021,.015,.023);
 c=1.121*c-.029;
 c=mix(c,.842+.157*(1.-exp(-max(vec3(0.),c-.842)*5.8)),step(.842,c));
 c+=(.84*n.r+.16*n.gbr)*(.015+.036*smoothstep(.01,.36,luma(c)))*(.34+.66*smoothstep(.0,.13,luma(c)));
 color=vec4(c*grade.w,1.);
}
