# growtopia-blacky

<p align="center"><img src="assets/cinematic/results/field_shot_9s_reach.jpg" width="75%"></p>

A Codex and Claude skill holding the rules and pipeline notes for making Growtopia animations, music videos and thumbnails in Blacky's style.

All new animation uses **24 fps**. For a single-screen 16:9 music video see [Midnight Heist • Refrain](references/refrain.md) and the [render scripts](scripts/refrain/). The **cinematic standard** covers 4:3 film-look shorts with real Growtopia avatars in foggy 3D sets made from Growtopia sprites, with grain, a muted grade and a slow camera. See [references/cinematic.md](references/cinematic.md).

For fights and first-person views, see [Action camera and POV](references/action-camera.md). **Jackpot GT · Rush** is a bad example for camera movement. The guide identifies where the viewer loses the target and how to keep impacts readable.

## Install

Copy this folder to `~/.codex/skills/growtopia-blacky/` for Codex or `~/.claude/skills/growtopia-blacky/` for Claude, so that `SKILL.md` sits directly inside it. Include the `references/`, `assets/` and `scripts/` folders.

## Contents

- `SKILL.md`: when to use the skill, plus the hard rules
- `references/cinematic.md`: the current standard, its references, and the full Blender, post and sound recipe
- `scripts/cinematic/`: the field-shot pipeline (avatar export, Blender scene, film look, SFX, mix, encode)
- `references/style.md`: characters, acting and camera, plus the old 2.5D look
- `references/audio.md`: SFX, ambience beds and mixing
- `references/render.md`: the machine, the 2.5D pipeline, and local vs Colab rendering
- `references/thumbnail.md`: thumbnails, titles and descriptions
- `references/gallery.md` and `assets/`: reference images, YouTube reference frames and approved results
- `references/cast-and-projects.md`: casts, stories and the workflow

## Gallery

### Cinematic standard: the field shot (10 s, 4:3)

A boy in a red scarf stands in a foggy pixel-grass field. A torn-out Growtopia world floats above, with crows circling it. The take opens on a daisy, racks focus to the boy, cranes up as the crows burst from the grass, and ends with him reaching toward the world.

<table>
<tr><td align="center" width="50%"><img src="assets/cinematic/results/field_shot_0s_daisy.jpg" width="100%"><br><sub>0 s: daisy in focus at f/1.4</sub></td><td align="center" width="50%"><img src="assets/cinematic/results/field_shot_4s_rack_focus.jpg" width="100%"><br><sub>4.5 s: rack focus to the boy</sub></td></tr>
<tr><td align="center" width="50%"><img src="assets/cinematic/results/field_shot_6s_crows.jpg" width="100%"><br><sub>6 s: crows burst from the grass</sub></td><td align="center" width="50%"><img src="assets/cinematic/results/field_shot_9s_reach.jpg" width="100%"><br><sub>9.5 s: he reaches toward the floating world</sub></td></tr>
</table>

<p align="center"><img src="assets/cinematic/results/field_shot_sheet.jpg" width="85%"><br><sub>Nine frames across the take</sub></p>

<table>
<tr><td align="center" width="50%"><img src="assets/cinematic/results/growtopia_env_items.jpg" width="100%"><br><sub>Growtopia items used to build cinematic sets</sub></td><td align="center" width="50%"><img src="assets/cinematic/results/avatar_outfit_options.jpg" width="100%"><br><sub>Avatar outfit options (the Ren look was used)</sub></td></tr>
</table>

### Cinematic references

- Ashita_Field (the main one): https://streamable.com/v82gik
- Walsii: https://www.youtube.com/@Walsiiiii
- Film-look tutorial: https://www.youtube.com/watch?v=676Yn7cabx4
- Tamino "Raven": https://vimeo.com/1228697751
- palekirill (surreal): https://x.com/palekirill/status/2133598383545663759
- orangepeelP67 (art direction): https://x.com/orangepeelP67/status/2133268308715782634

Lessons from each are in [references/cinematic.md](references/cinematic.md) and [references/visual-standards.md](references/visual-standards.md).

### Earlier finished work (2.5D and voxel)

<table>
<tr><td align="center" width="33%"><img src="assets/results/mv_thumbnail_ref_version.jpg" width="100%"><br><sub>MV thumbnail (from the wing-shadow ref)</sub></td><td align="center" width="33%"><img src="assets/results/one_more_dawn_thumbnail.jpg" width="100%"><br><sub>One More Dawn thumbnail</sub></td><td align="center" width="33%"><img src="assets/results/last_seed_thumbnail.jpg" width="100%"><br><sub>The Last Seed thumbnail</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/results/mv_cast_sheet.jpg" width="100%"><br><sub>MV cast: Aria, Ren, Enforcer, Seraph</sub></td><td align="center" width="33%"><img src="assets/results/mv_face_sheet.jpg" width="100%"><br><sub>MV faces (no fangs, not too cute)</sub></td><td align="center" width="33%"><img src="assets/results/one_more_dawn_cast_lineup.jpg" width="100%"><br><sub>One More Dawn cast</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/results/mv_sets_sheet.jpg" width="100%"><br><sub>MV sets</sub></td><td align="center" width="33%"><img src="assets/results/mv_final_frames.jpg" width="100%"><br><sub>MV final frames</sub></td><td align="center" width="33%"><img src="assets/results/mv_gate_host_fixed.jpg" width="100%"><br><sub>Gate host after the fix</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/results/mv_thumbnail_v1.jpg" width="100%"><br><sub>MV thumbnail v1</sub></td><td align="center" width="33%"><img src="assets/results/one_more_dawn_eyes_sheet.jpg" width="100%"><br><sub>Eye/mouth cells (cell 0,3 banned)</sub></td><td align="center" width="33%"><img src="assets/results/growtopia_wing_items.jpg" width="100%"><br><sub>Growtopia wing items as silhouettes</sub></td></tr>
</table>

### References Blacky sent

<table>
<tr><td align="center" width="33%"><img src="assets/user-refs/03_aria_ref_bandaged_angel.jpg" width="100%"><br><sub>Aria ref: bandaged angel</sub></td><td align="center" width="33%"><img src="assets/user-refs/04_aria_ref_eyepatch_cross_lilies.jpg" width="100%"><br><sub>Aria ref: eyepatch, lilies, candles</sub></td><td align="center" width="33%"><img src="assets/user-refs/05_aria_ref_sketch_wings.jpg" width="100%"><br><sub>Wing shape ref</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/user-refs/07_thumbnail_ref_wing_shadow.jpg" width="100%"><br><sub>Thumbnail ref: wing shadow</sub></td><td align="center" width="33%"><img src="assets/user-refs/08_lighting_ref_clip_1s.jpg" width="100%"><br><sub>Lighting ref clip</sub></td><td align="center" width="33%"><img src="assets/user-refs/08_lighting_ref_clip_3s.jpg" width="100%"><br><sub>Lighting ref clip</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/user-refs/01_omd_mira_boot_in_front_bug.jpg" width="100%"><br><sub>Bug: boot in front of the skirt</sub></td><td align="center" width="33%"><img src="assets/user-refs/06_mv_gate_host_clumped_bug.jpg" width="100%"><br><sub>Bug: host clumped and still</sub></td><td align="center" width="33%"><img src="assets/user-refs/02_omd_thumbnail_logo_center_request.jpg" width="100%"><br><sub>Request: logo in the centre</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/user-refs/09_mv_detail_ref_clip_04s.jpg" width="100%"><br><sub>MV detail ref clip</sub></td><td align="center" width="33%"><img src="assets/user-refs/09_mv_detail_ref_clip_12s.jpg" width="100%"><br><sub>MV detail ref clip</sub></td><td align="center" width="33%"><img src="assets/user-refs/09_mv_detail_ref_clip_20s.jpg" width="100%"><br><sub>MV detail ref clip</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/user-refs/09_mv_detail_ref_clip_28s.jpg" width="100%"><br><sub>MV detail ref clip</sub></td><td align="center" width="33%"><img src="assets/user-refs/09_mv_detail_ref_clip_36s.jpg" width="100%"><br><sub>MV detail ref clip</sub></td><td align="center" width="33%"><img src="assets/user-refs/09_mv_detail_ref_clip_44s.jpg" width="100%"><br><sub>MV detail ref clip</sub></td></tr>
</table>

### YouTube references

- DUNGEONS by Alkides: https://youtu.be/42kbfEpJm6c
- https://www.youtube.com/watch?v=TvQPouaHNik

<table>
<tr><td align="center" width="33%"><img src="assets/youtube-refs/dungeons_alkides_01.jpg" width="100%"><br><sub>DUNGEONS by Alkides</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/dungeons_alkides_02.jpg" width="100%"><br><sub>DUNGEONS by Alkides</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/dungeons_alkides_03.jpg" width="100%"><br><sub>DUNGEONS by Alkides</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/youtube-refs/dungeons_alkides_04.jpg" width="100%"><br><sub>DUNGEONS by Alkides</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/dungeons_alkides_05.jpg" width="100%"><br><sub>DUNGEONS by Alkides</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_01.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_02.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_03.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_04.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_05.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_06.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_07.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td></tr>
<tr><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_08.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_09.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td><td align="center" width="33%"><img src="assets/youtube-refs/tvqpouahnik_sheet_10.jpg" width="100%"><br><sub>TvQPouaHNik (acting and camera)</sub></td></tr>
</table>

Every image is explained in [references/gallery.md](references/gallery.md). Reference art and YouTube frames belong to their creators.
