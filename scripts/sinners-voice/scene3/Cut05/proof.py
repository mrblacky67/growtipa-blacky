from film import *
def sheet(ks,tag='reel',cols=4,w=336):
 h=w*3//4
 page=Image.new('RGB',(cols*w,(len(ks)+cols-1)//cols*h))
 for n,k in enumerate(ks):
    take(k);im=output(k)
    im.save('Study/%04d.jpg'%k,quality=95,subsampling=0)
    p=im.resize((w,h),1)
    ImageDraw.Draw(p).text((6,4),str(k),fill='white',stroke_width=1,stroke_fill='black')
    page.paste(p,(n%cols*w,n//cols*h))
 page.save('Study/'+tag+'.jpg',quality=94)
if __name__=='__main__':sheet(list(map(int,sys.argv[1:])) or [24,102,145,205,267,298,300,327,344,370,379,403,421,430,446,465,486,500,507,522,563,592,605,682])
