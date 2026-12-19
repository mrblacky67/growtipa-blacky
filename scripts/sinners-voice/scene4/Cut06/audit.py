from source import *
from PIL import ImageFont
L=[s for s in gt._items() if any(w in s.lower() for w in ['hair','beanie','guitar','drumkit','headband','headphone','beret','jacket','hoodie','microph','singer','ponytail','pompadour','highlights','rockstar','turtleneck','necklace','jumpsuit','sneakers','scarf','keytar','stage','buzz cut','vocal','amp','microphone']) and 'seed' not in s.lower() and 'sheet music' not in s.lower() and 'lamp' not in s.lower() and 'hair ' not in s[:5] and 'chair' not in s.lower()]
def native(n):
 t=gt._items()[n];p=t['texture'].split('.')[0]
 return gt.cell(p,t['tex_x'],t['tex_y']) if p.startswith('player') else item(n)
if __name__=='__main__':
 print(len(L))
 k=12
 im=Image.new('RGB',(k*100,((len(L)+k-1)//k)*82),'#464358')
 dr=ImageDraw.Draw(im)
 for i,n in enumerate(L):
    x,y=i%k*100,i//k*82
    u=native(n).resize((64,64),0)
    im.paste(u,(x+18,y),u);dr.text((x,y+65),str(i)+' '+n[:15],fill='#fff6de',font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',10))
 im.save('catalog.png')
