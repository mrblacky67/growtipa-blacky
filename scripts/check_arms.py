"""Regression check for both directions using the installed sprites, Pillow and NumPy."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image


def check(path):
    spec = spec_from_file_location("engine", path)
    gt = module_from_spec(spec)
    spec.loader.exec_module(gt)
    look = gt.Look((200, 154, 110), shirt="White Suit Jacket", pants="Black Pants")
    if gt.img("player_arm").size != (6, 10):
        raise ValueError(f"{path}: incorrect arm scale")

    # Swing both hands inward so the layer order affects actual opaque clothing pixels.
    pose = {"arm_f": -35, "arm_b": 35}
    empty = Image.new("RGBA", (gt.AL, gt.AL))
    for facing in (-1, 1):
        with patch.object(gt, "_rot_arm", return_value=empty):
            torso = np.asarray(gt.render_actor(look, dict(pose, facing=facing)))
        full = np.asarray(gt.render_actor(look, dict(pose, facing=facing)))
        changed = (torso[..., 3] == 255) & (full != torso).any(axis=2)
        left = changed[:, :gt.CW // 2].any()
        right = changed[:, gt.CW // 2:].any()
        if (left, right) != (facing == 1, facing == -1):
            raise ValueError(f"{path}: incorrect overlap for facing={facing}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    engines = [root / "refrain/engine.py", *sorted(root.glob("sinners-voice/scene*/*/engine.py"))]
    for engine in engines:
        check(engine)
    print(f"OK: {len(engines)} rigs, both facing directions.")
