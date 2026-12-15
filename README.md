# case-3d-printing

Phone cases (and similar parts) for 3D printing, written as code.

Each model is a small Python script. Running it produces the files a slicer
needs (STEP / STL). Change a number at the top of the script, re-run, and you
get a new version of the part.

## Workflow

Every case follows the same five steps.

1. **Define the phone and research it.** Name the exact model. Collect the
   official dimensions (height, width, depth), corner radius, and the position
   and size of the camera bump, buttons, ports, speakers and microphones.
   Record the numbers and their sources in `research/<phone>.md`. Anything not
   in official specs is marked as an estimate to verify with calipers.
2. **Create the model with build123d.** One script per case in
   `models/<phone>_case.py`, with every measurement as a named parameter at
   the top. Running it writes STEP and STL files to `output/<phone>_case/`.
3. **Publish a preview artifact.** The three.js viewer in `viewer/` is built
   from the generated STL and published as a private Claude artifact, so the
   model can be rotated and inspected in a browser.
4. **Review and approve.** Changes are made in the script and the preview is
   republished until the model is approved. Then the artifact is deleted.
5. **Download and print.** The approved STEP / STL files are delivered for
   download (and committed under `output/`). Slicing and printing in Elegoo
   Slicer is done by hand from there.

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
- **three.js** for the browser preview
- **Elegoo Slicer** to turn the model into G-code for the printer

### Why build123d and not Three.js or Blender for modelling

| Tool | Good for | Why not here |
|---|---|---|
| Three.js | Showing 3D in a browser | It is a renderer, not a modelling tool. It has no real fillets, shells or exact dimensions. Used here only for the preview. |
| Blender | Sculpted, organic shapes (figurines, art) | Mesh-based and not dimension-driven. Fitting a case to a phone within 0.2 mm is awkward. |
| OpenSCAD | Simple code-based parts | Works, but fillets and chamfers are painful and its language is limited. |
| build123d | Functional parts: cases, brackets, mounts | Chosen. Real CAD kernel (same one as FreeCAD), exact dimensions, easy fillets, plain Python, STEP export. |
| Fusion 360 / Onshape / FreeCAD | Same kind of parts, drawn with a mouse | Good alternatives if you prefer a GUI. Not scriptable from a repo in the same way. |

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
(cd viewer && npm install)
```

## Building a model and its preview

```bash
.venv/bin/python models/<phone>_case.py      # writes output/<phone>_case/*.step, *.stl, viewer.json
(cd viewer && node build.mjs <phone>_case)   # writes output/<phone>_case/viewer.html
```

`viewer.html` is one self-contained file that opens in any browser, offline.
It is the same file that gets published as the preview artifact.

The model script writes `viewer.json` next to its STL files to tell the viewer
what to show (title, parts, colours). The format is documented at the top of
`viewer/build.mjs`.

## Design rules for a 0.4 mm nozzle

- Walls: multiples of the nozzle width. 1.2 mm minimum, 1.6–2.0 mm for rigid parts.
- Clearance between the phone and the case: start at 0.2–0.3 mm per side and tune after a test print.
- Overhangs: keep under 45° from vertical, or design the part to print without them.
- Bridges: fine up to roughly 20–30 mm.
- Holes and cutouts print slightly small. Add 0.2–0.4 mm.
- Pick the print orientation while designing. Parts are weakest between layers.
- Material: TPU for a flexible case that snaps on; PLA or PETG only for rigid designs that slide or clip on.

## Layout

```
research/  phone measurements and sources, one file per phone
models/    one Python script per case
output/    generated files, one folder per model
viewer/    three.js preview source and build script
```
