#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D a,b,c;
void main(){
 vec3 left=texture(a,uv).rgb;
 vec3 mid=texture(b,uv).rgb;
 vec3 last=texture(c,uv).rgb;
 color=vec4(sqrt(left*left*.173+mid*mid*.654+last*last*.173),1.);
}
