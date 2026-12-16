"""Build one case variant.

Usage:  python build.py <phone>/<variant>        e.g.  python build.py pixel_11_pro/fernando
        python build.py <phone>/<variant> --no-viewer

Runs variants/<phone>/<variant>.py and writes STEP and STL to
output/<phone>/<variant>/, then builds the three.js preview (viewer.html)
next to them. A variant with more than one printed part (EXTRA_PARTS) gets
one STEP and STL per part.
"""

import importlib
import subprocess
import sys
from pathlib import Path

from casekit.export import export_variant

ROOT = Path(__file__).resolve().parent


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or args[0].count("/") != 1:
        sys.exit(__doc__)
    phone_key, variant_key = args[0].split("/")
    if not (ROOT / "variants" / phone_key / f"{variant_key}.py").exists():
        sys.exit(f"No such variant: variants/{phone_key}/{variant_key}.py")

    variant = importlib.import_module(f"variants.{phone_key}.{variant_key}")
    make_phone = getattr(variant, "make_phone", None)
    out = export_variant(
        variant.make(),
        phone_key,
        variant_key,
        variant.TITLE,
        phone=make_phone() if make_phone else None,
        colors=getattr(variant, "PREVIEW_COLORS", ("#3b82c4", "#2a2d33")),
        case_name=getattr(variant, "CASE_NAME", "Case"),
        extras=tuple(getattr(variant, "make_extra_parts", lambda: ())()),
    )

    if "--no-viewer" not in sys.argv:
        if not (ROOT / "viewer" / "node_modules").exists():
            sys.exit("Model written. For the preview, run: (cd viewer && npm install)")
        subprocess.run(
            ["node", "build.mjs", f"{phone_key}/{variant_key}"],
            cwd=ROOT / "viewer",
            check=True,
        )
    print(f"Wrote files to {out}")


if __name__ == "__main__":
    main()
