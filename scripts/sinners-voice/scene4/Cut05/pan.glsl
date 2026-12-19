#version 330
in vec2 uv;
uniform sampler2D plate;
uniform vec2 shift;
out vec4 frag;
void main(){
    vec2 span=shift/vec2(1440.,1080.)*(.45+.55*smoothstep(.05,.90,uv.y));
    vec3 sharp=textureLod(plate,uv,0.).rgb;
    vec3 acc=sharp;
    for(int i=1;i<=6;i++){
        vec2 d=span*float(i)/12.;
        acc+=textureLod(plate,uv-d,0.).rgb+textureLod(plate,uv+d,0.).rgb;
    }
    frag=vec4(mix(sharp,acc/13.,.67),1.);
}
