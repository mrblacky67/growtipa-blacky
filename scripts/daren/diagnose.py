import sys
from pathlib import Path

import numpy as np
from readout import DATA, source

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "depth18"))
import camera as C
import handheld as H
import perspective as P


def trace(i, clean=False):
    f = 2356 if i == 3 else 514
    a = np.loadtxt(DATA / f"anchor{i}-{f}-eye.csv", skiprows=1, delimiter=",")
    g = a[a[:, 4] > 0.73]
    t = (
        np.arange(13) / 6
        + (28 + 2 / 3 if clean else 28 + 17 / 30)
        + (50 if i == 3 else 0)
    )
    if clean:
        rows = np.round(t * source(i)["fps"]).astype(int) - f
        assert a[rows, 4].min() > 0.73
        p = a[rows, 2:4]
    else:
        p = np.array([np.interp(t, g[:, 1], g[:, k]) for k in (2, 3)]).T
    return (p - p[0]) * 4


def length(p):
    n = float(np.linalg.norm(p[-1] - p[0]))
    l = float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
    return [round(x, 2) for x in (l, n, n / l)]


def rig(frames, gain):
    path = []
    for k in frames:
        f = H.clock(k)
        v = P.view(f, C.CUTS, C.lens(f), tuple(gain * x for x in H.offset(f)))
        path.append(v.point(825, 281, 1.0))
    return np.array(path) * 1.6


if __name__ == "__main__":
    for i in (3, 7):
        for clean in [False, True]:
            print(i, clean, length(trace(i, clean)))
    frames = range(516, 553, 3)
    screen = trace(7, True)
    for gain in [1.0, 0.5, 0.25, 0.15, 0.1, 0.0]:
        diff = rig(frames, gain) - rig(frames, 1)
        print(
            "gain",
            gain,
            "fixed point",
            length(rig(frames, gain)),
            "predicted",
            length(screen + diff),
        )
    for lo, hi in [(468, 510), (516, 552)]:
        a = [H.clock(j) for j in range(lo, hi + 1)]
        deg = np.rad2deg([C.lens(x)[3] + H.offset(x)[2] for x in a])
        print("degrees", lo, hi, deg.min(), deg.max(), deg[-1] - deg[0])
