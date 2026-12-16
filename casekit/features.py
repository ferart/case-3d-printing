"""Add-ons that any case design can use."""

from dataclasses import dataclass

from math import cos, radians, sin

from build123d import (
    Circle,
    FontStyle,
    Plane,
    Polygon,
    Pos,
    Rectangle,
    Rot,
    mirror,
    offset,
)

from casekit import fonts


@dataclass(frozen=True)
class VerticalText:
    """A word running along the length of the phone on the back of the case."""

    text: str
    length: float = 84.0  # mm, length of the word along the phone
    depth: float = 0.6  # mm debossed into the back (3 layers at 0.2 mm)
    font: str = "DejaVu Sans"
    bold: bool = True
    reads_upward: bool = True  # True: bottom-to-top. False: top-to-bottom.

    def sketch(self):
        """Flat faces, centred on the origin, as placed on the bed side of the back."""
        style = FontStyle.BOLD if self.bold else FontStyle.REGULAR
        probe = fonts.text(self.text, font_size=10, font=self.font, font_style=style)
        size = 10 * self.length / probe.bounding_box().size.X
        text = fonts.text(self.text, font_size=size, font=self.font, font_style=style)
        text = Rot(0, 0, 90 if self.reads_upward else -90) * text
        # The back of the case is seen from below, so mirror left-right.
        return mirror(text, Plane.YZ)


def stencil_text(
    text: str,
    font_size: float,
    font: str = "DejaVu Sans",
    bold: bool = True,
    bridge: float = 0.9,
    width: float | None = None,
    italic: bool = False,
):
    """Text to cut right through a wall, centred on the origin.

    If width is given, font_size is ignored and the text is sized to that width.

    Letters with enclosed areas (O, A, B, P, D, R...) would lose their centres
    when cut out, so each one gets a thin vertical bridge that keeps the centre
    attached, like a spray-paint stencil.
    """
    style = {
        (True, True): FontStyle.BOLDITALIC,
        (True, False): FontStyle.BOLD,
        (False, True): FontStyle.ITALIC,
        (False, False): FontStyle.REGULAR,
    }[(bold, italic)]
    if width is not None:
        probe = fonts.text(text, font_size=10, font=font, font_style=style)
        font_size = 10 * width / probe.bounding_box().size.X
    sketch = fonts.text(text, font_size=font_size, font=font, font_style=style)
    for face in sketch.faces():
        box = face.bounding_box()
        for hole in face.inner_wires():
            x = hole.bounding_box().center().X
            bar = Rectangle(bridge, box.size.Y + 0.2)
            sketch -= Pos(x, box.center().Y) * bar
    return sketch


@dataclass(frozen=True)
class StencilWord:
    """A short word cut through the case, sized by its width."""

    text: str
    width: float
    font: str = "DejaVu Sans"
    bold: bool = True
    italic: bool = False
    bridge: float = 0.9

    def sketch(self):
        return stencil_text(
            self.text, 0, font=self.font, bold=self.bold, italic=self.italic,
            bridge=self.bridge, width=self.width,
        )


def text_on_arc(
    text: str,
    radius: float,
    centre_deg: float,
    step_deg: float,
    font_size: float,
    **kwargs,
):
    """Stencil letters around a circle about the origin, tops pointing inward.

    centre_deg is where the middle of the word sits (270 = bottom of the
    circle); step_deg is the angle between letters.
    """
    sketch = None
    start = centre_deg - step_deg * (len(text) - 1) / 2
    for i, char in enumerate(text):
        if char == " ":
            continue
        angle = start + i * step_deg
        glyph = stencil_text(char, font_size, **kwargs)
        placed = Rot(0, 0, angle) * Pos(radius, 0) * Rot(0, 0, 90) * glyph
        sketch = placed if sketch is None else sketch + placed
    return sketch


def petal(length: float, width: float):
    """A pointed leaf shape standing on the origin, tip at (0, length)."""
    d = (length**2 - width**2) / (4 * width)
    r = d + width / 2
    return (Pos(-d, length / 2) * Circle(r)) & (Pos(d, length / 2) * Circle(r))


def star(points: int, outer: float, inner: float):
    """A star centred on the origin with one point straight up."""
    corners = []
    for i in range(2 * points):
        r = outer if i % 2 == 0 else inner
        a = radians(90 + i * 180 / points)
        corners.append((r * cos(a), r * sin(a)))
    return Polygon(*corners, align=None)


def with_gap(art, shape, gap: float):
    """Adds shape to art, trimmed so a strip of material `gap` wide stays between them."""
    if art is None:
        return shape
    return art + (shape - offset(art, gap))
