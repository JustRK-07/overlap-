# ISGEC Drawing Overlay

Lays a **structural (STR)** CAD drawing over its **mechanical (MECH)**
counterpart, lines the two up by their grid, and lists where they disagree, in
millimetres.

Industry-guided academic project with
[ISGEC Heavy Engineering](https://www.isgec.com), by Rushabh Kalme.

[![tests](https://github.com/JustRK-07/overlap-/actions/workflows/tests.yml/badge.svg)](https://github.com/JustRK-07/overlap-/actions/workflows/tests.yml)

![The findings panel after a run on the sample drawings: a 7.5 mm offset is found](docs/images/findings.png)

*A run on the made-up sample drawings in this repo. One part was moved 7.5 mm on
purpose, and the check reports it.*

## The problem

The mechanical and structural drawings of one floor are made by different teams,
often in different software. They can use different origins, units and rotation, so
they can't simply be stacked. Comparing them by eye is slow, and a missed mismatch
is only found when steel and equipment don't fit on site.

## What it does

1. **Reads** two `.dxf` or `.dwg` files and keeps track of which is which.
2. **Finds the shared grid** (A, B, C… and 1, 2, 3…) and asks you to confirm it.
3. **Checks the units.** If the file headers disagree with the grid spacing, it
   stops and asks, instead of scaling the drawing wrongly.
4. **Lines the drawings up** with a least-squares fit that ignores bad grid points,
   and refuses a poor fit.
5. **Compares them**: bolts against holes, equipment against supports, outlines,
   clashes, and edges that should line up.
6. **Exports** one combined DXF with each source on its own layers, plus the
   findings as Word, CSV and JSON.

If nothing could be compared, it says so. It never reports "no findings" as
agreement.

```mermaid
flowchart LR
    M[MECH drawing] --> C[Validate, convert<br/>and clean]
    S[STR drawing] --> C
    C --> G[Find grid labels]
    G --> U{You confirm<br/>grid and units}
    U --> F[Fit<br/>Umeyama + RANSAC]
    F --> O[Combined DXF]
    F --> X[Five cross-drawing<br/>checks]
    X --> R[Findings<br/>Word, CSV, JSON]
```

## Results on a real drawing pair

Measured on one real pair of general-arrangement drawings, TP-104 (15.8 MB
mechanical, 8.4 MB structural):

| | |
|---|---|
| Grid intersections matched | 12 of 12 |
| Fit error (RMS) | under 0.001 mm |
| Wrong units caught | the mechanical file says inches but is drawn in millimetres |
| Structural parts recognised | 194 members, 935 plates, 283 bolts |
| Differences reported | 31 |

The 31 differences come from a provisional rule and **have not been confirmed by an
engineer**, so the app marks that run `review_required`. This is one drawing pair,
not a measure of accuracy across projects.

## Try it

Tested on Python 3.13.

```bash
git clone https://github.com/JustRK-07/overlap-.git
cd overlap-
pip install -r requirements.txt
python3 examples/make_sample.py
./run.sh
```

Open <http://localhost:8000>, add `examples/sample/sample_mech.dxf` and
`examples/sample/sample_str.dxf`, press **Start Overlay**, pick the suggested
`TP104-` grid, then press **Continue**.

`.dwg` files also need the free
[ODA File Converter](https://www.opendesign.com/guestfiles/oda_file_converter).

## Tests

```bash
pip install -r requirements-dev.txt pytest httpx
python3 -m pytest -q
```

Most tests build their own drawings with a known offset, rotation and scale, so
results are checked against exact answers. The ones that need the real TP-104
drawings are skipped without them. `tests/verify_fixes.py` re-runs 14 bugs found in review.

## Built with

Python, FastAPI, ezdxf, NumPy, Matplotlib, python-docx, plain JavaScript, pytest.

## Limits

- You confirm the grid labels; the app only suggests them.
- The offset rule's tolerances still need an engineer's sign-off.
- The combined DXF has not been re-checked in AutoCAD since the layer names changed.
- There is no login. `run.sh` only listens on your own computer by default.

## More

- [Technical reference](docs/REFERENCE.md): stages, settings, file formats, HTTP API
- [Fix log](FIXES.md): each defect found in review, its cause and its proof

The real drawings belong to the company and are not included here. No open-source
licence has been chosen for this code.
