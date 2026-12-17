"""Bundle the report in one HTML file with no local paths or runtime downloads."""

import argparse
import base64
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE.parents[1] / "assets" / "daren" / "studi-daren.html"
DATA_TAG = '<script id="data" type="application/json">'


def load_data(folder):
    if folder is None:
        embedded = (
            REPORT.read_text(encoding="utf8")
            .split(DATA_TAG, 1)[1]
            .split("</script>", 1)[0]
        )
        return json.loads(embedded)
    payload = json.loads((folder / "evidence.json").read_text(encoding="utf8"))
    for i, s in enumerate(payload["src"]):
        s.pop("src", None)
        s["id"] = json.loads((folder / f"source{i}.json").read_text(encoding="utf8"))[
            "id"
        ]
        if i >= 7:
            continue
        s["previews"] = []
        for f in range(0, s["n"], s["step"]):
            image = (folder / "frames" / str(i) / f"{f}.jpg").read_bytes()
            s["previews"].append(
                "data:image/jpeg;base64," + base64.b64encode(image).decode("ascii")
            )
    return payload


def render(d):
    assert len(d["chapters"]) == 15 and len(d["src"]) == 8
    assert sum(s["n"] for s in d["src"][:7]) == 19369
    assert sum(len(s["previews"]) for s in d["src"][:7]) == 1320
    assert all(len(c["images"]) == len(c["points"]) == 13 for c in d["compare"])
    for source in d["src"][:7]:
        assert len(source["previews"]) == len(range(0, source["n"], source["step"]))
        assert len(source["level"]) == len(source["bright"]) == source["n"]
    raw = json.dumps(d, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    if "</script" in raw.lower() or "file:" in raw.lower():
        raise ValueError("Embedded data must be portable")
    layout = (HERE / "layout.html").read_text(encoding="utf8")
    js = (HERE / "guide.js").read_text(encoding="utf8")
    return layout.replace("__JS__", js).replace("__PAYLOAD__", raw)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--from-study",
        type=Path,
        help="Working directory containing evidence.json and decoded previews",
    )
    parser.add_argument("--output", type=Path, default=REPORT)
    args = parser.parse_args()
    result = render(load_data(args.from_study))
    args.output.write_text(result, encoding="utf8", newline=chr(10))
    print(args.output, len(result.encode("utf8")), "bytes")
