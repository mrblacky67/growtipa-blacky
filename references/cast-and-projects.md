# Casts and finished projects

These are the patterns to reuse. Every character is a `Look(...)` built from real Growtopia item names in `items_index.json`. Custom touches are recolours or edits of item cells, done in code.

## The Last Seed (`D:\claude\growtopia-animation`)
- 3D voxel version, rendered in Blender at 60 fps. The 2D v1 is archived in `out\v1_2d`.
- English voices from ElevenLabs (auto tags). Growtopia SFX.
- This was the only voxel and 60 fps film. Do not use that format again unless Blacky asks.
- Lesson: items were held on the chest, and Blacky called that ugly. That gave the "items in hand" rule.

## One More Dawn (`D:\claude\growtopia-one-more-dawn`, about 7 minutes, 2.5D, 30 fps)
- **Story:** Ronan, a guardian, dies holding off the shadow Nox. His brother Kai takes his light and wins one more dawn for little Mira. The film has dialogue, a tense fight and a sad ending.
- **Cast** (`scripts/cast.py`):
  - **KAI:** Messy Brown Hair, Lumberjack Coat - Navy, Jeans, Brown Shoes. In the fight he gets Cursed Katana plus Winter Scarf.
  - **RONAN:** Long Black Hair, Combat Vest, Winter Scarf, Black Pants. Uses a bokken for sparring.
  - **MIRA:** Pigtails, Much-Too-Small Yellow Shirt, Blue Skirt. Black boots with a yellow band (`player_feet4` col 7 rows 2/3), which Blacky picked. She carries a lantern.
  - **NOX:** dark skin (24,18,32), Headsman's Hood, Ghastly Robe, Cape of Shadows, Black Pants.
- **Look:** a rainy brick city at night with cold blue fog, warm lanterns and windows, and a letterbox.
- **Extras:**
  - Voices via `script/lines.json` (ElevenLabs eleven_v4 with tags like [whispering]).
  - Subtitles go in the lower letterbox bar.
  - The title card is built from Growtopia items, and the logo must be centred.

## Angel With A Shotgun MV (`D:\claude\growtopia-fallen-angel-mv\gt2d`, 3:12, 2.5D, 30 fps)
- **Brief:** "karakter dan set nya harus beneran filsafat bagus heavenly … angel emo bawa shotgun … fallen angel melawan dunia yg tidak menyetujui dia … sad ending angel nya mati … angle kamera yg unik … vibe heavenly beautiful melancholy".
- **Story, 73 shots synced to the song:**
  1. Aria is judged in a golden heaven hall, her halo is cracked, and she falls.
  2. She lands in a grey rainy city where the crowd rejects her. Ren shelters her under an umbrella.
  3. Enforcers descend and there is a shotgun fight.
  4. They escape to a ruined church, where Ren gives her his red scarf.
  5. A bell-tower fight follows, then an aerial chase. She rescues Ren and her wing breaks.
  6. She flies up alone to heaven's gate against the whole host.
  7. She is pierced, her last shot cracks the Seraph's mask, and she falls into a lily field at dawn.
  8. She dies in Ren's arms and dissolves into petals and feathers. The shotgun is left planted with the scarf and her ribbon.
- **Cast** (`scripts/mvcast.py`):
  - **ARIA:**
    - Pale skin.
    - Hair: silver-recoloured Twintail Hair, with the bows turned to black ribbons and a straight fringe.
    - Golden Halo, with cracked and gone variants.
    - Wedding Dress. A heart-eyepatch face set with one red eye.
    - Wings: OVEROLL's Wings split and spread into a 64 px cell, with clean, bloodied and torn variants.
    - A hand-drawn shotgun held low.
    - Variants: HEAVEN, CRACKED, SCARF, TORN, LAST.
  - **REN:**
    - Hair: emo hair edit.
    - Stylish Draped Trench Coat, red scarf (an edit of Winter Scarf), Black Pants, Battle Boots.
    - Props: umbrella and candle.
  - **ENFORCER:** Knight's Helm - Crusader, Temple Robes, host wings, Holy Jeans, Battle Boots, Pegasus Lance.
  - **SERAPH:** Knight's Great Helm - Golden, Temple Robes, six wings, Dragon Knight's Spear, scale 1.6.
  - **Grey crowd:** Fedora or Top Hat, Pinstripe Suit or Tuxedo, desaturated.
- **Faces:** redrawn per character in `faces.py`, with no fangs and not too cute. Expressions used: neutral, angry (half-lid plus frown), sad, worried, smile_tear, cry.
- **Revision 2** (camera shake, heavy shotgun, lightning blowout fix, host formation, heavenly SFX) is documented in [style.md](style.md) and [audio.md](audio.md).
- **Outputs:** `out/fallen_angel_mv.mp4` (final with SFX), `_music_only`, and the `out/youtube/` thumbnails.

## Workflow that worked
1. Read these notes and look at the gallery.
2. Make a cast sheet and one test frame, and get Blacky's OK.
3. Build the shots, run `mvoverlap.py`, and check contact sheets of the key frames, including lightning frames.
4. Ask local or Colab (local is the default), then do the full render with `produce.py`. Post a short status line whenever Blacky asks "info".
5. Mix the SFX (`mvsound.py`) and remux. Make 720p previews under 30 MB to send.
6. Make the thumbnail (no text), then the title and a short English description.
