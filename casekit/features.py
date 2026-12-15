"""Add-ons that any case design can use."""

from dataclasses import dataclass

from build123d import FontStyle, Plane, Rot, Text, mirror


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
        probe = Text(self.text, font_size=10, font=self.font, font_style=style)
        size = 10 * self.length / probe.bounding_box().size.X
        text = Text(self.text, font_size=size, font=self.font, font_style=style)
        text = Rot(0, 0, 90 if self.reads_upward else -90) * text
        # The back of the case is seen from below, so mirror left-right.
        return mirror(text, Plane.YZ)
