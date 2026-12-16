"""Slim shell: a thin one-piece case with a lip over the screen edge.

Meant for flexible filament (TPU). Prints back-down on the bed, no supports.

Optionally a dual-material case: a rigid frame (PLA) around the phone's sides,
hidden inside the TPU shell. The frame sets the shape around the phone and
stiffens the sides; the TPU holds the frame and the phone together with its
lip and cushions them. Set Options.frame and print frame() as a second part.

Coordinates: the case lies back-down on the print bed.
  X = phone width  (+X is the phone's right side when you look at the screen)
  Y = phone height (+Y is the top of the phone)
  Z = up from the bed (the outside of the case back is Z = 0)
"""

from dataclasses import dataclass

from typing import Any

from build123d import (
    Align,
    Axis,
    Box,
    Cylinder,
    Plane,
    Pos,
    RectangleRounded,
    Rot,
    SlotOverall,
    chamfer,
    extrude,
    fillet,
    mirror,
)

from casekit.features import VerticalText
from casekit.phone import PhoneSpec


@dataclass(frozen=True)
class Options:
    fit: float = 0.25  # gap per side between phone and case; negative = tight, for TPU
    wall: float = 1.6  # side walls, 4 perimeters with a 0.4 mm nozzle
    back: float = 1.6  # back thickness
    lip: float = 1.0  # how far the rim rises above the screen and reaches over its edge
    # How far below the screen the lip starts to close in, for phones with
    # rounded edges. 0 = level with the screen.
    lip_drop: float = 0.0
    lip_reach: float | None = None  # how far the lip reaches inward; None = lip + lip_drop
    notch_floor: float = 1.2  # wall left under the side and bottom notches
    bed_chamfer: float = 0.8  # chamfer on the outside edge that sits on the bed
    camera_margin: float = 1.0  # extra room around the camera bar
    top_mic_diameter: float = 2.5
    text: VerticalText | None = None  # debossed on the back, below the camera
    # Art cut right through the back so the phone's colour shows through.
    # Any object from casekit/art with a .sketch() method.
    stencil: Any = None
    # Same, but placed in the space beside an off-centre camera bump.
    stencil_beside_camera: Any = None
    # Rigid inner frame around the phone's sides, printed separately in PLA.
    # 0 = no frame, a plain one-material shell.
    frame: float = 0.0  # frame thickness; 1.2 = 3 perimeters with a 0.4 mm nozzle
    frame_fit: float = 0.15  # gap per side between phone and frame (PLA does not stretch)
    frame_flat: float = 0.4  # flat left on top of the frame's 45 degree slope


def _frame_extra(opt: Options) -> float:
    """How much further out the TPU sits on each side to make room for the frame."""
    return opt.frame + opt.frame_fit if opt.frame else 0.0


def make(phone: PhoneSpec, opt: Options = Options()):
    """The TPU shell. With a frame, the inside wraps around the frame instead of the phone."""
    extra = _frame_extra(opt)
    cav_w = phone.width + 2 * (extra + opt.fit)
    cav_h = phone.height + 2 * (extra + opt.fit)
    cav_r = phone.corner_radius + extra + opt.fit
    out_w = cav_w + 2 * opt.wall
    out_h = cav_h + 2 * opt.wall
    z_screen = opt.back + phone.depth
    z_top = z_screen + opt.lip

    # Outer shell, with a chamfer where it meets the bed (prints cleanly).
    shell = extrude(RectangleRounded(out_w, out_h, cav_r + opt.wall), z_top)
    shell = chamfer(shell.edges().group_by(Axis.Z)[0], opt.bed_chamfer)

    # Space for the phone (and frame).
    # With a frame the slope starts lower by the frame's width and reaches
    # further in by the same amount, so above the frame it is the same lip
    # as without one, and its lower part covers the frame's sloped top.
    pocket = Pos(0, 0, opt.back) * extrude(
        RectangleRounded(cav_w, cav_h, cav_r), phone.depth - opt.lip_drop - extra
    )
    # With a frame the floor corner stays square, so the frame can stand on
    # its full width on the bed and still sit flat in the case.
    if not extra:
        pocket = fillet(pocket.edges().group_by(Axis.Z)[0], 1.0)  # small inside fillet
    # Above the screen the opening narrows at 45 degrees: this is the lip that
    # holds the phone in, and 45 degrees prints without supports.
    reach = (opt.lip + opt.lip_drop if opt.lip_reach is None else opt.lip_reach) + extra
    z_lip = z_screen - opt.lip_drop - extra
    lip = Pos(0, 0, z_lip) * extrude(RectangleRounded(cav_w, cav_h, cav_r), reach, taper=45)
    case = shell - pocket - lip
    if z_lip + reach < z_top:  # straight up from the end of the slope to the rim
        case -= Pos(0, 0, z_lip + reach) * extrude(
            RectangleRounded(cav_w - 2 * reach, cav_h - 2 * reach, cav_r - reach),
            z_top - z_lip - reach,
        )

    # Camera cutout through the back.
    cam_y = phone.height / 2 - phone.camera_top - phone.camera_height / 2
    cam_w = phone.camera_width + 2 * opt.camera_margin
    cam_h = phone.camera_height + 2 * opt.camera_margin
    if phone.camera_corner_radius is None:
        cam = SlotOverall(cam_w, cam_h)
    else:
        cam = RectangleRounded(cam_w, cam_h, phone.camera_corner_radius + opt.camera_margin)
    case -= Pos(phone.camera_x, cam_y, 0) * extrude(cam, opt.back)

    # Open notches (cut down from the rim) for the buttons and the bottom edge.
    notch_z = opt.back + opt.notch_floor
    notch_h = z_top - notch_z
    low = (Align.CENTER, Align.CENTER, Align.MIN)
    for side, spans in ((1, phone.right_buttons), (-1, phone.left_buttons)):
        for start, end in spans:
            y = phone.height / 2 - (start + end) / 2
            slot = Box(4 * opt.wall, end - start, notch_h, align=low)
            case -= Pos(side * out_w / 2, y, notch_z) * slot
    case -= Pos(0, -out_h / 2, notch_z) * Box(
        phone.bottom_ports_width, 4 * opt.wall, notch_h, align=low
    )

    # Top microphone hole.
    if phone.top_mic_x is not None:
        mic = Rot(90, 0, 0) * Cylinder(opt.top_mic_diameter / 2, 4 * opt.wall)
        case -= Pos(phone.top_mic_x, out_h / 2, opt.back + phone.depth / 2) * mic

    # Text, debossed into the outside of the back, centred below the camera.
    cam_bottom = cam_y - phone.camera_height / 2 - opt.camera_margin
    text_y = (cam_bottom - phone.height / 2) / 2  # centre of the free back area
    if opt.text:
        case -= Pos(0, text_y, 0) * extrude(opt.text.sketch(), opt.text.depth)

    # Stencil art, cut through the back, in the same area.
    if opt.stencil:
        art = mirror(opt.stencil.sketch(), Plane.YZ)  # the back is seen from below
        case -= Pos(0, text_y, 0) * extrude(art, opt.back)

    # Stencil art beside the camera, centred in the space the bump leaves free.
    if opt.stencil_beside_camera and phone.camera_x != 0:
        side = 1 if phone.camera_x > 0 else -1
        cam_edge = phone.camera_x - side * cam_w / 2  # bump edge facing the free space
        free_x = (cam_edge - side * phone.width / 2) / 2
        art = mirror(opt.stencil_beside_camera.sketch(), Plane.YZ)
        case -= Pos(free_x, cam_y, 0) * extrude(art, opt.back)
    return case


def frame(phone: PhoneSpec, opt: Options):
    """The rigid inner frame, for PLA. Lies on the bed as printed (Z = 0 at the bottom).

    In the case it sits on the TPU floor, at Z = opt.back. It hugs the phone's
    sides up to where the TPU lip starts, and its top slopes at 45 degrees
    under that lip.
    """
    assert opt.frame > opt.frame_flat, "Options.frame must be set (and thicker than frame_flat)"
    extra = _frame_extra(opt)
    rise = opt.frame - opt.frame_flat  # height of the 45 degree slope on top
    straight = phone.depth - opt.lip_drop - extra  # height up to where the slope starts
    height = straight + rise

    def outline(grow):
        return RectangleRounded(
            phone.width + 2 * grow, phone.height + 2 * grow, phone.corner_radius + grow
        )

    body = extrude(outline(extra), straight) + Pos(0, 0, straight) * extrude(
        outline(extra), rise, taper=45
    )
    # Small chamfer on the bottom outside edge against elephant's foot. The
    # inside edge needs none: the phone's back edge is rounded and leaves room.
    body = chamfer(body.edges().group_by(Axis.Z)[0], 0.3)
    ring = body - extrude(outline(opt.frame_fit), height)

    # Same openings as the TPU shell, cut right through the frame's side.
    # A 1.2 mm strip is left under the side and bottom notches to keep the
    # frame in one piece.
    notch_h = height - opt.notch_floor
    low = (Align.CENTER, Align.CENTER, Align.MIN)
    half_w = phone.width / 2 + extra
    half_h = phone.height / 2 + extra
    for side, spans in ((1, phone.right_buttons), (-1, phone.left_buttons)):
        for start, end in spans:
            y = phone.height / 2 - (start + end) / 2
            slot = Box(4 * extra, end - start, notch_h, align=low)
            ring -= Pos(side * half_w, y, opt.notch_floor) * slot
    ring -= Pos(0, -half_h, opt.notch_floor) * Box(
        phone.bottom_ports_width, 4 * extra, notch_h, align=low
    )
    if phone.top_mic_x is not None:
        mic = Rot(90, 0, 0) * Cylinder(opt.top_mic_diameter / 2, 4 * extra)
        ring -= Pos(phone.top_mic_x, half_h, phone.depth / 2) * mic
    return ring


def phone_dummy(phone: PhoneSpec, opt: Options = Options()):
    """A plain block the size of the phone, sitting in the case. Preview only."""
    body = extrude(RectangleRounded(phone.width, phone.height, phone.corner_radius), phone.depth)
    return Pos(0, 0, opt.back) * body
