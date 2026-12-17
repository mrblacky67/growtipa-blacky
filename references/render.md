# Machine, pipeline, render

## Machine
- **Blender 5.3:** the Steam install at `D:\steam\steamapps\common\Blender\blender.exe`.
  - It is not on PATH. Run it headless with `-b -P`, because the Blender MCP server usually fails to connect.
- **GPU:** RTX 5060 Laptop. Headless Eevee uses the NVIDIA card.
  - Speed is about 115 frames/min.
  - Power is capped at 55 W unless the laptop is in performance mode.
- **Eevee cost is mostly shadows.** Keep point-light shadows off and `shadow_step_count` at 2.
- **Work under `D:\claude`, one subfolder per project. Never on drive C.**

## Pipeline (cinematic standard)
- See [cinematic.md](cinematic.md) for the full recipe. The short version:
  - `export_assets.py`: export the avatar parts and item sprites.
  - `build.py`: build the Blender scene. Use `--test` for sheets and `--frames 1:240` for the full render.
  - `post.py`: the film look.
  - `sfx.py` and `mix.py`: sound.
  - `encode.py`: the mp4.
- **Speed:** test frames at 50% and 16 samples take about 2 to 5 s. Full quality (1440x1080, 64 samples) takes about 3 to 16 s per frame.
- Run the full render in the background and grade the finished frames while it runs.

## Pipeline (2.5D engine)
- `produce.py` runs:
  - export3d
  - 2 Blender workers (film_transparent)
  - composite
  - `out/shots/<shot>.mp4`
  - concat
  - mux
- It skips shot mp4s that already exist. To re-render a shot, delete its mp4.
- **Always pass the audio**, for example `--audio ../../audio/song.wav --name <name>`. Without it, produce.py tries mix.py and fails.
- **Bash resets the working directory on every call.** Start each command with `cd .../gt2d/scripts && FILM=mvfilm ../../.venv/Scripts/python ...`.
- **Fog in stills:** volumetric fog leaks into alpha. For cut-out stills, use `S.look.update(fog=0.0, sun_vol=0.0)`.
- **Large files:** previews to send must be under 30 MB. Use a 2-pass 720p encode.
- **Deletes:** use Python `unlink` or `shutil` on absolute paths. Never use wildcard `rm` on relative paths.

## Local vs Colab
- Ask before every full render whether to use the laptop or Colab.
  - Blacky has Google AI Ultra.
  - For the fallen angel MV they said: "full render lokal di laptop aja". Recommend the laptop.
- **Colab is a hassle ("ribet").**
  - The VM gets replaced mid-render and each run needs fresh Drive consent.
  - The user clicks the OAuth consent.
- **If Colab is used:**
  - `pack_colab.py` builds a zip and notebook. Upload them to MyDrive and run on a G4 GPU (L4 as fallback; never A100/H100 for EEVEE).
  - Register the NVIDIA EGL vendor json, or Blender silently renders on the CPU.
  - When G4 is unavailable, split the shot ranges between the laptop and Colab.
- **Never lower quality for speed.** Blacky: "kalo bikin quality jelek gausah".
