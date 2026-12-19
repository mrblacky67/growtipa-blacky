"""Read the user-selected PNG set and reuse the local item / wardrobe rig in native units."""
import sys, math, os, json, functools
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps, ImageFont
S=Path(__file__).parent
ROOT=Path(os.getenv('GT_PNG','D:/edit/asset/Growtopia_Extracted_PNG'))
sys.path.insert(0,str(S))
import engine as gt
gt.ITEMS_INDEX=ROOT/'items_index.json'
gt.ART=gt.ART2=ROOT/'01_all_rttex_png/game'
names=set()
@functools.lru_cache(None)
def sheet(name):
    im=Image.open(gt.ART/(name+'.png')).convert('RGBA')
    sz={'player_arm':(6,10),'player_head':(128,64),'pet_butterfly':(128,32)}.get(name,(256,256) if name.startswith('player_') and im.width==1000 else im.size)
    names.add(name)
    return im.resize(sz,0)
gt.img=sheet
def item(s):
    it=gt._items()[s]; names.add(s)
    return Image.open(ROOT/it['output_png']).convert('RGBA').resize((32,32),0)
