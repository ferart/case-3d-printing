"""A tied bouquet of three tulips under snowflakes and stars, as a stencil.

Everything returned here is the shape of the HOLES: what gets cut out of the
case back so the phone's own colour shows through. No piece is fully enclosed,
so nothing needs bridges.

Drawn as seen when looking at the back of the phone, centred on the origin,
in millimetres. About 62 mm wide and 105 mm tall.
"""

from dataclasses import dataclass
from math import atan2, degrees

from build123d import Circle, Pos, Rectangle, Rot, SlotCenterToCenter

from casekit.features import petal, star, with_gap


def _line(p0, p1, width):
    """A round-ended slot from p0 to p1."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = (dx**2 + dy**2) ** 0.5
    slot = SlotCenterToCenter(length, width)
    return Pos((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2) * Rot(0, 0, degrees(atan2(dy, dx))) * slot


def _curve(p0, mid, p1, width):
    """A gently bent stem: two slots meeting at mid."""
    return _line(p0, mid, width) + _line(mid, p1, width)


def _snowflake(radius: float, width: float):
    """Six arms. Larger flakes get side twigs; on small ones the twigs would
    close off loose pieces between the arms, so they are left plain."""
    arm = Pos(radius / 2, 0) * Rectangle(radius, width, align=None)
    if radius >= 5:
        twig_len = radius * 0.25
        for sign in (1, -1):
            twig = Pos(twig_len / 2, 0) * Rectangle(twig_len, width, align=None)
            arm += Pos(radius * 0.5, 0) * Rot(0, 0, sign * 50) * twig
    flake = Circle(width * 0.9)
    for i in range(6):
        flake += Rot(0, 0, 30 + i * 60) * arm
    return flake


@dataclass(frozen=True)
class TulipsChristmas:
    gap: float = 0.9  # material left between neighbouring holes
    stem: float = 1.5  # stem width

    def _tulip(self, size: float):
        """Three petals standing on the origin."""
        flower = petal(size, size * 0.44)
        for angle in (25, -25):
            side = Rot(0, 0, angle) * petal(size * 0.95, size * 0.42)
            flower = with_gap(flower, side, self.gap)
        return flower

    def sketch(self):
        g = self.gap
        # Ribbon bow that ties the bouquet.
        knot = (0, -31)
        art = Pos(*knot) * Circle(2.1)
        for angle in (72, -72):
            loop = Pos(*knot) * Rot(0, 0, angle) * petal(12, 6.5)
            art = with_gap(art, loop, g)
        for angle in (148, -148):
            tail = Pos(*knot) * Rot(0, 0, angle) * petal(12, 3.4)
            art = with_gap(art, tail, g)

        # Flowers: (base x, base y, size, lean in degrees).
        flowers = ((0, 15, 18, 0), (-15, 5, 15.5, 16), (15, 3, 15.5, -16))
        for x, y, size, lean in flowers:
            art = with_gap(art, Pos(x, y) * Rot(0, 0, lean) * self._tulip(size), g)

        # Stems down to the bow, then short ends below it.
        stems = (
            ((0, 13), (0.6, -8), (0, -26)),
            ((-14.4, 3.2), (-9.5, -13), (-2.6, -26)),
            ((14.4, 1.2), (9.8, -14), (2.6, -26)),
        )
        for p0, mid, p1 in stems:
            art = with_gap(art, _curve(p0, mid, p1, self.stem), g)
        for x0, x1 in ((0, 0), (-1.8, -4.5), (1.8, 4.5)):
            art = with_gap(art, _line((x0, -35.5), (x1, -47), self.stem), g)

        # Leaves.
        for x, angle in ((-3.6, 38), (3.6, -38)):
            leaf = Pos(x, -24) * Rot(0, 0, angle) * petal(25, 5.5)
            art = with_gap(art, leaf, g)

        # Christmas sky: snowflakes, four-point stars and snow.
        for x, y, r in ((17, 42, 7.5), (-19, 38, 5.8), (-2, 49, 4.2), (-23, -43, 4.2)):
            art += Pos(x, y) * _snowflake(r, 1.1)
        for x, y, r in ((-27, 19, 3.2), (4, 36, 2.6), (27, 20, 2.8), (26, -15, 2.6), (22, -42, 3.0)):
            art += Pos(x, y) * star(4, r, r * 0.32)
        snow = (
            (-9, 44, 1.1), (28, 33, 1.0), (-29, 30, 1.0), (9, 50, 0.9), (-27, 2, 1.0),
            (28, 4, 1.1), (-25, -14, 1.1), (18, -27, 1.0), (-15, -30, 0.9), (29, -33, 0.9),
            (-29, -30, 1.0), (12, -48, 1.0), (-11, -49, 1.1),
        )
        for x, y, r in snow:
            art += Pos(x, y) * Circle(r)
        return art
