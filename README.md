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
   Record the numbers and their sources in `phones/<phone>/research.md` and
   enter them in `phones/<phone>/spec.py`. Anything not in official specs is
   marked as an estimate to verify with calipers.
2. **Create the variant with build123d.** A variant is one concrete case: a
   phone, a design from `casekit/designs/`, and options such as text. It lives
   in `variants/<phone>/<variant>.py`. Building it writes STEP and STL files to
   `output/<phone>/<variant>/`.
3. **Publish a preview artifact.** The three.js viewer in `viewer/` is built
   from the generated STL and published as a private Claude artifact, so the
   model can be rotated and inspected in a browser.
4. **Review and approve.** Changes are made in the code and the preview is
   republished until the model is approved. Then the artifact is deleted.
5. **Download and print.** The approved STEP / STL files are delivered for
   download (and committed under `output/`). Slicing and printing in Elegoo
   Slicer is done by hand from there.

## Project structure

```
phones/                  facts about each phone, no design in here
  pixel_11_pro/
    research.md          sources, published vs. estimated values
    spec.py              the measurements as data
  iphone_16_pro_max/     same two files, from Apple's official drawing
casekit/                 shared code, knows no specific phone or variant
  phone.py               the PhoneSpec format every phones/*/spec.py fills in
  designs/               reusable case styles: PhoneSpec + options -> solid
    slim_shell.py        thin one-piece shell with a lip, for TPU
  features.py            add-ons any design can use (debossed text, stencil text)
  art/                   pictures to cut through a case back, not tied to a phone
    cruz_azul.py         Cruz Azul crest and BICAMPEÓN as a stencil
    tulips_christmas.py  tulip bouquet with snowflakes and stars as a stencil
  export.py              writes STEP, STL and the viewer manifest
variants/                concrete cases, one small file each
  pixel_11_pro/
    fernando.py          Pixel 11 Pro + slim shell + "Fernando" on the back
    cruz_azul_bicampeon.py   Pixel 11 Pro + slim shell + Cruz Azul stencil
  iphone_16_pro_max/
    tulips_christmas.py  iPhone 16 Pro Max + slim shell + tulips stencil
output/                  generated files, mirrors variants/
  pixel_11_pro/
    fernando/            .step and .stl (committed), viewer.html (rebuilt on demand)
viewer/                  three.js preview source and build script
build.py                 builds one variant
```

- **New phone:** add `phones/<phone>/` with its research and spec.
- **New variant for a phone** (another name, no text, thicker walls): add one
  short file in `variants/<phone>/`.
- **New case style:** add a file in `casekit/designs/`. It works for every
  phone that has a spec.
- **Corrected measurement:** change it once in `phones/<phone>/spec.py` and
  rebuild the variants for that phone.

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

## Building a variant

```bash
.venv/bin/python build.py pixel_11_pro/fernando
```

This writes to `output/pixel_11_pro/fernando/`:

- `pixel_11_pro_fernando.step` and `.stl`, for Elegoo Slicer
- `viewer.html`, one self-contained file that opens in any browser, offline.
  It is the same file that gets published as the preview artifact.

Add `--no-viewer` to skip the preview.

## Two colours from one filament: stencil backs

With a single filament, contrast comes from the phone itself. Art in
`casekit/art/` is cut right through the case back, so the phone's colour shows
through the holes and the case material forms the rest of the picture.

- Loose pieces (the centre of an O, a plaque inside a ring) are held by thin
  bridges, like a spray-paint stencil.
- Keep slots and bridges at least 0.8 mm wide. Smaller details close up or
  tear, especially in TPU.
- The back is the first layer on the bed, so it takes the bed's surface
  finish.

## Textured sides

A fine grain on the side walls, like a textured print bed, is added in the
slicer and not in the model. In Elegoo Slicer turn on **Fuzzy skin** and set
it to **Contour** so only the outside walls get it, not the holes of the
artwork. Start with thickness 0.2 mm and point distance 0.6 mm. The 3D
preview does not show this texture; the slicer preview does.

## Design rules for a 0.4 mm nozzle

- Walls: multiples of the nozzle width. 1.2 mm minimum, 1.6–2.0 mm for rigid parts.
- Clearance between the phone and the case: start at 0.2–0.3 mm per side and tune after a test print.
- Overhangs: keep under 45° from vertical, or design the part to print without them.
- Bridges: fine up to roughly 20–30 mm.
- Holes and cutouts print slightly small. Add 0.2–0.4 mm.
- Pick the print orientation while designing. Parts are weakest between layers.
- Material: TPU for a flexible case that snaps on; PLA or PETG only for rigid designs that slide or clip on.
