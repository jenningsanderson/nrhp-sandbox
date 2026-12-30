#!/usr/bin/env python3
"""MANUAL bespoke: Swan River Community Hall (02000567), 1932 + 1938-45 facade addition.
Read S7 + Photos pp.1,3,5,7,9 (pp.11,13 interior, 15,17 outhouses omitted - separate).
Evidence: one-storey rectangular Bungalow, gabled roof, historic gabled addition on
west facade, concrete foundations, drop lap siding, cedar shingles filling front
gables (addition + original), sheet-metal roof over wood shingles, concrete-block
chimney; centred modern metal six-panel double doors west, simple gabled overhang
exposed rafter ends on milled brackets, hand-painted SWAN RIVER COMMUNITY HALL sign
above overhang, nine-light awning window N+S of facade w/ 1x6 trim + flowerboxes,
louvered vent near apex original gable + rear gable; modern concrete access ramp
centred entry to NW corner w/ metal railings; north+south: drop siding, corner
boards, three six-light awning windows w/ flowerboxes (north only), infilled window
at east end, exposed rafter ends six-inch poles; east rear: vertical composite
paneling, horizontal siding gable, door offset north + step pad, crumbling central pad.
Photos p.1 west front, p.3 NW three-quarter, p.5 north, p.7 south detail, p.9 east rear.
Footprint 25.7x11.6m: main x[-9.9,12.3] y[-5.7,5.8], addition x[-13.3,-9.9] y[-3.9,3.4]
- fits text/photos well. Heights Overture eave 3.81/total 8.37 kept for main
(steep pitch in photos); addition eave 3.0/ridge 5.65 by proportion. x=east,y=north.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'2828b06b-4ed3-4e58-9087-91c004f03565','version':2,
  'outline':[[-114.0286275,48.0949939],[-114.0286307,48.0950944],[-114.0289275,48.0950903],[-114.028927,48.0950732],[-114.0289728,48.0950726],[-114.0289707,48.0950061],[-114.0289251,48.0950067],[-114.0289246,48.0949897],[-114.0286275,48.0949939]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "02000567", "2828b06b-4ed3-4e58-9087-91c004f03565"
EAVE, TOTAL = 3.81, 8.37
MX0, MX1, MY0, MY1 = -9.9, 12.3, -5.7, 5.75     # main hall
AX0, AY0, AY1 = -13.3, -3.9, 3.4                # west addition
AEAVE, ATOTAL = 3.0, 5.65

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main hall walls: concrete foundation, drop lap siding
    main = {"north": ([MX0, MY1], [MX1, MY1]), "south": ([MX1, MY0], [MX0, MY0]),
            "east": ([MX1, MY0], [MX1, MY1]), "west": ([MX0, MY1], [MX0, MY0])}
    for a, bb in main.values():
        B.wall(a, bb, 0.4, "trim", 0, 0.04)
        B.wall(a, bb, EAVE, "wall", 0.4, 0)
    # corner boards
    for cx, cy in [(MX0, MY0), (MX0, MY1), (MX1, MY0), (MX1, MY1)]:
        B.box("trim", cx - .09, cx + .09, cy - .09, cy + .09, 0.4, EAVE)
    # main gable roof, ridge E-W, wide overhang, sheet metal; cedar-shingle gables (trim)
    B.gable(MX0, MX1, MY0, MY1, EAVE, TOTAL, axis="x", mat="roof", over=0.55, gable_mat="trim")
    # exposed rafter-pole ends under north/south eaves (six-inch poles)
    for name in ("north", "south"):
        a, bb = main[name]; n = 24
        for i in range(n):
            B.rect(a, bb, (i + .5) / n, 0.15, EAVE - 0.34, EAVE - 0.04, mat="accent", trim=False, mullions=0)
    # --- west addition (1938-45), lower gable, shingle gable, sign, entry hood
    add = {"west": ([AX0, AY0], [AX0, AY1]), "north": ([AX0, AY1], [MX0, AY1]),
           "south": ([MX0, AY0], [AX0, AY0])}
    for a, bb in add.values():
        B.wall(a, bb, 0.4, "trim", 0, 0.04)
        B.wall(a, bb, AEAVE, "wall", 0.4, 0)
    B.gable(AX0, MX0 + 0.3, AY0, AY1, AEAVE, ATOTAL, axis="x", mat="roof", over=0.45, gable_mat="trim")
    for name in ("north", "south"):
        a, bb = add[name]
        for i in range(5):
            B.rect(a, bb, (i + .5) / 5, 0.13, AEAVE - 0.3, AEAVE - 0.04, mat="accent", trim=False, mullions=0)
    wf = add["west"]
    def tw(y): return (y - AY0) / (AY1 - AY0)
    # centred double doors, six-panel (panel lines as trim strips)
    B.door(wf[0], wf[1], tw(-0.25), w=1.7, h0=0.32, h1=2.5, double=True, transom=False)
    for hh in (0.95, 1.6):
        B.rect(wf[0], wf[1], tw(-0.25), 1.6, hh, hh + 0.07, mat="trim", trim=False, mullions=0)
    # gabled entry overhang on brackets, exposed rafter ends
    B.gable(AX0 - 0.95, AX0 + 0.15, -1.55, 1.05, 2.72, 3.42, axis="x",
            mat="roof", over=0.16, gable_mat="trim")
    for yy in (-1.35, 0.85):  # milled brackets
        B.box("accent", AX0 - 0.75, AX0 - 0.05, yy - 0.07, yy + 0.07, 2.15, 2.72)
    # sign plaque above overhang (geometry only, no text texture)
    B.rect(wf[0], wf[1], tw(-0.25), 2.9, 3.58, 4.18, mat="trim", trim=False, mullions=0)
    B.rect(wf[0], wf[1], tw(-0.25), 2.3, 3.72, 4.02, mat="accent", trim=False, mullions=6)
    # nine-light awning windows N+S of facade + flowerboxes
    for y in (-2.55, 2.05):
        B.rect(wf[0], wf[1], tw(y), 1.0, 1.45, 2.35, mullions=2)
        B.rect(wf[0], wf[1], tw(y), 1.0, 1.72, 1.79, mat="trim", trim=False, mullions=0)
        B.rect(wf[0], wf[1], tw(y), 1.0, 2.02, 2.09, mat="trim", trim=False, mullions=0)
        B.box("accent", AX0 - 0.34, AX0 - 0.02, y - 0.58, y + 0.58, 1.18, 1.42)  # flowerbox
    # cedar-shingle courses on addition gable (dark lines over trim gable)
    for hh, ww in [(3.25, 6.4), (3.7, 5.2), (4.15, 4.0), (4.6, 2.8), (5.05, 1.6)]:
        B.rect(wf[0], wf[1], tw(-0.25), ww, hh, hh + 0.07, mat="accent", trim=False, mullions=0)
    # louvered vents: original front gable apex (visible above addition roof) + rear
    B.rect(main["west"][0], main["west"][1], 0.5, 0.5, 7.35, 7.9, mat="accent", trim=False, mullions=0)
    B.rect(main["east"][0], main["east"][1], 0.5, 0.5, 7.35, 7.9, mat="accent", trim=False, mullions=0)
    # --- access ramp: centred entry running north to NW corner, metal railings
    # sloped deck as stepped slabs west of addition, y[-1.1, 4.6], x ~ AX0-1.5..AX0
    for i in range(14):
        y0 = -1.1 + i * 0.41; hh = 0.34 * (1 - i / 15)
        B.box("trim", AX0 - 1.55, AX0 - 0.05, y0, y0 + 0.43, 0, max(hh, 0.05))
    for i in range(9):  # railing posts + top rail segments (west edge)
        y = -1.0 + i * 0.68; hh = 0.34 * (1 - (y + 1.1) / 5.9)
        B.box("accent", AX0 - 1.58, AX0 - 1.5, y, y + 0.07, hh, hh + 0.92)
    for i in range(12):
        y0 = -1.05 + i * 0.47; hh = 0.34 * (1 - (y0 + 1.1) / 5.9) + 0.9
        B.box("accent", AX0 - 1.58, AX0 - 1.5, y0, y0 + 0.5, hh, hh + 0.07)
    # front railing across addition face south of door (p.1)
    B.box("accent", AX0 - 1.55, AX0 - 1.47, -3.6, -1.1, 0.95, 1.03)
    for y in (-3.6, -2.4, -1.15):
        B.box("accent", AX0 - 1.55, AX0 - 1.47, y, y + 0.07, 0.1, 0.98)
    # --- north & south elevations: three six-light awning windows + infilled east window
    for name, flower in [("north", True), ("south", False)]:
        a, bb = main[name]
        for x in (-5.6, -1.2, 3.2):
            t = (x - MX0) / (MX1 - MX0) if name == "north" else (MX1 - x) / (MX1 - MX0)
            B.rect(a, bb, t, 1.0, 1.7, 2.6, mullions=2)
            B.rect(a, bb, t, 1.0, 2.12, 2.19, mat="trim", trim=False, mullions=0)
            if flower:
                yy = MY1 if name == "north" else MY0
                sgn = 1 if name == "north" else -1
                B.box("accent", x - 0.58, x + 0.58, yy + sgn * 0.02, yy + sgn * 0.34, 1.42, 1.66)
        # infilled window opening at east end (siding panel outline)
        t = (9.6 - MX0) / (MX1 - MX0) if name == "north" else (MX1 - 9.6) / (MX1 - MX0)
        B.rect(a, bb, t, 1.0, 1.7, 2.6, mat="wall", trim=True, mullions=0)
    # --- east rear: vertical paneling overlay, offset-north door + pads
    e = main["east"]
    B.strip(e[0], e[1], 0.4, EAVE, "trim", 0.05)   # composite paneling (pale)
    for i in range(9):  # vertical panel seams
        B.rect(e[0], e[1], (i + .5) / 9, 0.06, 0.4, EAVE, mat="accent", trim=False, mullions=0)
    B.door(e[0], e[1], 0.78, w=1.0, h0=0.18, h1=2.3, transom=False)  # offset north door
    B.box("trim", MX1 + 0.05, MX1 + 1.0, 2.55, 3.75, 0, 0.18)        # step pad
    B.box("trim", MX1 + 0.05, MX1 + 0.9, -0.55, 0.55, 0, 0.12)       # crumbling central pad
    # concrete-block chimney (text; exact position not in photos - near east ridge, flagged)
    B.box("trim", 8.6, 9.35, -3.55, -2.85, 4.6, 7.7)  # south slope, unseen in N/W photos
    B.box("accent", 8.52, 9.43, -3.63, -2.77, 7.58, 7.78)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Swan River Community Hall", GERS, B,
        [0.90, 0.88, 0.82, 1], [0.62, 0.64, 0.66, 1], [0.20, 0.22, 0.24, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Drop-lap siding hall + lower "
        "west gabled addition, cedar-shingle gables, sheet-metal roofs, sign plaque, "
        "entry hood on brackets, nine-light facade windows w/ flowerboxes, access ramp "
        "to NW corner w/ railings, three six-light side windows + infilled east window "
        "each side, paneled east rear w/ offset door. Eave/total Overture 3.81/8.37m "
        "kept; addition 3.0/5.65m by proportion; chimney position inferred (flagged); "
        "outhouses separate, omitted. No generator, no photo textures.",
        texture="clapboard")
