"""Minimum overscan of centred, front-facing cards in the GT room rig.

Each path sample is [pan_x, pan_y, truck, lift, zoom, clockwise_degrees].
All distances use the unscaled set grid. One card texel spans one grid unit.
Pan moves the aim point. Truck and lift preserve the d=1 plane.
"""
import argparse
import json
import math
from pathlib import Path


def required(size, samples, d, push=0.0, pad=0.0):
    """Invert the camera transform at the four viewport corners of every sample."""
    half_w, half_h = size[0] / 2, size[1] / 2
    limits = [0.0] * 4
    for i, (x, y, truck, lift, zoom, roll) in enumerate(samples):
        if zoom <= 0:
            raise ValueError(f"Sample {i}: zoom must be positive")
        q = push * (1 - 1 / zoom)
        if 1 - q * d <= 0:
            raise ValueError(f"Sample {i}: camera crossed the plane d={d}")
        m = zoom * (1 - q) / (1 - q * d)
        if not math.isfinite(m) or m <= 0:
            raise ValueError(f"Sample {i}: invalid projection scale")
        cx, cy = x + truck * (d - zoom / m), y + lift * (d - zoom / m)
        # Extents of the inverse-rotated rectangle around the local centre.
        c, s = abs(math.cos(math.radians(roll))), abs(math.sin(math.radians(roll)))
        ex = ((half_w + pad) * c + (half_h + pad) * s) / m - half_w
        ey = ((half_h + pad) * c + (half_w + pad) * s) / m - half_h
        bounds = [ex - cx, ex + cx, ey - cy, ey + cy]
        if not all(math.isfinite(v) for v in bounds):
            raise ValueError(f"Sample {i}: projection is not finite")
        limits = [max(a, b) for a, b in zip(limits, bounds)]
    return tuple(math.ceil(v - 1e-8) for v in limits)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--size", type=float, nargs=2, default=[480, 360], metavar=("W", "H"))
    ap.add_argument("--bleed", type=float, nargs=2, default=[40, 30], metavar=("X", "Y"),
                    help="Available extra space on each horizontal and vertical side")
    ap.add_argument("--depths", type=float, nargs="+", default=[.72, .93, 1, 1.4])
    ap.add_argument("--pad", type=float, default=0, help="Extra screen margin, e.g. defocus radius")
    ap.add_argument("--push", type=float, default=0, help="Dolly fraction of zoom, from 0 to 1")
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--truck", type=float, nargs="+", default=[-80, 0, 80])
    src.add_argument("--path", type=Path, help="JSON array of camera samples")
    args = ap.parse_args()
    if (not all(math.isfinite(n) for n in [*args.size, *args.bleed, *args.depths, args.pad])
            or min(*args.size, *args.depths) <= 0 or min(*args.bleed, args.pad) < 0
            or not 0 <= args.push <= 1):
        ap.error("Require positive size and depths, nonnegative bleed and pad, push in [0,1]")
    try:
        frames = (json.loads(args.path.read_text(encoding="utf-8-sig")) if args.path
                  else [[0, 0, t, 0, 1, 0] for t in args.truck])
        if not isinstance(frames, list) or not frames or any(
            not isinstance(row, list) or len(row) != 6 or
            not all(type(n) in (float, int) and math.isfinite(n) for n in row)
            for row in frames
        ):
            raise ValueError("Supply rows of [x, y, truck, lift, zoom, roll] in a JSON array")
        available = (args.bleed[0],) * 2 + (args.bleed[1],) * 2
        print(f"{len(frames)} samples | extra units required per side")
        print("   d      left  right    top bottom    result")
        ok = True
        for depth in args.depths:
            need = required(args.size, frames, depth, args.push, args.pad)
            fits = all(a <= b for a, b in zip(need, available))
            ok &= fits
            print(f"{depth:5.2f}  " + "".join(f"{v:7d}" for v in need)
                  + ("    OK" if fits else "    EXPOSED"))
        return 0 if ok else 1
    except (OSError, ValueError, OverflowError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
