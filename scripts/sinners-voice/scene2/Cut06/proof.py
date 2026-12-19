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
if __name__=='__main__':sheet(list(map(int,sys.argv[1:])) or [6,25,58,76,88,104,113,125,126,134,148,149,164,178,193,214,246,247,254,255,268,269,282,283,296,297,308,309,332,333,363,364,391,392,415,416,434,435,440,441,442,443,444,449])
