"""Export every sprite the shot needs at native Growtopia resolution (32 px = one block = 1 m in Blender).

Character: the MV's Ren look (grey trench, red scarf, black hair), split into head / torso / two arms so the
head can tilt up and the front arm can rise. Images are mirrored so he faces left (-X in Blender).
Set: grass atlas, island blocks, house blocks, streetlamp, cherry tree, raven, daisy, roots, scarf tail."""
import json
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, r"D:\claude\growtopia-fallen-angel-mv\gt2d\scripts")
import engine  # noqa: E402
import faces  # noqa: E402
import mvcast  # noqa: E402
from engine import OX, OY, AL  # noqa: E402

GT_ROOT = Path(os.getenv("GT_PNG") or Path(__file__).resolve().parents[2] / "assets" / "Growtopia_Extracted_PNG").expanduser()
engine.ITEMS_INDEX = GT_ROOT / "items_index.json"
engine.ART = engine.ART2 = GT_ROOT / "01_all_rttex_png" / "game"
OUT = Path(r"D:\claude\growtopia-short-field\sprites")
OUT.mkdir(exist_ok=True)
faces.EXPR["lookup"] = ("up", "line", False, 0.0)
LOOK = mvcast.REN
meta = {}


def save(im, name):
    im.save(OUT / f"{name}.png")
    return im


def item(name):
    it = engine._items()[name]
    return engine.cell(it["texture"].replace(".rttex", ""), it["tex_x"], it["tex_y"]).copy()


def icon(name):
    """The item's inventory icon (02_items_all, upscaled 32 -> 1000 with nearest): sample pixel centres back to 32."""
    it = engine._items()[name]
    im = Image.open(GT_ROOT / it["output_png"].replace("\\", "/")).convert("RGBA")
    return im.resize((32, 32), Image.NEAREST)


def mirror(im):
    return im.transpose(Image.FLIP_LEFT_RIGHT)


# ----------------------------------------------------------------------------- character
CW = 160
body, arm, arm_back, _ = engine._body_parts(LOOK)
A = np.asarray(body)[..., 3] > 0
rows = A.sum(1)
head_w = rows[:12].max()
neck = int(next(r for r in range(8, 32) if 0 < rows[r] < head_w - 4))  # first narrow row under the head
meta["neck_row"] = neck


def layer():
    return Image.new("RGBA", (CW, CW))


def head(expr, blink):
    c = layer()
    top = body.crop((0, 0, 32, neck))
    c.alpha_composite(top, (OX, OY))
    f = engine.FACE_SETS[LOOK.face_set](expr, 0, blink)
    c.alpha_composite(f, (OX, OY))
    c.alpha_composite(engine.wcell(*LOOK.hair), (OX + LOOK.hair_dx, OY + LOOK.hair_dy))
    return mirror(c)


for ex in ("neutral", "lookup"):
    for bl in (False, True):
        save(head(ex, bl), f"char_head_{ex}{'_blink' if bl else ''}")

t = layer()
fsh, fx, fy = LOOK.feet
t.alpha_composite(engine.wcell(fsh, fx, fy), (OX, OY))
t.alpha_composite(engine.wcell(fsh, fx, fy + 1), (OX, OY))
low = Image.new("RGBA", (32, 32))
low.alpha_composite(body.crop((0, neck, 32, 32)), (0, neck))
t.alpha_composite(low, (OX, OY))
for s in ("pants", "shirt"):
    t.alpha_composite(engine.wcell(*getattr(LOOK, s)), (OX, OY))
save(mirror(t), "char_torso")
sc = layer()
sc.alpha_composite(engine.wcell(*LOOK.chest), (OX, OY))
save(mirror(sc), "char_scarf")

for front in (True, False):
    lay = engine._arm_layer(LOOK, front, False)
    save(mirror(lay), f"char_arm_{'f' if front else 'b'}")
    sx, sy = engine.SHOULDER_F if front else engine.SHOULDER_B
    # shoulder in the (mirrored) 160 canvas, and the arm layer centre = shoulder
    meta[f"shoulder_{'f' if front else 'b'}"] = [CW - 1 - (OX + sx) + 1, OY + sy]
meta["arm_layer"] = AL
meta["canvas"] = CW
meta["feet"] = [CW - (OX + 16), OY + 32]  # bottom centre of the player cell (mirrored)
meta["neck_pivot"] = [CW - (OX + 24), OY + neck]  # back of the neck (he faces left, so the back is +x)

# scarf colours for the tail ribbon (Blender builds the flapping strip from this)
scarf = np.asarray(engine.wcell(*LOOK.chest))
cols = scarf[scarf[..., 3] > 0][:, :3]
lum = cols.sum(1)
meta["scarf_cols"] = [cols[np.argsort(lum)[int(q * (len(lum) - 1))]].tolist() for q in (0.15, 0.5, 0.85)]

# ----------------------------------------------------------------------------- blocks and props
for nm, key in [("Dirt", "blk_dirt_top"), ("Riding Raven", "bird_raven"), ("Streetlamp", "prop_lamp")]:
    save(icon(nm), key)
for nm, key in [("Dirt", "blk_dirt"), ("Cave Dirt", "blk_cavedirt"), ("Rock", "blk_rock"), ("Bedrock", "blk_bedrock"),
                ("Bricks", "blk_bricks"), ("Window", "blk_window"), ("Door", "blk_door"), ("Main Door", "prop_maindoor"),
                ("Cherry Blossom Tree", "prop_cherry"), ("Daisy", "prop_daisy"),
                ("Pigeon", "bird_pigeon"), ("Steel Girder", "blk_girder"),
                ("Field Grass", "tex_fieldgrass"), ("Wooden Window", "blk_woodwindow"), ("Sign", "prop_sign"),
                ("Picket Fence", "prop_fence"), ("Rusted Chainlink Fence", "prop_chain")]:
    save(item(nm), key)


def recolor(im, ramp):
    a = np.asarray(im).astype(np.float32)
    L = (a[..., :3] * [0.3, 0.59, 0.11]).sum(-1) / 255.0
    lo, hi = L[a[..., 3] > 0].min(), L[a[..., 3] > 0].max()
    a[..., :3] = mvcast._ramp((L - lo) / max(hi - lo, 1e-3), ramp)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


# grass atlas: 8 cells of 32 px, 4 px gutters (36 px pitch) so nearest sampling never bleeds
grass = item("Grass")
wheat = item("Wheat")
daisy = item("Daisy")
happy = item("Happy Flower Grass")
weed = item("Seaweed")
cells = [
    grass,
    recolor(grass, [(46, 60, 30), (92, 112, 52), (150, 160, 86), (196, 196, 130)]),  # dry olive tuft
    wheat,
    recolor(wheat, [(40, 62, 34), (78, 110, 58), (128, 156, 88), (178, 196, 130)]),  # green tall grass
    daisy,
    happy,
    recolor(weed, [(30, 52, 30), (62, 96, 52), (104, 142, 78), (156, 186, 116)]),  # long blades
    recolor(weed, [(70, 66, 40), (122, 116, 66), (170, 160, 96), (210, 200, 140)]),  # straw blades
]
P = 36
atlas = Image.new("RGBA", (P * len(cells), P))
for k, c in enumerate(cells):
    # pad by replicating edge colours (alpha stays clipped) so filtering at mip levels stays clean
    atlas.alpha_composite(c, (k * P + 2, 2))
save(atlas, "grass_atlas")
meta["grass_atlas"] = {"pitch": P, "cells": len(cells), "pad": 2}
# per-cell vertical extent (to size the cards by the visible part)
ext = []
for c in cells:
    a = np.asarray(c)[..., 3] > 0
    ys = np.nonzero(a.any(1))[0]
    xs = np.nonzero(a.any(0))[0]
    ext.append([int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1])
meta["grass_ext"] = ext

roots = recolor(mirror(weed).transpose(Image.FLIP_TOP_BOTTOM), [(26, 20, 16), (54, 40, 30), (86, 66, 48), (120, 96, 70)])
save(roots, "prop_roots")
(OUT / "meta.json").write_text(json.dumps(meta, indent=1))
print(json.dumps(meta)[:900])
