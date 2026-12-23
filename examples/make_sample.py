#!/usr/bin/env python3
"""Write a small made-up MECH / STR pair to try the app with.

    python3 examples/make_sample.py            # → examples/sample/

One rectangle in the STR drawing is moved 7.5 mm on purpose, so the offset
check has something to find.  No company drawing is involved.
"""
from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

import ezdxf

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]

import synth  # noqa: E402

SHIFT_MM = 7.5


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "examples" / "sample"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        pair = synth.build_pair(Path(tmp), synth.LEGACY_COMPATIBLE)
        opts = pair.opts
        for path, (ox, oy), dx, name in (
                (pair.mech_path, opts.mech_offset, 0.0, "sample_mech.dxf"),
                (pair.str_path, opts.str_offset, SHIFT_MM, "sample_str.dxf")):
            doc = ezdxf.readfile(path)
            if "NEUTRAL" not in doc.layers:
                doc.layers.add("NEUTRAL")
            x, y = 1500.0 + ox + dx, 8000.0 + oy
            doc.modelspace().add_lwpolyline(
                [(x, y), (x + 200, y), (x + 200, y + 150), (x, y + 150)],
                close=True, dxfattribs={"layer": "NEUTRAL"})
            doc.saveas(path)
            shutil.copyfile(path, out / name)
            print(out / name)


if __name__ == "__main__":
    main()
