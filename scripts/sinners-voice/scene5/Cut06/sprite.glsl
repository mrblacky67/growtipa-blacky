#version 330
in vec2 uv;in vec2 scr;
uniform sampler2D plane,details;
uniform vec4 keyLight;
uniform float bodypart;
uniform float slant;
uniform vec4 bounds;uniform vec4 rect;
uniform vec4 tint,fmt;
out vec4 frag;
void main(){
 float xx=scr.x+slant*(scr.y-.5);
 if(xx<bounds.x||xx>bounds.z||scr.y<bounds.y||scr.y>bounds.w)discard;
 float kind=fmt.x,blur=fmt.y;
 vec2 n=1./vec2(textureSize(plane,0));
 vec2 coords=uv;
 if(kind==9.){
    float t=abs(keyLight.w);
    coords.x+=.011*(sin(scr.y*112.+t*3.)+.58*sin(scr.y*325.-t*2.)+.33*sin(scr.y*839.+t*1.4));
 }
 vec4 tex=texture(plane,coords,blur);
 if(tex.a<.002)discard;
 vec3 c=tex.rgb/max(.003,tex.a);
 if(kind==1. || kind==2.){
    if(kind==2.){
      vec2 cell=1./vec2(textureSize(details,0));
      float rim=1.-texture(plane,uv+vec2(.83,-.67)*cell).a;
      float ink=dot(c,vec3(.22,.65,.13));
      float v=smoothstep(.135,.58,ink);
      vec3 print=mix(vec3(.056,.031,.094),vec3(.38,.16,.21),v);
      if(bodypart==2.){
          float skin=texture(details,uv).b;
          vec3 lit=mix(vec3(.042,.02,.066),vec3(.98,.48,.36),smoothstep(.14,.68,ink));
          lit=mix(lit,vec3(1.3,1.35,1.42),smoothstep(.85,.91,ink));
          print=mix(print,lit,skin);
      }
      c=print+rim*vec3(.73,.28,.176);
    }
    else{
     vec4 map=texture(details,uv);
     vec2 normal=map.xy*2.-1.;
     vec2 native=1./vec2(textureSize(details,0));
     vec2 pos=(uv-.5)/native;
     float kt=abs(keyLight.w);
     vec2 key=normalize(vec2((keyLight.x-rect.x)/308.*sign(rect.z),min(-.27,(keyLight.y-rect.y)/495.)));
     float rim=max(0.,dot(normal,key));
     float edge=1.-texture(plane,uv+key*native*.97,blur).a;
     float side=clamp(.48+pos.x*.061*key.x,0.,1.);
     float sidelit=smoothstep(.12,.91,side);
     float pane=.5+.5*cos(4.01*scr.x+1.93*scr.y+kt);
     float fill=smoothstep(-.8,.66,dot(normal,vec2(.4,-.7)));
     float luma=dot(c,vec3(.24,.65,.11));
     vec3 cool=vec3(.395,.412,.63),sun=vec3(1.17,1.08,1.035);
     vec3 lit;
     if(bodypart==2.){
       float face=map.b;
       float cast=map.a;
       float cheek=.82*side+.18*fill-.28*cast-.17*smoothstep(-5.,-.2,pos.y);
       cheek+=.099*smoothstep(-12.,-6.,pos.y);
       cheek+=.16*smoothstep(-10.5,-8.7,pos.y);
       float hairlight=side*.49+.36*fill+.11*rim-.21*smoothstep(-22.,-5.,pos.y);
       vec3 hair=c*mix(cool*.83,sun,clamp(hairlight,0.,1.));
       float band=1.-smoothstep(.3,2.35,abs(pos.y+17.85-abs(pos.x)*.22+sin(pos.x*.62)*.61));
       hair+=vec3(.064,.054,.06)*band*(.34+.66*fill)*(.22+.86*luma);
       vec3 skin=c*mix(vec3(.569,.443,.61),vec3(1.105,.983,.883),smoothstep(.06,.965,cheek));
       skin+=vec3(.065,.032,.016)*(1.-abs(side-.6))*(1.-cast)*luma;
       skin*=1.-.139*cast;
       float lid=1.-smoothstep(-11.8,-7.,pos.y);
       skin*=vec3(1.,.99,.995)-vec3(.107,.122,.088)*lid;
       skin+=vec3(.17,.088,.053)*max(0.,normal.y)*luma;
       skin+=vec3(.039,.021,.021)*smoothstep(-6.,-1.,pos.y);
       hair+=vec3(.088,.087,.103)*band*smoothstep(.3,.6,side);
       hair*=.89+.187*sidelit;
       lit=mix(hair,skin,face);
       lit+=vec3(.08,.116,.163)*smoothstep(.76,1.,1.-side)*(.6+.51*normal.y);
     } else{
       float cuff=bodypart==3.?uv.y:uv.y-.26;
       float fall=1.-smoothstep(.54,1.,cuff);
       float collar=bodypart==1.?smoothstep(-1.8,5.,pos.y):1.;
       lit=c*mix(cool*.81,sun,(side*.49+fill*.32+.14*rim)*(.42+.58*collar));
       lit*=.69+.37*fall;
       lit+=vec3(.13,.087,.046)*max(0.,normal.y)*(.32+side);
     }
     float shine=smoothstep(.05,.945,rim);
     lit+=vec3(.44,.275,.15)*shine*shine*(.40+.46*side)*max(.20,1.-luma)*smoothstep(.08,.52,-normal.y+.24);
     float edge2=1.-texture(plane,uv+key*native*2.13,blur).a;
     vec3 warm=keyLight.w>=0.?vec3(.55,1.14,1.68):vec3(1.65,.77,.38);
     lit+=warm*edge*(.22+.61*rim)*(.34+.66*side)*keyLight.z;
     lit+=warm*(edge2-edge)*.115*sidelit;
     lit+=vec3(.036,.062,.128)*(1.-side)*max(.12,normal.x*(-key.x));
     lit*=.924+.076*pane;
     if(bodypart==2.)lit+=.033*map.b*vec3(1.,.704,.559)*smoothstep(.72,.87,luma);
     c=lit+vec3(.024,.019,.041);
     c=mix(c,.79+.43*(1.-exp(-max(c-.775,vec3(0.))*2.63)),step(.775,c));
    }
 }
 // All held props share the actor light. Evaluate the rim on the silhouette
 // and make the moving specular fall off along the metal and lacquer.
 if(kind==12. || kind==14.){
    vec2 side=vec2((keyLight.x-rect.x)*sign(rect.z),min(-35.,keyLight.y-rect.y));
    vec2 L=normalize(side);
    vec2 du=vec2(1./abs(rect.z),1./rect.w)*clamp(abs(rect.z)*.025,2.,10.);
    float edge=1.-texture(plane,uv+L*du,blur).a;
    float sideLight=clamp(.48+dot(uv-.5,L)*1.25,0.,1.);
    float shiny=smoothstep(.25,.94,dot(c,vec3(.23,.68,.09)));
    float tm=abs(keyLight.w);
    vec3 rim=keyLight.w>=0.?vec3(.55,.96,1.38):vec3(1.55,.72,.31);
    float bar=abs(uv.x+.26*uv.y-.49-.41*sin(tm*2.84+rect.x*.0012));
    float glint=exp(-bar*bar*128.);
    float light=clamp(.075+.97*sideLight+.13*glint,0.,1.);
    c*=mix(vec3(.58,.54,.76),vec3(1.23,1.14,1.06),light);
    c+=mix(vec3(.036,.039,.119),rim*.11,sideLight)*(.66+.31*glint);
    c+=rim*edge*keyLight.z*(.14+.31*sideLight);
    c+=rim*(.035+glint*.34)*shiny*keyLight.z;
    c+=vec3(.051,.028,.042)*smoothstep(.71,.91,uv.y);
    if(kind==14.)c*=.69+.32*smoothstep(.47,.62,uv.y);
 }
 if(kind==13.)c=vec3(.017,.009,.043);
 if(kind==15.){
    float sigma=exp2(blur-1.25);
    vec2 size=abs(rect.zw);
    vec2 width=size-4.*sigma;
    vec2 q=abs(uv-.5)*size-.5*width;
    vec2 fall=1.-smoothstep(vec2(-1.9*sigma),vec2(1.9*sigma),q);
    tex.a=fall.x*fall.y*min(1.,width.y/(2.5*sigma));
 }
 if(kind==11.){
    float fall = smoothstep(0.,.85,uv.y);
    float edge = 1.-texture(plane,uv+vec2(.011*sign(rect.z),-.019),blur).a;
    c=c*vec3(.57,.53,.65)*(.98-.62*fall)+vec3(.048,.031,.084)+vec3(1.2,.67,.37)*edge*(1.-fall)*.73;
 }
 if(kind==5.){
    float q=sign(rect.z);
    c=mix(c,vec3(.021,.047,.147),.787);
    float a=texture(plane,uv+vec2(.012*q,-.011)).a;
    float edge=1.-texture(plane,uv+vec2(-.005*q,-.006)).a;
    c+=vec3(.29,.69,1.18)*(.61*(1.-a)+.36*edge);
 }
 if(kind==6.){c=vec3(1.);tex.a*=.76;}
 if(kind==7.){float y=dot(c,vec3(.28,.62,.1));c=mix(vec3(.025,.018,.061),vec3(.95,.08,.193),smoothstep(.18,.81,y));}
 if(kind==3.){
    float y=dot(c,vec3(.239,.629,.132));
    c=mix(vec3(.058,.029,.09),vec3(1.1,1.,.87),smoothstep(.135,.825,y));
 }
 if(kind==10.){
   float y=dot(c,vec3(.244,.638,.118));
   vec3 image=mix(vec3(.044,.034,.083),vec3(.991,.906,.779),smoothstep(.11,.87,1.-y));
   c=image*.91+.09*(1.-c);
 }
 if(kind==8.){
   float y=dot(c,vec3(.23,.64,.13));
   float strip=smoothstep(.02,.05,abs(.38+uv.x*.14-uv.y));
   vec3 tint=mix(vec3(.058,.019,.095),vec3(.42,.025,.114),smoothstep(.08,.58,y));
   tint=mix(tint,vec3(1.,.145,.18),smoothstep(.38,.82,y));
   tint=mix(tint,vec3(1.3,.93,.65),smoothstep(.76,.92,y)*(.91-.79*strip));
   c=tint+vec3(.078,.012,.009)*(1.-strip);
 }
 if(kind==4.)c=vec3(1.);
 frag=vec4(c*tint.rgb,tex.a*tint.a);
}
