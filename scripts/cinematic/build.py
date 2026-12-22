"""THE FIELD (working title) - one 10 s, 4:3 cinematic shot, built in Blender from Growtopia sprites.

blender -b --factory-startup -P build.py -- [--frames 1:240] [--test 1,96,170,240] [--pct 100]
        [--samples 64] [--out DIR] [--save file.blend] [--norender]

A boy (the MV's Ren: grey trench, red scarf) stands waist-deep in a pixel-grass field in the fog. Above the
field hangs a whole Growtopia world torn out of the ground - dirt, cave dirt, rock and bedrock, a brick house,
a streetlamp, a cherry tree and the world's white Main Door - with crows circling it in the light. Petals
fall from it. The camera starts low in the grass on a daisy, racks to the boy, and cranes up as he looks up.

Every sprite is a voxel extrusion (front + back quads and one side quad per exposed pixel edge) or a card,
textured with nearest filtering. 32 px = one block = 1 m. Animation is a pure function of time (handler).
"""
import json
import math
import sys
import time
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

HERE = Path(__file__).resolve().parents[1]
SPR = HERE / "sprites"
META = json.loads((SPR / "meta.json").read_text())
U = 1.0 / 32.0
FPS, NF = 24, 240
RNG = np.random.default_rng(7)

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = {"--frames": "1:240", "--test": None, "--pct": "100", "--samples": "64", "--out": str(HERE / "frames"),
       "--save": None, "--vol": "4"}
flags = set()
i = 0
while i < len(argv):
    if argv[i] in opt:
        opt[argv[i]] = argv[i + 1]
        i += 2
    else:
        flags.add(argv[i])
        i += 1
T0 = time.time()

# ============================================================================ scene
bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene
SC.render.engine = "BLENDER_EEVEE"
SC.render.resolution_x, SC.render.resolution_y = 1440, 1080
SC.render.resolution_percentage = int(opt["--pct"])
SC.render.fps = FPS
SC.frame_start, SC.frame_end = 1, NF
SC.render.film_transparent = False
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = "None"
except TypeError:
    pass
SC.view_settings.exposure = 0.0
SC.render.image_settings.file_format = "PNG"
SC.render.image_settings.color_mode = "RGB"
SC.render.image_settings.color_depth = "16"
EV = SC.eevee
EV.taa_render_samples = int(opt["--samples"])
EV.use_shadows = True
EV.shadow_ray_count = 2
EV.shadow_step_count = 6
EV.use_volumetric_shadows = "--volshadow" in flags
EV.volumetric_tile_size = opt["--vol"]
EV.volumetric_samples = 96
EV.volumetric_start = 0.3
EV.volumetric_end = 420.0
EV.volumetric_light_clamp = 0.0
EV.volumetric_shadow_samples = 32
try:
    EV.volumetric_ray_depth = 2
except AttributeError:
    pass
SC.render.use_motion_blur = "--noblur" not in flags
SC.render.motion_blur_shutter = 0.5
try:
    EV.motion_blur_steps = 2
except AttributeError:
    pass
COL = SC.collection

_img, _pix, _mat, _mesh = {}, {}, {}, {}


def image(key):
    if key not in _img:
        im = bpy.data.images.load(str(SPR / f"{key}.png"), check_existing=True)
        im.alpha_mode = "STRAIGHT"
        _img[key] = im
    return _img[key]


def pixels(key):
    if key not in _pix:
        im = image(key)
        w, h = im.size
        a = np.empty(w * h * 4, np.float32)
        im.pixels.foreach_get(a)
        _pix[key] = a.reshape(h, w, 4)[::-1]  # row 0 = top, like the PNG
    return _pix[key]


def new_obj(name, data=None, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, data)
    COL.objects.link(o)
    if parent is not None:
        o.parent = parent
    o.location = loc
    return o


def nodes(m):
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    return nt.nodes, nt.links


def sprite_mat(key, rough=0.8, emit_bright=0.0, emit_col=(1.0, 0.75, 0.4), translucent=0.0, attr_tint=False,
               ao_attr=False, interp="Closest", name=None, sheen=0.0):
    """Principled sprite material: texture x object colour (x optional per-corner 'tint' and height 'ao'),
    alpha clipped at 0.5 (dithered), optional emission on the bright pixels, optional back-light translucency."""
    mk = name or (key, rough, emit_bright, translucent, attr_tint, ao_attr, interp)
    if mk in _mat:
        return _mat[mk]
    m = bpy.data.materials.new(f"m_{key}")
    N, L = nodes(m)
    out = N.new("ShaderNodeOutputMaterial")
    tex = N.new("ShaderNodeTexImage")
    tex.image = image(key)
    tex.interpolation = interp
    tex.extension = "CLIP"
    oi = N.new("ShaderNodeObjectInfo")
    col = N.new("ShaderNodeMixRGB")
    col.blend_type = "MULTIPLY"
    col.inputs[0].default_value = 1.0
    L.new(tex.outputs["Color"], col.inputs[1])
    L.new(oi.outputs["Color"], col.inputs[2])
    c = col.outputs[0]
    if attr_tint:
        at = N.new("ShaderNodeAttribute")
        at.attribute_name = "tint"
        mt = N.new("ShaderNodeMixRGB")
        mt.blend_type = "MULTIPLY"
        mt.inputs[0].default_value = 1.0
        L.new(c, mt.inputs[1])
        L.new(at.outputs["Color"], mt.inputs[2])
        c = mt.outputs[0]
    if ao_attr:  # darker at the roots of the grass (cheap occlusion)
        ah = N.new("ShaderNodeAttribute")
        ah.attribute_name = "ao"
        mr = N.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value = 0.32
        mr.inputs["To Max"].default_value = 1.0
        L.new(ah.outputs["Fac"], mr.inputs["Value"])
        ma = N.new("ShaderNodeMixRGB")
        ma.blend_type = "MULTIPLY"
        ma.inputs[0].default_value = 1.0
        L.new(c, ma.inputs[1])
        L.new(mr.outputs[0], ma.inputs[2])
        c = ma.outputs[0]
    b = N.new("ShaderNodeBsdfPrincipled")
    L.new(c, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.25
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
    gt = N.new("ShaderNodeMath")
    gt.operation = "GREATER_THAN"
    gt.inputs[1].default_value = 0.5
    L.new(tex.outputs["Alpha"], gt.inputs[0])
    am = N.new("ShaderNodeMath")
    am.operation = "MULTIPLY"
    L.new(gt.outputs[0], am.inputs[0])
    L.new(oi.outputs["Alpha"], am.inputs[1])
    L.new(am.outputs[0], b.inputs["Alpha"])
    if emit_bright > 0:
        # luminance above 0.55 glows: lamp glass, flames
        rgb = N.new("ShaderNodeRGBToBW")
        L.new(tex.outputs["Color"], rgb.inputs[0])
        mr = N.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 0.55
        mr.inputs["From Max"].default_value = 0.95
        mr.inputs["To Max"].default_value = emit_bright
        L.new(rgb.outputs[0], mr.inputs["Value"])
        L.new(tex.outputs["Color"], b.inputs["Emission Color"])
        ea = N.new("ShaderNodeAttribute")  # per-object 'lamp' multiplier (flicker)
        ea.attribute_type = "OBJECT"
        ea.attribute_name = "lamp"
        em = N.new("ShaderNodeMath")
        em.operation = "MULTIPLY"
        L.new(mr.outputs[0], em.inputs[0])
        L.new(ea.outputs["Fac"], em.inputs[1])
        L.new(em.outputs[0], b.inputs["Emission Strength"])
    shader = b.outputs[0]
    if translucent > 0:
        tr = N.new("ShaderNodeBsdfTranslucent")
        L.new(c, tr.inputs["Color"])
        mx = N.new("ShaderNodeMixShader")
        mx.inputs[0].default_value = translucent
        L.new(shader, mx.inputs[1])
        L.new(tr.outputs[0], mx.inputs[2])
        trn = N.new("ShaderNodeBsdfTransparent")
        mx2 = N.new("ShaderNodeMixShader")
        L.new(am.outputs[0], mx2.inputs[0])
        L.new(trn.outputs[0], mx2.inputs[1])
        L.new(mx.outputs[0], mx2.inputs[2])
        shader = mx2.outputs[0]
    L.new(shader, out.inputs["Surface"])
    m.surface_render_method = "DITHERED"
    m.use_backface_culling = False
    try:
        m.use_transparent_shadow = True
    except AttributeError:
        pass
    _mat[mk] = m
    return m


def voxel_mesh(key, thick, pivot, mat=None):
    """Extrude a sprite: front/back quads over its bounding box + one side quad per exposed pixel edge.
    pivot in image px (x right, y down); the mesh lies in the XZ plane, depth along Y (front face at -Y)."""
    mk = (key, round(float(thick), 3), round(float(pivot[0]), 2), round(float(pivot[1]), 2), id(mat))
    if mk in _mesh:
        return _mesh[mk]
    a = pixels(key)
    h, w = a.shape[:2]
    A = a[..., 3] > 0.5
    ys, xs = np.nonzero(A)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    T = thick / 2.0
    px, py = pivot

    def P(x, y, d):
        return np.stack([(np.asarray(x, np.float64) - px) * U, np.broadcast_to(np.asarray(d, np.float64) * U, np.shape(x)),
                         (py - np.asarray(y, np.float64)) * U], -1)

    quads, uvs = [], []
    quads.append(np.array([P(x0, y1, -T), P(x1, y1, -T), P(x1, y0, -T), P(x0, y0, -T)]))
    uvs.append(np.array([(x0 / w, 1 - y1 / h), (x1 / w, 1 - y1 / h), (x1 / w, 1 - y0 / h), (x0 / w, 1 - y0 / h)]))
    quads.append(np.array([P(x0, y1, T), P(x0, y0, T), P(x1, y0, T), P(x1, y1, T)]))
    uvs.append(np.array([(x0 / w, 1 - y1 / h), (x0 / w, 1 - y0 / h), (x1 / w, 1 - y0 / h), (x1 / w, 1 - y1 / h)]))
    Ap = np.pad(A, 1)
    sides = {"l": A & ~Ap[1:-1, :-2], "r": A & ~Ap[1:-1, 2:], "t": A & ~Ap[:-2, 1:-1], "b": A & ~Ap[2:, 1:-1]}
    for sd, M in sides.items():
        yy, xx = np.nonzero(M)
        if len(xx) == 0:
            continue
        xx = xx.astype(np.float64)
        yy = yy.astype(np.float64)
        if sd == "l":
            q = [P(xx, yy + 1, -T), P(xx, yy, -T), P(xx, yy, T), P(xx, yy + 1, T)]
        elif sd == "r":
            q = [P(xx + 1, yy + 1, -T), P(xx + 1, yy + 1, T), P(xx + 1, yy, T), P(xx + 1, yy, -T)]
        elif sd == "t":
            q = [P(xx, yy, -T), P(xx + 1, yy, -T), P(xx + 1, yy, T), P(xx, yy, T)]
        else:
            q = [P(xx, yy + 1, -T), P(xx, yy + 1, T), P(xx + 1, yy + 1, T), P(xx + 1, yy + 1, -T)]
        quads.append(np.stack(q, 1).reshape(-1, 3))
        uc = np.stack([(xx + 0.5) / w, 1 - (yy + 0.5) / h], -1)
        uvs.append(np.repeat(uc, 4, axis=0))
    V = np.concatenate([q.reshape(-1, 3) for q in quads])
    UV = np.concatenate([u.reshape(-1, 2) for u in uvs])
    me = mesh_from(f"v_{key}", V, UV)
    me.materials.append(mat or sprite_mat(key))
    _mesh[mk] = me
    return me


def mesh_from(name, V, UV=None, mat_idx=None):
    """Quads only: V is (4n, 3)."""
    nq = len(V) // 4
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(V))
    me.vertices.foreach_set("co", np.asarray(V, np.float32).ravel())
    me.loops.add(len(V))
    me.loops.foreach_set("vertex_index", np.arange(len(V), dtype=np.int32))
    me.polygons.add(nq)
    me.polygons.foreach_set("loop_start", np.arange(0, len(V), 4, dtype=np.int32))
    if UV is not None:
        uvl = me.uv_layers.new(name="UV")
        uvl.data.foreach_set("uv", np.asarray(UV, np.float32).ravel())
    if mat_idx is not None:
        me.polygons.foreach_set("material_index", np.asarray(mat_idx, np.int32))
    me.update(calc_edges=True)
    me.validate()
    return me


def sprite_obj(name, key, thick, pivot, loc=(0, 0, 0), scale=1.0, rot=(0, 0, 0), parent=None, mat=None, color=None):
    o = new_obj(name, voxel_mesh(key, thick, pivot, mat), parent, loc)
    o.scale = (scale, scale, scale)
    o.rotation_euler = rot
    if color is not None:
        o.color = (*color, 1.0)
    return o


# ============================================================================ timing helpers
def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ramp(t, t0, t1):
    return smooth((t - t0) / (t1 - t0))


def spline(t, keys):
    """Catmull-Rom through (time, value) keys, flat at both ends. value: float or tuple."""
    ts = [k[0] for k in keys]
    vs = [np.asarray(k[1], np.float64) for k in keys]
    if t <= ts[0]:
        return vs[0]
    if t >= ts[-1]:
        return vs[-1]
    i = max(j for j in range(len(ts) - 1) if ts[j] <= t)
    t0, t1 = ts[i], ts[i + 1]
    s = (t - t0) / (t1 - t0)
    p0, p1 = vs[i], vs[i + 1]
    m0 = np.zeros_like(p0) if i == 0 else (vs[i + 1] - vs[i - 1]) / (ts[i + 1] - ts[i - 1]) * (t1 - t0)
    m1 = np.zeros_like(p0) if i + 1 == len(ts) - 1 else (vs[i + 2] - vs[i]) / (ts[i + 2] - ts[i]) * (t1 - t0)
    s2, s3 = s * s, s * s * s
    return (2 * s3 - 3 * s2 + 1) * p0 + (s3 - 2 * s2 + s) * m0 + (-2 * s3 + 3 * s2) * p1 + (s3 - s2) * m1


def wobble(t, seed, freqs=(0.37, 0.83, 1.71)):
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 2 * np.pi, len(freqs))
    return sum(math.sin(2 * math.pi * f * t + p) / (k + 1) for k, (f, p) in enumerate(zip(freqs, ph))) / 1.83


# ============================================================================ the plan (all times in seconds)
BOY = Vector((2.1, 4.6, 0.0))  # feet
DAISY = Vector((2.02, 0.15, 0.0))
WIND = 1.0  # +X

CAM_LOC = [(0.0, (1.55, -0.90, 0.50)), (3.2, (1.53, -0.88, 0.53)), (5.2, (1.48, -0.86, 0.64)),
           (8.6, (1.30, -0.78, 0.93)), (10.0, (1.25, -0.75, 1.00))]
CAM_AIM = [(0.0, (3.10, 3.86, 0.67)), (3.4, (3.00, 3.90, 0.69)), (5.4, (2.30, 4.60, 1.10)),
           (8.6, (-0.41, 18.78, 4.74)), (10.0, (-0.60, 19.30, 5.05))]
FOCUS = [(0.0, "daisy"), (3.0, "daisy"), (4.5, "boy"), (10.0, "boy")]
FSTOP = [(0.0, 1.4), (3.0, 1.4), (5.0, 2.0), (8.6, 3.2), (10.0, 3.4)]
BLINKS = [2.35, 4.95, 8.85]
LOOKUP = (5.15, 6.15)  # head tilts up, eyes turn up
REACH = (7.05, 8.75)  # front hand rises toward the world
BIRDS_UP = 5.75  # crows burst out of the grass
LAMP_FLICKER = [(9.05, 9.13), (9.22, 9.34)]

# ============================================================================ world: sky + fog
SUN_TO = Vector((-0.27, 0.86, 0.43)).normalized()  # direction toward the sun: behind the floating world

W = bpy.data.worlds.new("sky")
SC.world = W
N, L = nodes(W)
wout = N.new("ShaderNodeOutputWorld")
tc = N.new("ShaderNodeTexCoord")
sep = N.new("ShaderNodeSeparateXYZ")
L.new(tc.outputs["Generated"], sep.inputs[0])
grad = N.new("ShaderNodeValToRGB")
grad.color_ramp.elements[0].position = 0.0
grad.color_ramp.elements[0].color = (0.50, 0.56, 0.54, 1)
grad.color_ramp.elements[1].position = 0.55
grad.color_ramp.elements[1].color = (0.30, 0.36, 0.40, 1)
L.new(sep.outputs["Z"], grad.inputs[0])
dot = N.new("ShaderNodeVectorMath")
dot.operation = "DOT_PRODUCT"
dot.inputs[1].default_value = SUN_TO
L.new(tc.outputs["Generated"], dot.inputs[0])
pw = N.new("ShaderNodeMath")
pw.operation = "POWER"
mx0 = N.new("ShaderNodeMath")
mx0.operation = "MAXIMUM"
mx0.inputs[1].default_value = 0.0
L.new(dot.outputs["Value"], mx0.inputs[0])
L.new(mx0.outputs[0], pw.inputs[0])
pw.inputs[1].default_value = 24.0
glow = N.new("ShaderNodeMixRGB")
glow.blend_type = "ADD"
L.new(pw.outputs[0], glow.inputs[0])
L.new(grad.outputs["Color"], glow.inputs[1])
glow.inputs[2].default_value = (1.6, 1.38, 1.05, 1)
bg = N.new("ShaderNodeBackground")
bg.inputs["Strength"].default_value = 1.0
L.new(glow.outputs[0], bg.inputs["Color"])
L.new(bg.outputs[0], wout.inputs["Surface"])
wv = N.new("ShaderNodeVolumePrincipled")
wv.inputs["Density"].default_value = 0.0
wv.inputs["Anisotropy"].default_value = 0.62
wv.inputs["Color"].default_value = (0.80, 0.86, 0.84, 1)
wv.inputs["Emission Color"].default_value = (0.62, 0.70, 0.69, 1)

# (no world volume: in Eevee it also dims the sun and the sky light on every surface)

import bmesh  # noqa: E402


def fog_box(name, center, size, base, falloff, noise_scale, noise_amt, emit_rgb, aniso):
    """A volume box: density = base * exp(-z / falloff) * (1 + noise), glowing with its own ambient
    (emission = density x colour) because Eevee does not scatter the sky into volumes."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.to_mesh(me)
    bm.free()
    o = new_obj(name, me, loc=center)
    o.scale = size
    m = bpy.data.materials.new(name)
    N, L = nodes(m)
    out = N.new("ShaderNodeOutputMaterial")
    geo = N.new("ShaderNodeNewGeometry")
    sz = N.new("ShaderNodeSeparateXYZ")
    L.new(geo.outputs["Position"], sz.inputs[0])
    dz = N.new("ShaderNodeMath")
    dz.operation = "MULTIPLY"
    dz.inputs[1].default_value = -1.0 / falloff
    L.new(sz.outputs["Z"], dz.inputs[0])
    ex = N.new("ShaderNodeMath")
    ex.operation = "EXPONENT"
    L.new(dz.outputs[0], ex.inputs[0])
    noi = N.new("ShaderNodeTexNoise")
    noi.inputs["Scale"].default_value = noise_scale
    noi.inputs["Detail"].default_value = 2.0
    L.new(geo.outputs["Position"], noi.inputs["Vector"])
    nm = N.new("ShaderNodeMath")
    nm.operation = "MULTIPLY_ADD"
    nm.inputs[1].default_value = 2.0 * noise_amt
    nm.inputs[2].default_value = 1.0 - noise_amt
    L.new(noi.outputs["Fac"], nm.inputs[0])
    d1 = N.new("ShaderNodeMath")
    d1.operation = "MULTIPLY"
    L.new(ex.outputs[0], d1.inputs[0])
    L.new(nm.outputs[0], d1.inputs[1])
    d2 = N.new("ShaderNodeMath")
    d2.operation = "MULTIPLY"
    d2.inputs[1].default_value = base
    L.new(d1.outputs[0], d2.inputs[0])
    pv = N.new("ShaderNodeVolumePrincipled")
    pv.inputs["Color"].default_value = (0.82, 0.88, 0.86, 1)
    pv.inputs["Anisotropy"].default_value = aniso
    pv.inputs["Emission Color"].default_value = (*emit_rgb, 1)
    L.new(d2.outputs[0], pv.inputs["Density"])
    L.new(d2.outputs[0], pv.inputs["Emission Strength"])
    L.new(pv.outputs[0], out.inputs["Volume"])
    me.materials.append(m)
    o.hide_render = "--nofog" in flags
    return o


FOG = 0.0030
HAZE = fog_box("haze", (0, 260, 69), (1000, 640, 140), FOG, 90.0, 0.012, 0.25, (0.47, 0.56, 0.55), 0.72)
MIST = fog_box("mist", (0, 120, 3.5), (420, 300, 7), 0.016, 2.2, 0.035, 0.6, (0.52, 0.60, 0.58), 0.5)
MIST.hide_render = MIST.hide_render or "--nomist" in flags

# ============================================================================ lights
sun_d = bpy.data.lights.new("sun", "SUN")
sun_d.energy = 4.0
sun_d.color = (1.0, 0.90, 0.76)
sun_d.angle = math.radians(2.5)
sun = new_obj("sun", sun_d)
sun.rotation_euler = (-SUN_TO).to_track_quat("-Z", "Y").to_euler()
try:
    sun_d.volume_factor = 2.0
except AttributeError:
    pass
fill_d = bpy.data.lights.new("fill", "AREA")
fill_d.energy = 140.0
fill_d.size = 4.0
fill_d.color = (0.86, 0.94, 1.0)
fill_d.use_shadow = False
try:
    fill_d.volume_factor = 0.0
except AttributeError:
    pass
fill = new_obj("fill", fill_d, loc=(3.4, -1.6, 2.2))
fill.rotation_euler = (BOY + Vector((0, 0, 0.8)) - fill.location).to_track_quat("-Z", "Y").to_euler()

# ============================================================================ ground
gm = bpy.data.meshes.new("ground")
gm.from_pydata([(-400, -60, 0), (400, -60, 0), (400, 400, 0), (-400, 400, 0)], [], [(0, 1, 2, 3)])
ground = new_obj("ground", gm)
gmat = bpy.data.materials.new("ground")
N, L = nodes(gmat)
go = N.new("ShaderNodeOutputMaterial")
gtc = N.new("ShaderNodeTexCoord")
gtex = N.new("ShaderNodeTexImage")
gtex.image = image("tex_fieldgrass")
gtex.interpolation = "Linear"
gtex.extension = "REPEAT"
L.new(gtc.outputs["Object"], gtex.inputs["Vector"])
gn = N.new("ShaderNodeTexNoise")
gn.inputs["Scale"].default_value = 0.08
L.new(gtc.outputs["Object"], gn.inputs["Vector"])
gr = N.new("ShaderNodeValToRGB")
gr.color_ramp.elements[0].color = (0.16, 0.20, 0.10, 1)
gr.color_ramp.elements[1].color = (0.42, 0.44, 0.24, 1)
L.new(gn.outputs["Fac"], gr.inputs[0])
gmul = N.new("ShaderNodeMixRGB")
gmul.blend_type = "MULTIPLY"
gmul.inputs[0].default_value = 1.0
L.new(gtex.outputs["Color"], gmul.inputs[1])
L.new(gr.outputs["Color"], gmul.inputs[2])
gb = N.new("ShaderNodeBsdfPrincipled")
gb.inputs["Roughness"].default_value = 0.95
L.new(gmul.outputs[0], gb.inputs["Base Color"])
L.new(gb.outputs[0], go.inputs["Surface"])
gm.materials.append(gmat)

# far hills, swallowed by the fog
hill_mat = bpy.data.materials.new("hill")
hill_mat.diffuse_color = (0.1, 0.13, 0.1, 1)
N, L = nodes(hill_mat)
ho = N.new("ShaderNodeOutputMaterial")
hb = N.new("ShaderNodeBsdfPrincipled")
hb.inputs["Base Color"].default_value = (0.09, 0.12, 0.09, 1)
hb.inputs["Roughness"].default_value = 1.0
L.new(hb.outputs[0], ho.inputs["Surface"])
for k, (x, y, sx, sy, sz_) in enumerate([(-120, 230, 110, 40, 26), (40, 260, 120, 50, 34), (170, 210, 90, 40, 22),
                                         (-30, 330, 160, 60, 48)]):
    hm = bpy.data.meshes.new(f"hill{k}")
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
    bm.to_mesh(hm)
    bm.free()
    hm.materials.append(hill_mat)
    for p in hm.polygons:
        p.use_smooth = True
    h = new_obj(f"hill{k}", hm, loc=(x, y, -sz_ * 0.35))
    h.scale = (sx, sy, sz_)

# ============================================================================ grass field (cards)
GA = META["grass_atlas"]
PITCH, NCELL, PAD = GA["pitch"], GA["cells"], GA["pad"]
EXT = np.array(META["grass_ext"], np.float64)  # x0, x1, y0, y1 per cell
AW, AH = PITCH * NCELL, PITCH
# cell: 0 tuft, 1 dry tuft, 2 wheat, 3 green tall grass, 4 daisy, 5 flower grass, 6 blades, 7 straw blades
MIX = np.array([0.10, 0.08, 0.16, 0.26, 0.07, 0.05, 0.22, 0.06])
SCALE = {0: (1.2, 1.9), 1: (1.2, 1.9), 2: (0.75, 1.25), 3: (0.8, 1.35), 4: (0.55, 0.85), 5: (0.8, 1.2),
         6: (0.6, 1.05), 7: (0.6, 1.0)}


def cam_path_pts():
    return np.array([spline(t, CAM_LOC) for t in np.linspace(0, 10, 60)])


CAMP = cam_path_pts()


def scatter(n, x0, x1, y0, y1, smin=1.0, seed=0):
    r = np.random.default_rng(seed)
    # more density close to the boy's line of sight
    x = r.uniform(x0, x1, n)
    y = r.uniform(y0, y1, n)
    return x, y


def build_grass():
    parts = []
    # (count, x range, y range, size multiplier, seed)
    regions = [(5200, (-3.5, 5.5), (-1.2, 9.0), 0.62, 1), (9000, (-16, 20), (9.0, 30.0), 0.85, 2),
               (7000, (-45, 55), (30.0, 75.0), 1.6, 3), (4000, (-90, 110), (75.0, 140.0), 2.6, 4)]
    for n, (xa, xb), (ya, yb), mul, seed in regions:
        r = np.random.default_rng(seed)
        x = r.uniform(xa, xb, n)
        y = r.uniform(ya, yb, n)
        c = r.choice(NCELL, n, p=MIX / MIX.sum())
        lo = np.array([SCALE[k][0] for k in c])
        hi = np.array([SCALE[k][1] for k in c])
        s = r.uniform(lo, hi) * mul
        parts.append((x, y, c, s, r))
    x = np.concatenate([p[0] for p in parts])
    y = np.concatenate([p[1] for p in parts])
    c = np.concatenate([p[2] for p in parts])
    s = np.concatenate([p[3] for p in parts])
    r = np.random.default_rng(11)
    n = len(x)
    # keep the lens and the hero daisy clear; keep grass under the boy's chin
    P2 = np.stack([x, y], 1)
    dcam = np.min(np.linalg.norm(P2[:, None, :] - CAMP[None, :, :2], axis=2), axis=1)
    keep = dcam > 0.32
    keep &= np.hypot(x - DAISY.x, y - DAISY.y) > 0.22
    dboy = np.hypot(x - BOY.x, y - BOY.y)
    keep &= dboy > 0.12
    x, y, c, s, dboy = x[keep], y[keep], c[keep], s[keep], dboy[keep]
    dcam = dcam[keep]
    near = dcam < 2.2
    rz = np.random.default_rng(13)
    drop = near & (rz.random(len(x)) < 0.78)
    x, y, c, s, dboy, dcam = x[~drop], y[~drop], c[~drop], s[~drop], dboy[~drop], dcam[~drop]
    near = dcam < 2.2
    c = np.where(near, rz.choice([3, 6, 7], len(x)), c)
    s = np.where(near, s * 1.25, s)  # the lens-side blades keep their size (they were shrunk with region 1)
    n = len(x)
    ex = EXT[c]
    pw = (ex[:, 1] - ex[:, 0]) * U * s
    ph = (ex[:, 3] - ex[:, 2]) * U * s
    # sight lines from the camera path to the boy's face: grass under them stays below the line
    face = np.array([BOY.x, BOY.y, 0.28])
    rr_ = np.random.default_rng(12)
    wild = rr_.random(n) < 0.05  # a few blades are allowed to cross (foreground occlusion)
    for cp in np.array([spline(tt, CAM_LOC) for tt in np.linspace(0, 10, 12)]):
        seg = face[:2] - cp[:2]
        L2 = float(seg @ seg)
        u = np.clip(((np.stack([x, y], 1) - cp[:2]) @ seg) / L2, 0, 1)
        proj = cp[:2] + u[:, None] * seg
        dperp = np.hypot(x - proj[:, 0], y - proj[:, 1])
        zs = cp[2] + (face[2] - cp[2]) * u
        lane = (dperp < 0.25 + 0.45 * u + pw / 2 + 0.12) & (u > 0.04) & (u < 0.96) & ~wild
        cap = np.maximum(0.04, zs - 0.06)
        ph = np.where(lane, np.minimum(ph, cap), ph)
    # the daisy stays visible from the opening frames
    cp = np.array(CAM_LOC[0][1])
    dh = np.array([DAISY.x, DAISY.y, 0.66])
    seg = dh[:2] - cp[:2]
    u = np.clip(((np.stack([x, y], 1) - cp[:2]) @ seg) / float(seg @ seg), 0, 1)
    proj = cp[:2] + u[:, None] * seg
    dperp = np.hypot(x - proj[:, 0], y - proj[:, 1])
    lane = (dperp < 0.2 + 0.3 * u) & (u > 0.02) & (u < 1.0)
    ph = np.where(lane, np.minimum(ph, np.maximum(0.04, cp[2] + (dh[2] - cp[2]) * u - 0.2)), ph)
    # near the lens most blades stay under the eye line; a few cross it (soft foreground)
    camz = np.interp(dcam, [0, 2.2], [0.5, 0.9])
    low = near & (rr_.random(n) < 0.9)
    ph = np.where(low, np.minimum(ph, np.maximum(0.05, camz - 0.14)), ph)
    near_boy = dboy < 1.3
    ph = np.where(near_boy, np.minimum(ph, 0.20 + 0.06 * dboy + 0.04 * np.random.default_rng(14).random(n)), ph)
    # face roughly toward the camera (normal -Y), some fully random
    yaw = np.where(r.random(n) < 0.75, r.normal(0, 0.55, n), r.uniform(-np.pi, np.pi, n))
    rx, ry = np.cos(yaw), np.sin(yaw)
    lean = r.normal(0, 0.12, (n, 2)) * ph[:, None]
    b = np.stack([x, y, np.zeros(n)], 1)
    R = np.stack([rx, ry, np.zeros(n)], 1)
    up = np.stack([lean[:, 0] + 0.08 * ph * WIND, lean[:, 1], ph], 1)
    BL = b - R * (pw / 2)[:, None]
    BR = b + R * (pw / 2)[:, None]
    V = np.stack([BL, BR, BR + up, BL + up], 1).reshape(-1, 3)
    u0 = (c * PITCH + PAD + ex[:, 0]) / AW
    u1 = (c * PITCH + PAD + ex[:, 1]) / AW
    flip = r.random(n) < 0.5
    u0, u1 = np.where(flip, u1, u0), np.where(flip, u0, u1)
    vb = 1 - (PAD + ex[:, 3]) / AH
    vt = 1 - (PAD + ex[:, 2]) / AH
    UV = np.stack([np.stack([u0, vb], 1), np.stack([u1, vb], 1), np.stack([u1, vt], 1), np.stack([u0, vt], 1)], 1)
    me = mesh_from("grass", V, UV.reshape(-1, 2))
    # per-card tint (value / hue jitter) and per-vertex root darkening
    tint = np.ones((n, 3))
    v = r.uniform(0.72, 1.08, n)
    warm = r.normal(0, 0.06, n)
    tint[:, 0] = v * (1 + warm)
    tint[:, 1] = v
    tint[:, 2] = v * (1 - warm * 0.5) * 0.92
    ca = me.color_attributes.new("tint", "FLOAT_COLOR", "CORNER")
    ca.data.foreach_set("color", np.repeat(np.concatenate([tint, np.ones((n, 1))], 1), 4, 0).astype(np.float32).ravel())
    ao = me.attributes.new("ao", "FLOAT", "POINT")
    ao.data.foreach_set("value", np.tile([0.0, 0.0, 1.0, 1.0], n).astype(np.float32))
    me.materials.append(sprite_mat("grass_atlas", rough=0.75, translucent=0.35, attr_tint=True, ao_attr=True))
    o = new_obj("grass", me)
    vg = o.vertex_groups.new(name="sway")
    wts = np.clip(ph / 0.7, 0.2, 1.6)
    top = np.stack([np.arange(n) * 4 + 2, np.arange(n) * 4 + 3], 1)
    order = np.argsort(wts)
    for k in order:
        vg.add([int(top[k, 0]), int(top[k, 1])], float(wts[k]), "REPLACE")
    # wind: slow gust waves + quick flutter (textures scroll with two empties)
    for nm, size, strength, mid, axis in (("gust", 3.2, 0.34, 0.35, "X"), ("flutter", 0.45, 0.07, 0.5, "Y")):
        e = new_obj(f"wind_{nm}")
        tx = bpy.data.textures.new(f"wind_{nm}", "CLOUDS")
        tx.noise_scale = size
        tx.noise_depth = 1
        md = o.modifiers.new(nm, "DISPLACE")
        md.texture = tx
        md.texture_coords = "OBJECT"
        md.texture_coords_object = e
        md.direction = axis
        md.vertex_group = "sway"
        md.strength = strength
        md.mid_level = mid
    return o, n


GRASS, NGRASS = build_grass()

# hero daisy right in front of the lens
HDAISY = sprite_obj("hero_daisy", "prop_daisy", 2.0, (16, 32), loc=DAISY, scale=1.0, rot=(0, 0, math.radians(-16)))

# ============================================================================ the boy
CW = META["canvas"]
FEET = META["feet"]  # (80, 104) in the mirrored 160 canvas
NECK = (86, 72 + META["neck_row"])
SHF, SHB = META["shoulder_f"], META["shoulder_b"]
AL = META["arm_layer"]


def cpos(px, py):  # canvas px -> offset from the feet (x, z)
    return ((px - FEET[0]) * U, (FEET[1] - py) * U)


ROOT = new_obj("boy", loc=BOY)
ROOT.rotation_euler = (0, 0, math.radians(8))  # a touch toward the camera
TORSO = sprite_obj("torso", "char_torso", 8.0, FEET, parent=ROOT)
SCARF = sprite_obj("scarf", "char_scarf", 10.0, FEET, loc=(0, -0.006, 0), parent=ROOT)
nx, nz = cpos(*NECK)
HEADS = {}
HEAD = new_obj("head_pivot", parent=ROOT, loc=(nx, 0.0, nz))
for k in ("neutral", "neutral_blink", "lookup", "lookup_blink"):
    HEADS[k] = sprite_obj(f"head_{k}", f"char_head_{k}", 9.0, NECK, loc=(0, 0.004, 0), parent=HEAD)
ARMS = {}
# The mirrored boy faces left. Positive Y puts the screen-left arm behind the torso.
for side, sh, dy in (("f", SHF, 0.205), ("b", SHB, -0.185)):
    ax, az = cpos(*sh)
    piv = new_obj(f"arm_{side}_pivot", parent=ROOT, loc=(ax, dy, az))
    sprite_obj(f"arm_{side}", f"char_arm_{side}", 4.0, (AL / 2, AL / 2), parent=piv)
    ARMS[side] = piv

# scarf tail: a pixel ribbon from the back of the neck, flying with the wind
SCOLS = [np.array(c) / 255.0 for c in META["scarf_cols"]]
NSEG = 14
TAIL_W, TAIL_L = 3.2 * U, 0.62
tail_tex = bpy.data.images.new("scarf_tail", 4, NSEG * 2, alpha=True)
tp = np.zeros((NSEG * 2, 4, 4), np.float32)
for yy in range(NSEG * 2):
    for xx in range(4):
        c = SCOLS[1] if (xx + yy // 3) % 4 else SCOLS[0]
        if yy % 7 == 3:
            c = SCOLS[0] * 0.8
        tp[yy, xx, :3] = c ** 2.2  # sRGB -> linear-ish for a float image
        tp[yy, xx, 3] = 1.0
tp[-1, 0, 3] = tp[-1, 3, 3] = 0.0  # ragged end
tp[-2, 0, 3] = 0.0
tail_tex.pixels.foreach_set(tp.ravel())
tail_tex.pack()
_img["scarf_tail"] = tail_tex
tail_tex.colorspace_settings.name = "Non-Color"
TAIL_V = NSEG + 1
tv = np.zeros((TAIL_V * 2, 3))
tme = bpy.data.meshes.new("scarf_tail")
tme.vertices.add(TAIL_V * 2)
faces = []
for s_ in range(NSEG):
    faces.append((s_ * 2, s_ * 2 + 1, s_ * 2 + 3, s_ * 2 + 2))
tme.loops.add(NSEG * 4)
tme.polygons.add(NSEG)
lv = np.array(faces, np.int32).ravel()
tme.loops.foreach_set("vertex_index", lv)
tme.polygons.foreach_set("loop_start", np.arange(0, NSEG * 4, 4, dtype=np.int32))
uvl = tme.uv_layers.new(name="UV")
tuv = []
for s_ in range(NSEG):
    v0, v1 = 1 - s_ / NSEG, 1 - (s_ + 1) / NSEG
    tuv += [(0, v0), (1, v0), (1, v1), (0, v1)]
uvl.data.foreach_set("uv", np.array(tuv, np.float32).ravel())
tme.update(calc_edges=True)
tmat = bpy.data.materials.new("scarf_tail")
N, L = nodes(tmat)
to_ = N.new("ShaderNodeOutputMaterial")
tt = N.new("ShaderNodeTexImage")
tt.image = tail_tex
tt.interpolation = "Closest"
tb = N.new("ShaderNodeBsdfPrincipled")
tb.inputs["Roughness"].default_value = 0.9
L.new(tt.outputs["Color"], tb.inputs["Base Color"])
L.new(tt.outputs["Alpha"], tb.inputs["Alpha"])
L.new(tb.outputs[0], to_.inputs["Surface"])
tmat.surface_render_method = "DITHERED"
tmat.use_backface_culling = False
tme.materials.append(tmat)
TAIL = new_obj("scarf_tail", tme, parent=ROOT)
sol = TAIL.modifiers.new("thick", "SOLIDIFY")
sol.thickness = 1.5 * U

# ============================================================================ the floating world
ISL_LOC = Vector((-8.5, 40.0, 17.5))
ISL_ROT = (20.0, -3.0, 10.0)
ISL = new_obj("island", loc=ISL_LOC)
ISL.rotation_euler = tuple(math.radians(a) for a in ISL_ROT)
BLOCKS = ["blk_dirt_top", "blk_dirt", "blk_cavedirt", "blk_rock", "blk_bedrock", "blk_bricks", "blk_window",
          "blk_door", "tex_fieldgrass", "blk_woodwindow"]
bmats = [sprite_mat(k, rough=0.9, name=f"blk_{k}") for k in BLOCKS]
cells = {}
r = np.random.default_rng(3)
for i_ in range(-17, 18):
    for j_ in range(-10, 11):
        rr = (i_ / 14.5) ** 2 + (j_ / 9.0) ** 2 + r.normal(0, 0.06)
        if rr >= 1.0:
            continue
        top = 0 if r.random() > 0.12 else -1
        depth = 2 + int(12 * (1 - rr) ** 1.4 + r.integers(0, 3))
        for k in range(depth):
            z = top - k
            if k == 0:
                t = 0
            elif k < 3:
                t = 1
            elif k < 6 + r.integers(0, 2):
                t = 2
            elif k < depth - 2:
                t = 3
            else:
                t = 4
            cells[(i_, j_, z)] = t
# the house: a 5 x 3 x 3 brick box with a window and a door on the camera side
HX, HY = -4, -1
for a in range(5):
    for b in range(3):
        for z in range(1, 4):
            t = 5
            if b == 0 and z == 2 and a in (1, 3):
                t = 6
            if b == 0 and z == 1 and a == 2:
                t = 7
            cells[(HX + a, HY + b, z)] = t
cells[(HX + 4, HY + 2, 4)] = 5  # chimney
FACES = [((1, 0, 0), "r"), ((-1, 0, 0), "l"), ((0, 1, 0), "f"), ((0, -1, 0), "k"), ((0, 0, 1), "u"), ((0, 0, -1), "d")]
QV = {  # unit quad corners for each face direction, counter-clockwise seen from outside, v up / along +y
    "r": [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
    "l": [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)],
    "f": [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)],
    "k": [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)],
    "u": [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
    "d": [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)],
}
QUV = [(0, 0), (1, 0), (1, 1), (0, 1)]
V, UV, MI = [], [], []
for (i_, j_, z), t in cells.items():
    for (dx, dy, dz), fk in FACES:
        if (i_ + dx, j_ + dy, z + dz) in cells:
            continue
        if t == 0:
            m = 8 if fk == "u" else (1 if fk == "d" else 0)
        elif t in (6, 7):
            m = t if fk == "k" else 5
        else:
            m = t
        if t in (0, 1, 2, 3, 4) and fk == "u" and t != 0:
            m = 8 if (i_, j_, z + 1) not in cells and t == 1 else t
        for c_ in QV[fk]:
            V.append((i_ + c_[0] - 0.5, j_ + c_[1] - 0.5, z + c_[2] - 1.0))
        UV += QUV
        MI.append(m)
ime = mesh_from("island", np.array(V), np.array(UV), MI)
for m in bmats:
    ime.materials.append(m)
ISLAND = new_obj("island_blocks", ime, parent=ISL)
# the props on top
sprite_obj("isl_lamp", "prop_lamp", 3.0, (16, 32), loc=(2.6, -1.6, 0.0), scale=2.2, parent=ISL,
           mat=sprite_mat("prop_lamp", emit_bright=14.0))
LAMP = bpy.data.objects["isl_lamp"]
LAMP["lamp"] = 1.0
lamp_d = bpy.data.lights.new("lamp", "POINT")
lamp_d.energy = 900.0
lamp_d.color = (1.0, 0.62, 0.30)
lamp_d.shadow_soft_size = 0.3
lamp_d.use_shadow = False
try:
    lamp_d.volume_factor = 2.0
except AttributeError:
    pass
LAMPL = new_obj("lamp_light", lamp_d, parent=ISL, loc=(2.6, -1.75, 1.95))
sprite_obj("isl_cherry", "prop_cherry", 7.0, (16, 32), loc=(-8.5, 0.5, 0.0), scale=4.2, parent=ISL,
           rot=(0, 0, math.radians(-8)))
sprite_obj("isl_door", "prop_maindoor", 3.0, (16, 32), loc=(8.6, -2.2, 0.0), scale=1.5, parent=ISL,
           rot=(0, 0, math.radians(-12)))
sprite_obj("isl_sign", "prop_sign", 2.0, (16, 32), loc=(5.2, -3.4, 0.0), scale=1.0, parent=ISL)
for k, (fx, fy) in enumerate([(10.5, 1.0), (11.5, 1.0), (12.5, 1.0)]):
    sprite_obj(f"isl_fence{k}", "prop_fence", 2.0, (16, 32), loc=(fx, fy - 4.5, 0.0), parent=ISL,
               rot=(0, 0, math.radians(-12)))
# roots hanging from the underside (cards)
bottoms = {}
for (i_, j_, z) in cells:
    if (i_, j_) not in bottoms or z < bottoms[(i_, j_)]:
        bottoms[(i_, j_)] = z
rootV, rootUV = [], []
r = np.random.default_rng(5)
for (i_, j_), z in bottoms.items():
    if z > -1 or r.random() > 0.42:
        continue
    for _ in range(r.integers(1, 3)):
        L_ = r.uniform(1.6, 4.4)
        Wd = L_ * 0.6
        ya = r.uniform(-np.pi, np.pi)
        cx, cy = i_ + r.uniform(-0.4, 0.4), j_ + r.uniform(-0.4, 0.4)
        dxy = np.array([math.cos(ya), math.sin(ya)]) * Wd / 2
        zt = z - 1.0 + 0.2
        rootV += [(cx - dxy[0], cy - dxy[1], zt - L_), (cx + dxy[0], cy + dxy[1], zt - L_),
                  (cx + dxy[0], cy + dxy[1], zt), (cx - dxy[0], cy - dxy[1], zt)]
        rootUV += QUV
rme = mesh_from("roots", np.array(rootV), np.array(rootUV))
rme.materials.append(sprite_mat("prop_roots", rough=0.95, translucent=0.15))
new_obj("roots", rme, parent=ISL)
# loose blocks drifting around the world
DEBRIS = []
for k in range(9):
    t = int(r.choice([1, 2, 3, 4, 0]))
    dm_ = bpy.data.meshes.new(f"deb{k}")
    Vd, UVd, MId = [], [], []
    for (dx, dy, dz), fk in FACES:
        m = (8 if fk == "u" else 0) if t == 0 else t
        for c_ in QV[fk]:
            Vd.append((c_[0] - 0.5, c_[1] - 0.5, c_[2] - 0.5))
        UVd += QUV
        MId.append(m)
    dmesh = mesh_from(f"deb{k}", np.array(Vd), np.array(UVd), MId)
    for m in bmats:
        dmesh.materials.append(m)
    ang = r.uniform(0, 2 * np.pi)
    rad = r.uniform(15.5, 21.0)
    d = new_obj(f"debris{k}", dmesh, parent=ISL, loc=(rad * math.cos(ang), rad * 0.45 * math.sin(ang), r.uniform(-9, 2)))
    s_ = r.uniform(0.5, 1.0)
    d.scale = (s_, s_, s_)
    DEBRIS.append((d, Vector(d.location), r.uniform(0, 6.28), r.uniform(0.05, 0.18), Vector(r.normal(0, 1, 3))))

# ============================================================================ pylons and wires (Ashita)
pyl_mat = bpy.data.materials.new("pylon")
N, L = nodes(pyl_mat)
po = N.new("ShaderNodeOutputMaterial")
pb = N.new("ShaderNodeBsdfPrincipled")
pb.inputs["Base Color"].default_value = (0.05, 0.055, 0.06, 1)
pb.inputs["Roughness"].default_value = 0.7
pb.inputs["Metallic"].default_value = 0.6
L.new(pb.outputs[0], po.inputs["Surface"])


def beams(segs, thick):
    Vb = []
    F = []
    for p0, p1 in segs:
        p0, p1 = Vector(p0), Vector(p1)
        d = p1 - p0
        q = d.to_track_quat("Z", "Y")
        Mx = q.to_matrix()
        base = len(Vb)
        for z_ in (0.0, d.length):
            for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                Vb.append(p0 + Mx @ Vector((sx * thick / 2, sy * thick / 2, z_)))
        for a_ in range(4):
            b_ = (a_ + 1) % 4
            F.append((base + a_, base + b_, base + 4 + b_, base + 4 + a_))
    return Vb, F


def pylon(loc, yaw, H=30.0):
    segs = []
    b, tp_ = 2.6, 0.7
    lv = np.linspace(0, H * 0.8, 9)
    for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        segs.append(((sx * b, sy * b, 0), (sx * tp_, sy * tp_, H)))
    def wid(z):
        return b + (tp_ - b) * z / H
    for k in range(len(lv) - 1):
        z0, z1 = lv[k], lv[k + 1]
        w0, w1 = wid(z0), wid(z1)
        for face in range(4):
            ang0 = face * math.pi / 2
            ca, sa = math.cos(ang0), math.sin(ang0)
            def P_(w, z, s):
                return (ca * w - sa * w * s, sa * w + ca * w * s, z)
            segs.append((P_(w0, z0, -1), P_(w1, z1, 1)))
            segs.append((P_(w0, z0, 1), P_(w1, z1, -1)))
    arms = [(H * 0.78, 8.0), (H * 0.9, 5.5)]
    for z, half in arms:
        segs.append(((-half, 0, z), (half, 0, z)))
        segs.append(((-half, 0, z), (0, 0, z + 1.6)))
        segs.append(((half, 0, z), (0, 0, z + 1.6)))
    segs.append(((0, 0, H), (0, 0, H + 2.5)))
    Vb, F = beams(segs, 0.16)
    pm = bpy.data.meshes.new("pylon")
    pm.from_pydata([tuple(v) for v in Vb], [], F)
    pm.materials.append(pyl_mat)
    o = new_obj("pylon", pm, loc=loc)
    o.rotation_euler = (0, 0, yaw)
    return o, [o.matrix_world @ Vector(p) for p in [(-8.0, 0, H * 0.78), (8.0, 0, H * 0.78), (-5.5, 0, H * 0.9),
                                                       (5.5, 0, H * 0.9)]]


bpy.context.view_layer.update()
PYL = []
for loc, yaw in [((16.0, 32.0, 0), 0.32), ((30.0, 78.0, 0), 0.28), ((44.0, 128.0, 0), 0.25), ((58.0, 182.0, 0), 0.22)]:
    o, pts = pylon(loc, yaw)
    bpy.context.view_layer.update()
    PYL.append([o.matrix_world @ Vector(p) for p in [(-8.0, 0, 30 * 0.78), (8.0, 0, 30 * 0.78), (-5.5, 0, 30 * 0.9),
                                                       (5.5, 0, 30 * 0.9)]])
wire_c = bpy.data.curves.new("wires", "CURVE")
wire_c.dimensions = "3D"
wire_c.bevel_depth = 0.022
wire_c.bevel_resolution = 1
start = [Vector((-6.0, -20.0, 22.0)) + Vector((k * 3.6, 0, (k // 2) * 3)) for k in range(4)]
for k in range(4):
    chain = [start[k]] + [P[k] for P in PYL]
    sp = wire_c.splines.new("POLY")
    pts = []
    for a_, b_ in zip(chain[:-1], chain[1:]):
        for s_ in np.linspace(0, 1, 24, endpoint=False):
            p = a_.lerp(b_, s_)
            p.z -= 3.2 * 4 * s_ * (1 - s_) * (b_ - a_).length / 50.0
            pts.append(p)
    pts.append(chain[-1])
    sp.points.add(len(pts) - 1)
    for pp, p in zip(sp.points, pts):
        pp.co = (*p, 1.0)
wire_c.materials.append(pyl_mat)
new_obj("wires", wire_c)

# a dark tree line on the horizon (cherry trees in silhouette)
for k in range(14):
    x = -150 + k * 23 + float(r.uniform(-6, 6))
    y = 150 + float(r.uniform(-10, 25))
    s_ = float(r.uniform(5, 9))
    sprite_obj(f"far_tree{k}", "prop_cherry", 8.0, (16, 32), loc=(x, y, 0), scale=s_, color=(0.10, 0.13, 0.11),
               rot=(0, 0, float(r.uniform(-0.3, 0.3))))

# ============================================================================ particles (one mesh each, moved by the handler)


class Cards:
    """n camera-facing quads; positions/sizes/uv set every frame."""

    def __init__(self, name, n, key, mat):
        self.n = n
        me = bpy.data.meshes.new(name)
        me.vertices.add(n * 4)
        me.loops.add(n * 4)
        me.loops.foreach_set("vertex_index", np.arange(n * 4, dtype=np.int32))
        me.polygons.add(n)
        me.polygons.foreach_set("loop_start", np.arange(0, n * 4, 4, dtype=np.int32))
        me.uv_layers.new(name="UV")
        me.update(calc_edges=True)
        me.materials.append(mat)
        self.me = me
        self.obj = new_obj(name, me)

    def set(self, C, right, up, uv=None):
        """C (n,3) centres, right/up (n,3) half-extent vectors."""
        V = np.stack([C - right - up, C + right - up, C + right + up, C - right + up], 1).reshape(-1, 3)
        self.me.vertices.foreach_set("co", V.astype(np.float32).ravel())
        if uv is not None:
            self.me.uv_layers[0].data.foreach_set("uv", uv.astype(np.float32).ravel())
        self.me.update()


def flat_mat(name, rgb, emit=0.0, alpha_tex=None):
    m = bpy.data.materials.new(name)
    N, L = nodes(m)
    o = N.new("ShaderNodeOutputMaterial")
    b = N.new("ShaderNodeBsdfPrincipled")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 0.8
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    L.new(b.outputs[0], o.inputs["Surface"])
    m.use_backface_culling = False
    m.surface_render_method = "DITHERED"
    return m


NB = 150  # crows around the world
NB_UP = 26  # crows that burst out of the grass
NB_ALL = NB + NB_UP
BIRDS = Cards("crows", NB_ALL, "bird_raven", sprite_mat("bird_raven", rough=0.7, attr_tint=False, name="crow"))
rb = np.random.default_rng(21)
B_RAD = rb.uniform(4.0, 14.0, NB)
B_H = rb.uniform(-6.0, 15.0, NB)
B_PH = rb.uniform(0, 2 * np.pi, NB)
B_W = rb.uniform(0.22, 0.42, NB) * np.where(rb.random(NB) < 0.85, 1, -1)
B_FL = rb.uniform(5.5, 8.5, NB_ALL)  # flaps per second
B_FP = rb.uniform(0, 2 * np.pi, NB_ALL)
B_SZ = rb.uniform(0.55, 0.95, NB_ALL)
B_AX = Vector((-6.0, 37.0, 19.0))  # the column of light the crows circle
UP_START = np.stack([rb.uniform(-3, 5, NB_UP), rb.uniform(6, 12, NB_UP), np.full(NB_UP, 0.25)], 1)
UP_T0 = BIRDS_UP + rb.uniform(0, 0.7, NB_UP)
UP_SPD = rb.uniform(4.0, 6.5, NB_UP)

NP = 240  # petals (pink from the cherry tree, white from daisies)
PET = Cards("petals", NP, None, flat_mat("petal", (0.92, 0.34, 0.50), emit=0.12))
PET_W = Cards("petals_w", 60, None, flat_mat("petal_w", (0.92, 0.92, 0.88), emit=0.2))
rp = np.random.default_rng(31)
P_BOX = np.array([[-16.0, 2.5, 0.4], [8.0, 36.0, 15.0]])
P0 = rp.uniform(P_BOX[0], P_BOX[1], (NP, 3))
P0W = rp.uniform([-4, 0.6, 0.1], [6, 10, 2.2], (60, 3))
P_SP = rp.uniform(0.6, 1.4, NP)
P_SPW = rp.uniform(0.4, 1.0, 60)
P_PH = rp.uniform(0, 2 * np.pi, (NP, 3))
P_PHW = rp.uniform(0, 2 * np.pi, (60, 3))
NM = 36  # motes in the light near the lens
MOTE = Cards("motes", NM, None, flat_mat("mote", (1.0, 0.92, 0.78), emit=1.2))
M0 = rp.uniform([0.0, 0.6, 0.2], [4.0, 5.0, 1.8], (NM, 3))
M_PH = rp.uniform(0, 2 * np.pi, (NM, 3))
NC = 140  # dirt crumbs falling from the world
CRUMB = Cards("crumbs", NC, None, flat_mat("crumb", (0.16, 0.11, 0.08)))
C0 = rp.uniform([-10, -5, 0], [10, 5, 1], (NC, 3))
C_T = rp.uniform(0, 1, NC)
C_SZ = rp.uniform(0.08, 0.22, NC)

# ============================================================================ camera
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 32.0
cam_d.sensor_fit = "HORIZONTAL"
cam_d.sensor_width = 36.0
cam_d.clip_start = 0.05
cam_d.clip_end = 1500.0
cam_d.dof.use_dof = True
cam_d.dof.aperture_blades = 0
cam_d.dof.aperture_ratio = 1.0
CAM = new_obj("camera", cam_d)
SC.camera = CAM


def fval(keys, t):
    return float(spline(t, [(k[0], k[1]) for k in keys]))


def focus_dist(t, cam_loc, cam_dir):
    def d(name):
        p = (DAISY + Vector((0, 0, 0.55))) if name == "daisy" else (BOY + Vector((0, 0, 0.85)))
        return max(0.1, (p - cam_loc).dot(cam_dir))
    ks = [(k[0], d(k[1])) for k in FOCUS]
    return float(spline(t, ks))


# ============================================================================ the handler
def update(scene, *_):
    t = (scene.frame_current + scene.frame_subframe - 1) / FPS
    # --- camera (with a breath of handheld)
    loc = Vector(spline(t, CAM_LOC))
    aim = Vector(spline(t, CAM_AIM))
    hh = Vector((wobble(t, 1), wobble(t, 2), wobble(t, 3))) * 0.006
    loc += hh
    d = (aim - loc).normalized()
    q = d.to_track_quat("-Z", "Y")
    local = Euler((math.radians(0.18) * wobble(t, 4), math.radians(0.22) * wobble(t, 5),
                   math.radians(0.35 + 0.12 * wobble(t, 6))), "XYZ")  # handheld + a whisper of dutch
    Rm = q.to_matrix() @ local.to_matrix()
    CAM.location = loc
    CAM.rotation_euler = Rm.to_euler()
    cam_d.dof.focus_distance = focus_dist(t, loc, d)
    cam_d.dof.aperture_fstop = fval(FSTOP, t)
    cright = Rm @ Vector((1, 0, 0))
    cup = Rm @ Vector((0, 1, 0))

    # --- wind
    bpy.data.objects["wind_gust"].location = (-1.9 * t, 0.15 * t, 0)
    bpy.data.objects["wind_flutter"].location = (-3.1 * t, 0.7 * t, 0.2 * t)
    gust = 0.5 + 0.5 * math.sin(t * 0.9 + 0.6)  # 0..1, peaks around 4.6 s and 11 s

    # --- hero daisy nods in the wind
    HDAISY.rotation_euler = (math.radians(1.5 * wobble(t, 9)), math.radians(4.5 + 4.0 * wobble(t * 1.4, 10) + 3 * gust),
                             math.radians(-16))

    # --- the boy
    blink = any(b <= t < b + 0.13 for b in BLINKS)
    look = ramp(t, LOOKUP[0] + 0.15, LOOKUP[0] + 0.35) > 0.5
    key = ("lookup" if look else "neutral") + ("_blink" if blink else "")
    for k, o in HEADS.items():
        o.hide_render = o.hide_viewport = (k != key)
    breath = math.sin(2 * math.pi * 0.27 * t)
    TORSO.scale = (1.0, 1.0, 1.0 + 0.012 * breath)
    tilt = ramp(t, *LOOKUP)
    HEAD.rotation_euler = (0, math.radians(9.0 * tilt + 0.8 * wobble(t, 12)), 0)
    HEAD.location.z = nz + 0.012 * breath
    reach = ramp(t, *REACH)
    ARMS["f"].rotation_euler = (0, math.radians(108.0 * reach + 2.0 * breath + 2.0 * wobble(t * 2, 13) * reach), 0)
    ARMS["b"].rotation_euler = (0, math.radians(1.5 * breath + 2.0 * gust), 0)
    # scarf tail: travelling wave, streaming +X with the wind (he faces -X, so it flies behind him)
    s = np.linspace(0, 1, TAIL_V)
    amp = 0.035 + 0.05 * gust
    wave = np.sin(9.0 * s - 11.0 * t) * amp * s
    wave2 = np.sin(5.0 * s - 7.3 * t + 1.0) * 0.025 * s
    root = Vector((cpos(87, 72 + META["neck_row"] + 1)[0], 0.02, cpos(87, 72 + META["neck_row"] + 1)[1] - 0.05))
    root.z += 0.012 * breath
    cx = root.x + s * TAIL_L * (0.86 + 0.1 * gust)
    cz = root.z - s * TAIL_L * (0.42 - 0.18 * gust) + wave
    cy = root.y + wave2 + s * 0.05
    hw = TAIL_W / 2 * (1 - 0.25 * s)
    V = np.zeros((TAIL_V, 2, 3))
    V[:, 0] = np.stack([cx, cy, cz + hw], 1)
    V[:, 1] = np.stack([cx, cy, cz - hw], 1)
    tme.vertices.foreach_set("co", V.reshape(-1).astype(np.float32))
    tme.update()

    # --- the floating world breathes
    ISL.location = ISL_LOC + Vector((0.08 * math.sin(t * 0.4), 0.0, 0.22 * math.sin(t * 0.55 + 0.4)))
    ISL.rotation_euler = (math.radians(ISL_ROT[0] + 0.3 * math.sin(t * 0.35)),
                          math.radians(ISL_ROT[1] + 0.2 * math.sin(t * 0.3 + 1)), math.radians(ISL_ROT[2] + 0.15 * t))
    for o, base, ph, spd, ax in DEBRIS:
        o.location = base + Vector((0, 0, 0.35 * math.sin(t * spd * 6 + ph)))
        o.rotation_euler = (ax.x * t * spd, ax.y * t * spd, ax.z * t * spd)
    lamp_on = 0.0 if any(a <= t < b for a, b in LAMP_FLICKER) else 1.0
    LAMP["lamp"] = lamp_on
    lamp_d.energy = 900.0 * lamp_on
    LAMP.update_tag()

    # --- crows: circling the column of light; a flock bursts out of the grass and climbs to join it
    ang = B_PH + B_W * t
    bx = B_AX.x + B_RAD * np.cos(ang)
    by = B_AX.y + B_RAD * np.sin(ang) * 0.6
    bz = B_AX.z + B_H + 1.5 * np.sin(ang * 2 + B_PH)
    Pc = np.stack([bx, by, bz], 1)
    vel = np.stack([-B_RAD * np.sin(ang) * B_W, B_RAD * np.cos(ang) * B_W * 0.6, 3 * np.cos(ang * 2 + B_PH) * B_W], 1)
    tu = np.clip(t - UP_T0, 0, None)
    goal = B_AX + Vector((6.0, -6.0, -4.0))
    gvec = np.array(goal) - UP_START
    gdir = gvec / np.linalg.norm(gvec, axis=1, keepdims=True)
    climb = np.stack([np.zeros(NB_UP), np.zeros(NB_UP), np.ones(NB_UP)], 1)
    k_ = np.clip(tu / 1.2, 0, 1)[:, None]
    dirs = climb * (1 - k_) + gdir * k_
    dist = UP_SPD * tu * (0.55 + 0.45 * np.clip(tu / 0.8, 0, 1))
    Pu = UP_START + dirs * dist[:, None] + np.stack([np.sin(tu * 3 + B_FP[NB:]) * 0.3, np.zeros(NB_UP),
                                                       np.sin(tu * 2.3 + B_FP[NB:]) * 0.2], 1)
    Pu[tu <= 0] = UP_START[tu <= 0] - np.array([0, 0, 2.0])  # hidden under the ground until they take off
    vu = dirs * UP_SPD[:, None]
    P = np.concatenate([Pc, Pu])
    VEL = np.concatenate([vel, vu])
    flap = np.cos(2 * np.pi * B_FL * t + B_FP)
    size = np.concatenate([B_SZ[:NB], B_SZ[NB:] * 0.8])
    R = np.array(cright)[None, :] * size[:, None] * 0.5
    Uu = np.array(cup)[None, :] * (size * (0.15 + 0.85 * np.abs(flap)) * np.sign(flap + 1e-6))[:, None] * 0.5 * 0.75
    sx = VEL @ np.array(cright)
    uvb = np.array([(0, 0.25), (1, 0.25), (1, 1), (0, 1)], np.float64)[None].repeat(NB_ALL, 0)
    left = sx < 0
    uvb[left, :, 0] = 1 - uvb[left, :, 0]
    BIRDS.set(P, R, Uu, uvb)

    # --- petals drift with the wind and fall (wrapping inside their box)
    span = P_BOX[1] - P_BOX[0]
    Pp = P0 + np.stack([1.7 * P_SP * t, 0.2 * np.sin(t * 0.7 + P_PH[:, 1]), -0.55 * P_SP * t], 1)
    Pp += 0.35 * np.sin(t * np.array([1.3, 0.9, 1.7]) * P_SP[:, None] + P_PH)
    Pp = P_BOX[0] + np.mod(Pp - P_BOX[0], span)
    spin = t * 4.0 * P_SP + P_PH[:, 0]
    a, b = np.cos(spin)[:, None], np.sin(spin)[:, None]
    sz_ = 0.026
    PET.set(Pp, (np.array(cright) * a + np.array(cup) * b) * sz_, (np.array(cup) * a - np.array(cright) * b) * sz_ * 0.6)
    spanw = np.array([10, 9.4, 2.1])
    Pw = P0W + np.stack([1.1 * P_SPW * t, 0.15 * np.sin(t + P_PHW[:, 1]), -0.12 * P_SPW * t], 1)
    Pw += 0.18 * np.sin(t * np.array([1.6, 1.1, 2.1]) * P_SPW[:, None] + P_PHW)
    Pw = np.array([-4, 0.6, 0.1]) + np.mod(Pw - np.array([-4, 0.6, 0.1]), spanw)
    spin = t * 5.0 * P_SPW + P_PHW[:, 0]
    a, b = np.cos(spin)[:, None], np.sin(spin)[:, None]
    PET_W.set(Pw, (np.array(cright) * a + np.array(cup) * b) * 0.022, (np.array(cup) * a - np.array(cright) * b) * 0.013)
    Pm = M0 + 0.12 * np.sin(t * 0.5 + M_PH) + np.array([0.12 * t, 0, 0.02 * t])
    MOTE.set(Pm, np.array(cright)[None] * 0.004, np.array(cup)[None] * 0.004)
    # crumbs: fall from the underside (in the island's frame), slow and dreamy
    ph_ = np.mod(C_T + t / 7.0, 1.0)
    Ploc = C0 + np.stack([np.zeros(NC), np.zeros(NC), -14.0 * ph_ ** 1.6 - 6.0], 1)
    M = Matrix.Translation(ISL.location) @ ISL.rotation_euler.to_matrix().to_4x4()
    Pcw = np.array([M @ Vector(p) for p in Ploc])
    fade = np.clip(1 - ph_, 0, 1)[:, None] * C_SZ[:, None]
    CRUMB.set(Pcw, np.array(cright)[None] * fade, np.array(cup)[None] * fade)


bpy.app.handlers.frame_change_pre.clear()
bpy.app.handlers.frame_change_pre.append(update)
SC.frame_set(1)
print(f"built in {time.time() - T0:.1f}s, grass cards {NGRASS}", flush=True)

if opt["--save"]:
    bpy.ops.wm.save_as_mainfile(filepath=opt["--save"])

if "--norender" not in flags:
    out = Path(opt["--out"])
    out.mkdir(parents=True, exist_ok=True)
    if opt["--test"]:
        frames = [int(x) for x in opt["--test"].split(",")]
    else:
        a_, b_ = (int(x) for x in opt["--frames"].split(":"))
        frames = list(range(a_, b_ + 1))
    for f in frames:
        p = out / f"f{f:04d}.png"
        if p.exists() and "--force" not in flags:
            continue
        t1 = time.time()
        SC.frame_set(f)
        SC.render.filepath = str(p)
        bpy.ops.render.render(write_still=True)
        print(f"frame {f} {time.time() - t1:.1f}s focus {cam_d.dof.focus_distance:.2f} f/{cam_d.dof.aperture_fstop:.1f}", flush=True)
