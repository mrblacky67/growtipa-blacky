# Cinematic standard (the default from 2026-12-18)

On 2026-12-18 Blacky scrapped the old look: "animasi lama mah gausah itu jelek kita scrap aja kita buat baru". The 2.5D parallax films (One More Dawn, the Angel With A Shotgun MV) stay as they are, but **every new Growtopia piece starts from this standard**. The goal is an "Oscar short film" feel, not a game cutscene.

The first piece made to this standard is a 10-second single take, "the field shot". It lives in `D:\claude\growtopia-short-field`, and its scripts are copied into [`scripts/cinematic/`](../scripts/cinematic). Frames from it are in `assets/cinematic/results/`.

## The references and what each one teaches

Blacky said to study these "sampe masuk ke otak lu" (until they are in your head). Watch them at the links; their frames are not republished here. Frame sheets made while studying them are kept privately in `D:\claude\growtopia-short-field\refs`. [visual-standards.md](visual-standards.md) adds timestamps, more references and shot checks.

| Reference | What it is | Take from it |
|---|---|---|
| **Ashita_Field**, https://streamable.com/v82gik (the main one: "harus kaya gini pokonya") | A voxel Growtopia avatar waist-deep in a painterly grass field, with power pylons and wires, in a mint haze | 4:3 frame, grain, a slow camera, an extreme close-up with bokeh, foreground grass covering the subject. Blacky asked to study it again for character placement, grain, colour, shading, shadow and lighting. |
| **TvQPouaHNik**, https://www.youtube.com/watch?v=TvQPouaHNik | A Growtopia voxel film | Still the bar for acting, held items and a dynamic camera (sheets in `assets/youtube-refs/`) |
| **Walsii**, https://www.youtube.com/@Walsiiiii (Blacky: "keren keren gw mau visualnya kaya gini") | Short 4:3 animated pieces | Dreamy blur and bloom, one or two colour palettes per piece (amber, deep blue, red on cream, black and white), heavy grain, glitches, minimal type. |
| **676Yn7cabx4**, https://www.youtube.com/watch?v=676Yn7cabx4 (Blacky: "gw mau animasi kita begini nanti warnanya") | A film-look grading tutorial | The colour: a warm amber or teal-green muted grade, soft halation, lifted blacks, small red accents, wide-angle interiors. |
| **Tamino "Raven"**, https://vimeo.com/1228697751 (dir. Thibaut Grevet) | A live-action music video | Long-exposure motion blur, a saturated red coat with yellow accents against dark silhouettes, a pink flower path, forest trunks, a burning match. |
| **palekirill**, https://x.com/palekirill/status/2133598383545663759 (Blacky: "coba buat sueralis gini") | "how the road home sounds": a Soviet panel block floating over a snowy field, its underside made of pink and blue floral fabric, intercut with white bellflowers swaying in mountain fog | The surreal idea: an impossible object in an ordinary place. 4:3, pastel, foggy, quiet. |
| **orangepeelP67**, https://x.com/orangepeelP67/status/2133268308715782634 | Game art direction stills | Foggy brick towers, pigeon flocks streaming and spiralling in a light shaft, a lone figure in golden leaves inside a giant grid room. |

## The look

- **Frame:** 4:3 at 1440x1080, 24 fps. Prefer single long takes or very few cuts.
- **Characters:**
  - Real Growtopia avatars built from item sprites, extruded into thin voxel slabs so they catch real light and shadow.
  - Never custom-modelled or anime characters.
  - The acting rules still apply: items in hand, arms in front, shoes behind, no clipping, the face rules.
- **Sets:** real-feeling 3D spaces made from Growtopia sprites and blocks: thousands of grass and flower cards, block cubes, and fog that eats the distance.
- **Placement:**
  - The subject is either small in a vast space or in an extreme close-up, off-centre, with plenty of negative space.
  - Foreground grass, flowers or leaves partly cover the subject, out of focus.
  - The subject must still read. In a field, the avatar stands about waist-deep, never buried to the chin.
- **Light:**
  - Soft overcast or backlit volumetric fog, with god rays where the light breaks around an object.
  - Bloom and halation on highlights.
  - One warm practical light or one colour accent (red or orange) in a muted scene. In the field shot that is the red scarf and the lamp on the floating world.
- **Grade:**
  - Muted, olive greens, lifted mint blacks, warm mids, and a warm halation glow around highlights.
  - Film grain, vignette, slight gate weave, a soft lens, a little chromatic aberration at the edges.
- **Camera:**
  - Slow and contemplative: drift, crane, rack focus. Shallow depth of field (f/1.4 opening up to about f/3.4).
  - Small handheld wobble and a slight dutch angle.
  - Motion blur on, and long-exposure blur for dreamlike moments.
- **Surreal ideas:**
  - An impossible object in an ordinary place, such as a torn-out Growtopia world floating over a field with roots hanging below.
  - Flocks spiralling in a light shaft.
  - A lone figure in a giant space.
- **Mood:** melancholy and quiet. Nature keeps moving: wind in the grass, petals, birds, falling crumbs.
- **Text:** none on screen unless asked.

## Recipe: how the field shot was built

The shot is one Blender scene built from a script (`build.py`) and rendered headless with Eevee:

```
blender -b --factory-startup -P build.py -- --test 1,100,175,240 --pct 50 --samples 16
blender -b --factory-startup -P build.py -- --frames 1:240 --pct 100 --samples 64
```

### The avatar

`export_assets.py` exports the avatar from the 2.5D engine as separate part images. Each part is mirrored to face left, and `meta.json` holds the pivot positions. The parts are:
- `char_head_{neutral,neutral_blink,lookup,lookup_blink}`
- `char_torso` (feet, pants, shirt)
- `char_scarf`
- `char_arm_f` and `char_arm_b`, on 128 px canvases with the shoulder at the centre

`build.py` then builds the avatar:
- Each part becomes a voxel slab (`voxel_mesh`, a few pixels thick) on a rig: a root, the torso, a head pivot at the neck, and arm pivots at the shoulders in front of the torso.
- The four head slabs are toggled with `hide_render` for blinks and the look-up.
- Positive Y rotation lifts the head of a left-facing avatar and swings the front arm forward.
- **Scale:** one pixel is 1/32 m, so the avatar is 1 m tall and the neck is at 0.5 m. Size the grass for that: field grass is about 0.35 to 1 m, and lower right around the subject.
- **Arm reach:** Growtopia arms are short. A reach reads best at about 108° forward. Higher, the hand covers the face.
- The scarf tail is a 14-segment pixel ribbon whose vertices are set every frame, with a travelling wave in the wind.

### The grass field

- About 25,000 camera-facing cards (±0.55 rad yaw, 75% of them) use an 8-cell atlas made from game items:
  - Grass, plus a dry recolour
  - Wheat, plus a green recolour
  - Daisy
  - Happy Flower Grass
  - Seaweed recoloured as blades
  - Straw blades
- There are four distance bands with growing card size, so the far field still reads as texture.
- Per-corner colour jitter and root darkening come from `tint` and `ao` attributes.
- **Wind:** two Displace modifiers on a `sway` vertex group (the top vertices only): a slow gust (CLOUDS, size 3.2) and a quick flutter (size 0.45). Their texture coordinates come from two empties that the frame handler moves.
- **Keep the subject visible:**
  - **Sight-line lanes:** from 12 samples of the camera path toward the subject's chest, cap every card under the line. The lane width must include the card's half-width (`pw/2`) plus the sway margin. Without that, wide tufts whose centres sit outside the lane still cover the subject.
  - Thin the cards near the lens by about 78% and keep most of them under the eye line, but let a few cross it as soft foreground.
  - Cap the cards within about 1.3 m of the subject at waist height.

### Fog: what works in Eevee

- **Do not use a world volume.** It puts a grey veil over the whole foreground and dims every surface.
- Use **volume boxes** instead, with density = base × exp(−z / falloff) × (1 + noise):
  - **Haze:** a tall, thin box (base 0.003, falloff 90 m) that eats the distance.
  - **Mist:** a low box (base 0.016, falloff 2.2 m, noisy) lying on the grass.
- **Eevee volumes do not scatter sky light**, so fog lit only by the sun goes black. Give each box an emission of density × colour, using a mint grey such as (0.47, 0.56, 0.55) for the haze.
- **The sun** sits behind the floating object (backlight) with `volume_factor` about 2. Higher whitens everything.
- Leave volumetric shadows off. Rays still read at the object's edges, and the frame stays bright.
- Volumetrics: tile size 4, 96 samples, end distance 420.
- **Fill light:** an area light of about 140 W from the camera side, aimed at the subject, with no shadow and `volume_factor` 0. Otherwise the subject is a dark silhouette.
- **A volume-only material** renders as a black solid when its volume link is removed. Hide the box with `hide_render` instead.

### The floating world

- An ellipse of block cubes with layers: grass-topped dirt (the item icon), dirt, cave dirt, rock and bedrock.
- On top: a 5×3×3 brick house with windows, a door and a chimney, a streetlamp (a warm emissive practical with a point light that flickers), a cherry tree, Main Door, a sign and fences.
- Below: root cards (Seaweed mirrored, flipped and recoloured brown), crumbs falling, and debris cubes bobbing.
- Tilt it about 20° so its top faces the camera.
- For items whose native sheet cell is cropped or missing a top, use the full item icon from `02_items_all` instead.

### Particles

Each particle system is one mesh of camera-facing quads, updated every frame by the handler:
- 150 crows circling plus 26 bursting out of the grass. The wing flap flips the card vertically.
- Pink and white petals (small, few, with only a little emission).
- Light motes.
- Crumbs falling from the floating world.

### The camera

- Everything is driven from `bpy.app.handlers.frame_change_pre`, with t = (frame + subframe − 1) / 24 so motion blur works.
- Position and aim come from Catmull-Rom keys.
- Rotation = to_track_quat × a *local* Euler wobble and dutch. A world-space Euler rolls the wrong way.
- **Rack focus:** `focus_distance` = the target's projection on the view axis, with f-stop keys.
- Lens 32 mm, motion blur shutter 0.5.
- A .blend reloaded without the script does not run the handlers, so focus checks must come from the render log.

### Test, then render

- Make test sheets of six frames at 50% resolution and 16 samples (about 2 to 5 s per frame), and fix everything there.
- Time two frames at full quality before the full render.
- Full quality on the RTX 5060 Laptop: 1440x1080, 64 samples, 16-bit PNG, AgX. It takes about 3 to 16 s per frame, so 240 frames take roughly 35 to 50 minutes.
- Run the render in the background, and grade the finished frames while it runs.

## Film look in post (`post.py`)

These settings work on the AgX PNGs:

- **Bloom and halation:** linear threshold 0.72. Bloom is three blurs (9, 26 and 70 px) at 0.30. Halation is a red-orange fringe (1, 0.32, 0.10) at 0.22.
- **Soft lens:** 20% of a 0.6 px blur, plus extra blur toward the edges. Chromatic aberration ±0.09%.
- **Curve:**
  - Exposure 0.92, then gamma 1.18 for deeper mids.
  - Contrast 1.22 around a pivot of 0.44.
  - A highlight shoulder from 0.62, so the fog tops out around 0.82 instead of clipping white.
- **Colour:**
  - Saturation 0.8 overall. Reds and oranges +0.22, so the accent survives. Greens −0.12, pushed toward olive.
  - Split tone: teal shadows, slightly green highlights, warm mids.
  - Lifted mint blacks: (0.040, 0.054, 0.050).
- **Film artefacts:**
  - Vignette 0.26.
  - Flicker about 0.7%.
  - Sub-pixel gate weave of about 0.5 px.
  - Grain clumped at two sizes, strongest in the mids (amplitude about 0.019 plus 0.006), plus a little chroma grain.
- **Too much is easy.** Grain at 0.04 and a 45% soft lens looked like a dirty VHS. Keep it subtle at full resolution.

## Sound (`sfx.py`, `mix.py`)

- **Beds:** fog field wind (two layers), far crows panned toward the floating world, power-line crackle panned toward the pylon, and a sub rumble that swells with the crane.
- **Events timed to the picture:**
  - a gust over the lens at the start
  - a soft breath in when he looks up
  - the crow burst at 5.75 s, panned right to left as they climb
  - a grass rustle as the arm lifts, and the scarf flutter
  - distant crumbs falling
  - an air swell toward the end
  - the lamp flicker, distant and reverberant
- ElevenLabs Sound Effects makes the recorded-sounding layers. When the quota runs out, synthesise the rest with numpy: a noise drone, a band-passed swell, scarf flaps (noise gated at about 11 Hz), a breath (shaped band-passed noise), debris (random clicks).
- No music and no pitched drops.
- **Mix:** about −21 dBFS RMS, peak −1 dBFS. It starts quiet and peaks at the crow burst.

## Delivery

- Encode with `-crf 14 -preset slow -tune grain`: a 10 s master is about 120 MB because of the grain.
- Previews sent to Blacky must be under 30 MB. Make a second copy at about 19 Mbit/s (about 24 MB for 10 s).

## Workflow

1. Study the references and write the shot as one beat list with times. For example: daisy in focus 0 to 3 s, rack focus to the boy at 4.5 s, look up at 5.15 s, crows at 5.75 s, reach at 7.05 s, lamp flicker at 9.05 s.
2. Build the scene in one script, so every fix is a re-run.
3. Run test sheets at 50% and 16 samples until the subject reads, the fog is right and the frame is composed.
4. Time two full-quality frames, then render everything locally in the background while grading the finished frames.
5. Do the SFX and mix, encode, and send the small copy.
