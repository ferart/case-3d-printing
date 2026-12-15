"""Quick test: a small parametric box with a friction-fit lid.

Run:  python models/test_box.py
Outputs go to output/ (STEP, STL, and an SVG preview).

All dimensions are in millimetres. Both parts print flat on the bed
with no supports.
"""

from pathlib import Path

from build123d import (
    Axis,
    Box,
    ExportSVG,
    LineType,
    Location,
    Pos,
    export_step,
    export_stl,
    fillet,
)

# --- Parameters (change these and re-run) -----------------------------------
WIDTH = 60.0  # outer X
DEPTH = 40.0  # outer Y
HEIGHT = 25.0  # outer Z of the box body
WALL = 2.0  # 5 perimeters with a 0.4 mm nozzle
FLOOR = 2.0
CORNER_RADIUS = 4.0
LID_THICKNESS = 2.0
LIP_HEIGHT = 4.0  # how far the lid's lip goes into the box
LIP_WALL = 1.6  # 4 perimeters
CLEARANCE = 0.2  # gap per side between lip and inner wall; tune after printing

OUT = Path(__file__).resolve().parent.parent / "output"


def rounded_box(width: float, depth: float, height: float, radius: float):
    """A box sitting on Z=0 with rounded vertical edges."""
    solid = Pos(0, 0, height / 2) * Box(width, depth, height)
    return fillet(solid.edges().filter_by(Axis.Z), radius)


def make_body():
    inner_radius = CORNER_RADIUS - WALL
    outer = rounded_box(WIDTH, DEPTH, HEIGHT, CORNER_RADIUS)
    cavity = rounded_box(WIDTH - 2 * WALL, DEPTH - 2 * WALL, HEIGHT, inner_radius)
    return outer - Pos(0, 0, FLOOR) * cavity


def make_lid():
    """Modelled upside down (plate on the bed, lip pointing up) = print orientation."""
    lip_w = WIDTH - 2 * WALL - 2 * CLEARANCE
    lip_d = DEPTH - 2 * WALL - 2 * CLEARANCE
    lip_radius = CORNER_RADIUS - WALL - CLEARANCE

    plate = rounded_box(WIDTH, DEPTH, LID_THICKNESS, CORNER_RADIUS)
    lip_outer = rounded_box(lip_w, lip_d, LIP_HEIGHT, lip_radius)
    lip_inner = rounded_box(
        lip_w - 2 * LIP_WALL, lip_d - 2 * LIP_WALL, LIP_HEIGHT, lip_radius - LIP_WALL
    )
    return plate + Pos(0, 0, LID_THICKNESS) * (lip_outer - lip_inner)


def export_preview(shape, path: Path):
    """Isometric line drawing so the model can be eyeballed without a 3D viewer."""
    view_origin = (-120, -140, 110)
    visible, hidden = shape.project_to_viewport(view_origin)
    svg = ExportSVG(scale=2)
    svg.add_layer("visible", line_weight=0.4)
    svg.add_layer("hidden", line_weight=0.15, line_type=LineType.ISO_DOT)
    svg.add_shape(visible, layer="visible")
    svg.add_shape(hidden, layer="hidden")
    svg.write(str(path))


def main():
    OUT.mkdir(exist_ok=True)
    body = make_body()
    lid = make_lid()

    for name, part in (("test_box_body", body), ("test_box_lid", lid)):
        assert part.is_valid, f"{name} is not a valid solid"
        export_step(part, str(OUT / f"{name}.step"))
        export_stl(part, str(OUT / f"{name}.stl"), tolerance=0.01, angular_tolerance=0.1)
        size = part.bounding_box().size
        print(
            f"{name}: {size.X:.1f} x {size.Y:.1f} x {size.Z:.1f} mm, "
            f"volume {part.volume / 1000:.1f} cm3"
        )

    # Preview with the lid placed next to the body.
    lid_beside = Location((0, DEPTH + 10, 0)) * lid
    export_preview(body + lid_beside, OUT / "test_box_preview.svg")
    print(f"Wrote files to {OUT}")


if __name__ == "__main__":
    main()
