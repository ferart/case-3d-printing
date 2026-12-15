"""iPhone 16 Pro Max slim shell with tulips and Christmas motifs cut through the back,
and the name "Gris" beside the camera.

The artwork is holes: the phone's own colour shows through them.
"""

from casekit.art.tulips_christmas import TulipsChristmas
from casekit.designs import slim_shell
from casekit.features import StencilWord
from phones.iphone_16_pro_max.spec import PHONE

TITLE = "iPhone 16 Pro Max case: tulips and Christmas"
PREVIEW_COLORS = ("#b3263a", "#f1ede6")  # (case filament, phone back): placeholders

OPTIONS = slim_shell.Options(
    back=1.2,
    stencil=TulipsChristmas(),
    stencil_beside_camera=StencilWord("Gris", width=23, font="FreeSerif", italic=True),
)


def make():
    return slim_shell.make(PHONE, OPTIONS)


def make_phone():
    return slim_shell.phone_dummy(PHONE, OPTIONS)
