# case-3d-printing

Parametric 3D models for printing, written as code.

Each model is a small Python script. Running it produces the files a slicer
needs (STL / STEP). Change a number at the top of the script, re-run, and you
get a new version of the part.

## Printer

| | |
|---|---|
| Printer | Elegoo Centauri Carbon (enclosed CoreXY) |
| Firmware | v1.1.40 |
| Nozzle | 0.4 mm (default) |
| Build volume | 256 × 256 × 256 mm |
| Slicer | Elegoo Slicer (based on OrcaSlicer) |

## Tech stack

- **[build123d](https://build123d.readthedocs.io/)** (Python) for modelling
- **STEP** and **STL** as output formats, both of which Elegoo Slicer opens
- **Elegoo Slicer** to turn the model into G-code for the printer

### Why this and not Three.js or Blender

| Tool | Good for | Why not here |
|---|---|---|
| Three.js | Showing 3D in a browser | It is a renderer, not a modelling tool. It has no real fillets, shells or exact dimensions, and its meshes are often not watertight. Useful later as a web viewer. |
| Blender | Sculpted, organic shapes (figurines, art) | Mesh-based and not dimension-driven. Making a lid fit a box to 0.2 mm is awkward. |
| OpenSCAD | Simple code-based parts | Works, but fillets and chamfers are painful and its language is limited. |
| build123d | Functional parts: cases, brackets, mounts | Chosen. Real CAD kernel (same one as FreeCAD), exact dimensions, easy fillets, plain Python, STEP export. |
| Fusion 360 / Onshape / FreeCAD | Same kind of parts, drawn with a mouse | Good alternatives if you prefer a GUI. Not scriptable from a repo in the same way. |

## Quick start

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python models/test_box.py
```

This writes to `output/`:

- `test_box_body.step` / `.stl`
- `test_box_lid.step` / `.stl`
- `test_box_preview.svg` (line drawing for a quick look)

![Test box preview](output/test_box_preview.svg)

### 3D viewer

`output/viewer.html` is a self-contained three.js viewer of the generated
parts. Open it in any browser (no server needed). To rebuild it after changing
a model:

```bash
cd viewer && npm install && npm run build
```

Other ways to look at the files: drag the STEP or STL into Elegoo Slicer, or
open an STL on GitHub, which renders it in 3D.

To see models in 3D while editing, install the
[OCP CAD Viewer](https://marketplace.visualstudio.com/items?itemName=bernhard-42.ocp-cad-viewer)
extension for VS Code.

## Printing the test box

1. Open Elegoo Slicer and select the Centauri Carbon with the 0.4 mm nozzle.
2. Drag in `test_box_body.step` and `test_box_lid.step` (STEP gives smoother
   curves than STL).
3. Both parts are already in print orientation: flat side down, no supports.
4. Use the default 0.20 mm layer height profile with PLA.
5. Slice, send to the printer, print.

The lid is a friction fit. If it is too tight or too loose, change `CLEARANCE`
in `models/test_box.py` (0.2 mm per side to start with) and re-run.

## Design rules for a 0.4 mm nozzle

- Walls: multiples of the nozzle width. 1.2 mm minimum, 1.6–2.0 mm for cases.
- Clearance between mating parts: 0.2 mm per side for a snug fit, 0.3–0.4 mm for a loose one.
- Overhangs: keep under 45° from vertical, or design the part to print without them.
- Bridges: fine up to roughly 20–30 mm.
- Holes print slightly small. Add 0.2–0.4 mm to the diameter for screws.
- Pick the print orientation while designing. Parts are weakest between layers.

## Layout

```
models/    one Python script per model
output/    generated STEP / STL / preview files and viewer.html
viewer/    three.js viewer source and build script
```
