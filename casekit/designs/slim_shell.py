"""Slim shell: a thin one-piece case with a lip over the screen edge.

Meant for flexible filament (TPU). Prints back-down on the bed, no supports.

Coordinates: the case lies back-down on the print bed.
  X = phone width  (+X is the phone's right side when you look at the screen)
  Y = phone height (+Y is the top of the phone)
  Z = up from the bed (the outside of the case back is Z = 0)
"""

from dataclasses import dataclass

from build123d import (
    Align,
    Axis,
    Box,
    Cylinder,
    Pos,
    RectangleRounded,
    Rot,
    SlotOverall,
    chamfer,
    extrude,
    fillet,
)

from casekit.features import VerticalText
from casekit.phone import PhoneSpec


@dataclass(frozen=True)
class Options:
    fit: float = 0.25  # gap per side between phone and case; tune after a test print
    wall: float = 1.6  # side walls, 4 perimeters with a 0.4 mm nozzle
    back: float = 1.6  # back thickness
    lip: float = 1.0  # how far the rim rises above the screen and reaches over its edge
    notch_floor: float = 1.2  # wall left under the side and bottom notches
    bed_chamfer: float = 0.8  # chamfer on the outside edge that sits on the bed
    camera_margin: float = 1.0  # extra room around the camera bar
    top_mic_diameter: float = 2.5
    text: VerticalText | None = None  # debossed on the back, below the camera


def make(phone: PhoneSpec, opt: Options = Options()):
    cav_w = phone.width + 2 * opt.fit
    cav_h = phone.height + 2 * opt.fit
    cav_r = phone.corner_radius + opt.fit
    out_w = cav_w + 2 * opt.wall
    out_h = cav_h + 2 * opt.wall
    z_screen = opt.back + phone.depth
    z_top = z_screen + opt.lip

    # Outer shell, with a chamfer where it meets the bed (prints cleanly).
    shell = extrude(RectangleRounded(out_w, out_h, cav_r + opt.wall), z_top)
    shell = chamfer(shell.edges().group_by(Axis.Z)[0], opt.bed_chamfer)

    # Space for the phone, with a small inside fillet along the floor.
    pocket = Pos(0, 0, opt.back) * extrude(
        RectangleRounded(cav_w, cav_h, cav_r), phone.depth
    )
    pocket = fillet(pocket.edges().group_by(Axis.Z)[0], 1.0)
    # Above the screen the opening narrows at 45 degrees: this is the lip that
    # holds the phone in, and 45 degrees prints without supports.
    lip = Pos(0, 0, z_screen) * extrude(
        RectangleRounded(cav_w, cav_h, cav_r), opt.lip, taper=45
    )
    case = shell - pocket - lip

    # Camera bar cutout through the back.
    cam_y = phone.height / 2 - phone.camera_top - phone.camera_height / 2
    cam = SlotOverall(
        phone.camera_width + 2 * opt.camera_margin,
        phone.camera_height + 2 * opt.camera_margin,
    )
    case -= Pos(0, cam_y, 0) * extrude(cam, opt.back)

    # Open notches (cut down from the rim) for the buttons and the bottom edge.
    notch_z = opt.back + opt.notch_floor
    notch_h = z_top - notch_z
    low = (Align.CENTER, Align.CENTER, Align.MIN)
    btn_len = phone.buttons_end - phone.buttons_start
    btn_y = phone.height / 2 - (phone.buttons_start + phone.buttons_end) / 2
    case -= Pos(out_w / 2, btn_y, notch_z) * Box(4 * opt.wall, btn_len, notch_h, align=low)
    case -= Pos(0, -out_h / 2, notch_z) * Box(
        phone.bottom_ports_width, 4 * opt.wall, notch_h, align=low
    )

    # Top microphone hole.
    mic = Rot(90, 0, 0) * Cylinder(opt.top_mic_diameter / 2, 4 * opt.wall)
    case -= Pos(phone.top_mic_x, out_h / 2, opt.back + phone.depth / 2) * mic

    # Text, debossed into the outside of the back, centred below the camera.
    if opt.text:
        cam_bottom = cam_y - phone.camera_height / 2 - opt.camera_margin
        text_y = (cam_bottom - phone.height / 2) / 2
        case -= Pos(0, text_y, 0) * extrude(opt.text.sketch(), opt.text.depth)
    return case
