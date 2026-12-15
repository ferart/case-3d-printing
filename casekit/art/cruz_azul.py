"""Cruz Azul crest and "BICAMPEÓN", drawn as a stencil.

Everything returned here is the shape of the HOLES: what gets cut out of the
case back so the phone's own colour shows through. The case material forms
the rest of the picture.

The crest is a simplified redraw sized so every slot and bridge is printable
with a 0.4 mm nozzle. Drawn as seen when looking at the back of the phone,
centred on the origin, in millimetres.
"""

from dataclasses import dataclass
from math import cos, radians, sin

from build123d import Circle, Polygon, Pos, Rectangle, Rot

from casekit.features import stencil_text, text_on_arc


def _star(outer: float, inner: float):
    points = []
    for i in range(10):
        r = outer if i % 2 == 0 else inner
        a = radians(90 + i * 36)
        points.append((r * cos(a), r * sin(a)))
    return Polygon(*points, align=None)


@dataclass(frozen=True)
class CruzAzulBicampeon:
    crest_diameter: float = 58.0
    stars: int = 11  # one per league title
    word: str = "BICAMPEÓN"
    word_width: float = 56.0
    crest_y: float = 12.0  # crest centre, relative to the centre of the free back area
    word_y: float = -30.0  # word centre, same reference
    bridge: float = 0.9  # width of the strips that hold loose pieces in place

    def crest(self):
        s = self.crest_diameter / 58.0  # the numbers below are for a 58 mm crest
        ring_inner = 22.0 * s  # the solid ring runs from here to the outer edge
        ring_mid = 25.6 * s

        # Blue field: the disc inside the ring, minus the central plaque. The
        # plaque's corners reach into the ring, which is what holds it in place.
        plaque = Rectangle(30 * s, 36 * s)
        art = Circle(ring_inner) - plaque

        # Plaque: DEPORTIVO / cross in a circle / CRUZ AZUL.
        art += Pos(0, 13.6 * s) * stencil_text("DEPORTIVO", 0, width=25 * s, bridge=self.bridge * 0.8)
        art += Pos(0, -13.6 * s) * stencil_text("CRUZ AZUL", 0, width=25 * s, bridge=self.bridge * 0.8)
        halo = Circle(8.2 * s) - Circle(6.6 * s)
        for angle in (45, 135):
            halo -= Rot(0, 0, angle) * Rectangle(20 * s, 1.3 * s)
        art += halo
        art += Rectangle(3.2 * s, 9.4 * s) + Rectangle(9.4 * s, 3.2 * s)

        # Ring: stars over the top, MEXICO along the bottom.
        span = 150.0
        for i in range(self.stars):
            angle = 90 + span / 2 - i * span / (self.stars - 1)
            star = Rot(0, 0, angle - 90) * _star(2.3 * s, 0.95 * s)
            art += Pos(ring_mid * cos(radians(angle)), ring_mid * sin(radians(angle))) * star
        art += text_on_arc(
            "MEXICO", ring_mid, centre_deg=270, step_deg=13, font_size=4.8 * s, bridge=self.bridge * 0.8
        )
        return art

    def sketch(self):
        word = stencil_text(self.word, 0, width=self.word_width, bridge=self.bridge)
        return Pos(0, self.crest_y) * self.crest() + Pos(0, self.word_y) * word
