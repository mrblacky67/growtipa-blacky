import json
import sys
from pathlib import Path

import cv2 as cv
import numpy as np

cv.setNumThreads(1)
DATA = (
    Path(".")
    if Path("source0.json").exists()
    else Path(__file__).resolve().parent / "data"
)


def source(i):
    return json.loads((DATA / f"source{i}.json").read_text(encoding="utf8"))


def data(i):
    return np.genfromtxt(DATA / f"metrics{i}.csv", names=True, delimiter=",").view(
        np.recarray
    )


def read(i):
    paths = json.loads(Path("videos.local.json").read_text(encoding="utf8"))
    cap = cv.VideoCapture(paths[i], cv.CAP_FFMPEG, [cv.CAP_PROP_N_THREADS, 2])
    if not cap.isOpened():
        cap = cv.VideoCapture(paths[i])
    if not cap.isOpened():
        raise OSError(paths[i])
    return cap


def strip(i, a, b, delta=0.5, cols=6, width=208, name="look"):
    meta = source(i)
    fps = meta["fps"]
    h = round(width * 9 / 16)
    usecache = delta >= 0.5 and width <= 224
    cap = None if usecache else read(i)
    k0 = round(a * fps)
    if cap is not None:
        cap.set(1, k0)
    rows = []
    pos = k0
    for j, t in enumerate(np.arange(a, b - 0.000001, delta)):
        idx = min(meta["count"] - 1, round(t * fps))
        if usecache:
            st = meta["step"]
            idx = min((meta["count"] - 1) // st, round(idx / st)) * st
            im = cv.imread(f"frames/{i}/{idx}.jpg")
        else:
            while pos < idx:
                cap.grab()
                pos += 1
            ok, im = cap.read()
            pos += 1
            if not ok:
                break
        if im is None:
            continue
        tile = np.zeros((h + 16, width, 3), np.uint8)
        tile[:h] = cv.resize(im, (width, h), interpolation=cv.INTER_AREA)
        cv.putText(
            tile,
            f"{idx / fps:5.2f}  f{idx}",
            (4, h + 12),
            cv.FONT_HERSHEY_SIMPLEX,
            0.38,
            (194, 229, 252),
            1,
            cv.LINE_AA,
        )
        rows.append(tile)
    if cap is not None:
        cap.release()
    while len(rows) % cols:
        rows.append(np.zeros_like(rows[-1]))
    cv.imwrite(
        f"{name}.jpg",
        np.vstack([np.hstack(rows[k : k + cols]) for k in range(0, len(rows), cols)]),
        [1, 94],
    )


if __name__ == "__main__":
    for j, a in enumerate(sys.argv[1:]):
        i, s, e, dt, cols, w = map(float, a.split(","))
        strip(int(i), s, e, dt, int(cols), int(w), "look" + str(j))
