"""Read the user-selected PNG set and reuse the local item / wardrobe rig in native units."""
import sys, math, os, json, functools
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageOps, ImageFont
S=Path(__file__).parent
sys.path.insert(0,str(S))
import engine as gt
ROOT=gt.GT_ROOT
names=set()
_native_sheet=gt.img
@functools.lru_cache(None)
def sheet(name):
    names.add(name)
    return _native_sheet(name)
gt.img=sheet
def item(s):
    it=gt._items()[s]; names.add(s)
    return Image.open(ROOT/it['output_png'].replace('\\','/')).convert('RGBA').resize((32,32),0)
