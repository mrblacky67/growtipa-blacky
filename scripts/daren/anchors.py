"""Motion of visually checked landmarks. Coordinates in the 480x270 preview space."""

from collections import defaultdict

import cv2 as cv
import numpy as np
from readout import DATA, read, source

# id, start frame inclusive, stop frame inclusive, (name, x,y, width, height, search x/y)
cases = [
    (
        1,
        3846,
        3864,
        [
            ("pole", 149, 131, 39, 80, 89, 32),
            ("nose", 209, 131, 33, 33, 23, 15),
            ("ear", 327, 94, 49, 61, 40, 20),
        ],
    ),
    (
        2,
        435,
        473,
        [
            ("HUD", 368, 37, 48, 44, 8, 8),
            ("subject", 237, 114, 27, 92, 32, 23),
            ("building", 183, 92, 44, 27, 39, 26),
        ],
    ),
    (
        0,
        597,
        631,
        [
            ("eye", 196, 109, 33, 31, 28, 20),
            ("bubble", 309, 83, 74, 44, 86, 20),
            ("small", 343, 16, 58, 56, 54, 20),
        ],
    ),
    (
        3,
        2356,
        2422,
        [
            ("eye", 354, 58, 26, 25, 22, 19),
            ("cheek", 338, 81, 45, 35, 25, 20),
            ("title", 61, 94, 31, 72, 13, 9),
        ],
    ),
    (
        7,
        514,
        553,
        [
            ("eye", 324, 106, 37, 33, 24, 19),
            ("cheek", 366, 138, 56, 55, 24, 19),
            ("pin", 385, 87, 63, 68, 24, 18),
        ],
    ),
    (
        8,
        514,
        553,
        [
            ("eye", 324, 106, 37, 33, 24, 19),
            ("cheek", 366, 138, 56, 55, 24, 19),
            ("pin", 385, 87, 63, 68, 24, 18),
        ],
    ),
    (
        3,
        2292,
        2350,
        [
            ("body", 323, 168, 30, 62, 24, 20),
            ("meteor", 210, 48, 25, 26, 47, 41),
            ("grid", 18, 80, 30, 95, 12, 14),
        ],
    ),
    (6, 2187, 2225, [("window", 114, 49, 34, 24, 22, 20)]),
]


def grab(i, f, e, w=960):
    cap = read(i)
    cap.set(1, f)
    for idx in range(f, e + 1):
        ok, frame = cap.read()
        if not ok:
            break
        yield cv.resize(frame, (w, w * 9 // 16), interpolation=cv.INTER_AREA)
    cap.release()


def shift(mat, x, y):
    def sub(a, b, c):
        return 0.5 * (a - c) / (a + c - 2 * b) if a + c - 2 * b < -0.00001 else 0.0

    return (
        sub(mat[y, x - 1], mat[y, x], mat[y, x + 1])
        if 0 < x < mat.shape[1] - 1
        else 0.0,
        sub(mat[y - 1, x], mat[y, x], mat[y + 1, x])
        if 0 < y < mat.shape[0] - 1
        else 0.0,
    )


def measure(case):
    i, f, e, rois = case
    fps = source(i)["fps"]
    tracks = defaultdict(list)
    for j, im in enumerate(grab(i, f, e)):
        im = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
        if not j:
            orig = im.copy()
        for label, X, Y, W, H, R, S in rois:
            x, y, w, h, r, s = [z * 2 for z in (X, Y, W, H, R, S)]
            a, b = max(0, x - r), max(0, y - s)
            mat = cv.matchTemplate(
                im[b : y + h + s, a : x + w + r],
                orig[y : y + h, x : x + w],
                cv.TM_CCOEFF_NORMED,
            )
            _, score, _, (px, py) = cv.minMaxLoc(mat)
            dx, dy = shift(mat, px, py)
            tracks[label].append(
                [
                    f + j,
                    (f + j) / fps,
                    (px + a - x + dx) / 2,
                    (py + b - y + dy) / 2,
                    score,
                ]
            )
    print(i, f, e)
    for k, rows in tracks.items():
        arr = np.array(rows)
        good = arr[arr[:, 4] > 0.73]
        diff = arr[:, 2:4]
        step = round(fps / 6)
        det = np.linalg.norm(diff[step:] - diff[:-step], axis=1)
        take = det[(arr[:-step, 4] > 0.73) & (arr[step:, 4] > 0.73)]
        print(
            k,
            "minscore %.2f" % arr[:, 4].min(),
            "pass",
            len(good),
            "end",
            arr[-1, 2:].round(2),
            "xrange",
            good[:, 2].min().round(1),
            good[:, 2].max().round(1),
            "med-step",
            np.median(take).round(2) if len(take) else None,
        )
        np.savetxt(
            f"anchor{i}-{f}-{k}.csv",
            arr,
            delimiter=",",
            header="frame,t,dx480,dy480,NCC",
            comments="",
            fmt="%.5f",
        )


if __name__ == "__main__":
    for case in cases:
        if (DATA / f"source{case[0]}.json").exists():
            measure(case)
