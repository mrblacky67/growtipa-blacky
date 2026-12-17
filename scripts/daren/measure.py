"""Local footage measurements. Frame numbers are 0-based, display RGB in SDR, no source is changed."""

import argparse
import json
import math
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2 as cv
import numpy as np

cv.setNumThreads(1)

ids = [
    "PTOVJDZpsRU",
    "IBbiohFlW0s",
    "4_b3j4nm4kQ",
    "U48UfLRh6XM",
    "uzEuUl5VVaM",
    "c3qKzMkj2IM",
    "zi7tgDFrMv8",
]
names = [
    "Mariko",
    "Sakamoto",
    "After God",
    "Blue Archive",
    "Blue Lock",
    "JJK",
    "Gokurakugai",
]
ids += ["Depth18", "Handheld18"]
names += ["Depth18", "Handheld18"]
W, H = 480, 270


def field(g):
    # Exclude the border, use features across the frame, check the flow in both directions.
    p = cv.goodFeaturesToTrack(g, 230, 0.009, 9, blockSize=5)
    if p is None:
        return np.empty((0, 2), np.float32)
    p = p.reshape(-1, 2)
    return p[(p[:, 0] > 9) & (p[:, 0] < W - 9) & (p[:, 1] > 8) & (p[:, 1] < H - 8)]


def track(a, b):
    missing = [np.nan] * 4 + [0, 0, 0, np.nan, np.nan, np.nan]
    p = field(a)
    if len(p) < 12:
        return missing
    opts = dict(winSize=(17, 17), maxLevel=3, criteria=(3, 16, 0.025))
    q, s, e = cv.calcOpticalFlowPyrLK(a, b, p, None, **opts)
    r, rb, eb = cv.calcOpticalFlowPyrLK(b, a, q, None, **opts)
    ok = (
        (s[:, 0] > 0)
        & (rb[:, 0] > 0)
        & (np.linalg.norm(r - p, axis=1) < 1.3)
        & (q[:, 0] > 0)
        & (q[:, 0] < W)
        & (q[:, 1] > 0)
        & (q[:, 1] < H)
    )
    n = len(p)
    p = p[ok]
    q = q[ok]
    if len(p) < 10:
        return missing
    M, m = cv.estimateAffinePartial2D(
        p,
        q,
        method=cv.RANSAC,
        ransacReprojThreshold=1.55,
        maxIters=180,
        confidence=0.99,
        refineIters=7,
    )
    if M is None:
        return missing
    m = m[:, 0] > 0
    pts = p[m]
    x, y = M @ np.array([W / 2, H / 2, 1.0]) - [W / 2, H / 2]
    scale = np.hypot(*M[0, :2])
    roll = math.degrees(math.atan2(M[1, 0], M[0, 0]))
    tiles = len(set((pts[:, 1] // (H / 3) * 4 + pts[:, 0] // (W / 4)).astype(int)))
    res = np.linalg.norm(q - cv.transform(p[:, None, :], M).reshape(-1, 2), axis=1)
    dif = q - p
    return [
        x,
        y,
        scale,
        roll,
        m.sum(),
        m.sum() / n,
        tiles,
        np.percentile(res, 85),
        np.median(dif[:, 0]),
        np.median(dif[:, 1]),
    ]


head = "frame t y avgR avgG avgB p05 p50 p95 bright dark sharp mad dx dy scale roll count support tiles res85 tx ty reliable".split()


def scan(item):
    i, video = item
    cv.setRNGSeed(215)
    v = cv.VideoCapture(str(video), cv.CAP_FFMPEG, [cv.CAP_PROP_N_THREADS, 2])
    if not v.isOpened():
        v = cv.VideoCapture(str(video))
    if not v.isOpened():
        raise OSError(video)
    fps = v.get(5)
    N = round(v.get(7))
    res = []
    a = None
    step = max(1, round(fps * 0.5))
    out = Path("frames") / str(i)
    out.mkdir(parents=True, exist_ok=True)
    while True:
        ok, src = v.read()
        if not ok:
            break
        frame = len(res)
        if frame % step == 0:
            cv.imwrite(
                str(out / f"{frame}.jpg"),
                cv.resize(src, (224, 126), interpolation=cv.INTER_AREA),
                [1, 87],
            )
        im = cv.resize(src, (W, H), interpolation=cv.INTER_AREA)
        g = cv.transform(im, np.array([[0.0722, 0.7152, 0.2126]], np.float32))
        r = (
            track(a, g)
            if a is not None
            else [np.nan] * 4 + [0, 0, 0, np.nan, np.nan, np.nan]
        )
        L = cv.mean(g)[0]
        B, G, R = cv.mean(im)[:3]
        hist = np.cumsum(np.bincount(g.ravel(), minlength=256)) / (W * H)
        p05, p50, p95 = np.searchsorted(hist, [0.05, 0.5, 0.95])
        mad = cv.mean(cv.absdiff(a, g))[0] if a is not None else 0.0
        sharp = cv.mean(cv.convertScaleAbs(cv.Laplacian(g, cv.CV_16S)))[0]
        score = (
            r[4] >= 23
            and r[5] >= 0.52
            and r[6] >= 6
            and 0.80 < r[2] < 1.23
            and abs(r[3]) < 10
        )
        res.append(
            [
                frame,
                frame / fps,
                L,
                R,
                G,
                B,
                p05,
                p50,
                p95,
                100 * (1.0 - hist[234]),
                100 * hist[20],
                sharp,
                mad,
                *r,
                int(score),
            ]
        )
        a = g
    v.release()
    assert len(res) == N, (i, len(res), N)
    rows = np.asarray(res)
    np.savetxt(
        f"metrics{i}.csv",
        rows,
        delimiter=",",
        header=",".join(head),
        comments="",
        fmt="%.6f",
    )
    meta = dict(
        i=i,
        name=names[i],
        id=ids[i],
        fps=fps,
        count=N,
        step=step,
        seconds=N / fps,
        reliable=int(rows[:, -1].sum()),
    )
    Path(f"source{i}.json").write_text(
        json.dumps(meta, ensure_ascii=False), encoding="utf8"
    )
    print(i, names[i], N, "reliable", meta["reliable"], flush=True)


if __name__ == "__main__":
    start = time.perf_counter()
    parser = argparse.ArgumentParser(
        description="Measure Daren references and GT exports in a fresh working directory."
    )
    parser.add_argument(
        "videos",
        type=Path,
        help="Folder of seven MP4s with YouTube IDs in the filenames",
    )
    parser.add_argument("depth", type=Path, help="GT Depth 18 fps master")
    parser.add_argument(
        "--handheld", type=Path, help="Optional earlier Handheld 18 fps export"
    )
    args = parser.parse_args()
    files = []
    for key in ids[:7]:
        matches = [p for p in args.videos.glob("*.mp4") if key in p.name]
        if len(matches) != 1:
            parser.error(f"Expected one MP4 for {key}, found {len(matches)}")
        files.append(matches[0])
    files.append(args.depth)
    if args.handheld:
        files.append(args.handheld)
    if not all(f.is_file() for f in files):
        parser.error("Missing GT export")
    if Path("source0.json").exists() or Path("videos.local.json").exists():
        parser.error("Use a fresh directory to avoid overwriting earlier results.")
    Path("videos.local.json").write_text(
        json.dumps([str(f.resolve()) for f in files]), encoding="utf8"
    )
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(scan, enumerate(files)))
    print("Time", time.perf_counter() - start)
