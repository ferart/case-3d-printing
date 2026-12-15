"""Writes a finished case to output/<phone>/<variant>/."""

import json
from pathlib import Path

from build123d import export_step, export_stl

ROOT = Path(__file__).resolve().parent.parent


def export_variant(
    case,
    phone_key: str,
    variant_key: str,
    title: str,
    phone=None,
    colors: tuple[str, str] = ("#3b82c4", "#2a2d33"),
) -> Path:
    """Checks the solid, then writes STEP, STL and the viewer manifest.

    phone is an optional stand-in solid for the phone, shown in the preview
    only. colors are (case, phone) for the preview.
    """
    assert case.is_valid, "case is not a valid solid"
    assert len(case.solids()) == 1, "case came out in more than one piece"

    out = ROOT / "output" / phone_key / variant_key
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{phone_key}_{variant_key}"
    export_step(case, str(out / f"{stem}.step"))
    export_stl(case, str(out / f"{stem}.stl"), tolerance=0.01, angular_tolerance=0.1)

    size = case.bounding_box().size
    dims = f"{size.X:.1f} × {size.Y:.1f} × {size.Z:.1f} mm"
    flip = {"rotY": 3.14159265, "z": size.Z}  # first view: back facing up
    extra = []
    if phone is not None:
        export_stl(phone, str(out / "preview_phone.stl"), tolerance=0.05)
        extra.append(
            {
                "name": "Phone (preview only)",
                "color": colors[1],
                "stl": "preview_phone.stl",
                "apart": flip,
                "assembled": {},
            }
        )
    manifest = {
        "title": title,
        "modes": ["Back", "Inside (as printed)"],
        "parts": [
            {
                "name": "Case",
                "color": colors[0],
                "stl": f"{stem}.stl",
                "size": dims,
                "apart": flip,
                "assembled": {},
            },
            *extra,
        ],
    }
    (out / "viewer.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(f"{stem}: {dims}, volume {case.volume / 1000:.1f} cm3")
    return out
