"""Film look for the rendered frames: bloom + halation, a muted mint/warm grade, vignette, gate weave,
softness, flicker and 35mm-style grain. Display-referred (works on the AgX PNGs from Blender).

python post.py <in_dir> <out_dir> [--frames a:b] [--workers 6]
"""
import argparse
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

FPS = 24


def load16(p):
    im = Image.open(p)
    a = np.asarray(im)
    if a.dtype == np.uint16 or a.max() > 255:
        return a[..., :3].astype(np.float32) / 65535.0
    return a[..., :3].astype(np.float32) / 255.0


def blur(img, sigma):
    """Gaussian blur, done at reduced size for big sigmas."""
    if sigma < 4:
        return ndimage.gaussian_filter(img, (sigma, sigma, 0))
    k = int(sigma // 3)
    h, w = img.shape[:2]
    small = img[: h - h % k, : w - w % k].reshape(h // k, k, w // k, k, 3).mean((1, 3))
    small = ndimage.gaussian_filter(small, (sigma / k, sigma / k, 0))
    up = ndimage.zoom(small, (h / small.shape[0], w / small.shape[1], 1), order=1)
    up = up[:h, :w]
    if up.shape[0] < h or up.shape[1] < w:
        up = np.pad(up, ((0, h - up.shape[0]), (0, w - up.shape[1]), (0, 0)), mode="edge")
    return up


def smooth_noise(t, seed, freqs=(0.7, 1.9, 4.3)):
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 2 * np.pi, len(freqs))
    return sum(np.sin(2 * np.pi * f * t + p) / (i + 1) for i, (f, p) in enumerate(zip(freqs, ph))) / 1.83


def luma(x):
    return x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722


def grade(x):
    # --- exposure and a gentle film curve (rolls the bright fog off, keeps the darks soft)
    x = np.clip(x, 0, 1)
    x = x * 0.92
    x = np.power(x, 1.18)  # deeper mids
    pivot = 0.44
    x = pivot + (x - pivot) * 1.22
    sh0 = 0.62
    x = np.where(x > sh0, sh0 + (1 - np.exp(-(x - sh0) / 0.26)) * 0.26, x)  # highlight shoulder: the fog stops at ~0.82
    x = np.clip(x, 0, 1)
    # --- saturation: muted overall, greens pulled toward olive, the red scarf kept
    L = luma(x)[..., None]
    mx = x.max(-1, keepdims=True)
    mn = x.min(-1, keepdims=True)
    sat = (mx - mn) / (mx + 1e-4)
    red = np.clip((x[..., 0:1] - np.maximum(x[..., 1:2], x[..., 2:3])) * 4.0, 0, 1)  # reds/oranges
    green = np.clip((x[..., 1:2] - np.maximum(x[..., 0:1], x[..., 2:3])) * 5.0, 0, 1)
    s = 0.80 + 0.22 * red - 0.12 * green
    x = L + (x - L) * s
    x[..., 0:1] += green * 0.018  # olive
    x[..., 2:3] -= green * 0.012
    # --- split tone: mint/teal shadows, warm highlights
    L = luma(x)[..., None]
    sh = np.clip(1 - L / 0.5, 0, 1) ** 1.5
    hi = np.clip((L - 0.55) / 0.45, 0, 1)
    mid = np.clip(1 - np.abs(L - 0.45) / 0.25, 0, 1)
    x = x + sh * np.array([-0.018, 0.006, 0.010]) + hi * np.array([-0.022, 0.010, -0.004]) + mid * np.array([0.012, 0.004, -0.010])
    # --- lifted, minty blacks
    lift = np.array([0.040, 0.054, 0.050])
    x = lift + x * (1 - lift)
    return np.clip(x, 0, 1)


def process(args):
    src, dst, f, H, W = args
    t = (f - 1) / FPS
    x = load16(src)
    lin = x ** 2.2
    # --- bloom + halation (red-orange fringe around bright edges, like film)
    hl = np.clip(lin - 0.72, 0, None)
    bloom = blur(hl, 9) * 0.45 + blur(hl, 26) * 0.35 + blur(hl, 70) * 0.30
    hal = blur(hl, 3.0) * 0.6 + blur(hl, 9.0) * 0.4
    halc = np.array([1.0, 0.32, 0.10], np.float32)
    lin = lin + bloom * 0.30 + hal * halc * 0.22
    x = np.clip(lin, 0, None) ** (1 / 2.2)
    # --- a soft lens: tiny overall softness + stronger at the edges
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rx = (xx - W / 2) / (W / 2)
    ry = (yy - H / 2) / (H / 2)
    r2 = (rx ** 2 + ry ** 2)[..., None]
    soft = ndimage.gaussian_filter(x, (0.6, 0.6, 0))
    edge = ndimage.gaussian_filter(x, (1.6, 1.6, 0))
    x = x * 0.8 + soft * 0.2
    x = x + (edge - x) * np.clip((r2 - 0.6) / 1.2, 0, 1) * 0.5
    # --- chromatic aberration at the edges (R out, B in)
    for c, k in ((0, 1.0009), (2, 0.9991)):
        x[..., c] = ndimage.map_coordinates(x[..., c], [(yy - H / 2) / k + H / 2, (xx - W / 2) / k + W / 2],
                                            order=1, mode="nearest")
    x = grade(x)
    # --- vignette
    v = 1 - 0.26 * np.clip(r2 * 0.6, 0, 1.4) ** 1.5
    x = x * v
    # --- flicker
    x = x * (1 + 0.007 * smooth_noise(t * 3.1, 7) + 0.004 * np.random.default_rng(f).normal())
    # --- gate weave (sub-pixel)
    dx = 0.55 * smooth_noise(t, 11) + 0.15 * np.random.default_rng(f + 999).normal()
    dy = 0.40 * smooth_noise(t, 12) + 0.12 * np.random.default_rng(f + 1999).normal()
    x = ndimage.shift(x, (dy, dx, 0), order=1, mode="nearest")
    # --- grain: luma grain strongest in the mids, a little chroma grain, clumped
    rg = np.random.default_rng(10_000 + f)
    g = rg.normal(0, 1, (H, W)).astype(np.float32)
    g = ndimage.gaussian_filter(g, 0.55) * 1.7
    g2 = ndimage.gaussian_filter(rg.normal(0, 1, (H // 2, W // 2)).astype(np.float32), 0.7)
    g = g + 0.35 * ndimage.zoom(g2, 2, order=1)[:H, :W] * 1.6
    L = luma(x)
    amp = 0.019 * (4 * L * (1 - L)) ** 0.5 + 0.006
    cg = ndimage.gaussian_filter(rg.normal(0, 1, (H, W, 3)).astype(np.float32), (1.0, 1.0, 0)) * 2.0
    x = x + (g * amp)[..., None] + cg * 0.004
    x = np.clip(x, 0, 1)
    out = (x * 255 + rg.uniform(-0.5, 0.5, x.shape)).round().clip(0, 255).astype(np.uint8)
    Image.fromarray(out).save(dst)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--frames", default=None)
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    src, dst = Path(a.src), Path(a.dst)
    dst.mkdir(parents=True, exist_ok=True)
    files = sorted(src.glob("f*.png"))
    jobs = []
    for p in files:
        f = int(p.stem[1:])
        if a.frames:
            lo, hi = (int(v) for v in a.frames.split(":"))
            if not lo <= f <= hi:
                continue
        q = dst / f"g{f:04d}.png"
        if q.exists():
            continue
        im = Image.open(p)
        jobs.append((str(p), str(q), f, im.height, im.width))
    with ProcessPoolExecutor(a.workers) as ex:
        for f in ex.map(process, jobs):
            print("post", f, flush=True)


if __name__ == "__main__":
    main()
