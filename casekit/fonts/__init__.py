"""The fonts the designs use, bundled so every computer builds the same letters.

build123d silently falls back to Arial when a font is missing. Text made with
text() below stops with an error instead.

To use another font, add its file and licence to this folder and list it here.
"""

from functools import cache
from pathlib import Path

from build123d import FontStyle, Text
from OCP.Font import Font_FontMgr

FONTS = {
    ("DejaVu Sans", FontStyle.BOLD): "DejaVuSans-Bold.ttf",
    ("FreeSerif", FontStyle.BOLDITALIC): "FreeSerifBoldItalic.ttf",
}


@cache
def _load(font: str, style: FontStyle) -> None:
    file = FONTS.get((font, style))
    if file is None:
        raise ValueError(f"Font {font!r} ({style.name}) is not in casekit/fonts")
    manager = Font_FontMgr.GetInstance_s()
    loaded = manager.CheckFont(str(Path(__file__).parent / file))
    if loaded is None or not manager.RegisterFont(loaded, True):
        raise RuntimeError(f"Could not load casekit/fonts/{file}")


def text(txt: str, font_size: float, font: str, font_style: FontStyle) -> Text:
    """build123d Text, using only the bundled fonts."""
    _load(font, font_style)
    return Text(txt, font_size=font_size, font=font, font_style=font_style)
