"""Sound design mix for the 10 s field shot -> audio/mix.wav (48 kHz stereo 16-bit).
Beds (fog field wind, far crows, pylon crackle, sub rumble) + events timed to the picture
(gusts, the crow burst at 5.75 s, his breath when he looks up, the reach, the lamp flicker).
Procedural layers fill what ElevenLabs could not make (quota): drone, swell, scarf, breath, debris.
"""
import wave
from pathlib import Path

import numpy as np
from scipy import signal

ROOT = Path(__file__).resolve().parents[1]
SFX = ROOT / "audio" / "sfx"
OUTW = ROOT / "audio" / "mix.wav"
SR = 48000
DUR = 10.0
N = int(SR * DUR)
T = np.arange(N) / SR

# picture timing (keep in step with build.py)
LOOKUP = (5.15, 6.15)
BIRDS_UP = 5.75
REACH = (7.05, 8.75)
LAMP = [(9.05, 9.13), (9.22, 9.34)]


def load(name):
    w = wave.open(str(SFX / f"{name}.wav"))
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768.0
    if w.getnchannels() > 1:
        a = a.reshape(-1, w.getnchannels()).mean(1)
    return a


def norm(x, rms_db=-20.0):
    r = np.sqrt(np.mean(x ** 2)) + 1e-9
    return x * (10 ** (rms_db / 20) / r)


def db(v):
    return 10 ** (v / 20)


def sos_f(x, kind, f):
    sos = signal.butter(2, np.array(f) / (SR / 2), kind, output="sos")
    return signal.sosfilt(sos, x)


def env(keys):
    ks = np.array(keys, np.float64)
    return np.interp(T, ks[:, 0], ks[:, 1])


def fade(x, a=0.05, b=0.05):
    n = len(x)
    e = np.ones(n)
    na, nb = int(a * SR), int(b * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nb:
        e[-nb:] = np.minimum(e[-nb:], np.linspace(1, 0, nb))
    return x * e


def place(x, t0):
    out = np.zeros(N)
    i0 = int(t0 * SR)
    a = max(0, -i0)
    i0 = max(0, i0)
    seg = x[a: a + N - i0]
    out[i0: i0 + len(seg)] = seg
    return out


def pan(x, p):
    """equal-power pan, p in [-1, 1] (scalar or per-sample)"""
    p = np.clip(p, -1, 1)
    th = (p + 1) * np.pi / 4
    return np.stack([x * np.cos(th), x * np.sin(th)], 1)


def make_ir(sec=2.6, seed=3, damp=3000.0):
    r = np.random.default_rng(seed)
    n = int(sec * SR)
    t = np.arange(n) / SR
    L = r.normal(0, 1, n) * np.exp(-t * 6.9 / sec)
    R = r.normal(0, 1, n) * np.exp(-t * 6.9 / sec)
    L, R = sos_f(L, "low", damp), sos_f(R, "low", damp)
    pre = int(0.025 * SR)
    L = np.concatenate([np.zeros(pre), L])
    R = np.concatenate([np.zeros(pre), R])
    s = np.sqrt(np.sum(L ** 2))
    return L / s, R / s


IRL, IRR = make_ir()


def reverb(st):
    mono = st.mean(1)
    L = signal.fftconvolve(mono, IRL)[:N]
    R = signal.fftconvolve(mono, IRR)[:N]
    return np.stack([L, R], 1)


def noise(n, seed):
    return np.random.default_rng(seed).normal(0, 1, n)


# ---------------------------------------------------------------- procedural layers
def drone():
    x = sos_f(noise(N, 1), "low", 70.0) * 1.0 + sos_f(noise(N, 2), "band", (60.0, 240.0)) * 0.35
    x = norm(x)
    am = 1 + 0.25 * np.sin(2 * np.pi * 0.11 * T + 0.7) + 0.15 * np.sin(2 * np.pi * 0.27 * T + 2.1)
    return x * am


def swell():
    x = norm(sos_f(noise(N, 4), "band", (700.0, 7000.0)))
    hush = sos_f(noise(N, 5), "band", (200.0, 1400.0))
    return x + norm(hush) * 0.5


def scarf():
    r = np.random.default_rng(6)
    f = 11.0 + 3.0 * np.interp(T, np.linspace(0, DUR, 40), r.uniform(-1, 1, 40))
    ph = 2 * np.pi * np.cumsum(f) / SR
    flap = (0.5 + 0.5 * np.sin(ph)) ** 3
    gust = 0.55 + 0.45 * np.interp(T, np.linspace(0, DUR, 14), r.uniform(0, 1, 14))
    x = sos_f(noise(N, 7), "band", (300.0, 2600.0)) * flap * gust
    return norm(x)


def breath(t_in, d_in, t_out, d_out):
    out = np.zeros(N)
    for t0, d, lo, hi, g, sd in ((t_in, d_in, 600.0, 3200.0, 1.0, 8), (t_out, d_out, 300.0, 1800.0, 0.8, 9)):
        n = int(d * SR)
        tt = np.linspace(0, 1, n)
        e = np.sin(np.pi * tt) ** 1.5 * (0.6 + 0.4 * tt if t0 == t_in else 1.0 - 0.3 * tt)
        x = sos_f(noise(n, sd), "band", (lo, hi)) * e
        out += place(norm(x) * g, t0)
    return out


def debris(t0, t1, rate=16.0, seed=10):
    r = np.random.default_rng(seed)
    out = np.zeros(N)
    t = t0
    while t < t1:
        t += r.exponential(1.0 / rate)
        n = int(r.uniform(0.006, 0.03) * SR)
        click = r.normal(0, 1, n) * np.exp(-np.linspace(0, 8, n))
        i = int(t * SR)
        if i + n < N:
            out[i: i + n] += click * r.uniform(0.2, 1.0)
    out = sos_f(out, "band", (180.0, 2400.0))
    return norm(out)


def swish(t0, d, seed):
    n = int(d * SR)
    tt = np.linspace(0, 1, n)
    x = sos_f(noise(n, seed), "band", (900.0, 6500.0)) * np.sin(np.pi * tt) ** 2
    return place(norm(x), t0)


# ---------------------------------------------------------------- the mix
def main():
    st = np.zeros((N, 2))
    wet = np.zeros((N, 2))  # reverb send

    def add(x, gain_db, p=0.0, send=0.0, g_env=None):
        nonlocal st, wet
        y = x * db(gain_db)
        if g_env is not None:
            y = y * g_env
        s = pan(y, p)
        st += s
        if send:
            wet += s * send

    # beds
    amb = norm(load("sf_amb_field"))
    ambb = norm(load("sf_amb_field_b"))
    add(place(amb, 0.0), -9.0, -0.15, 0.1, env([(0, 1.0), (4, 1.0), (8.6, 1.15), (10, 1.1)]))
    add(place(ambb, -0.4), -12.0, 0.25, 0.1)
    add(place(norm(load("sf_crows_far")), 0.0), -15.0, -0.45, 0.6,
        env([(0, 0.15), (3.0, 0.3), (6.0, 0.8), (8.6, 1.0), (10, 1.0)]))
    add(place(norm(load("sf_pylon_hum")), 0.0), -21.0, 0.6, 0.3,
        env([(0, 0.35), (3.5, 0.6), (8.6, 1.0), (10, 1.0)]))
    add(drone(), -17.0, 0.0, 0.0, env([(0, 0.35), (3.0, 0.45), (6.0, 0.8), (8.6, 1.0), (10, 0.95)]))

    # gusts that move the grass (one over the lens at the start, one as the crows rise)
    g = norm(load("sf_gust"))
    add(place(g, 0.5), -10.0, np.interp(T, [0.5, 4.5], [-0.5, 0.4]), 0.15)
    add(place(g, 6.1), -9.0, np.interp(T, [6.1, 10], [0.4, -0.4]), 0.2)

    # the look up: a slow breath in
    add(breath(LOOKUP[0] - 0.05, 0.95, REACH[1] + 0.05, 1.1), -24.0, 0.25, 0.25)
    # crows burst out of the grass and climb to the flock (right -> left)
    cb = norm(load("sf_crows_burst"))
    add(place(fade(cb, 0.01, 0.4), BIRDS_UP - 0.12), -5.0, np.interp(T, [BIRDS_UP, BIRDS_UP + 3.5], [0.25, -0.55]),
        0.35)
    # the reach: grass rustle as the arm lifts, scarf in the wind
    add(swish(REACH[0] - 0.05, 0.7, 21), -23.0, 0.3, 0.1)
    add(scarf(), -27.0, 0.3, 0.05, env([(0, 0.0), (3.0, 0.2), (5.5, 0.7), (8.6, 1.0), (10, 0.9)]))
    # crumbs falling from the world, far away
    add(debris(6.2, 9.9), -27.0, -0.4, 0.9, env([(6.2, 0), (7.0, 1), (10, 1)]))
    # the air swells toward the end of the crane, then hushes
    add(swell(), -26.0, 0.0, 0.5, env([(0, 0), (5.2, 0.0), (8.4, 1.0), (9.0, 0.75), (10, 0.55)]))
    # the lamp on the world flickers
    lf = norm(load("sf_lamp_flicker"))
    for t0, t1 in LAMP:
        seg = lf[: int((t1 - t0 + 0.15) * SR)]
        add(place(fade(seg, 0.003, 0.05), t0 - 0.02), -20.0, -0.35, 0.8)

    st = st + reverb(wet) * 0.9
    # gentle master: high-pass rumble below 25 Hz, soft knee limiter, fades at the cuts
    st = np.stack([sos_f(st[:, 0], "high", 25.0), sos_f(st[:, 1], "high", 25.0)], 1)
    pk = np.max(np.abs(st)) + 1e-9
    st = st / pk * 0.95
    st = np.tanh(st * 1.4) / np.tanh(1.4)
    st *= db(-1.0) / (np.max(np.abs(st)) + 1e-9)
    e = np.ones(N)
    e[: int(0.12 * SR)] = np.linspace(0, 1, int(0.12 * SR))
    e[-int(0.08 * SR):] = np.linspace(1, 0, int(0.08 * SR))
    st *= e[:, None]
    OUTW.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16)
    w = wave.open(str(OUTW), "wb")
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
    w.close()
    rms = 20 * np.log10(np.sqrt(np.mean(st ** 2)) + 1e-9)
    print("wrote", OUTW, "rms dBFS", round(float(rms), 1))


if __name__ == "__main__":
    main()
