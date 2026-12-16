"""Dual-material Cruz Azul case for the Pixel 11 Pro: a PLA frame inside a TPU shell.

The same TPU case as cruz_azul_bicampeon, with a rigid PLA frame around the
phone's sides hidden inside it. The single-material TPU case was loose at one
corner; the frame holds the shape around the phone, and the TPU lip holds the
frame and the phone together.

Two prints:
  ..._dual.stl        TPU, back down, as before
  ..._dual_frame.stl  PLA, flat on the bed, as exported

To put it on: slide the frame onto the phone from the back, then stretch the
TPU case over both.
"""

from casekit.art.cruz_azul import CruzAzulBicampeon
from casekit.designs import slim_shell
from casekit.export import ExtraPart
from phones.pixel_11_pro.spec import PHONE

TITLE = "Pixel 11 Pro case: Cruz Azul bicampeón, PLA frame inside TPU"
CASE_NAME = "Case (TPU)"
PREVIEW_COLORS = ("#1f4fa8", "#e9e6df")  # (case filament, phone back): placeholders
FRAME_COLOR = "#f08a1c"  # orange, to tell the PLA frame from the TPU in the preview

# Same TPU case as cruz_azul_bicampeon, with the side walls down from 1.6 to
# 1.2 mm because the 1.2 mm PLA frame now adds stiffness and width.
# frame_fit is the gap between phone and frame: PLA does not stretch, so this
# is the number to tune after printing the frame on its own.
OPTIONS = slim_shell.Options(
    fit=-0.2,  # the TPU stretches over the frame as it did over the phone
    wall=1.2,
    back=1.2,
    lip_drop=0.9,
    lip_reach=1.3,
    top_mic_diameter=3.2,
    stencil=CruzAzulBicampeon(),
    frame=1.2,
    frame_fit=0.15,
)


def make():
    return slim_shell.make(PHONE, OPTIONS)


def make_extra_parts():
    return [
        ExtraPart(
            name="Frame (PLA)",
            suffix="frame",
            solid=slim_shell.frame(PHONE, OPTIONS),
            color=FRAME_COLOR,
            z=OPTIONS.back,
        )
    ]


def make_phone():
    return slim_shell.phone_dummy(PHONE, OPTIONS)
