from palette import *
from audit import L
from PIL import ImageDraw
# Rushia / lead guitar / vocals / bass / drums. All placement in native sprite pixels.
black='0c0b1b 1e1d30 34304b 66516a'
indigo='171532 2e2651 564368 a56e9a'
copper='150f21 4e1932 8a2c4d dc5965'
ivory='613e54 ce956f ffde9f fff4da'
blue='122035 1c3851 33707a 80ded2'
red='240f22 691932 bb3240 ff9560'
cream='271d32 794453 c1a094 fcf0ca'
gold='30162a 77233d c44c37 ff9f57'
silver='251d34 645773 a698b1 dfced2'
marine='12192b 223657 3e708a 89d8db'
faces=['idle','smile','awe','open','glance','close','sing','grit','joy','resolve','listen','low','up','play','closed_smile']
uncovered={}
looks=[
 (92,216,83,'e2a17f','0c0d1a 161728 2a2742 444363 877697',black, red),
 (58,140,49,'ffc097',silver,red,black),
 (5,140,49,'e4a387','0e0b1a 271323 541b32 983c56',black,red),
 (3,184,139,'d89465',indigo,blue,silver),
 (203,27,32,'b87851',black,cream,red)]
variation=[(0,red),(4,black),(37,blue),(92,ivory),(45,copper),(220,indigo),(24,black),(56,red),(201,black),(175,red),(213,silver),(127,gold),(219,marine),(3,indigo),(64,black),(174,black),(25,copper),(93,ivory),(58,marine),(119,silver),(203,copper),(204,black),(219,red),(198,black)]
for i,(h,dye) in enumerate(variation):
 looks.append((h,[140,50,216,27,184,85,140][i%7],[32,0,83,0,139][i%5],['c28763','efaf88','f2bf96','ad694a'][i%4],dye,[red,marine,blue,cream,gold,indigo,black,red][i%8],[black,copper,blue,red,ivory][i%5]))
@lru_cache(None)
def wardrobe(i):
 h,s,n,sk,hc,coat,nc=looks[i]
 look=gt.Look(rgb(sk),shirt='Aviator Jacket',pants='Black Pants',feet='Brown Shoes')
 base,arm,*_=gt._body_parts(look)
 body=blank()
 for off in [0,1]:
    t,x,y=look.feet
    body.alpha_composite(ramp(gt.wcell(t,x,y+off),'130f21 392239 935243 f7d28e'),(16,16))
 body.alpha_composite(base.crop((0,16,32,32)),(16,32))
 body.alpha_composite(ramp(native('Black Pants' if i not in [0,1,2] else 'Plaid Skirt'), '151525 24273a 3a4055 83555a'),(16,16))
 if s in (140,50):
    lining=ramp(native('Green Shirt'),'111225 242238 302942 53415d')
    body.alpha_composite(lining.crop((9,16,23,24)),(25,32))
 body.alpha_composite(ramp(native(L[s]),coat),(16,16))
 if n:
    if n in (49,31):pin(body,L[n],24,31,16,7,nc)
    else:body.alpha_composite(ramp(native(L[n]),nc),(16,16))
 if i==0:
    strap=ImageDraw.Draw(body)
    strap.rectangle((25,33,27,41),fill='#231a29')
    strap.rectangle((26,33,26,39),fill='#624347')
    strap.rectangle((25,36,27,37),fill='#a17158')
    strap.point((26,36),fill='#3a2330')
    pin(body,'Ancient Pin',32,33,4,5,'6b2d32 e08a50 ffb478')
 if i==2:pin(body,'Ruby Necklace',24,31,16,6,red)
 a=np.array(arm).copy()
 sleeve=gt._arm_layer(look,True,False)
 if sleeve.getbbox():a[:5]=np.array(ramp(sleeve.crop(sleeve.getbbox()).resize((6,10),0),coat))[:5]
 return base,body,Image.fromarray(a)
@lru_cache(None)
def jacket_back(i):
    # Reassemble each GT garment from its side fabric, lining and folded collar.
    # No chest opening, lapel badge, front buttons, scarf ends or pendant survive.
    _,style,n,_,_,coat,nc=looks[i]
    img=blank()
    cloth=ramp(native(L[style]),coat)
    c=[rgb(z) for z in coat.split()]
    neck=[rgb(z) for z in nc.split()]
    p=ImageDraw.Draw(img)
    # Brown Shoes seen from behind have two dark heel counters instead of toes.
    shoes=ramp(native('Brown Shoes'),'15111e 302238 795148 aa7650')
    for x in (23,33):
        img.alpha_composite(shoes.crop((7,29,16,32)),(x,45))
        p.rectangle((x+1,45,x+7,46),'#362937')
        p.line((x,47,x+7,47),'#160f25')
        p.line((x+2,46,x+6,46),'#604049')
    if i in (0,1,2):
        skirt=ramp(native('Plaid Skirt'),'141527 232638 40465f 7f5256')
        img.alpha_composite(ImageOps.mirror(skirt),(16,16))
        for x in (27,32,37):
            p.line((x,41,x,44),'#1a172c')
    else:
        denim=ramp(native('Black Pants'),'131225 29263e 40425d 7a5f74')
        img.alpha_composite(ImageOps.mirror(denim),(16,16))
        for x in (24,35):
            p.line((x,41,x+4,41),'#4a425b')
            p.line((x,42,x+4,42),'#29233c')
            p.line((x+1,43,x+3,43),'#1c182e')
    # Seam placement in the underlying item's 32-pixel player cell.
    panel={216:(18,17,22,23),140:(9,17,14,24),184:(7,17,13,23),
           27:(7,18,14,23),50:(7,17,12,23),85:(9,17,16,23)}[style]
    width=8 if style in (216,140) else 9
    mid=32
    bottom=41 if style in (140,50,184) else 40
    p.rectangle((mid-width,32,mid+width-1,bottom-1),c[1])
    piece=cloth.crop(panel).resize((width,bottom-32),0)
    img.alpha_composite(piece,(mid-width,32))
    img.alpha_composite(ImageOps.mirror(piece),(mid,32))
    # The uninterrupted back panel meets a horizontal shoulder yoke.
    p.line((mid-width,32,mid-width,bottom-1),c[0])
    p.line((mid+width-1,32,mid+width-1,bottom-1),c[0])
    if style!=85:
        p.line((mid-width+1,34,mid+width-2,34),c[1])
        p.line((mid-width+2,35,mid+width-3,35),c[0])
        p.line((mid-width+2,36,mid-width+5,36),c[2])
        p.line((mid+width-5,36,mid+width-3,36),c[2])
        for x in [mid-width+1,mid+width-2]:
            p.point((x,38),c[0])
    p.line((mid-width+1,bottom-1,mid+width-2,bottom-1),c[0])
    if style==216:
        p.line((25,38,38,38),c[2])
    if style==184:
        p.line((24,36,30,36),c[2]);p.line((33,36,39,36),c[2])
        p.line((25,37,29,37),c[3]);p.line((34,37,38,37),c[3])
    # Only the wrapped portion of each neck item crosses the nape.
    if n:
        sector={83:(6,15,13,19),49:(5,14,13,17),32:(7,15,13,18),139:(7,14,13,17)}[n]
        band=ramp(native(L[n]),nc).crop(sector).resize((9,3),0)
        img.alpha_composite(band,(23,31))
        img.alpha_composite(ImageOps.mirror(band),(32,31))
        p.line((25,33,38,33),neck[1])
        p.line((27,34,36,34),neck[0])
    else:
        p.line((26,32,37,32),c[0])
    if i==2:
        # Small woven patch cut directly from the game shirt, visible only from the back.
        patch=ramp(native('Heart Shirt').crop((14,18,22,25)),'581633 8a1c37 b02a41 d55855')
        img.alpha_composite(patch,(28,34))
        p.line((25,40,38,40),'#341426')
    if i in (1,3):
        # This strap runs over the rear cloth and disappears behind the instrument.
        for k in range(10):
            x=36-k
            p.line((x,31+k,x+2,31+k),'#160f20')
            p.point((x+1,31+k),'#604353')
        p.line((33,35,35,35),'#ce915a')
    return img

@lru_cache(None)
def locks(i):
 h,s,n,sk,hc,coat,nc=looks[i]
 hair=blank();rear=blank()
 def lock(where,id,x=0,y=0,col=hc):
    where.alpha_composite(ramp(native(L[id]),col),(16+x,y))
 if h in (58,3,119,93,24):lock(rear,5,0,1)
 if i==1:lock(rear,3,-1,3)
 shifts={174:(0,0),58:(0,-1),119:(0,-1),203:(0,-3),24:(0,14),45:(0,-2),204:(0,-2),198:(0,-3),0:(0,-1),213:(0,-3),175:(0,-3),219:(0,-2),25:(0,10),93:(0,11),37:(0,-2)}
 # Each hairstyle uses its own skull registration. Native eyes start at y=20.
 if i>=5:
    shifts.update({219:(0,6),25:(0,-2),175:(0,-2),213:(-1,-3),198:(-1,-2),203:(0,-2)})
    if h==219:
        lock(hair,45,0,-2)
        lock(rear,5,0,1)
    if h==213:lock(hair,45,0,-4,"251d34 514468 8d7d9f bbaac7")
    if h in (213,175):
        lock(rear,5,0,-1)
    if i in (6,12):
        lock(hair,92,-1,-1)
 lock(hair,h,*shifts.get(h,(0,-1)))
 if i==0:
    lock(rear,3,-1,2)
    lock(rear,93,-3,14)
    lock(rear,3,-2,8)
    lock(hair,45,0,-4,'151127 2a183c 552445 9f4460')
    pin(hair,'Butterfly Hair Pin',17,15,8,8,'2d1834 8e333b e18044 ffd79c')
 if i==1:
    pin(hair,'Rose Hairpin',15,13,9,8,'450e28 8a123d f53555 ffa465')
    pin(hair,'Hoop Earrings',18,23,5,6,gold)
 if i==2:
    lock(rear,3,0,3)
    lock(rear,24,-3,13)
    lock(rear,3,0,7)
    lock(hair,45,0,-4,'100d20 34152f 772440 b84a54')
    pin(hair,'Rose Hairpin',16,17,7,7,'2f1622 812342 db4650')
 if i==3:
    lock(hair,35,-1,-1,'160f2a 622128 b6363c ee7366')
    lock(hair,45,0,-2,indigo)
 if i==4:pin(hair,'Rockin\' Headband',17,14,29,6,red)
 if i>=5 and i%6==0:pin(hair,'Slouch Beanie',*{6:(16,7,30,17),12:(16,7,30,17),18:(15,6,31,18),24:(15,6,31,18)}[i],[marine,red,blue][i//6%3])
 if i in (8,20):pin(hair,'Pink Hair Bow',16,13,9,8,red)
 if i>=5:
    # Enclosed transparent pixels above the jaw are leaks in the silhouette.
    from scipy.ndimage import binary_fill_holes
    x=rear.copy()
    x.alpha_composite(wardrobe(i)[0].crop((0,0,32,16)),(16,16))
    x.alpha_composite(hair)
    m=np.array(x)[:,:,3]>96
    holes=binary_fill_holes(m)&~m
    a=np.array(rear)
    a[holes]=[*rgb(hc.split()[1]),255]
    rear=Image.fromarray(a)
 return rear,hair
def reverse_cut(i,hair):
 h,_,_,_,dye,_,_=looks[i]
 a=np.array(hair)
 cap=np.zeros_like(a)
 pal=np.array([rgb(k) for k in dye.split()],float)
 top={219:11,213:11,175:10,198:10,174:10,203:11,25:14,64:16,201:15,24:15,45:14}.get(h,13)
 bot={3:32,93:34,213:30,219:31,175:29,4:30,56:29,198:29,201:28,119:31}.get(h,29)
 if i<5:bot=32
 elif h in (175,56,45,25,64,24,201,4):bot+=1
 # Keep the natural long side pieces. Comb the inner locks toward the neck.
 model=ramp(native(L[93 if h in (3,219,213,93,24,119) else 175]),dye)
 src=np.asarray(model)
 for x in range(19,45):
    dx=abs(x-31.5)
    lo=top+(2 if dx>=10 else 0)+(2 if dx>11 else 0)
    end=bot-(2 if dx>10 else 0)+round(.8*sin(x*1.13+h)+.57*sin(x*.59))
    for y in range(lo,end+1):
        if dx>11 and (y<=lo+1 or y>=end-1 or h in (64,201,37,25,204,127)):continue
        uv=(y-top)/max(1,bot-top)
        q=x+round((31.5-x)*.17*uv)+round(1.2*sin(uv*3.4))
        p=src[int(6+uv*12)%31, 3+(q-26)%10]
        fc=.39+.4*(1-uv)+.12*sin(1.68*q+uv)
        val=pal[0]+(pal[1]-pal[0])*fc
        val+=(pal[2]-pal[1])*max(.0,.44-abs(uv-.32)*.96)*(.59+.36*sin(q*.87+uv))
        if p[3]>65:val=.8*val+.2*p[:3].astype(float)
        if y>=end-1:val=.94*pal[0]
        cap[y,x,:3]=np.uint8(val)
        cap[y,x,3]=255
 # Crop inner fringe on the back, retaining the bright edge and the natural crown.
 for y in range(12,36):
    for x in range(20,44):
        if cap[y,x,3] and y>top+(1 if h==213 else 3)+(abs(x-31)//5)+int(1.35*sin(x*.61)) and (i%6!=0 or i==0):
            a[y,x,3]=0
 o=Image.fromarray(cap)
 o.alpha_composite(Image.fromarray(a))
 return o
@lru_cache(None)
def avatar(i,j=0):
 b,body,arm=wardrobe(i);behind,hair=locks(i)
 # A few smaller apertures and a sustained vowel from the same GT cells.
 # Only the lips change. The singer can articulate without blinking per syllable.
 pose_id=j
 vowels={16:(3,3,3),17:(6,5,2),18:(6,6,4),19:(7,5,2)}
 if i==2 and j in vowels:j=vowels[j][0]
 # Native GT gaze cells. Hold the jaw through the blink and change only the lids.
 if i==0 and j>=16:j=5 if pose_id==21 else 0
 head=blank()
 head.alpha_composite(b.crop((0,0,32,16)),(16,16))
 if j==15:
    # Back view has a distinct silhouette at the nape. Fill it with shaded locks
    # sampled from the same GT hair textures. No skin, eyes or front fringe at the nape.
    back=reverse_cut(i,hair)
    # Use the game skull under the nape. A shadow hides the front neck highlight.
    neck=ramp(head,"2b1523 4d2530 854843 ac6760")
    neck.alpha_composite(back)
    back=neck
    if i==4:back.putpixel((19,16),(23,17,39,255))
    uncovered[i,j]=np.zeros((64,64),'uint8')
    return behind.copy(),jacket_back(i),back,arm
 else:
    E=[(0,0),(0,0),(0,0),(3,1),(0,0),(1,5),(1,5),(2,3),(1,5),(3,3),(0,0),(2,3),(0,0),(3,3),(1,5)][j]
    M=[(0,0),(0,1),(1,0),(1,0),(0,0),(0,0),(2,2),(6,1),(0,1),(0,1),(0,1),(0,0),(0,0),(0,0),(0,1)][j]
    if j==10:E=(0,2)
    if j==11:E=(0,0)
    if j==9:M=(0,0)
    if j in (0,1,4,5,7,8,9,10,11,12,13,14):M=(0,2) if j in (0,5,10,11,13,14) else (0,0)
    if j==1:M=(0,2)
    if j==2:M=(0,0)
    if i==2 and j in (3,7):
        E=(0,0) if j==7 else (1,5)
        M=(2,2) if j==7 else (1,0)
    eyes=gt.cell('player_eyes',*E).crop((0,0,32,9))
    if E==(0,0):
        e=np.array(eyes);m=(e[:,:,0]<78)&(e[:,:,3]>80)
        e[m]=[255,251,243,255]
        dx,dy={2:(0,-1),4:(-1,1),10:(0,-1),11:(-1,1),12:(0,-1)}.get(j,(0,0))
        newmask=np.roll(m,(dy,dx),axis=(0,1));e[newmask]=[30,17,39,255]
        eyes=Image.fromarray(e)
    if j in (0,4,7,12,11,1,2):
        arr=np.array(eyes)
        mask=(arr[:,:,3]>110)
        arr[3,:,3]=0
        arr[4,mask[4],:3]=[71,38,50]
        eyes=Image.fromarray(arr)
    if j in (0,1,2,4,7,11,12):
        arr=np.array(eyes)
        arr[7,12:15,:3]=[157,87,75]
        arr[7,20:23,:3]=[157,87,75]
        eyes=Image.fromarray(arr)
    if i==0 and pose_id>=16 and j!=5:
        base=np.array(gt.cell('player_eyes',0,0).crop((0,0,32,9)))
        pupils=(base[:,:,0]<78)&(base[:,:,3]>80)
        base[pupils]=[248,246,240,255]
        dx,dy,lid={16:(-1,0,4),17:(-2,1,4),18:(-1,0,6),19:(-1,0,2),
                   20:(-2,1,3),22:(-1,-1,3),23:(-2,0,3),24:(0,0,4)}[pose_id]
        base[:lid,:,3]=0
        base[3:8,:,:3]=np.uint8(base[3:8,:,:3]*np.array([.72,.86,.99,.94,.81])[:,None,None])
        base[np.roll(pupils,(dy,dx),axis=(0,1))]=[18,23,36,255]
        base[:lid,:,3]=0
        for x0 in (12,20):
            base[lid-1,x0:x0+7]=[45,27,43,255]
            if lid<5:
                base[8,x0+1:x0+6]=[106,61,62,83]
                if lid<=3:base[0,x0+1:x0+6]=[55,33,51,246]
        eyes=Image.fromarray(base)
    if j in [5,6,8,14] or (i==2 and j==3):eyes=gt.tint(eyes,(43,26,52),230)
    head.alpha_composite(eyes,(16,16 if j not in (5,6,8,14) else 19 if i==0 and pose_id==21 else 17))
    mouth=gt.cell('player_eyes',*M).crop((0,9,32,16))
    if i==0 and pose_id>=16:
        lip=gt.cell('player_eyes',0,2).crop((18,12,22,13))
        lip=gt.tint(lip,(47,32,49),240)
        if pose_id in (19,20,23):lip=lip.resize((3,2),0)
        head.alpha_composite(lip,(34,28))
    elif i in (1,3,4):
        # Keep one short, straight line across gaze changes and blinks.
        # Only the level central pixels of the original GT lip are exposed.
        lip=gt.cell('player_eyes',0,2).crop((18,12,22,13))
        ink={1:(129,75,72),3:(112,64,61),4:(91,46,46)}[i]
        lip=gt.tint(lip,ink,215)
        head.alpha_composite(lip,(34,28))
    elif i==2 and pose_id in vowels:
        _,width,height=vowels[pose_id]
        part=mouth.crop(mouth.getbbox())
        if pose_id==16:part=part.crop((1,0,4,3))
        if height==2:part=part.crop((0,0,part.width,2))
        part=part.resize((width,height),Image.Resampling.NEAREST)
        head.alpha_composite(part,(33+(5-width)//2,27+(4-height)//2))
    elif M==(0,0):mouth=mouth.crop((16,0,21,7));head.alpha_composite(mouth,(33,25))
    else:head.alpha_composite(mouth,(16,25))
 mask=np.array(head)[:,:,3].copy();mask[np.array(hair)[:,:,3]>96]=0
 uncovered[i,pose_id]=mask if j!=15 else np.zeros_like(mask)
 head.alpha_composite(hair)
 return behind.copy(),body,head,arm
def assembled(i,j=0):
 t,b,h,a=avatar(i,j)
 t=t.copy()  # Keep the cached back layer clean across poses.
 if j==15:
    for x in (23,35):t.alpha_composite(a,(x,33))
 else:
    t.alpha_composite(a,(37,33))  # right-facing, far arm
 t.alpha_composite(b);t.alpha_composite(h)
 if j!=15:
    t.alpha_composite(a,(21,33))
 return t
if __name__=='__main__':
 im=Image.new('RGBA',(1250,620),'#34304b')
 for i in range(10):
    k=i%5;u=assembled(k,[2,9,1,0,1][k] if i<5 else 15);print(k,u.getbbox())
    u=u.resize((416,416),0)
    im.alpha_composite(u,(k*250-83,i//5*310-17))
 im.save('fit.png')
