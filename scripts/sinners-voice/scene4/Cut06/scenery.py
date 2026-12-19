from kinetic import *
from defocus import focus_layer
from dataclasses import dataclass
import random
vs="""
out vec2 uv;
void main(){
 uv=vec2(gl_VertexID%2,gl_VertexID/2);
 gl_Position=vec4(2.*uv-1.,0.,1.);
}"""
sky=mk('weather',vs)
mirror=mk('surface',vs)
mirror.program['plate'].value=4
plate=ctx.texture((SW,SH),3,dtype='f2')
copy=ctx.framebuffer([plate])
plate.repeat_x=plate.repeat_y=False
plate.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
def color(h):return tuple(v/255 for v in rgb(h))
def palette(h):return [color(k) for k in h.split()]
def imb(key,a):
    a=a.convert('RGBA')
    if a.width<100:a=a.resize((a.width*8,a.height*8),0)
    texture(key,a)
def prop(key,n,col=None,mask=None):
    a=cut(n)
    if mask:
        a=a.crop(mask)
    imb(key,ramp(a,col))
def tint(key,n,col):
    a=Image.open(ROOT/'05_backgrounds_weather_and_scenes'/(n+'.png')).convert('RGBA')
    a=a.crop(a.getbbox())
    imb(key,ramp(a,col))
def ink(key,n):
    a=cut(n);base=Image.new('RGBA',a.size,'white');base.putalpha(a.getchannel('A'));imb(key,base)
def lamp_art():
    for key,n in [('wire','Chainlink Fence'),('iron','Wrought-Iron Fence'),('weeds','Grass'),('daisy','Daisy'),('giant','Wall Clock'),('lamp','Streetlamp'),('gauge','Street Clock'),('bar','Traffic Barricade'),('koi','Koi Fish'),('orca','Orca'),('gate','Manor House Door'),('window','Haunted Window'),('column','Granite Column'),('rose','Rose'),('piano','Sheet Music: Piano Note'),('lumen','Steam Lamp'),('island','Cherry Blossom Tree'),('light','Wooden Window'),('rope','Steam Pipe'),('leaf','Oak Tree')]:
        prop(key,n)
        ink('cut_'+key,n)
    for n in ('city_skyline','city2_skyline','field_front','field_back','st_asec_front','st_asec_back','mtn_2','float_land1','float_land3','float_land4','su_skyline1','autumn_front','jungle_hills2','hills2_monochrome','mtn_cloud_01','jungle_tree02','ld_ctymid2'):
        tint(n,n,'fdfdfd ffffff')
    a=cut('Daisy')
    imb('head',a.crop((4,0,27,15)))
    prop('bw_flower','Daisy','13111c 522538 be514f ffe8d6')
    prop('roadclock','Street Clock','110e1c 252234 996655 fff1c2')
    prop('barrier','Traffic Barricade','140f1f 482430 de3730 f7b365')
    prop('neon','Streetlamp','100e21 252733 fe6754 fff6a0')
    prop('flower','Daisy','131821 2d3c50 fcabb7 fffdef')
    prop('paper','Sheet Music: Piano Note','11101b b49b9a e7c293 fff9e4')
    prop('gate2','Manor House Door','100d21 322342 824353 d78665')
    prop('music','Sheet Music: Blank','5d3942 e8d5ad')
    # A note cut from the original sheet music cell without the staff.
    a=np.array(native('Sheet Music: Piano Note'))
    a[a[:,:,:3].mean(axis=2)>106]=0
    a=Image.fromarray(a);a=a.crop(a.getbbox())
    a.putalpha(a.getchannel('A'))
    imb('quaver',a)
    im=Image.new('RGBA',a.size,'white');im.putalpha(a.getchannel('A'));imb('cut_note',im)
    for n in ['attic','open','clock','manor','wings','storage','boards','mouldings','loose']:
        a=Image.open(Path('../../scene2/Cut06/room')/(n+'.png')).convert('RGBA')
        imb('home_'+n,a.crop(a.getbbox()))
    # Suburban facades from the same window, wall and pipe tiles used in the rooms.
    r=random.Random(430)
    for j in range(4):
        w=512;h=244
        q=blank(w,h);d=ImageDraw.Draw(q)
        cursor=0
        while cursor<w:
            width=r.randint(5,13)*4
            height=r.randint(59,213)
            y=h-height
            col=r.choice(['#181a2c','#1b1a2e','#131423','#232036'])
            d.rectangle((cursor,y,cursor+width-1,h),col)
            d.rectangle((cursor,y,cursor+width-1,y+2),'#342946')
            d.rectangle((cursor,y+2,cursor+3,h),'#0e1020')
            if r.random()<.75:d.rectangle((cursor+7,y-5,cursor+width-8,y),'#191829')
            if r.random()<.55:
                d.line((cursor+9,y-18,cursor+9,y),'#201c2b')
                d.point((cursor+9,y-18),'#f37668')
            warm=r.random()>.62
            for v in range(y+5,h-3,7):
                power=r.random()
                for u in range(cursor+5,min(w,cursor+width-3),6):
                    c=r.choice(['#765363','#ffd39a','#ff915d'] if warm else ['#365880','#547d9e','#94ced0']) if r.random()<power*.52 else '#2a273f'
                    d.rectangle((u,v,u+2,v+3),c)
            cursor+=width
        imb('build'+str(j),q.resize((2048,976),0))
    q=blank(288,184);d=ImageDraw.Draw(q)
    tile=ramp(native('White Brick Wall'),'1e1929 272033 362e3f')
    for x in range(9):
        for y in range(6):q.alpha_composite(tile,(x*32,y*32))
    for x in range(5,287,48):
        for y in [10,65,120]:
            win=ramp(cut('Haunted Window'),'16121f 292a43 887071 feb379' if r.random()<.25 else '0d0d1b 232432 46394c 776878')
            q.alpha_composite(win.resize((27,39),0),(x,y))
            d.rectangle((x-1,y+39,x+27,y+41),'#534255')
            d.rectangle((x+2,y+42,x+29,y+48),'#181629')
    for x in (42,186):
        q.alpha_composite(ramp(cut('Steam Pipe'),'100d1f 232235 494059').resize((6,184),0),(x,0))
    imb('flats',q.resize((1152,736),0))
lamp_art()
# Sky, horizon, source, floor, reflected light, grade, ground type, wetness.
colors={
 'rain':('0b0e21 266185 99ebff 111329 41b7ef',(.74,.83,.99),1,1.),
 'fire':('350f30 f05736 ffdba0 230e22 fb6246',(.97,.68,.59),1,.84),
 'blue':('121435 577ebe f7edff 1b1933 6899cc',(.88,.91,.98),1,.78),
 'hall':('100d19 402c41 ffeecc 25192a bb6e52',(.78,.73,.87),0,.68),
 'clock':('17142b 7f4064 ffe9b0 171029 e98478',(.96,.81,.94),0,.91),
 'ink':('c7bec0 f0e6d2 fff2de 211624 c9aa88',(.95,.84,.82),3,.14),
 'scar':('260d27 d82c30 ffb374 210c22 e73333',(.84,.42,.51),3,.52),
 'tide':('1b6c87 080e27 81f6ff 081223 33a9bb',(.62,.9,1.08),2,1.05),
 'orbit':('0b0a1f 3e2961 ffe5d3 160e22 c0639f',(.9,.78,1.04),3,.65),
 'bloom':('382361 fc8983 ffe9c3 2a1730 e76859',(1.02,.84,.86),2,.76),
 'dawn':('255097 fbb594 fffced 17132a e7958a',(.99,.91,.94),2,.94),
 'white':('bbb1be f8e6d3 fffdeb 3e2538 e18976',(1.,.85,.83),2,.78),
 'void':('09091b 1a1732 fadcc1 0c091b 716889',(.68,.64,.88),2,.91)}
@dataclass
class Set:
    k:int
    name:str
    x:float
    y:float
    z:float
    def __post_init__(self):
        self.t=self.k/15
        self.u=position(self.k)*16
        self.b=self.k*.2
        self.power=exp(-((self.b-.2-round(self.b-.2))/.26)**2)
        self.cx=656+(720-self.x)/self.z
        self.cy=874+(540-self.y)/self.z
        self.l=self.cx-720/self.z;self.r=self.cx+720/self.z
        self.ground=874
        col,self.tint,self.road,self.wet=colors[self.name]
        self.top,self.bottom,self.sun,self.base,self.lit=palette(col)
        self.sunx=1030-125*sin(self.t*.32)
        self.suny=340+66*cos(self.t*.41)
        self.radius=150
        self.source=.83;self.cl=.93;self.stars=.65;self.special=0
        if self.name=='rain':self.radius=107;self.source=.57;self.cl=1.35
        if self.name=='blue':self.sunx=485;self.radius=225
        if self.name=='tide':self.source=0;self.special=1;self.cl=.51;self.stars=.91
        if self.name in ('hall','clock'):self.source=0;self.cl=.45
        if self.name=='ink':self.source=0;self.cl=.24;self.stars=0
        if self.name in ('orbit','scar','void'):
            self.radius=313 if self.name!='void' else 121
            self.special=2
            self.sunx=750+60*sin(self.t*.71)
            self.stars=2.46;self.source=1.27;self.cl=.47
        if self.name in ('bloom','dawn','white'):
            self.suny=480;self.radius=169;self.source=.84
            self.stars=.31;self.cl=.78
            # Only the shared sky projection changes the apparent size during the fall.
        if self.name=='fire':
            self.suny=460;self.radius=202
    def start(self):
        setcam3(self.cx,self.cy,self.z)
        sky.program['camera'].value=(self.x,self.y,self.z,self.u)
        sky.program['light'].value=(self.sunx,self.suny,self.radius,self.source)
        sky.program['clock'].value=(self.k,self.cl,self.stars,self.special)
        for key,v in [('top',self.top),('bottom',self.bottom),('sun',self.sun)]:sky.program[key].value=v
        sky.render(gl.TRIANGLE_STRIP,vertices=4)
    def passby(self,pitch,d,offset=0,pad=200):
        # Fixed world markers move in proportion to the inverse camera distance.
        shift=self.u*d-offset
        a=floor((self.l+shift-pad)/pitch)
        b=ceil((self.r+shift+pad)/pitch)
        for i in range(a,b+1):yield i,i*pitch-shift
    def belt(self,n,base,width,h,d,c,bl=0,op=1,offset=0):
        for i,u in self.passby(width,d,offset,width*.51):
            draw(n,u,base-h*.5,width+.96,h,0,c,op,blur=bl)
    def street(self,reflect=False):
        ctx.copy_framebuffer(copy,st.scene)
        plate.build_mipmaps(max_level=4)
        st.scene.use()
        plate.use(4)
        mirror.program['gate'].value=(self.x,self.y,self.z,self.u)
        mirror.program['params'].value=(self.road,self.wet,1.,float(reflect))
        mirror.program['base'].value=self.base
        mirror.program['lit'].value=self.lit
        mirror.render(gl.TRIANGLE_STRIP,vertices=4)
    def city(self):
        warm=self.name=='fire'
        far=mix(self.top,self.bottom,.64)
        self.belt('su_skyline1',729,1021,363,.041,far,2,.68)
        self.belt('ld_ctymid2',750,1390,419,.081,mix(self.top,self.bottom,.52),1.4,.76)
        for i,u in self.passby(1130,.133,37,705):
            draw('build'+str(i%4),u,571,1131,495,0,(1.17,.72,.59) if warm else (.68,.94,1.11),.75,blur=1.9)
        if warm:
            for i,u in self.passby(1250,.101,88,715):
                draw('build'+str((i+1)%4),u,47,1254,-598,0,(.82,.44,.64),.93,blur=1.7)
        else:
            for i,u in self.passby(760,.26,59,365):
                draw('flats',u,785-95*(i%3),425,426,0,(.62,.68,1.04),.91,blur=1.75)
        with shine():
            for i,u in self.passby(408,.21,45,450):
                halo(u,623+80*sin(i),748,627,self.bottom,.42)
                halo(u+82,681,370,184,self.sun,.17)
        self.belt('white',852,720,87,.64,(.12,.09,.15))
        self.belt('wire',786,191,191,.69,(.37,.39,.53),.44,.73)
        for h in (591,776):
            self.belt('white',h,720,8,.69,(.093,.078,.137))
        for i,u in self.passby(382,.69,0,65):
            draw('white',u,687,11,204,c=(.089,.075,.127))
        for i,u in self.passby(804,.56,193,930):
            col=(.087,.068,.111)
            for j in range(3):
                a=99+26*j
                for l in range(12):
                    p=l/12;q=(l+1)/12
                    line(u+804*p,a+sin(p*pi)*(89+j*15),u+804*q,a+sin(q*pi)*(89+j*15),3.6,col)
            draw('white',u,399,16,810,c=col)
            draw('white',u,120,104,14,c=col)
            draw('white',u+33,141,69,7,.33,col)
            for v in [-37,4,39]:
                draw('white',u+v,94,8,47,c=col)
            if warm:
                warning(u,381,159,.19*sin(i),1.,self.k)
            else:
                draw('neon',u+64,510,192,552,0,(.97,.83,.81))
                with shine():
                    halo(u+64,340,372,409,(1.,.32,.12),.71)
                    halo(u+64,342,76,71,(1.,.76,.45),1.4)
        for j,u in self.passby(556,.785,41,300):
            if warm:draw('barrier',u,729,154,142,0,(.82,.68,.7),.95)
            with shine():halo(u,791,276,15,self.sun,.54)
        with shine():
            halo(778,709,3506,322,self.bottom,.36)
def warning(x,y,size,a,power,k):
    # Diamond crossing markers mounted to the telegraph poles.
    c=(.08,.042,.093)
    draw('white',x,y,size,size,.785+a,c)
    draw('white',x,y,size*.89,size*.89,.785+a,(1.27,.471,.12))
    draw('white',x,y,size*.75,size*.75,.785+a,c)
    for r in (-.785,.785):draw('white',x,y,size*.16,size*.87,r+a,(1.34,.56,.14))
    with shine():halo(x,y,size*2.5,size*2.5,(1.,.18,.064),.22*power)
