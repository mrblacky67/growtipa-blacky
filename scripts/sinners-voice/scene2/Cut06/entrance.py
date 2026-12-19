"""The two entrance shots. The aperture, actor and profile door occupy separate planes."""
from roomlight import *
from walk import gait_at,leg,torso
sash=blank(560,420)
sash.alpha_composite(Image.open('room/manor.png').crop((255,227,301,286)),(255,227))
texture('lit-sash',sash.resize((2240,1680),0))
def exterior(k):
 t=k/15
 st.vign=.74;st.bloom=.74;st.satval=.69;st.expval=.956
 draw('white',240,180,780,610,c=(.055,.039,.057))
 with shine():halo(259,189,430,345,(.211,.177,.158),.35)
 with depth(.86):
    # Dim only the practicals and their footprint on the clapboard.
    card('manor',(.668,.648,.668))
    card('lit-sash',(.995,.933,.84),.961)
    for n in range(7):
        u=130+33*n
        l=lamp(k,n)
        draw('disk',u,181,6.48,c=(.155+.16*l,.149+.14*l,.141+.125*l))
        with shine():
            draw('disk',u,181,5.72,c=(1.71,1.51,1.22),op=l)
            halo(u,181,55,47,(1.,.834,.595),.415*l)
            halo(u,181,16,16,(1.,.884,.735),.81*l)
            draw('ray',u,212,47,63,c=(1.,.855,.626),op=.174*l)
            halo(u,181,57,7,(1.,.87,.69),.142*l)
    with shine():
        halo(237,224,111,132,(1.,.781,.528),.252+.046*cos(.56*k))
        for n in range(6):
            u=116;v=193+14*n
            l=lamp(k,n+2)
            draw('disk',u,v,3,c=(1.49,1.26,.974),op=l);halo(u,v,22,34,(1.,.84,.68),.53*l)
    halo(239,316,571,68,(.021,.014,.024),.918)
 with depth(1.63):
    with focus_layer(4):card('wings',.903)
 motes(t,.52,.26)
 st.grade=(1.,1.,.945,step(-3,4,k))
a=np.asarray(cut('Mariachi Guitar'))
yy,xx=np.where(a[:,:,3]>119)
ux=(xx+.5-a.shape[1]*.5)*1.125
uy=(yy+.5-a.shape[0]*.5)*1.125
def dragged(k):
 # Horizontal dragging hand is the neck anchor. Solve rotation with the
 # lower bout constrained against the rug on every planted or passing step.
 t=k/15
 x,y,s,ground,walk,swing,lean,p,legs,coat=gait_at(k)
 cc=(.238,.226,.209)
 hx,hy=p(0,-16+.14*sin(walk-.84));th=lean+.066+.027*cos(walk-.52)+.042*step(36,47,k)
 shadow(x,ground,s,.72)
 light(*screen(294,68),1.12,t)
 arm(0,p(7,-14.4),p(9.2+3.22*swing,-7.3-.56*sin(walk)),s,cc)
 hair_and_face(0,(hx,hy),s,th,cc)
 for shoe in legs:
    halo(shoe.boot[0],ground,13*s,1.47*s,(.026,.019,.021),.87/(1+shoe.lift*.71))
 for shoe in legs:leg(shoe,s)
 torso(coat,s,cc)
 hair_and_face(2,(hx,hy),s,th,cc,17)
 # The weight trails the leading shoulder. Preserve arm span and solve the
 # guitar angle about the palm, independently of torso bob.
 shoulder=p(-9.6,-18.2)
 hand=pt(*shoulder,0,6.55*s,.484+.043*sin(walk-.64))
 u,v=hand;scale=s*.918
 lo,hi=-.78,.07
 for _ in range(13):
    r=(lo+hi)/2
    low=v+scale*(np.max((ux-10.13)*sin(r)+(uy+.41)*cos(r))+.47)
    if low>ground:lo=r
    else:hi=r
 angle=(lo+hi)*.5
 gx,gy=pt(u,v,-10.13*scale,.41*scale,angle)
 halo(gx-35,ground,180,10,(.039,.027,.036),.98)
 draw(('inst',0),gx,gy,36*scale,None,angle,(.374,.359,.337),kind=12)
 arm(0,shoulder,hand,s,(.303,.282,.255))
def passage(k):
 t=k/15
 st.bloom=.765;st.vign=.615;st.expval=.968;st.satval=.83
 st.grade=(1.,1.,.956,1.)
 draw('white',240,180,640,460,c=(.093,.065,.091))
 with depth(.85):
    draw('white',249,175,300,300,c=(.845,.84,.803))
    with shine():
        halo(244,96,207,172,(.98,.96,.864),.192)
        halo(236,295,171,212,(.98,.9,.71),.24)
 card('threshold')
 draw('white',245,283,183,5,c=(.381,.34,.303))
 draw('white',245,287,183,6,c=(.76,.704,.613))
 draw('white',245,335,196,49,c=(.076,.055,.062))
 with shine():halo(245,315,181,28,(.765,.686,.557),.18)
 dragged(k)
 # True foreground occlusion, no alpha reveal of the player.
 with depth(1.06):
    draw('wall',236,180,792,420)
    draw('open',261,180,560,420,c=(.837,.82,.802))
    with shine():
        halo(245,46,76,57,(1.,.899,.741),.44)
        halo(239,188,188,420,(1.,.859,.696),.081)
        halo(246,321,131,45,(1.,.838,.594),.239)
        for u in [210,253,284]:halo(u,322,35,63,(1.,.858,.638),.13)
