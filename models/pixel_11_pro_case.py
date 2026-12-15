"""Google Pixel 11 Pro case with "Fernando" debossed vertically on the back.

Run:  python models/pixel_11_pro_case.py
Outputs go to output/pixel_11_pro_case/ (STEP, STL, viewer.json).

All dimensions are in millimetres. See research/pixel_11_pro.md for where the
numbers come from. Values tagged ESTIMATE were not found in any source and
must be checked against the real phone with calipers.

Coordinates: the case lies back-down on the print bed.
  X = phone width  (+X is the phone's right side when you look at the screen)
  Y = phone height (+Y is the top of the phone)
  Z = up from the bed (the outside of the case back is Z = 0)
"""

import json
from pathlib import Path

from build123d import (
    Align,
    Axis,
    Box,
    Cylinder,
    FontStyle,
    Mode,
    Plane,
    Pos,
    RectangleRounded,
    Rot,
    SlotOverall,
    Text,
    chamfer,
    export_step,
    export_stl,
    extrude,
    fillet,
    mirror,
)

NAME = "pixel_11_pro_case"

# --- Phone (see research/pixel_11_pro.md) ------------------------------------
PHONE_H = 152.7  # published
PHONE_W = 71.9  # published
PHONE_D = 8.4  # published, body only (without camera bar)
PHONE_CORNER_R = 10.5  # ESTIMATE: corner radius seen from the front

# Camera bar: a pill ("stadium") shape across the back.
CAM_W = 57.0  # ESTIMATE: bar width
CAM_H = 23.0  # ESTIMATE: bar height
CAM_TOP = 10.0  # ESTIMATE: phone top edge -> top of the bar
CAM_MARGIN = 1.0  # extra room around the bar in the cutout

# Buttons, right side: power on top, volume rocker below. One open notch
# covers both, so the estimate has room for error.
BTN_START = 34.0  # ESTIMATE: phone top edge -> start of notch
BTN_END = 84.0  # ESTIMATE: phone top edge -> end of notch

# Bottom edge: USB-C, speaker and microphone. One open notch covers them all.
BOTTOM_NOTCH_W = 46.0  # ESTIMATE

# Top edge microphone hole.
TOP_MIC_X = 12.0  # ESTIMATE: offset from centre toward the phone's right side
TOP_MIC_DIA = 2.5

# --- Case --------------------------------------------------------------------
FIT = 0.25  # gap per side between phone and case; tune after a test print
WALL = 1.6  # side walls, 4 perimeters with a 0.4 mm nozzle
BACK = 1.6  # back thickness
LIP = 1.0  # how far the rim rises above the screen and reaches over its edge
NOTCH_FLOOR = 1.2  # wall left under the side and bottom notches
BED_CHAMFER = 0.8  # chamfer on the outside edge that sits on the bed

# --- Text --------------------------------------------------------------------
TEXT = "Fernando"
TEXT_FONT = "DejaVu Sans"
TEXT_LENGTH = 84.0  # length of the word along the phone
TEXT_DEPTH = 0.6  # debossed into the outside of the back (3 layers at 0.2 mm)
TEXT_READS_UPWARD = True  # True: bottom-to-top. False: top-to-bottom.

OUT = Path(__file__).resolve().parent.parent / "output" / NAME


def make_text():
    """The name as flat faces, sized so the word is TEXT_LENGTH long."""
    probe = Text(TEXT, font_size=10, font=TEXT_FONT, font_style=FontStyle.BOLD)
    size = 10 * TEXT_LENGTH / probe.bounding_box().size.X
    text = Text(TEXT, font_size=size, font=TEXT_FONT, font_style=FontStyle.BOLD)
    # Rotate to run along the phone, then mirror: the back is seen from below.
    text = Rot(0, 0, 90 if TEXT_READS_UPWARD else -90) * text
    return mirror(text, Plane.YZ)


def make_case():
    cav_w = PHONE_W + 2 * FIT
    cav_h = PHONE_H + 2 * FIT
    cav_r = PHONE_CORNER_R + FIT
    out_w = cav_w + 2 * WALL
    out_h = cav_h + 2 * WALL
    z_screen = BACK + PHONE_D
    z_top = z_screen + LIP

    # Outer shell, with a chamfer where it meets the bed (prints cleanly).
    shell = extrude(RectangleRounded(out_w, out_h, cav_r + WALL), z_top)
    shell = chamfer(shell.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    # Space for the phone, with a small inside fillet along the floor.
    pocket = Pos(0, 0, BACK) * extrude(RectangleRounded(cav_w, cav_h, cav_r), PHONE_D)
    pocket = fillet(pocket.edges().group_by(Axis.Z)[0], 1.0)
    # Above the screen the opening narrows at 45 degrees: this is the lip that
    # holds the phone in, and 45 degrees prints without supports.
    lip = Pos(0, 0, z_screen) * extrude(
        RectangleRounded(cav_w, cav_h, cav_r), LIP, taper=45
    )
    case = shell - pocket - lip

    # Camera bar cutout through the back.
    cam_y = PHONE_H / 2 - CAM_TOP - CAM_H / 2
    cam = SlotOverall(CAM_W + 2 * CAM_MARGIN, CAM_H + 2 * CAM_MARGIN)
    case -= Pos(0, cam_y, 0) * extrude(cam, BACK)

    # Open notches (cut down from the rim) for the buttons and the bottom edge.
    notch_z = BACK + NOTCH_FLOOR
    notch_h = z_top - notch_z
    low = (Align.CENTER, Align.CENTER, Align.MIN)
    btn_len = BTN_END - BTN_START
    btn_y = PHONE_H / 2 - (BTN_START + BTN_END) / 2
    case -= Pos(out_w / 2, btn_y, notch_z) * Box(4 * WALL, btn_len, notch_h, align=low)
    case -= Pos(0, -out_h / 2, notch_z) * Box(BOTTOM_NOTCH_W, 4 * WALL, notch_h, align=low)

    # Top microphone hole.
    mic = Rot(90, 0, 0) * Cylinder(TOP_MIC_DIA / 2, 4 * WALL)
    case -= Pos(TOP_MIC_X, out_h / 2, BACK + PHONE_D / 2) * mic

    # Name, debossed into the outside of the back, centred below the camera.
    cam_bottom = cam_y - CAM_H / 2 - CAM_MARGIN
    text_y = (cam_bottom - PHONE_H / 2) / 2
    case -= Pos(0, text_y, 0) * extrude(make_text(), TEXT_DEPTH)
    return case


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    case = make_case()
    assert case.is_valid, "case is not a valid solid"
    assert len(case.solids()) == 1, "case came out in more than one piece"

    export_step(case, str(OUT / f"{NAME}.step"))
    export_stl(case, str(OUT / f"{NAME}.stl"), tolerance=0.01, angular_tolerance=0.1)

    size = case.bounding_box().size
    dims = f"{size.X:.1f} × {size.Y:.1f} × {size.Z:.1f} mm"
    manifest = {
        "title": "Pixel 11 Pro case",
        "modes": ["Back (name side)", "Inside (as printed)"],
        "parts": [
            {
                "name": "Case",
                "color": "#3b82c4",
                "stl": f"{NAME}.stl",
                "size": dims,
                # First view: flipped over so the back and the name face up.
                "apart": {"rotY": 3.14159265, "z": size.Z},
                "assembled": {},
            }
        ],
    }
    (OUT / "viewer.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print(f"{NAME}: {dims}, volume {case.volume / 1000:.1f} cm3")
    print(f"Wrote files to {OUT}")


if __name__ == "__main__":
    main()
