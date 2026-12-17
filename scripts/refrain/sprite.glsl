#version 330
in vec2 uv;in vec2 scr;
uniform sampler2D plane,details;
uniform vec4 keyLight;
uniform float bodypart;uniform vec4 rect;
uniform vec4 tint,fmt;
out vec4 frag;
void main(){
 float kind=fmt.x,blur=fmt.y;
 vec2 n=1./vec2(textureSize(plane,0));
 vec4 tex=texture(plane,uv,blur);
 if(tex.a<.002)discard;
 vec3 c=tex.rgb/max(.003,tex.a);
 if(kind==1. || kind==2.){
    if(kind==2.)c=c*.02+vec3(.02,.012,.03);
    else{
     vec4 map=texture(details,uv);
     vec2 normal=map.xy*2.-1.;
     vec2 native=1./vec2(textureSize(details,0));
     vec2 pos=(uv-.5)/native;
     float kt=keyLight.w;
     vec2 key=normalize(vec2((keyLight.x-rect.x)/308.*sign(rect.z),min(-.27,(keyLight.y-rect.y)/495.)));
     float rim=max(0.,dot(normal,key));
     float edge=1.-texture(plane,uv+key*native*.97,blur).a;
     float side=clamp(.48+pos.x*.061*key.x,0.,1.);
     float sidelit=smoothstep(.12,.91,side);
     float pane=.5+.5*cos(4.01*scr.x+1.93*scr.y+kt);
     float fill=smoothstep(-.8,.66,dot(normal,vec2(.4,-.7)));
     float luma=dot(c,vec3(.24,.65,.11));
     vec3 cool=vec3(.34,.34,.54),sun=vec3(1.12,1.004,.854);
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
       hair+=vec3(.11,.084,.07)*band*(.34+.66*fill)*(.22+.86*luma);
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
       lit=c*mix(cool*.62,sun,(side*.49+fill*.32+.14*rim)*(.42+.58*collar));
       lit*=.69+.37*fall;
       lit+=vec3(.13,.087,.046)*max(0.,normal.y)*(.32+side);
     }
     float shine=smoothstep(.05,.945,rim);
     lit+=vec3(.44,.275,.15)*shine*shine*(.40+.46*side)*max(.20,1.-luma)*smoothstep(.08,.52,-normal.y+.24);
     float edge2=1.-texture(plane,uv+key*native*2.13,blur).a;
     vec3 warm=vec3(1.27,.819,.464);
     lit+=warm*edge*(.37+.77*rim)*(.38+.62*side)*keyLight.z;
     lit+=warm*(edge2-edge)*.186*sidelit;
     lit+=vec3(.036,.062,.128)*(1.-side)*max(.12,normal.x*(-key.x));
     lit*=.924+.076*pane;
     if(bodypart==2.) lit+=.08*map.b*vec3(1.,.704,.559)*smoothstep(.72,.87,luma);
     c=lit+vec3(.024,.019,.041);
     c=mix(c,.79+.43*(1.-exp(-max(c-.775,vec3(0.))*2.63)),step(.775,c));
    }
 }
 if(kind==3.){
    float y=dot(c,vec3(.239,.629,.132));
    c=mix(vec3(.058,.029,.09),vec3(1.1,1.,.87),smoothstep(.135,.825,y));
 }
 if(kind==4.)c=vec3(1.);
 frag=vec4(c*tint.rgb,tex.a*tint.a);
}
