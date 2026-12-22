"""Tiny 2D pixel-art animation engine for 'The Last Seed'.

Everything is evaluated as a pure function of time so any frame can be
rendered independently (lets us render in parallel processes).
World units are native art pixels (one Growtopia tile = 32).
"""
from __future__ import annotations

import functools
import json
import math
import os
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
GT_ROOT = Path(os.getenv("GT_PNG") or Path(__file__).resolve().parents[2] / "assets" / "Growtopia_Extracted_PNG").expanduser()
ART = ART2 = GT_ROOT / "01_all_rttex_png" / "game"
ITEMS_INDEX = GT_ROOT / "items_index.json"
W, H, FPS = 1920, 1080, 24
FONT_BOLD = "C:/Windows/Fonts/GOTHICB.TTF"
FONT_REG = "C:/Windows/Fonts/GOTHIC.TTF"
FONT_ITAL = "C:/Windows/Fonts/GOTHICBI.TTF"
FONT_TITLE = "C:/Windows/Fonts/impact.ttf"
if os.environ.get("OMD_PACK"):  # Colab / Linux: assets and fonts come from the packed bundle (pack_colab.py)
    _P = Path(os.environ["OMD_PACK"])
    ART, ART2, ITEMS_INDEX = _P / "game", _P / "game2", _P / "items_index.json"
    FONT_BOLD, FONT_REG, FONT_ITAL, FONT_TITLE = (str(_P / "fonts" / f) for f in
                                                   ("GOTHICB.TTF", "GOTHIC.TTF", "GOTHICBI.TTF", "impact.ttf"))
TILE = 32

# --------------------------------------------------------------------------- assets


SHEETS = {}  # custom sprite sheets made in code: name -> function returning an RGBA image


@functools.lru_cache(None)
def img(name: str) -> Image.Image:
    if name in SHEETS:
        return SHEETS[name]()
    p = ART / f"{name}.png"
    if not p.exists():
        p = ART2 / f"{name}.png"
    im = Image.open(p).convert("RGBA")
    # The PNG collection includes enlarged copies. Restore the player grid before cropping cells.
    native = {"player_arm": (6, 10), "player_head": (128, 64), "pet_butterfly": (128, 32)}
    size = native.get(name, (256, 256) if name.startswith("player_") and im.width == 1000 else im.size)
    return im if im.size == size else im.resize(size, Image.NEAREST)


@functools.lru_cache(None)
def cell(name: str, cx: int, cy: int, size: int = 32) -> Image.Image:
    return img(name).crop((cx * size, cy * size, cx * size + size, cy * size + size))


@functools.lru_cache(None)
def _items():
    d = json.loads(ITEMS_INDEX.read_text(encoding="utf-8"))
    return {it["name"]: it for it in d["items"]}


@functools.lru_cache(None)
def tile(name: str, dx: int = 0, dy: int = 0) -> Image.Image:
    it = _items()[name]
    page = it["texture"].replace(".rttex", "")
    return cell(page, it["tex_x"] + dx, it["tex_y"] + dy)


def tint(im: Image.Image, rgb, ref: float = 255.0) -> Image.Image:
    a = np.asarray(im, dtype=np.float32).copy()
    a[..., :3] = np.clip(a[..., :3] * (np.array(rgb[:3], np.float32) / ref), 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def recolor_alpha(im: Image.Image, alpha: float) -> Image.Image:
    if alpha >= 0.999:
        return im
    a = im.getchannel("A").point(lambda v: int(v * max(0.0, alpha)))
    out = im.copy()
    out.putalpha(a)
    return out


def dominant_color(im: Image.Image):
    a = np.asarray(im)
    px = a[a[..., 3] > 0][:, :3]
    if len(px) == 0:
        return (200, 200, 200)
    vals, counts = np.unique(px.reshape(-1, 3), axis=0, return_counts=True)
    return tuple(int(v) for v in vals[counts.argmax()])


@functools.lru_cache(None)
def font(path: str, size: int):
    return ImageFont.truetype(path, size)


# --------------------------------------------------------------------------- easing / tracks


def ease(kind, s):
    s = min(1.0, max(0.0, s))
    if kind == "linear":
        return s
    if kind == "in":
        return s * s * s
    if kind == "out":
        return 1 - (1 - s) ** 3
    if kind == "inout":
        return 4 * s * s * s if s < 0.5 else 1 - (-2 * s + 2) ** 3 / 2
    if kind == "back":  # overshoot
        c1, c3 = 1.70158, 2.70158
        return 1 + c3 * (s - 1) ** 3 + c1 * (s - 1) ** 2
    if kind == "elastic":
        if s in (0, 1):
            return s
        return 2 ** (-10 * s) * math.sin((s * 10 - 0.75) * (2 * math.pi / 3)) + 1
    if kind == "step":
        return 0.0 if s < 1 else 1.0
    return s


class Track:
    """Keyframed value. Numbers interpolate, anything else steps."""

    def __init__(self, v0):
        self.keys = [(-1e9, v0, "linear")]

    def key(self, t, v, e="inout"):
        self.keys.append((t, v, e))
        self.keys.sort(key=lambda k: k[0])
        return self

    def __call__(self, t):
        ks = self.keys
        if t >= ks[-1][0]:
            return ks[-1][1]
        lo, hi = 0, len(ks) - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if ks[mid][0] <= t:
                lo = mid
            else:
                hi = mid
        (t0, v0, _), (t1, v1, e) = ks[lo], ks[hi]
        if lo == 0:  # before the first real key: hold the default
            return v0
        if not isinstance(v0, (int, float)) or not isinstance(v1, (int, float)) or isinstance(v0, bool):
            return v0
        if t1 - t0 <= 1e-9:
            return v1
        return v0 + (v1 - v0) * ease(e, (t - t0) / (t1 - t0))


def lerp(a, b, s):
    return a + (b - a) * s


def clamp01(x):
    return max(0.0, min(1.0, x))


# --------------------------------------------------------------------------- characters

EXPR = {  # (eyes cell, mouth cell) in player_eyes.png
    "neutral": ((0, 0), (0, 0)),
    "happy": ((0, 0), (0, 1)),
    "grin": ((0, 0), (7, 1)),
    "sad": ((1, 1), (1, 1)),
    "frown": ((0, 2), (0, 2)),
    "shock": ((3, 1), (3, 1)),
    "angry": ((3, 3), (0, 2)),  # stern lids + frown (the red-eyed fanged face is banned by the user)
    "smirk": ((0, 0), (4, 0)),
    "laugh": ((2, 2), (2, 2)),
    "determined": ((2, 3), (6, 1)),
    "worried": ((1, 1), (2, 0)),
    "evil": ((6, 2), (6, 2)),
    "dead": ((5, 0), (5, 0)),
    "closed": ((5, 3), (6, 1)),
    "wink": ((4, 2), (4, 2)),
    "awe": ((3, 1), (2, 0)),
}
MOUTH_OPEN = (1, 0)
MOUTH_HALF = (2, 0)
EYE_SPLIT = 9  # rows < 9 are eyes, rows >= 9 are mouth inside a 32px face cell


@functools.lru_cache(None)
def face_img(eyes, mouth, blink=False):
    e = cell("player_eyes", *eyes)
    m = cell("player_eyes", *mouth)
    if blink:
        e = cell("player_eyes", 5, 3)
    out = Image.new("RGBA", (32, 32))
    out.paste(e.crop((0, 0, 32, EYE_SPLIT)), (0, 0))
    out.paste(m.crop((0, EYE_SPLIT, 32, 32)), (0, EYE_SPLIT))
    return out


@functools.lru_cache(None)
def face_tinted(eyes, mouth, blink, eye_tint):
    """Face with the eye whites recoloured (Nox's red eyes)."""
    im = face_img(eyes, mouth, blink)
    if not eye_tint:
        return im
    a = np.asarray(im).copy()
    eye = a[:EYE_SPLIT]
    m = (eye[..., 3] > 0) & (eye[..., :3].min(axis=2) > 170)
    eye[m, 0], eye[m, 1], eye[m, 2] = eye_tint
    a[:EYE_SPLIT] = eye
    return Image.fromarray(a, "RGBA")


@functools.lru_cache(None)
def wcell(sheet, cx, cy, ct=None):
    """A wearable cell, optionally multiplied by a clothing tint (rgb 0-255)."""
    im = cell(sheet, cx, cy)
    return tint(im, ct) if ct else im


HELD = {}  # name -> function returning (image, (grip_x, grip_y)); props held in the front hand


SLOT_SHEET = {"hair": "player_hair", "shirt": "player_shirt", "pants": "player_pants", "feet": "player_feet",
              "face": "player_faceitem", "back": "player_back", "hand": "player_handitem", "chest": "player_chestitem"}


def wear(slot, v):
    """An outfit slot: an item name ("Legendary Katana"), (cx, cy) on the default sheet, or (sheet, cx, cy)."""
    if v is None:
        return None
    if isinstance(v, str):
        it = _items()[v]
        sheet = it["texture"].replace(".rttex", "")
        if sheet.startswith("player_longhanditem"):
            return (sheet, it["tex_x"], it["tex_y"], "long")
        if slot == "feet":  # shoes come as a pair of rows (2k, 2k+1); an item may point at either row
            return (sheet, it["tex_x"], it["tex_y"] - it["tex_y"] % 2)
        return (sheet, it["tex_x"], it["tex_y"])
    if len(v) == 2:
        return (SLOT_SHEET[slot], v[0], v[1])
    return tuple(v)


class Look:
    def __init__(self, skin, body=(1, 0), hair=None, shirt=None, pants=None, feet=None,
                 face=None, back=None, hand=None, chest=None, hair_dy=-16, hair_dx=0, back_dx=0, back_dy=0,
                 face_dy=0, hand_dx=0, hand_dy=0, sleeve=None, eye_tint=None, scale=1.0, held=None, cloth_tint=None):
        self.skin, self.body, self.sleeve, self.eye_tint, self.scale = skin, body, sleeve, eye_tint, scale
        self.cloth_tint = cloth_tint
        self.hair_dy, self.hair_dx, self.back_dx, self.back_dy = hair_dy, hair_dx, back_dx, back_dy
        self.face_dy, self.hand_dx, self.hand_dy = face_dy, hand_dx, hand_dy
        for slot, v in (("hair", hair), ("shirt", shirt), ("pants", pants), ("feet", feet), ("face", face),
                        ("back", back), ("hand", hand), ("chest", chest)):
            setattr(self, slot, wear(slot, v))
        self.held = held  # name of a custom prop drawn in the front hand (see HELD)

    def _key(self):
        return tuple(sorted((k, v) for k, v in self.__dict__.items()))

    def __hash__(self):
        return hash(self._key())

    def __eq__(self, o):
        return isinstance(o, Look) and self._key() == o._key()

    def but(self, **kw):
        import copy
        n = copy.copy(self)
        for k, v in kw.items():
            setattr(n, k, wear(k, v) if k in SLOT_SHEET else v)
        return n


CW = 160  # character canvas (room for long weapons swung around)
OX, OY = (CW - 32) // 2, 72  # where the 32px cell sits inside the canvas
AL = 128  # arm layer size; the shoulder sits at its centre
AM = (AL - 32) // 2  # margin from the arm layer to the player cell
# Two arms hanging at the sides of the torso (torso spans x 8..23), like the good Growtopia animations:
# the back arm on the left edge, the front arm (facing side, holds the item) on the right edge.
SHOULDER_F = (24, 17)  # in cell coords
SHOULDER_B = (8, 17)
REST_F, REST_B = 7.0, -7.0  # resting splay (deg): hands sit just outside the body
ITEM_SHIFT = (16 - SHOULDER_F[0], 16 - SHOULDER_F[1])  # sheets place hand items for the old centre arm


@functools.lru_cache(None)
def _body_parts(look: Look):
    skin = look.skin
    body = tint(cell("player_head", *look.body), skin, 200)
    arm = tint(img("player_arm"), skin, 200)
    arm_back = tint(img("player_arm"), [c * 0.78 for c in skin], 200)
    sleeve_col = look.sleeve or (dominant_color(wcell(*look.shirt, look.cloth_tint)) if look.shirt else None)
    return body, arm, arm_back, sleeve_col


@functools.lru_cache(None)
def _arm_layer(look: Look, front: bool, with_item: bool):
    """32x32 layer (cell space) with arm hanging at the shoulder (+ hand item)."""
    body, arm, arm_back, sleeve_col = _body_parts(look)
    a = arm.copy()  # both arms sit in front of the body (like the good Growtopia animations): same shade
    if sleeve_col:
        d = ImageDraw.Draw(a)
        sc = sleeve_col
        px = a.load()
        for y in range(0, 4):
            for x in range(a.width):
                if px[x, y][3] > 0:
                    px[x, y] = (*sc, 255)
    lay = Image.new("RGBA", (AL, AL))  # margin around the cell for rotation and long weapons
    if with_item and look.hand and front:
        h = look.hand
        if len(h) == 4:  # long hand item: 64x32 cell; put its hilt in the fist
            it = img(h[0]).crop((h[1] * 64, h[2] * 32, h[1] * 64 + 64, h[2] * 32 + 32))
            gx, gy = long_grip(h)
            lay.alpha_composite(it, (AL // 2 - gx + look.hand_dx, AL // 2 + 6 - gy + look.hand_dy))
        else:
            it = cell(*h)
            # the layer centre is the shoulder; the item keeps its offset from the arm it was drawn for
            lay.alpha_composite(it, (AL // 2 - 16 + look.hand_dx, AL // 2 - 16 + look.hand_dy))
    if with_item and look.held and front:
        it, (gx, gy) = HELD[look.held]()
        # grip point of the prop goes to the hand (end of the hanging arm, 9px below the shoulder)
        lay.alpha_composite(it, (AL // 2 - gx, AL // 2 + 9 - gy))
    lay.alpha_composite(a, (AL // 2 - 3, AL // 2 - 1))
    return lay


@functools.lru_cache(None)
def long_grip(h):
    """Fist position in a 64x32 long hand item. The sheets leave a fist-wide gap at the cell centre
    (pommel on the left, blade on the right), so the fist goes at x 32, on the row of the hilt."""
    a = np.asarray(img(h[0]).crop((h[1] * 64, h[2] * 32, h[1] * 64 + 64, h[2] * 32 + 32)))[..., 3]
    band = a[:, 20:44]
    ys = np.where(band.max(axis=1) > 0)[0]
    if len(ys) == 0:
        ys = np.where(a.max(axis=1) > 0)[0]
    # the hilt row: the densest row near the centre
    rows = band[ys].astype(bool).sum(axis=1)
    return 32, int(ys[int(np.argmax(rows))])


def arm_offset(front):
    """Top-left of the arm layer relative to the cell origin."""
    sx, sy = SHOULDER_F if front else SHOULDER_B
    return sx - AL // 2, sy - AL // 2


def _rot_arm(look, front, angle, with_item=True):
    lay = _arm_layer(look, front, with_item)
    if abs(angle) < 0.5:
        return lay
    # rotate around the shoulder (cell 16,16 = layer centre)
    return lay.rotate(angle, resample=Image.NEAREST, center=(AL / 2, AL / 2))


def render_actor(look: Look, pose: dict) -> Image.Image:
    """Returns a CWxCW image. Cell origin at (OX, OY); feet bottom-center at (OX+16, OY+32)."""
    can = Image.new("RGBA", (CW, CW))
    walk = pose.get("walk", 0.0)
    moving = pose.get("moving", False)
    ph = 2 * math.pi * walk
    bob = -1 if (moving and math.sin(2 * ph) > 0.3) else 0
    bob += int(pose.get("bob", 0))
    arm_f = REST_F + pose.get("arm_f", 0.0) + (32 * math.sin(ph) if moving else 0)
    arm_b = REST_B + pose.get("arm_b", 0.0) - (32 * math.sin(ph) if moving else 0)
    body, arm, arm_back, _ = _body_parts(look)

    # back item
    if look.back:
        fr = int(pose.get("back_frame", 0)) % 2
        sh, bx, by = look.back
        can.alpha_composite(wcell(sh, bx + fr, by, look.cloth_tint), (OX + look.back_dx, OY + look.back_dy + bob))
    # feet
    if look.feet:
        fsh, fx, fy = look.feet
        s = math.sin(ph) if moving else 0.0
        dxb = int(round(2 * s))
        lift_b = -1 if (moving and s > 0.4) else 0
        lift_f = -1 if (moving and s < -0.4) else 0
        can.alpha_composite(wcell(fsh, fx, fy, look.cloth_tint), (OX + dxb, OY + lift_b))
        can.alpha_composite(wcell(fsh, fx, fy + 1, look.cloth_tint), (OX - dxb, OY + lift_f))
    # body
    can.alpha_composite(body, (OX, OY + bob))
    if look.pants:
        can.alpha_composite(wcell(*look.pants, look.cloth_tint), (OX, OY + bob))
    if look.shirt:
        can.alpha_composite(wcell(*look.shirt, look.cloth_tint), (OX, OY + bob))
    if look.chest:
        can.alpha_composite(wcell(*look.chest, look.cloth_tint), (OX, OY + bob))
    # face
    eyes, mouth = EXPR.get(pose.get("expr", "neutral"), EXPR["neutral"])
    mo = pose.get("mouth", 0)
    if mo == 2:
        mouth = MOUTH_OPEN
    elif mo == 1:
        mouth = MOUTH_HALF
    fimg = face_tinted(eyes, mouth, bool(pose.get("blink", False)), look.eye_tint)
    can.alpha_composite(fimg, (OX, OY + bob))
    if look.face:
        can.alpha_composite(wcell(*look.face, look.cloth_tint), (OX, OY + bob + look.face_dy))
    if look.hair:
        can.alpha_composite(wcell(*look.hair, look.cloth_tint), (OX + look.hair_dx, OY + look.hair_dy + bob))
    # both arms in front of the torso
    ab = _rot_arm(look, False, arm_b, False)
    bx_, by_ = arm_offset(False)
    can.alpha_composite(ab, (OX + bx_, OY + by_ + bob))
    af = _rot_arm(look, True, arm_f, pose.get("item", True))
    fx_, fy_ = arm_offset(True)
    can.alpha_composite(af, (OX + fx_, OY + fy_ + bob))
    if pose.get("facing", 1) < 0:
        can = can.transpose(Image.FLIP_LEFT_RIGHT)
    return can


class Actor:
    """A character placed in the world. x = feet center, y = feet bottom (world px)."""

    def __init__(self, name, look, x, y, facing=1, z=0):
        self.name, self.look, self.z = name, look, z
        self.tr = {
            "x": Track(float(x)), "y": Track(float(y)), "facing": Track(facing),
            "arm_f": Track(0.0), "arm_b": Track(0.0), "expr": Track("neutral"),
            "walk": Track(0.0), "visible": Track(1), "alpha": Track(1.0), "rot": Track(0.0),
            "scale": Track(1.0), "jet": Track(0), "bob": Track(0.0), "glow": Track(0.0),
            "tintv": Track(0.0), "hover": Track(0.0),
        }
        self.jumps = []  # (t0, dur, height)
        self.talks = []  # (t0, t1, env, fps)
        self.blink_seed = sum(ord(c) * (i + 1) for i, c in enumerate(name)) % 997

    # ---- authoring helpers
    def key(self, t, e="inout", **kw):
        for k, v in kw.items():
            self.tr[k].key(t, v, e)
        return self

    def set(self, t, **kw):
        """Instant change at t (holds previous value until t)."""
        for k, v in kw.items():
            tr = self.tr[k]
            tr.key(t - 1e-4, tr(t - 1e-4), "linear")
            tr.key(t, v, "step" if not isinstance(v, (int, float)) else "linear")
        return self

    def walk_to(self, t0, t1, x, e="linear", stride=14):
        x0 = self.tr["x"](t0)
        dist = abs(x - x0)
        cycles = max(1, round(dist / stride))
        w0 = self.tr["walk"](t0)
        w0r = round(w0)
        self.tr["walk"].key(t0, float(w0r), "linear").key(t1, float(w0r + cycles), "linear")
        self.tr["x"].key(t0, x0, "linear").key(t1, float(x), e)
        if x != x0:
            self.set(t0, facing=1 if x > x0 else -1)
        return t1

    def punch(self, t, arm="arm_f"):
        tr = self.tr[arm]
        base = tr(t - 1e-3)
        tr.key(t, base, "linear").key(t + 0.07, 95.0, "out").key(t + 0.24, base, "inout")
        return t + 0.24

    def jump(self, t, dur=0.6, h=40):
        self.jumps.append((t, dur, h))
        return t + dur

    def talk(self, t0, env, fps):
        self.talks.append((t0, t0 + len(env) / fps, env, fps))

    # ---- evaluation
    def pose(self, t):
        g = {k: tr(t) for k, tr in self.tr.items()}
        w = g["walk"]
        g["moving"] = abs(self.tr["walk"](t + 0.04) - self.tr["walk"](t - 0.04)) > 1e-4
        yoff = 0.0
        for (t0, d, h) in self.jumps:
            if t0 <= t <= t0 + d:
                s = (t - t0) / d
                yoff -= 4 * h * s * (1 - s)
        if g["hover"]:
            yoff += g["hover"] * math.sin(t * 3.1 + self.blink_seed)
        g["yoff"] = yoff
        mouth = 0
        for (t0, t1, env, fps) in self.talks:
            if t0 <= t < t1:
                i = int((t - t0) * fps)
                v = env[min(i, len(env) - 1)]
                mouth = 2 if v > 0.55 else (1 if v > 0.22 else 0)
        g["mouth"] = mouth
        # blink every ~3.3s for 0.12s
        p = (t + self.blink_seed * 0.37) % 3.3
        g["blink"] = p < 0.12 and g["expr"] not in ("closed", "laugh", "dead", "wink")
        g["back_frame"] = int(t * 8) % 2 if g["jet"] else 0
        return g


# --------------------------------------------------------------------------- particles


class Burst:
    """Stateless particle burst. kind: 'rect' (color list) or a sprite image list."""

    def __init__(self, t0, x, y, n=12, speed=(40, 120), angle=(0, 360), gravity=200, life=(0.5, 1.0),
                 colors=((255, 255, 255),), size=(1, 3), sprites=None, seed=0, spin=0, drag=0.0,
                 screen=False, fade=True, grow=0.0, spread=0.0):
        rnd = random.Random(seed * 7919 + int(t0 * 1000) + int(x) * 31 + int(y) * 17)
        self.t0, self.gravity, self.screen, self.fade, self.drag, self.grow = t0, gravity, screen, fade, drag, grow
        self.parts = []
        for i in range(n):
            a = math.radians(rnd.uniform(*angle))
            sp = rnd.uniform(*speed)
            self.parts.append(dict(
                x=x + rnd.uniform(-spread, spread), y=y + rnd.uniform(-spread, spread),
                vx=math.cos(a) * sp, vy=-math.sin(a) * sp, life=rnd.uniform(*life),
                col=rnd.choice(colors), size=rnd.randint(*size),
                spr=(rnd.choice(sprites) if sprites else None), rot0=rnd.uniform(0, 360),
                spin=rnd.uniform(-spin, spin)))
        self.tmax = t0 + max(p["life"] for p in self.parts) if self.parts else t0

    def draw(self, t, canvas, ox, oy):
        if t < self.t0 or t > self.tmax:
            return
        dt = t - self.t0
        d = ImageDraw.Draw(canvas)
        for p in self.parts:
            if dt > p["life"]:
                continue
            k = math.exp(-self.drag * dt) if self.drag else 1.0
            px = p["x"] + p["vx"] * dt * k
            py = p["y"] + p["vy"] * dt * k + 0.5 * self.gravity * dt * dt
            al = 1 - dt / p["life"] if self.fade else 1.0
            sx, sy = px - ox, py - oy
            if p["spr"] is not None:
                spr = p["spr"]
                if self.grow:
                    sc = 1 + self.grow * dt
                    spr = spr.resize((max(1, int(spr.width * sc)), max(1, int(spr.height * sc))), Image.NEAREST)
                if p["spin"]:
                    spr = spr.rotate(p["rot0"] + p["spin"] * dt, resample=Image.NEAREST, expand=True)
                spr = recolor_alpha(spr, al)
                canvas.alpha_composite(spr, (int(sx - spr.width / 2), int(sy - spr.height / 2)))
            else:
                s = p["size"]
                c = (*p["col"], int(255 * al))
                d.rectangle([int(sx), int(sy), int(sx) + s - 1, int(sy) + s - 1], fill=c)


# --------------------------------------------------------------------------- tiles

DIRT_VARIANT = {  # exposure (up, down, left, right) -> (dx, dy) offset from base tile
    (0, 0, 0, 0): (0, 0), (1, 0, 0, 0): (1, 0), (0, 0, 1, 0): (3, 0), (0, 0, 0, 1): (4, 0),
    (1, 0, 1, 0): (5, 0), (1, 0, 0, 1): (6, 0), (0, 0, 1, 1): (1, 1), (1, 0, 1, 1): (2, 1),
    (0, 1, 1, 0): (7, 0), (0, 1, 0, 1): (0, 1), (1, 1, 1, 1): (4, 1), (1, 1, 0, 0): (1, 0),
    (0, 1, 0, 0): (0, 0), (1, 1, 1, 0): (5, 0), (1, 1, 0, 1): (6, 0), (0, 1, 1, 1): (1, 1),
}
SMART = {"Dirt", "Sand"}


class TileSpec:
    __slots__ = ("name", "dx", "dy", "born", "dies", "void_t", "hits", "tintc", "img", "wet")

    def __init__(self, name, born=-1e9, dies=1e9, void_t=None, hits=(), tintc=None, image=None):
        self.name, self.born, self.dies, self.void_t, self.hits = name, born, dies, void_t, list(hits)
        self.dx = self.dy = 0
        self.tintc = tintc
        self.img = image
        self.wet = False


class TileMap:
    def __init__(self):
        self.fg: dict = {}
        self.bg: dict = {}

    def put(self, tx, ty, name, layer="fg", **kw):
        (self.fg if layer == "fg" else self.bg)[(tx, ty)] = TileSpec(name, **kw)

    def fill(self, x0, y0, x1, y1, name, layer="fg", **kw):
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                self.put(tx, ty, name, layer, **kw)

    def autotile(self):
        for (tx, ty), s in self.fg.items():
            if s.name in SMART:
                def same(p):
                    o = self.fg.get(p)
                    return o is not None and o.name in SMART
                ex = (int(not same((tx, ty - 1))), int(not same((tx, ty + 1))),
                      int(not same((tx - 1, ty))), int(not same((tx + 1, ty))))
                s.dx, s.dy = DIRT_VARIANT.get(ex, (0, 0))

    def sprite(self, s: TileSpec, t):
        im = s.img if s.img is not None else tile(s.name, s.dx, s.dy)
        if s.tintc:
            im = tint(im, s.tintc)
        return im

    def draw(self, canvas, t, ox, oy, layer="fg"):
        tiles = self.fg if layer == "fg" else self.bg
        x0, y0 = int(ox // TILE) - 1, int(oy // TILE) - 1
        x1, y1 = int((ox + canvas.width) // TILE) + 1, int((oy + canvas.height) // TILE) + 1
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                s = tiles.get((tx, ty))
                if s is None or not (s.born <= t < s.dies):
                    continue
                im = self.sprite(s, t)
                px, py = tx * TILE - ox, ty * TILE - oy
                # punch shake
                for ht in s.hits:
                    if 0 <= t - ht < 0.12:
                        px += 1 if int((t - ht) * 60) % 2 else -1
                if s.void_t is not None and t >= s.void_t:
                    k = (t - s.void_t) / 0.45
                    if k >= 1:
                        continue
                    im = _void_tile(im, k)
                canvas.alpha_composite(im, (int(round(px)), int(round(py))))
                # cracks
                if s.hits and layer == "fg":
                    n = sum(1 for ht in s.hits if ht <= t)
                    if n:
                        canvas.alpha_composite(cell("crack", min(3, n - 1), 0), (int(round(px)), int(round(py))))


@functools.lru_cache(maxsize=4096)
def _void_tile_cached(key, k10):
    im = Image.open(key) if False else None
    return im


def _void_tile(im, k):
    a = np.asarray(im, dtype=np.float32).copy()
    purple = np.array([70, 20, 110], np.float32)
    a[..., :3] = a[..., :3] * (1 - min(1, k * 2)) * 0.6 + purple * min(1, k * 2)
    # pixel dissolve
    rnd = np.random.RandomState(int(k * 20) + 3)
    mask = rnd.rand(32, 32) < k
    a[..., 3][mask] = 0
    return Image.fromarray(a.astype(np.uint8), "RGBA")


# --------------------------------------------------------------------------- backgrounds


@functools.lru_cache(None)
def sky_image(name, size=(W, H)):
    return img(name).convert("RGB").resize(size, Image.BILINEAR).convert("RGBA")


@functools.lru_cache(None)
def gradient(top, bottom, size=(W, H)):
    a = np.linspace(0, 1, size[1])[:, None, None]
    c = np.array(top, np.float32)[None, None, :] * (1 - a) + np.array(bottom, np.float32)[None, None, :] * a
    c = np.repeat(c, size[0], axis=1).astype(np.uint8)
    return Image.fromarray(c, "RGB").convert("RGBA")


@functools.lru_cache(None)
def scaled(name, scale, tintc=None, resample=Image.BILINEAR):
    im = img(name)
    im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), resample)
    if tintc:
        im = tint(im, tintc)
    return im


class Layer:
    """Screen-space parallax layer. y is the screen y of the image *bottom* when cam is at ref."""

    def __init__(self, name, scale=2.0, y=H, parallax=0.2, repeat=True, x=0, tintc=None, alpha=1.0,
                 drift=0.0, py=0.15, gap=0):
        self.__dict__.update(locals())
        del self.__dict__["self"]

    def draw(self, frame, cam_x, cam_y, ref_y, t):
        im = scaled(self.name, self.scale, self.tintc)
        if self.alpha < 1:
            im = recolor_alpha(im, self.alpha)
        offx = -(cam_x * self.parallax) + self.x + self.drift * t
        offy = self.y - im.height - (cam_y - ref_y) * self.py
        if self.repeat:
            step = im.width + self.gap
            x = offx % step - step
            while x < W:
                frame.alpha_composite(im, (int(x), int(offy)))
                x += step
        else:
            frame.alpha_composite(im, (int(offx), int(offy)))


# --------------------------------------------------------------------------- overlays


@functools.lru_cache(None)
def radial(size, color, power=2.0):
    s = size
    y, x = np.mgrid[0:s, 0:s].astype(np.float32)
    r = np.sqrt((x - s / 2 + 0.5) ** 2 + (y - s / 2 + 0.5) ** 2) / (s / 2)
    a = np.clip(1 - r, 0, 1) ** power
    out = np.zeros((s, s, 4), np.uint8)
    out[..., 0], out[..., 1], out[..., 2] = color
    out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def add_glow(frame, cx, cy, size, color, strength=1.0):
    """Additive glow in screen space."""
    size = int(size)
    if size < 4 or strength <= 0:
        return
    g = radial(size, color)
    x0, y0 = int(cx - size / 2), int(cy - size / 2)
    box = (max(0, x0), max(0, y0), min(W, x0 + size), min(H, y0 + size))
    if box[2] <= box[0] or box[3] <= box[1]:
        return
    region = frame.crop(box)
    gcrop = g.crop((box[0] - x0, box[1] - y0, box[2] - x0, box[3] - y0))
    ra = np.asarray(region, np.float32)
    ga = np.asarray(gcrop, np.float32)
    k = (ga[..., 3:4] / 255.0) * strength
    ra[..., :3] = np.clip(ra[..., :3] + ga[..., :3] * k, 0, 255)
    frame.paste(Image.fromarray(ra.astype(np.uint8), "RGBA"), box[:2])


@functools.lru_cache(None)
def vignette(strength=0.55):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 1.414
    a = np.clip((r - 0.45) / 0.55, 0, 1) ** 1.6 * strength
    out = np.zeros((H, W, 4), np.uint8)
    out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def wrap(text, fnt, maxw, draw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


@functools.lru_cache(maxsize=256)
def bubble_image(text, name=None, color=(255, 255, 255), tail="down", size=34):
    fnt = font(FONT_BOLD, size)
    nf = font(FONT_BOLD, int(size * 0.62))
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = wrap(text, fnt, 640, tmp)
    lh = int(size * 1.22)
    tw = max(int(tmp.textlength(l, font=fnt)) for l in lines)
    pad = 22
    bw, bh = tw + pad * 2, lh * len(lines) + pad * 2 - 6
    tail_h = 22
    im = Image.new("RGBA", (bw + 12, bh + tail_h + 12))
    d = ImageDraw.Draw(im)
    # shadow
    d.rounded_rectangle([6, 8, 6 + bw, 8 + bh], radius=18, fill=(0, 0, 0, 90))
    d.rounded_rectangle([3, 3, 3 + bw, 3 + bh], radius=18, fill=(*color, 245), outline=(40, 40, 50, 255), width=4)
    if tail == "down":
        cx = 3 + bw // 2
        d.polygon([(cx - 14, 3 + bh - 4), (cx + 14, 3 + bh - 4), (cx, 3 + bh + tail_h)], fill=(*color, 245))
        d.line([(cx - 14, 3 + bh), (cx, 3 + bh + tail_h), (cx + 14, 3 + bh)], fill=(40, 40, 50, 255), width=4)
    for i, l in enumerate(lines):
        lw = tmp.textlength(l, font=fnt)
        d.text((3 + (bw - lw) / 2, 3 + pad - 4 + i * lh), l, font=fnt, fill=(25, 25, 35, 255))
    return im


@functools.lru_cache(maxsize=128)
def subtitle_image(text, italic=False, size=42, name=None, color=(255, 255, 255)):
    fnt = font(FONT_ITAL if italic else FONT_BOLD, size)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = wrap(text, fnt, 1500, tmp)
    lh = int(size * 1.25)
    tw = max(int(tmp.textlength(l, font=fnt)) for l in lines)
    nh = 0
    if name:
        nf = font(FONT_BOLD, 28)
        nh = 38
    im = Image.new("RGBA", (tw + 40, lh * len(lines) + 30 + nh))
    d = ImageDraw.Draw(im)
    if name:
        nw = tmp.textlength(name, font=nf)
        d.text(((im.width - nw) / 2, 0), name, font=nf, fill=(*color, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    for i, l in enumerate(lines):
        lw = tmp.textlength(l, font=fnt)
        d.text(((im.width - lw) / 2, nh + 8 + i * lh), l, font=fnt, fill=(255, 255, 255, 255),
               stroke_width=5, stroke_fill=(10, 10, 20, 255))
    return im


def strip_tags(s):
    import re
    s = re.sub(r"\[[^\]]*\]\s*", "", s)
    return re.sub(r"\s+", " ", s).strip()
