---
name: growtopia-blacky
description: Make Growtopia animated films, music videos and YouTube thumbnails the way Blacky wants them. Covers the cinematic 4:3 film look with real Growtopia avatars in 3D sprite sets (the default since 2026-12-18), the single-screen 16:9 Refrain MV workflow, character acting rules, lighting, camera, SFX and mixing, rendering and thumbnails. Use for any new or revised Growtopia animation, short, MV, SFX pass or thumbnail.
---

# Growtopia animation (Blacky's rules)

These rules come from feedback on four finished projects:
- **The Last Seed** (3D voxel, 60 fps)
- **One More Dawn** (2.5D, 30 fps, about 7 minutes)
- **Angel With A Shotgun** (fallen angel MV, 2.5D, 30 fps, 3:12)
- **The field shot** (10 s cinematic test, 4:3, 24 fps): the first piece in the new standard

Every rule below was a correction. Breaking one costs a re-render.

## Choose the format for this brief

All new animation, including tests and revisions, runs at **24 fps**. For a widescreen MV or a brief like Midnight Heist, use one 1920 × 1080 image and the [Refrain workflow](references/refrain.md). Read its [working example](scripts/refrain/) for rigging, grounding, lighting, moving particles and audio. Use the current brief for aspect ratio and staging. Keep the field workflow for cinematic 4:3 shorts.

## Cinematic shorts

On 2026-12-18 Blacky scrapped the old look ("animasi lama mah gausah itu jelek kita scrap aja kita buat baru"). For a field-style short, start from [references/cinematic.md](references/cinematic.md):
- a 4:3 film look at 1440x1080, 24 fps
- real Growtopia avatars as voxel slabs in real-feeling 3D sets made of Growtopia sprites and blocks
- fog, foreground occlusion, a slow camera with rack focus
- a muted grade with grain and halation
- surreal, melancholy ideas

The references behind it are Ashita_Field, TvQPouaHNik, Walsii, a film-look tutorial, Tamino "Raven", palekirill and orangepeelP67. The 2.5D notes below still hold for revising the old films, and the character, face, sound and secret rules hold for everything.

## Before you start

1. **Read the references that apply:**
   - [references/cinematic.md](references/cinematic.md): the current standard, its references, and the Blender, post and sound recipe from the field shot. Read this first.
   - [references/visual-standards.md](references/visual-standards.md): visual benchmarks for color, staging, character variety and surrealism, with timestamps and shot checks
   - [references/style.md](references/style.md): characters, acting, camera, and the old 2.5D look
   - [references/audio.md](references/audio.md): SFX, beds, mixing
   - [references/render.md](references/render.md): machine, pipeline, local vs Colab
   - [references/thumbnail.md](references/thumbnail.md): thumbnails, titles, descriptions
   - [references/gallery.md](references/gallery.md): every reference image Blacky sent, the YouTube reference frames and the approved results, in `assets/`. Open the matching image before you start.
   - [references/cast-and-projects.md](references/cast-and-projects.md): cast item lists, stories and the workflow from all three finished projects
2. **Start from the existing code.** Do not build from zero.
   - Cinematic pipeline: `D:\claude\growtopia-short-field\scripts` (a copy is in [scripts/cinematic/](scripts/cinematic)). It covers avatar export, the Blender scene, film-look post, SFX, mix and encode.
   - 2.5D engine (avatars and items are exported from here): `D:\claude\growtopia-one-more-dawn\scripts`
   - MV fork: `D:\claude\growtopia-fallen-angel-mv\gt2d\scripts`
   - Assets: `D:\edit\asset\Growtopia_Extracted_PNG`
3. **Get approval early.** Send a character sheet and one test frame before building shots.

## Hard rules (summary)

**Look**
- The field style uses 4:3, fog, grain, a muted grade, one warm or red accent, foreground occlusion, a slow camera, shallow DOF.
- Sets are built from Growtopia sprites and blocks: grass cards, block cubes, item props.
- Characters are real Growtopia avatars dressed in real game items, shown as flat sprites for the MV or thin voxel slabs in the field workflow. Never custom-modelled 3D or anime characters.
- "Make it your own" means mixing, recolouring and editing game items, not modelling new ones.
- The subject must read. In tall grass the avatar stands about waist-deep, never buried to the chin.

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
- Treat the camera in **Jackpot GT · Rush** as a **bad example**. Never reuse its camera tracks, edit rhythm or stacked roll, zoom and shake. Read [Action and first-person camera](references/action-camera.md) before planning action, POV or camera revisions.
- Establish direction, keep a clear target and let the actor accelerate into contact. Hold the horizon steady. Use a single motivated camera move and let it settle for the reaction.
- Keep slot bounces local to the reels. Reserve a brief directional kick for a decisive hit when needed. Show changes in wind through the subject and environment first.

**Format**
- Render shorts at 1440x1080 for 4:3 and MVs at 1920x1080 for 16:9. Use 24 fps throughout.
- No text or titles on the video.
- Thumbnails without text.
- Files sent to Blacky must be under 30 MB. Send a small copy next to the master.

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
