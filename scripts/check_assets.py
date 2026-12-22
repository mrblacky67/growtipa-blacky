"""Check the bundled Growtopia assets from any working directory with Python alone."""
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "assets" / "Growtopia_Extracted_PNG"
EXPECTED = {
    "01_all_rttex_png": 1428,
    "02_items_all": 5935,
    "03_items_background_tiles": 238,
    "04_items_seeds": 5935,
    "05_backgrounds_weather_and_scenes": 231,
    "06_animated_frames": 10828,
}


def check():
    items = json.loads((ROOT / "items_index.json").read_text(encoding="utf-8"))["items"]
    animations = json.loads((ROOT / "06_animated_frames/animation_index.json").read_text(encoding="utf-8"))
    entries = animations["entries"]
    if len(items) != 11870 or len(entries) != 1957:
        raise ValueError("Incomplete item or animation index")

    paths = set()
    for folder, count in EXPECTED.items():
        found = list((ROOT / folder).rglob("*.png"))
        if len(found) != count:
            raise ValueError(f"{folder}: expected {count} PNGs, found {len(found)}")
        for p in found:
            with p.open("rb") as stream:
                if stream.read(8) != b"\x89PNG\r\n\x1a\n":
                    raise ValueError(f"Invalid PNG or unresolved pointer: {p}")
            paths.add(p.relative_to(ROOT).as_posix())

    required = {item["output_png"] for item in items}
    for name in ("player_arm", "player_eyes", "player_head"):
        required.add(f"01_all_rttex_png/game/{name}.png")
    for row in entries:
        for prefix, key in [("", "frame_count"), ("pet_", "companion_pet_frame_count")]:
            for n in range(1, row[key] + 1):
                required.add(f"{row['folder']}/{prefix}frame_{n:02d}.png")
    missing = required - paths
    if missing:
        raise ValueError(f"{len(missing)} missing images, including {min(missing)}")
    print(f"OK: {len(paths)} PNGs, {len(items)} item records, {len(entries)} animation entries.")


if __name__ == "__main__":
    check()
