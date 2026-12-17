"""Graded frames + mix -> out/field_shot.mp4 (1440x1080 4:3, 24 fps, H.264 crf 14, AAC 256k)."""
import subprocess
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
FF = imageio_ffmpeg.get_ffmpeg_exe()
G = ROOT / "frames_graded"
OUT = ROOT / "out" / "field_shot.mp4"
OUT.parent.mkdir(parents=True, exist_ok=True)
n = len(list(G.glob("g*.png")))
assert n == 240, f"{n} graded frames, expected 240"
subprocess.run([
    FF, "-y", "-loglevel", "error", "-framerate", "24", "-i", str(G / "g%04d.png"),
    "-i", str(ROOT / "audio" / "mix.wav"),
    "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-tune", "grain",
    "-x264-params", "colorprim=bt709:transfer=bt709:colormatrix=bt709",
    "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(OUT)], check=True)
print("wrote", OUT, round(OUT.stat().st_size / 1e6, 1), "MB")
