import numpy as np
from readout import DATA, data, source


def travel(x):
    # Compose reliable translations/rotations/scales over the same 1/6-second baseline.
    s = 1 + 0j
    pos = 0j
    for a, b, z, r in zip(x.dx, x.dy, x.scale, x.roll):
        f = z * np.exp(1j * np.radians(r))
        pos = f * pos + complex(a, b)
        s *= f
    return abs(pos) / 4.8, abs(np.angle(s, deg=True)), abs(100 * np.log(abs(s)))


def window(i, start=0, end=9999):
    src = source(i)
    fps = src["fps"]
    raw = data(i)
    rows = raw[(raw.t >= start) & (raw.t < end)]
    k = round(fps / 6)
    good = rows.reliable.astype(bool)
    # Restrict the centre measurement to a mostly coherent frame. Reject long static cards and dramatic cuts in the aggregate separately.
    changes = np.array(
        [
            travel(rows[j + 1 : j + k + 1])
            for j in range(len(rows) - k)
            if np.all(good[j + 1 : j + k + 1]) and rows.p95[j] - rows.p05[j] > 32
        ]
    )
    if len(changes) < 3:
        return
    speed, roll, z = changes.T
    out = [
        len(speed),
        len(rows) - k,
        100 * len(speed) / (len(rows) - k),
        *np.percentile(speed, [50, 90]),
        *np.percentile(roll, [50, 90]),
        *np.percentile(z, [50, 90]),
        100 * np.mean(speed < 0.15),
    ]
    return [round(float(y), 3) for y in out]


if __name__ == "__main__":
    for i in range(9):
        if (DATA / f"source{i}.json").exists():
            print(i, source(i)["name"], window(i))
    for a, b in [
        (0, 34),
        (1, 5.7),
        (9, 14),
        (14.6, 17.1),
        (18.5, 22),
        (22, 24.7),
        (26, 28.4),
        (28.5, 30.85),
    ]:
        print("range", a, b)
        for i in [3, 7, 8]:
            if not (DATA / f"source{i}.json").exists():
                continue
            add = 50 if i == 3 else 0
            print(i, window(i, a + add, b + add))
