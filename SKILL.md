---
name: growtopia-blacky
description: Plan, produce or review Blacky's Growtopia animation, music videos, POV, SFX and thumbnails. Covers GT sprite characters, backgrounds, camera shake, 3D parallax, the 18 fps After the Bell workflow and 24 fps examples. Use for Indonesian requests about animasi Growtopia, MV or GT.
---

# Growtopia animation

## Choose the format for the brief

Before framing a new shot or building a set, check the latest brief and any format already agreed for this project. If the active aspect ratio or output resolution is unclear, ask only for the missing choice and wait before composing, previewing or rendering. When both are missing, ask in one message.

> “Mau anamorphic (sekitar 2,39:1), 4:3, atau 16:9 normal? Resolusinya mau 1080p, 1440p, 4K, atau ukuran lain?”

Keep confirmed settings across revisions and scenes unless the user changes them. Honor custom formats. For anamorphic output, clarify native wide or letterboxed delivery if unspecified. Compose inside the active image and keep effects out of the bars.

Use **18 fps** for After the Bell and similar widescreen music videos. Preserve 24 fps for the existing Refrain and piano workflows and as the default for other animation unless the brief changes it. The 24 ticks per second in the Depth camera are an internal clock. Explicitly set delivery fps, sample the curves at exposure centers and keep audio in seconds.

Start a new story with a fresh cast, environment, blocking, palette and shot plan. The gallery shows specific techniques. Check each shot against its own purpose.

## Before you start

1. Choose references for the task.
   - [Gallery](references/gallery.md) shows the current GT renders and the relevant details to inspect.
   - [Character standard](references/characters.md) covers original GT items, hair registration, expressions, costume layering, shading, feet and hand contact.
   - [Background standard](references/backgrounds.md) covers depth, lighting, negative space, occlusion and perspective.
   - For set design or background revisions, use [Growtopia Background](skills/growtopia-background/SKILL.md) for plate construction, visual examples and camera coverage tests.
   - For visual work, start with the [animation standard](references/blacky-animation-standard.md). Read the [seven-film Daren study](references/daren-local-study.md) for framing, movement, camera shake, 3D parallax, focus, lighting and timing. It takes priority over [earlier camera notes](references/daren-camera.md) and past [Depth rig](scripts/depth18/) settings.
   - The [interactive study](assets/daren/studi-daren.html) compares GT with the reference. Use [the measurements and tools](scripts/daren/) for quantitative checks.
   - For a multi-scene film, read [Sinner’s Voice](references/sinners-voice.md) for the edit, VO, music and assembly. Follow [the character examples](references/sinners-voice-animation.md) for grip, gaze, foot plants and matching poses, and [the set breakdown](references/sinners-voice-backgrounds.md) for foreground wipes, camera projection, lighting and focus. [Production scripts](scripts/sinners-voice/) include offline checks. Its 1440 × 1080, 15 fps timing belongs to this film. Retarget action times and audio cues for new briefs.
   - [Refrain](references/refrain.md) and its [scripts](scripts/refrain/) cover a 24 fps MV production.
   - [Visual references](references/visual-standards.md) and [acting](references/style.md) give more context. Use [the field workflow](references/cinematic.md) only for a 4:3 cinematic brief.
   - See [audio](references/audio.md), [rendering](references/render.md), [thumbnails](references/thumbnail.md) and [archived projects](references/cast-and-projects.md) as needed.
2. **Start from the existing code.** Do not build from zero.
   - Cinematic pipeline: `D:\claude\growtopia-short-field\scripts` (a copy is in [scripts/cinematic/](scripts/cinematic)). It covers avatar export, the Blender scene, film-look post, SFX, mix and encode.
   - 2.5D engine (avatars and items are exported from here): `D:\claude\growtopia-one-more-dawn\scripts`
   - MV fork: `D:\claude\growtopia-fallen-angel-mv\gt2d\scripts`
   - Use [the bundled GT sprites](assets/Growtopia_Extracted_PNG/) relative to this SKILL.md. Resolve item paths in `items_index.json` and animation folders in `06_animated_frames/animation_index.json` from the PNG root. Set `GT_PNG` to its absolute path when copying scripts outside this skill. Run `python -B scripts/check_assets.py` from the skill directory to check the installation.
3. **Get approval early.** Send a character sheet and one test frame before building shots.

## Hard rules (summary)

**Look**
- The field style uses 4:3, fog, grain, a muted grade, one warm or red accent, foreground occlusion, a slow camera, shallow DOF.
- Sets are built from Growtopia sprites and blocks: grass cards, block cubes, item props.
- Characters are real Growtopia avatars dressed in real game items, shown as flat sprites for the MV or thin voxel slabs in the field workflow. Never custom-modelled 3D or anime characters.
- "Make it your own" means mixing, recolouring and editing game items, not modelling new ones.
- The subject must read. In tall grass the avatar stands about waist-deep, never buried to the chin.

**Characters**
- Use native GT eyes, mouths, arm sprites and clothing. Verify the hairline, temples and pupils at native size. Rotate headwear and both hair layers around the head pivot.
- Keep shoes and contact shadows on the supporting surface through the entire camera move.
- Held items sit in the hand at the end of the arm, never on the chest.
- Layer arms by the direction the avatar faces. Facing left, place the screen-left arm and hand behind the torso and the right arm in front. Facing right, place the screen-right arm and hand behind the torso and the left arm in front.
- Shoes sit behind the pants or skirt.
- Characters never clip into each other. Run the overlap scan before rendering.

**Faces**
- No red-pupil fanged face and no fang mouth.
- Show anger with half-lidded eyes and a frown.
- Faces should not be too cute.

**Shots**
- Track a readable point in the finished composite. For a drifting portrait, compare the length of the eye path to its net travel. Start with one motivated move and settle before the reaction. Adjust handheld amplitude per shot, including zero. Keep brief contact impulses separate.
- Check the light source, lit surface and shadow separately. Cut on a change of attention or a visible consequence. Let individual layers finish moving after the camera settles.
- Use perspective on GT sprite planes. Check near occlusion against far landmarks without particles. Draw screen overlays after focus and shutter effects.
- Treat the camera in **Jackpot GT · Rush** as a **bad example**. Never reuse its camera tracks, edit rhythm or stacked roll, zoom and shake. Read [Action and first-person camera](references/action-camera.md) before planning action, POV or camera revisions.
- Establish direction, keep a clear target and let the actor accelerate into contact. Hold the horizon steady. Use a single motivated camera move and let it settle for the reaction.
- Keep slot bounces local to the reels. Reserve a brief directional kick for a decisive hit when needed. Show changes in wind through the subject and environment first.

**Format**
- Use the agreed resolution and aspect ratio. At 1080p, 4:3 uses 1440 × 1080 and normal 16:9 uses 1920 × 1080. Use the frame rate chosen above throughout production and delivery.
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
- When a piece or revision is ready, show the result and ask “Mau langsung di-push ke Git atau ada yang mau diperbaiki dulu?” Wait for the choice before pushing. If revisions are requested, show the updated result and ask again. Honor an explicit push decision for that version.
- During long renders, post short status lines. "info" means: report render progress.

## Secrets

- The ElevenLabs API key lives in `.env` files only.
- Never print, commit, pack or push it, or any user email.
