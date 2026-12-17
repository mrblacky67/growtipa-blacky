---
name: growtopia-blacky
description: Make Growtopia animated films, music videos and YouTube thumbnails the way Blacky wants them. Covers the 2.5D sprite look with real Growtopia avatars, character acting rules, lighting, camera, SFX and mixing, rendering and thumbnails. Use for any new or revised Growtopia animation, MV, SFX pass or thumbnail.
---

# Growtopia animation (Blacky's rules)

These rules come from feedback on three finished projects:
- **The Last Seed** (3D voxel, 60 fps)
- **One More Dawn** (2.5D, 30 fps, about 7 minutes)
- **Angel With A Shotgun** (fallen angel MV, 2.5D, 30 fps, 3:12)

Every rule below was a correction. Breaking one costs a re-render.

## Before you start

1. **Read the references that apply:**
   - [references/style.md](references/style.md): look, characters, acting, camera
   - [references/visual-standards.md](references/visual-standards.md): visual benchmarks for color, staging, character variety and surrealism
   - [references/audio.md](references/audio.md): SFX, beds, mixing
   - [references/render.md](references/render.md): machine, pipeline, local vs Colab
   - [references/thumbnail.md](references/thumbnail.md): thumbnails, titles, descriptions
   - [references/gallery.md](references/gallery.md): every reference image Blacky sent, the YouTube reference frames and the approved results, in `assets/`. Open the matching image before you start.
   - [references/cast-and-projects.md](references/cast-and-projects.md): cast item lists, stories and the workflow from all three finished projects
2. **Start from the existing 2.5D engine.** Do not build a new one.
   - Engine: `D:\claude\growtopia-one-more-dawn\scripts`
   - MV fork: `D:\claude\growtopia-fallen-angel-mv\gt2d\scripts`
   - Assets: `D:\edit\asset\Growtopia_Extracted_PNG`
3. **Get approval early.** Send a character sheet and one test frame before building shots.

## Hard rules (summary)

**Look**
- Growtopia 2D only: flat game sprites on parallax depth layers.
- Characters are real Growtopia avatars dressed in real game items. Never custom 3D or anime characters.
- "Make it your own" means mixing, recolouring and editing game items, not modelling new ones.

**Characters**
- Held items sit in the hand at the end of the arm, never on the chest.
- Both arms hang in front of the torso.
- Shoes sit behind the pants or skirt.
- Characters never clip into each other. Run the overlap scan before rendering.

**Faces**
- No red-pupil fanged face and no fang mouth.
- Show anger with half-lidded eyes and a frown.
- Faces should not be too cute.

**Shots**
- Vary the coverage: close-up, medium and wide, with unique angles.
- Use strong camera shake in fights.
- In flight, use gusty, windy camera buffet.

**Format**
- 30 fps, 1080p.
- No text or titles on the video.
- Thumbnails without text.

**Sound**
- Every film or MV gets SFX and ambience beds, never the song alone.
- No pitched "tuing" water-drop sounds.

**Rendering**
- Never lower quality to go faster.
- Ask before a full render whether to render locally or on Colab. Default to the laptop.

**Talking to Blacky**
- Reply in Indonesian.
- During long renders, post short status lines. "info" means: report render progress.

## Secrets

- The ElevenLabs API key lives in `.env` files only.
- Never print, commit, pack or push it, or any user email.
