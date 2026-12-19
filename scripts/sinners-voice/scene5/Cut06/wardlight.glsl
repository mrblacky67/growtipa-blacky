#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D image;
uniform vec4 lens;
uniform vec4 take;
float pool(vec2 p,vec2 pos,vec2 dim){vec2 d=(p-pos)/dim;return exp(-dot(d,d));}
float block(float a,float b,float x,float f){return smoothstep(a-f,a+f,x)*(1.-smoothstep(b-f,b+f,x));}
void main(){
 vec2 p=(uv*vec2(1440.,1080.)-vec2(720.,540.))/lens.z+lens.xy;
 vec2 d=p-lens.xy;
 p=lens.xy+mat2(cos(take.z),-sin(take.z),sin(take.z),cos(take.z))*d;
 vec3 col=textureLod(image,uv,0.).rgb;
 float x=p.x,y=p.y;
 float t=take.x;
 if(take.y<.5){
    float l=x+.46*y;
    float band=smoothstep(1138.,1300.,l)*(1.-smoothstep(1940.,2170.,l));
    float mullion=.72+.28*smoothstep(12.,72.,abs(mod(l-140.,321.)-160.));
    float beam=band*mullion;
    float body=pool(p,vec2(941.,639.),vec2(570.,348.));
    float overhead=pool(p,vec2(382.,60.),vec2(446.,525.));
    float shine=pool(p,vec2(1349.,197.),vec2(625.,363.));
    float floor=pool(p,vec2(1150.,846.),vec2(809.,105.));
    vec3 key=vec3(.586,.68,.818)+vec3(.32,.28,.22)*beam;
    key+=vec3(.44,.272,.127)*overhead+vec3(.12,.07,.09)*shine;
    col*=mix(key,vec3(1.03,1.,1.012),body*.78);
    col+=vec3(.042,.114,.151)*floor*beam*.7;
    col+=vec3(.036,.07,.119)*shine;
    col*=1.-.24*smoothstep(909.,1082.,y);
 }else if(take.y<1.5){
    float lamp=pool(p,vec2(1369.,390.),vec2(390.,416.));
    float warm=pool(p,vec2(1189.,397.),vec2(424.,205.));
    float bounce=pool(p,vec2(932.,324.),vec2(288.,221.));
    float ecg=pool(p,vec2(219.,614.),vec2(285.,172.));
    float pane=pool(p,vec2(817.,136.),vec2(594.,387.));
    float rim=pool(p,vec2(1233.,698.),vec2(249.,330.));
    float l=x+y*.36;
    float shadows=.59+.41*smoothstep(8.,94.,abs(mod(l+17.,291.)-145.));
    float sky=smoothstep(489.,714.,l)*(1.-smoothstep(1120.,1400.,l))*shadows;
    vec3 light=vec3(.457,.531,.683);
    light+=sky*vec3(.23,.285,.286)+pane*vec3(.164,.186,.184);
    light+=lamp*vec3(.613,.46,.197)+warm*vec3(.182,.083,.028);
    light+=ecg*vec3(.32,.362,.307);
    light*=1.-.185*smoothstep(634.,885.,y);
    light=mix(light,vec3(1.045,.986,.96),bounce*.91);
    col*=light;
    col+=vec3(.093,.036,.018)*rim+vec3(.029,.032,.055)*pane;
    col+=vec3(.0,.049,.035)*ecg;
    col+=vec3(.084,.029,.0)*lamp;
 }else if(take.y<2.5){
    float q=pool(p,vec2(195.,578.),vec2(157.,95.));
    col*=mix(vec3(.55,.69,.83),vec3(1.,1.,1.),q);
    col+=vec3(.00,.061,.021)*q;
 }
 if(take.y>2.5){
    float l=p.x+.574*p.y;
    float admit=smoothstep(616.,740.,l)*(1.-smoothstep(1436.,1570.,l));
    float mullion=1.-.78*(block(900.,947.,l,21.)+block(1188.,1240.,l,22.));
    float slat=.74+.26*smoothstep(0.,18.,abs(mod(p.y-.138*p.x+27.,81.)-38.));
    float band=admit*mullion*slat;
    float pool1=pool(p,vec2(692.,614.),vec2(287.,472.));
    float gleam=pool(p,vec2(747.,594.),vec2(130.,180.));
    vec3 sky=vec3(.32,.392,.59)+vec3(.412,.526,.615)*band+vec3(.17,.19,.258)*pool1;
    sky+=vec3(.56,.21,.035)*pool(p,vec2(115.,980.),vec2(434.,547.));
    col*=mix(sky,vec3(1.02,.92,.892),.815*gleam);
    col+=vec3(.043,.032,.014)*gleam+vec3(.045,.094,.161)*band*exp(-abs(y-260.)/696.);
    col*=.66+.34*pool(p,vec2(695.,664.),vec2(764.,801.));
 }
 frag=vec4(col,1.);
}
