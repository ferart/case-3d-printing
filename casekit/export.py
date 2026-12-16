"""Writes a finished case to output/<phone>/<variant>/."""

import json
from dataclasses import dataclass
from pathlib import Path

from typing import Any

from build123d import export_step, export_stl

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class ExtraPart:
    """A second printed part, such as a PLA frame for a TPU case.

    solid lies as printed, on the bed. z is how high it sits inside the
    case when assembled, for the preview.
    """

    name: str  # shown in the preview, e.g. "Frame (PLA)"
    suffix: str  # file name ending, e.g. "frame" -> <phone>_<variant>_frame.stl
    solid: Any
    color: str
    z: float = 0.0


def _write(solid, path_stem: Path):
    assert solid.is_valid, f"{path_stem.name} is not a valid solid"
    assert len(solid.solids()) == 1, f"{path_stem.name} came out in more than one piece"
    export_step(solid, str(path_stem.with_suffix(".step")))
    export_stl(solid, str(path_stem.with_suffix(".stl")), tolerance=0.01, angular_tolerance=0.1)
    size = solid.bounding_box().size
    dims = f"{size.X:.1f} × {size.Y:.1f} × {size.Z:.1f} mm"
    print(f"{path_stem.name}: {dims}, volume {solid.volume / 1000:.1f} cm3")
    return dims


def export_variant(
    case,
    phone_key: str,
    variant_key: str,
    title: str,
    phone=None,
    colors: tuple[str, str] = ("#3b82c4", "#2a2d33"),
    case_name: str = "Case",
    extras: tuple[ExtraPart, ...] = (),
) -> Path:
    """Checks each solid, then writes STEP, STL and the viewer manifest.

    phone is an optional stand-in solid for the phone, shown in the preview
    only. colors are (case, phone) for the preview. extras are more parts
    to print, each written to its own STEP and STL.
    """
    out = ROOT / "output" / phone_key / variant_key
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{phone_key}_{variant_key}"
    dims = _write(case, out / stem)

    case_z = case.bounding_box().size.Z
    flip = {"rotY": 3.14159265, "z": case_z}  # first view: back facing up
    extra = []
    for part in extras:
        part_dims = _write(part.solid, out / f"{stem}_{part.suffix}")
        extra.append(
            {
                "name": part.name,
                "color": part.color,
                "stl": f"{stem}_{part.suffix}.stl",
                "size": part_dims,
                "apart": {"rotY": 3.14159265, "z": case_z - part.z},
                "assembled": {"z": part.z},
            }
        )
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
                "name": case_name,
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
    return out
