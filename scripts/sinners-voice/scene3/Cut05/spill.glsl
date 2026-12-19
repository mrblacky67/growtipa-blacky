#version 330
in vec2 uv;
uniform sampler2D sourceFrame;
out vec4 bright;
void main(){
    // Extract energy BEFORE downfiltering. Alpha keeps a separate source mask for emulsion scatter.
    vec3 rgb=max(textureLod(sourceFrame,uv,0.).rgb,vec3(0.));
    float y=dot(rgb,vec3(.243,.664,.093));
    float k=max(y,.62*max(max(rgb.r,rgb.g),rgb.b));
    float a=smoothstep(.635,1.06,k);
    vec3 bloom=min(rgb,vec3(2.15))*smoothstep(.46,1.08,k);
    bright=vec4(bloom,a*min(1.7,.68+k*.38));
}
