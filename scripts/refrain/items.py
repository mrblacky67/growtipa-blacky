from source import *
opts=['Top Hat','Black Beret','Pirate Hat','Steampunk Top Hat','Raspberry Beret','Witch Hat','Fairy Crown','Fedora',"Dame's Fedora",'Country Tweed Flat Cap','Long Black Hair','Long Brown Hair','Festival Hair Bun','Platinum Blonde Hair','Grey Hair Bun','Messy Brown Hair','Seafoam Hair','Shocking Hair','Pink Hair','Preppy Blonde Hair','Twintail Hair','Anime Female Hair','Cavewoman Hair','Slick Black Hair','Anime Male Hair','Ginger Hair Bun','Curly Hair','Tousled Hair','Twintail Hair','Braided Hair','Tuxedo','Pinstripe Suit','Green Skirt','Flamenco Dress','Gothic Corset','Vamp Vest','Flapper Dress','Wedding Dress','White Suit Jacket','Ringmaster Suit','Eyepatch','Monocle','Gold-Rimmed Glasses','Burglar Mask','Green Bowtie','Diamond Lock','Chandelier','Castle Chandelier','Theater Curtain','Heartcastle Column','Bat Wings','Vampire Cape','Diamond Wings','Brown Shoes','Black Pants','Black Shoes','Maid Dress','Crystal Clock','Card Block - Spade','Card Block - Heart']
if __name__=='__main__':
 im=Image.new('RGB',(1170,6*139),'#737078')
 d=ImageDraw.Draw(im)
 for i,k in enumerate(opts):
    if k not in gt._items():continue
    it=gt._items()[k]
    name=it['texture'].split('.')[0]
    try:
        raw=Image.open(gt.ART/(name+'.png'))
        a=gt.cell(name,it['tex_x'],it['tex_y']) if name.startswith('player') else item(k)
        if name.startswith('player') and raw.width!=1000:print(k,name,raw.size,a.getbbox())
    except Exception as e:print(e);continue
    x=i%10*117;y=i//10*139
    a=a.resize((108,108),0)
    im.paste(a,(x,y),a)
    d.text((x,y+110),str(i)+' '+k,fill='white')
    d.text((x,y+121),name,fill='#eccdbd')
 im.save('items.png')
