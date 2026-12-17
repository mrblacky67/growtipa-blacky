#version 330
in vec2 uv;
uniform vec4 eye; // radius, pitch, aim-height, focal
uniform vec4 aim; // yaw, roll, horizontal aim, vertical center
uniform vec4 mood;
uniform sampler2D tiles,dial,arch;
out vec4 color;
mat2 spin(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float sq(float x){return x*x;}
void main(){
 vec2 p=spin(-aim.y)*(uv*vec2(1200,675)-vec2(600,aim.w))/eye.w;
 float c=cos(eye.y),s=sin(eye.y);
 float denom=p.y*c+s;
 if(denom<=0.) discard;
 float z=(c*eye.z-p.y*(eye.x+s*eye.z))/denom;
 float x=p.x*(eye.x+s*eye.z+z*c);
 vec2 g=spin(-aim.x)*vec2(x,z)+vec2(aim.z,0.);
 if(g.y>616.||abs(g.x)>1750.)discard;
 float radial=length(g*vec2(.93,1.05));
 vec2 tc=spin(.48)*g/1920.+.503;
 vec2 tc2=1.-abs(mod(tc,2.)-1.);
 vec3 tile=texture(tiles,tc2).rgb;
 vec2 coord=vec2(g.x,-g.y)/1390.+.5;
 float r=length(g);
 float spot=exp(-sq(radial/680.));
 float path=exp(-sq((g.x+.25*g.y)/270.));
 float rim=exp(-sq((r-668.)/26.));
 vec3 bg=vec3(.073,.033,.077);
 vec3 lamp=vec3(1.22,.806,.46);
 vec3 rgb;
 if(mood.x>.5){
    if(r>696.)discard;
    vec4 t=texture(dial,coord);
    rgb=mix(bg,vec3(.28,.166,.097),smoothstep(687.,666.,r));
    rgb=mix(rgb,t.rgb,.32+.59*t.a);
    rgb+=lamp*(.115*rim);
    float phi=atan(g.x,g.y);
    float delta=abs(sin(phi-mood.y*1.24));
    float delta2=abs(sin(phi-.16*mood.y));
    if(r<372. && (delta*r<8.||delta2*r<11.))rgb*=.34;
    rgb*=.67+.28*spot;
 }else{
    float band=cos(g.y*.0122+g.x*.0041+1.3);
    float s1=.153+.32*spot+.33*path+.28*pow(max(.0,band*.51+.49),6.);
    rgb=tile*mix(vec3(.51,.398,.678),vec3(1.21,1.04,.923),spot)*s1+vec3(.021,.012,.033);
    vec2 a=vec2(g.x/1710.+.5,.6+g.y/1700.);
    vec3 mapped=textureLod(arch,a,4.1).rgb;
    rgb+=mapped*vec3(.18,.134,.127)*(.81+.19*cos(g.y*.25));
    for(int i=-1;i<=1;i+=2)rgb+=lamp*exp(-sq((g.x-540.*float(i)-g.y*.04)/68.)-sq((g.y-330.)/460.))*.11;
 }
 rgb+=lamp*(.072*path+.15*exp(-sq((g.y-542.)/114.)-sq(g.x/541.)));
 rgb*=.66+.34*smoothstep(640.,120.,g.y);
 float fog=.5*smoothstep(310.,710.,g.y);
 rgb=mix(rgb,vec3(.216,.111,.127),fog);
 color=vec4(rgb,1.);
}
