"""Pixel 11 Pro slim shell with the Cruz Azul crest and BICAMPEÓN cut through the back.

The crest and word are holes: the phone's own colour shows through them.
"""

from casekit.art.cruz_azul import CruzAzulBicampeon
from casekit.designs import slim_shell
from phones.pixel_11_pro.spec import PHONE

TITLE = "Pixel 11 Pro case: Cruz Azul bicampeón"
PREVIEW_COLORS = ("#1f4fa8", "#e9e6df")  # (case filament, phone back): placeholders

# A thinner back than the default 1.6 mm so the phone shows clearly through
# the narrow slots of the letters.
OPTIONS = slim_shell.Options(back=1.2, stencil=CruzAzulBicampeon())


def make():
    return slim_shell.make(PHONE, OPTIONS)


def make_phone():
    return slim_shell.phone_dummy(PHONE, OPTIONS)
