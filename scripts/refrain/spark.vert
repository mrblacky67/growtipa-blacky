#version 330
in vec4 position;in vec4 options;out vec2 uv;flat out vec4 opt;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
 vec2 v=position.zw*uv;
 float a=options.x;
 vec2 pt=position.xy+mat2(cos(a),sin(a),-sin(a),cos(a))*v;
 gl_Position=vec4(pt/vec2(600.,337.5)-1.,0.,1.);
 opt=options;
}
