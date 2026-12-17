import cv2 as cv
import numpy as np
from anchors import grab, shift

labels = [
    ("near", 832, 395, 95, 80),
    ("far", 716, 310, 71, 80),
    ("left", 45, 310, 63, 64),
]


def locate(im, ref, roi, prev):
    tag, x, y, w, h = roi
    cx, cy, s0 = prev
    scores = []
    for s in np.arange(max(0.5, s0 - 0.065), min(1.03, s0 + 0.07), 0.005):
        a = cv.resize(
            ref[y : y + h, x : x + w], None, fx=s, fy=s, interpolation=cv.INTER_AREA
        )
        hh, ww = a.shape
        x0, y0 = int(cx) - 12, int(cy) - 12
        sl = im[y0 : y0 + hh + 24, x0 : x0 + ww + 24]
        mat = cv.matchTemplate(sl, a, cv.TM_CCOEFF_NORMED)
        _, score, _, (px, py) = cv.minMaxLoc(mat)
        dx, dy = shift(mat, px, py)
        scores.append((score, x0 + px + dx, y0 + py + dy, s))
    return max(scores)


if __name__ == "__main__":
    out = []
    for k, img in enumerate(grab(1, 6204, 6237, w=960)):
        img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
        if k == 0:
            ref = img.copy()
            locs = [[x, y, 1.0] for _, x, y, w, h in labels]
        row = [6204 + k]
        for j, roi in enumerate(labels):
            score, x1, y1, s = locate(img, ref, roi, locs[j])
            locs[j] = (x1, y1, s)
            name, x, y, w, h = roi
            row.extend((x1 - x, y1 - y, s, score))
        out.append(row)
    a = np.array(out)
    np.savetxt(
        "skyline.csv",
        a,
        delimiter=",",
        header="frame,"
        + ",".join(
            x[0] + "_" + k for x in labels for k in ["x960", "y960", "scale", "ncc"]
        ),
        comments="",
        fmt="%.5f",
    )
    print(a[::6].round(2))
    print("end", a[-1].round(2))
    print("ncc", a[:, 4::4].min(axis=0))
