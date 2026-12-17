#version 330
in vec2 uv;flat in vec4 opt;out vec4 color;
void main(){
 vec2 a=abs(uv);
 float k=opt.y;
 vec3 c=mix(vec3(1.45,.667,.207),vec3(1.74,1.52,1.18),opt.z);
 float r=length(uv);
 float f=1.-smoothstep(.38,.88,r);
 if(k<.0){
   float side=cos(atan(uv.x,uv.y)*6.);
   f=1.-smoothstep(.62,.98,r+.038*side);
   f*=.67+.59*smoothstep(.5,.78,r);
 }else if(k>1.5){
   float h=max(.0,1.-a.x-a.y);
   f=smoothstep(.0,.39,h);
   c=mix(vec3(.34,.04,.093),vec3(1.32,.21,.18),opt.z);
 }else if(k>.5){
   f=exp(-r*r*17.)+.94*exp(-a.x*41.-a.y*2.)+.87*exp(-a.y*41.-a.x*2.);
 }
 color=vec4(c,clamp(f*opt.w,0.,1.));
}
