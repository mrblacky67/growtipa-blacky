#version 330
in vec2 uv;uniform sampler2D frame,noiseMap,emulsion;
uniform vec4 grade,prism,sweep,hud,hudcolor;
uniform vec4 tone,aperture,lens,screen,light;
out vec4 color;
uniform float dream;
float sq(float z){return z*z;}
float luma(vec3 c){return dot(c,vec3(.26,.615,.125));}
vec3 readshot(vec2 q,float b){return textureLod(frame,q,b).rgb;}
vec4 glowAt(vec2 p,float level) {
 vec2 q=exp2(level)*.56/vec2(textureSize(emulsion,0));
 return .4*textureLod(emulsion,p,level)+.15*(
    textureLod(emulsion,p+q*vec2(1.,.43),level)+textureLod(emulsion,p-q*vec2(1.,.43),level)+
    textureLod(emulsion,p+q*vec2(.43,-1.),level)+textureLod(emulsion,p-q*vec2(.43,-1.),level));
}
vec3 printCurve(vec3 v){
 // Soft toe and a luminance-dependent warm shoulder, working from the artwork's display palette.
 v=max(vec3(0.),v);
 float y=luma(v);
 float dark=1.-smoothstep(.045,.48,y);
 v+=vec3(-.011,.013,.021)*dark;
 v*=vec3(1.027,1.012,.972);
 v=mix(v,vec3(luma(v)),.068+.17*smoothstep(.64,1.16,y));
 v=(v-.285)*1.075+.287;
 v=max(vec3(0.),v);
 v+=vec3(.028,.026,.039)*exp(-v*10.2);
 vec3 k=max(v-.682,vec3(0.));
 v=min(v,vec3(.682))+.314*(1.-exp(-k/.314));
 return v;
}
vec3 grain(vec2 pix,float f,float y){
 // Every exposure uses a fresh offset. Keep a shared luminance component and a small dye component.
 vec2 jitter=fract(vec2(.7548776662,.569840296)*f);
 vec2 seed=fract(jitter.yx*vec2(119.19,54.31)+f*.028);
 vec3 fine=textureLod(noiseMap,pix/1350.+jitter,0.).rgb-.5;
 vec3 soft=textureLod(noiseMap,pix/2490.+seed,0.).bgr-.5;
 vec3 coarse=textureLod(noiseMap,pix/3620.+jitter.yx,0.).rgb-.5;
 vec3 cluster=1.08*fine+.50*soft+.17*coarse;
 float density=(.026+.043*smoothstep(.06,.38,y))*(1.-.84*smoothstep(.57,.975,y));
 return (.91*cluster.g+.09*cluster)*density;
}
void main(){
 vec2 v=(uv-.5)*vec2(1.3333333,1.);
 vec2 p=.5+(uv-.5)*.972+lens.zw;
 float r=length(v);
 float z=lens.x;float b=.235+lens.y;
 vec2 u=p-.5;

 vec3 c=readshot(p,b);
 if(abs(z)>.0001){
    for(int i=1;i<8;i++)c+=readshot(p-u*(float(i)*z/7.),b+.57);
    c*=.125;
 }
 if(abs(sweep.y)>.0001){
    for(int i=1;i<=6;i++){
       vec2 d=sweep.xy*float(i)/12.;
       c+=readshot(p-d,b+.7)+readshot(p+d,b+.7);
    }
    c/=13.;
 }
 if(sweep.z>.0001){
    float scan=.56+.44*cos(gl_FragCoord.y*1.54+4.*sin(gl_FragCoord.x*.16+screen.w*1.89));
    float amount=smoothstep(.033,.47,luma(c));
    c=mix(c,vec3(scan*amount)*vec3(.77,.919,1.32),sweep.z);
 }
 if(sweep.w>.0001)c+=vec3(.49,.55,.69)*sweep.w*smoothstep(.05,.266,luma(c));
 float raw=luma(c);
 vec4 small=glowAt(p,2.44),wide=glowAt(p,4.18),haze=glowAt(p,5.88);
 // Warm short scatter along the dark side of highlights. Wide diffusion keeps the lamp hue.
 float scatter=max(0.,.83*small.a+.31*wide.a+.085*haze.a-.71*smoothstep(.57,.96,raw));
 float mask=(1.-smoothstep(.38,.87,raw))*(.76+.24*smoothstep(.025,.17,raw));
 // A hot orange-red edge and a longer pink emulsion spill outside highlights.
 float d=clamp(dream,0.,1.);
 vec4 outer=glowAt(p,6.83);
 float fringeLight=max(0.,small.a*.51+wide.a*.89+haze.a*.68+outer.a*.19-.89*smoothstep(.43,1.,raw));
 c+=vec3(.39,.071,.022)*scatter*mask;
 c+=vec3(.77,.151,.076)*fringeLight*mask*(.33+.96*d);
 c+=d*(wide.rgb*.15+haze.rgb*.17+outer.rgb*.11)*vec3(1.04,.92,1.10);

 c+=(.079*small.rgb+.111*wide.rgb+.077*haze.rgb)*tone.w;
 float l=luma(c);
 c=mix(c,vec3(l),.47*tone.y);
 c*=tone.x;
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
 float leak=screen.y;
 c+=vec3(1.,.375,.078)*leak*max(0.,1.-length(v-vec2(-.54,.09))*.65);
 c+=vec3(1.65,1.26,.93)*light.w;
 if(prism.w>.0002){
   vec2 dir=v-prism.xy;
   float d=length(dir)-prism.z;
   float f=max(0.,1.-abs(d)*5.1);
   float w=prism.w*f*f;
   vec3 arc=vec3(.03,.083,.14)*exp(-sq((d-.017)/.032));
   arc+=vec3(.17,.081,.028)*exp(-sq((d+.007)/.013));
   arc+=vec3(.054,.244,.185)*exp(-sq(d/.008));
   float axis=prism.x<0.?dir.x:-dir.x;
   float mask=smoothstep(.36,.77,axis)*exp(-sq((dir.y-.15)/.341));
   c+=w*arc*mask;
 }
 c*=grade.rgb;
 // One stock across the porch, door, and practice room. Cool charcoal toe,
 // pale parchment highlights, restrained middle-tone reds on the scarf/rug.
 float lum=luma(c);
 vec3 chalk=mix(vec3(.876,.945,1.033),vec3(1.039,1.022,.939),smoothstep(.065,.635,lum));
 float real=1.-d;
 c=mix(c,lum*chalk,real*(.285+.18*smoothstep(.46,.83,lum)));
 vec3 indigo=vec3(.021,.008,.061)*(1.-smoothstep(.04,.33,lum));
 vec3 silver=vec3(.052,.048,.061)*smoothstep(.35,.96,lum);
 c+=d*(indigo+silver);
 c=mix(c,vec3(luma(c))*vec3(1.07,.96,1.06),.085*d);
 c=mix(c,vec3(luma(c))*vec3(.69,1.01,1.24),.265*real);
 c=printCurve(c);
 c+=grain(gl_FragCoord.xy,screen.w,luma(c));
 if(hudcolor.a>0.){
    vec2 gap=hud.zw*.5-abs(uv*vec2(1440.,1080.)-hud.xy);
    vec2 seg=1.-smoothstep(vec2(.34),vec2(1.02),abs(gap));
    float mark=max(seg.x*step(0.,gap.y)*step(gap.y,26.),seg.y*step(0.,gap.x)*step(gap.x,34.));
    c=mix(c,clamp(hudcolor.rgb,0.,1.),hudcolor.a*mark);
 }
 color=vec4(c*grade.w,1.);
}
