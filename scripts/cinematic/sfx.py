"""SFX for the field shot (48 kHz mono wav in audio/sfx), made with ElevenLabs Sound Effects.
No music and no pitched drops. The API key is read from One More Dawn's .env and never printed.
"""
import json
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio" / "sfx"
OUT.mkdir(parents=True, exist_ok=True)
ENV = Path(r"D:\claude\growtopia-one-more-dawn\.env")
FF = imageio_ffmpeg.get_ffmpeg_exe()

GEN = {
    "sf_amb_field": ("wide open grass field in thick fog, soft steady wind through tall grass, gentle rustling, "
                     "quiet and lonely, no birds, no music", 11.0),
    "sf_amb_field_b": ("tall meadow grass swaying in a cold breeze, soft continuous rustle, misty morning, "
                       "very calm, no birds, no music", 11.0),
    "sf_gust": ("a gentle wind gust sweeping across a field of tall grass, rustling swell then fading away", 4.0),
    "sf_crows_burst": ("a flock of crows suddenly taking off from tall grass, many wings flapping hard, "
                       "a few crow caws, rising up and away", 4.0),
    "sf_crows_far": ("distant crows circling high in a foggy sky, occasional far caws and wing flutters, "
                     "sparse and open, no music", 10.0),
    "sf_pylon_hum": ("high voltage power lines softly crackling in wet fog, faint electrical buzz, distant, "
                     "no music", 10.0),
    "sf_lamp_flicker": ("an old street lamp flickering, short electrical buzzes and small relay clicks, "
                        "slightly distant", 1.6),
    "sf_debris": ("small clumps of dirt and pebbles crumbling and falling through the air, soft distant trickle", 4.0),
    "sf_drone": ("deep dark cinematic sub rumble, slow airy swelling low drone, vast and ominous, "
                 "no melody, no music", 10.0),
    "sf_swell": ("soft breathy cinematic air swell rising slowly into a hush, emotional, no melody, "
                 "no tones, no music", 6.0),
    "sf_scarf": ("a wool scarf fluttering in steady wind, soft cloth flapping close to the microphone", 5.0),
    "sf_breath": ("a young man taking one slow quiet breath in and softly exhaling, close and intimate", 2.0),
    "sf_grass_step": ("someone shifting their weight in tall dry grass, soft rustle and crunch, close", 1.5),
}


def to_wav(src, dst):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(src), "-ar", "48000", "-ac", "1", str(dst)], check=True)


def main():
    key = [l.split("=", 1)[1].strip() for l in ENV.read_text().splitlines() if l.startswith("ELEVENLABS_API_KEY")][0]
    only = set(sys.argv[1:])
    ok, bad = 0, []
    for name, (prompt, dur) in GEN.items():
        if only and name not in only:
            continue
        dst = OUT / f"{name}.wav"
        if dst.exists():
            continue
        req = urllib.request.Request(
            "https://api.elevenlabs.io/v1/sound-generation",
            data=json.dumps({"text": prompt, "duration_seconds": dur, "prompt_influence": 0.5}).encode(),
            headers={"xi-api-key": key, "Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                body = r.read()
        except urllib.error.HTTPError as e:
            bad.append((name, e.code, e.read()[:160]))
            if e.code in (401, 403):
                break
            continue
        mp3 = OUT / f"{name}.mp3"
        mp3.write_bytes(body)
        to_wav(mp3, dst)
        mp3.unlink()
        ok += 1
        print("generated", name, flush=True)
    print("generated", ok, "failed", len(bad))
    for b in bad:
        print("FAILED", *b)


if __name__ == "__main__":
    main()
