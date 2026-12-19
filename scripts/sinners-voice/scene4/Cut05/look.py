from scenery import *
def render(k,n,z=1.,x=632,y=885,mode=1):
    begin()
    scene=Set(k,n,x,y,z)
    scene.start()
    scene.city()
    light(1040,95,1.18,scene.t,n!='fire')
    st.dream=.52
    st.satval=.24
    st.bloom=.92
    st.vign=.69
    scene.street()
    runner(k,656,874,16,scene.tint,mode)
    scene.street(True)
    contact(k,656,874,16)
    return output(k)
if __name__=='__main__':
    page=Image.new('RGB',(1332,999))
    for j,(k,n,z,x,y) in enumerate([(41,'rain',1,613,881),(196,'fire',.74,670,796),(128,'blue',1.54,562,1100),(18,'rain',2.4,453,1571),(300,'fire',1.25,526,918),(771,'rain',.85,696,735),(63,'blue',.81,694,734),(64,'fire',.59,556,822),(131,'rain',1.7,640,515)]):
        page.paste(render(k,n,z,x,y).resize((444,333),1),(j%3*444,j//3*333))
    page.save('Study/stage1.jpg',quality=95)
