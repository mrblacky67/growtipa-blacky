# Style, characters, acting, camera

> **The current look is in [cinematic.md](cinematic.md).** From 2026-12-18 every new piece uses the 4:3 cinematic standard with voxel-slab avatars in 3D sprite sets. The "Growtopia 2D only" and "Lighting look" sections below describe the old 2.5D films and are kept for revising them. The character and acting rules still apply to everything.

## Growtopia 2D only (the old films)
- After The Last Seed, every Growtopia video uses flat game sprites on depth layers. The One More Dawn 2.5D engine renders the camera, light and fog in Blender and composites the sprites.
- Characters are standard Growtopia player avatars dressed in real items:
  - hair, shirt, pants, feet
  - wings, halo, face items
  - a held weapon
- Build the cast from `items_index.json`.
- **Why:** the first MV attempt used custom 3D anime chibis and was rejected angrily after hours of work ("gw maunya ttp growtopia 2d dan pake karakter growtopia").
- The 3D voxel, 60 fps bar was for The Last Seed only. That bar used the DUNGEONS animation by Alkides (https://youtu.be/42kbfEpJm6c) as the minimum. The habit of varied coverage carries over to later films.

## Character acting
- The reference for acting, world building and camera is https://www.youtube.com/watch?v=TvQPouaHNik.
- **Held items:** rig the arm with a shoulder pivot and attach the prop to the hand tip. Items floating on the chest read as ugly.
- **Arms:** both arms hang in front of the torso, one on each side, with the same shade.
  - Engine shoulders are at cells (8,17) and (24,17).
  - Draw both arms after the shirt.
- **Shoes:** always behind the pants or skirt in depth.
  - Feet items are pairs of sheet rows (2k, 2k+1), and an item may point at the odd row.
  - Mira's boots: `player_feet4`, col 7, rows 2/3.
- **Faces:**
  - Never use `player_eyes` cell (0,3), the red-pupil fanged face.
  - For anger, use half-lidded eyes (3,3) and a frown mouth (0,2).
  - Faces should not look too cute.
- **No clipping between characters:**
  - Chibi heads are huge, so embraces, carries and held-in-arms poses go side by side, touching only at the hands.
  - Run `gt2d/scripts/mvoverlap.py`, a same-depth body and face overlap scan, before every render and fix every hit.
- **Grounding:** keep characters in the middle of the set with their feet on the ground. They should not stand at the very front of the frame.

## Lighting look (the user's reference clip, used for the 2.5D films)
- Cold teal or blue volumetric fog, lit from behind so it rims the characters, with a weak front fill.
- Warm practical lights (lanterns, windows, glowing blades) light faces from below or the side, for a teal and orange contrast.
- Strong bloom, wet glossy ground, and rain or snow at several depths.
- Very shallow depth of field, a slight dutch angle and a 2.39:1 letterbox.
- Magenta storms read wrong. Cold indigo matches.
- Start new looks from `city.LOOK`, `ENV` and the composite GRADES.
- For the MV vibe ("heavenly beautiful melancholy"), use gold heaven light, dawn skies and white lilies against the storm city.

## Camera
- Follow the [action and POV guide](action-camera.md). Jackpot GT · Rush is a bad example for camera motion.
- Choose wide shots for geography, medium shots for a gesture and close-ups for a decision or result. Change the angle when the viewer needs new information.
- Let the pose and reaction carry the impact. Keep the horizon steady through fast action. A brief kick on contact should settle before the next gesture. Keep changes in wind visible in the costume and scenery.
- **Lightning:** keep the sun energy low, about 1.15. At 9.0 it blew characters out to white blobs, and Blacky reported that as things "vanishing".
- **Crowds and hosts:** use a formation with a slow figure-eight drift and screen-space separation. Never use a static, clumped group.
- **Story:** sad or dramatic endings are welcome, with tense fight scenes and strong VFX.
