# Thumbnails, titles, descriptions

## Thumbnails
- **No text on the thumbnail** ("coba gapake tulisan nya").
- Render the character with the same Blender pipeline as the film so it matches. Composite the background in Python (PIL + numpy).
- Use the 1920×1080 jpg plus a 1280×720 copy, both under YouTube's 2 MB limit.
- **When Blacky sends a reference image, match its composition closely** ("buat sama persis bedanya ini versi gt"). Change only what makes it Growtopia:
  - an avatar instead of an anime girl
  - Growtopia blocks
  - pixel-art shapes
- **Example: the fallen angel thumbnail** (`gt2d/scripts/mvthumb.py`, mode `ref`):
  - The wall is the Growtopia White Brick Wall tile, scaled up, shifted toward cream, and grimed.
  - Aria has no wings, her hand is at her chin, and her expression is "worried". She is cut below the frame so she doesn't read as a floating bust.
  - One huge wing shadow is drawn (an arm up to the wrist, secondaries hanging, primaries fanning right) and pixelated to 12 px. It is translucent dark brown, with pixel drips and spatter.
  - Bright bokeh discs sit only inside the wing.
  - Warm key light from the top, a sepia grade and a vignette.
- Keep earlier designs as `_v1` when making a new one.

## Titles and descriptions
- Write them in English.
- Keep them short: a one-line hook, a 2–3 sentence story without big spoilers, and a closing line.
- Include a song credit to the original artist; check whether the link is a cover or nightcore.
- Add a "Fully animated in Growtopia 2.5D, 1080p 30 fps" line and hashtags.
