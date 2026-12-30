#!/usr/bin/env python3
"""MANUAL bespoke: Charles Hoffman House (88001277), ca.1914, 807 S Third,
Hamilton. Read nomination text + Photos p.1.
Evidence: prominent two-story wood-frame Prairie house, concrete foundation,
multi-hipped roof, heavy ~3ft overhangs with exposed rafter tails, wood
shingles, 8in-exposure wood siding mitered corners, rectilinear multi-faceted
plan, one-story hipped open front porch on two square sided piers (~2x2ft),
four-riser wood steps with lateral short walls, large picture window flanked
by multi-paned shutter-type windows, upper multi-lite/double-hung broad
windows with broad trim, solid oak front door with beveled etched glass,
large corbelled brick chimney at focal point of main hip, cut-away open
porch on second floor of south-projecting wing, contributing rear garage
(NOT modeled: separate building; east footprint projection treated as rear
bay, flagged). Photo: white siding, dark trim/roof, front facade with
projecting north bay (triple upper / double lower banded windows), centre
picture unit, porch at south end, broad upper windows.
Orientation: front faces west to S Third (photo looking east; porch at
south/right, south wing + SW porch match footprint south projection;
open porch west of south wing is outside footprint polygon, as usual).
Footprint 14x17.5m multi-faceted fits main+south wing+east bay.
Heights: Overture ML 4.75m impossible as eave for 2 stories; eave 6.05m,
ridge 8.35m (ML total-ish 8.78 in manifest) by photo proportion, flagged.
Plan: x east, y north; front at -x.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'f3ebe1f7-79d2-4d5d-a839-850d6bf24fea','version':2,
  'outline':[[-114.1579808,46.2388233],[-114.1580644,46.2388182],[-114.1580619,46.238799],[-114.1580713,46.2387984],[-114.1580575,46.23869],[-114.1580326,46.2386915],[-114.1580292,46.2386649],[-114.157934,46.2386707],[-114.1579374,46.2386974],[-114.1579103,46.2386991],[-114.1579183,46.2387618],[-114.1578894,46.2387635],[-114.1578951,46.2388085],[-114.1579783,46.2388035],[-114.1579808,46.2388233]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "88001277", "f3ebe1f7-79d2-4d5d-a839-850d6bf24fea"
EAVE, RIDGE = 6.05, 8.35

def build():
    pts, b = footprint(GERS)
    B = Builder(pts)
    # main block, north bay, south wing, east rear bay (footprint-rooted)
    MX0, MX1, MY0, MY1 = -5.9, 5.4, -6.2, 7.7
    SX0, SX1, SY0 = -3.2, 4.1, -9.0            # south wing (to SY0)
    EX1, EY0, EY1 = 7.3, 1.8, 6.6              # east projection
    # concrete foundation
    B.box("trim", MX0 - .05, MX1 + .05, MY0 - .05, MY1 + .05, 0, 0.5)
    B.box("trim", SX0 - .05, SX1 + .05, SY0 - .05, MY0 + .05, 0, 0.5)
    # main walls
    faces = {"W": ([MX0, MY0], [MX0, MY1]), "E": ([MX1, MY0], [MX1, MY1]),
             "N": ([MX0, MY1], [MX1, MY1]), "S": ([MX0, MY0], [MX1, MY0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.5)
    # north-west projecting bay (photo left: banded windows, slight projection)
    B.box("wall", -6.45, MX0 + 0.1, 4.0, MY1, 0.5, EAVE)
    # south wing walls (2 story; upper SW corner cut away as open porch)
    B.wall([SX0, SY0], [SX0, MY0], EAVE, "wall", 0.5)            # west
    B.wall([SX0, SY0], [SX1, SY0], 3.35, "wall", 0.5)            # south lower
    B.wall([-0.6, SY0], [SX1, SY0], EAVE, "wall", 3.35)          # south upper (set east)
    B.wall([SX1, SY0], [SX1, MY0], EAVE, "wall", 0.5)            # east
    # cut-away porch: deck, corner post, rails, glass door on set-back wall
    B.box("trim", SX0, -0.6, SY0, SY0 + 0.18, 3.28, 3.42)
    B.column(SX0 + 0.18, SY0 + 0.18, 3.35, 5.95, r=0.14, mat="trim", square=True)
    B.box("accent", SX0 + .1, -0.7, SY0 + .02, SY0 + .1, 4.15, 4.28)   # rail
    B.door([SX0, SY0], [SX1, SY0], 0.30, w=0.95, h0=3.42, h1=5.6, transom=False)
    # east rear bay (footprint projection; possibly merged garage - flagged)
    B.box("wall", MX1 - 0.1, EX1, EY0, EY1, 0.5, 5.75)
    # ---- roofs: multi-hipped, heavy overhangs
    B.hip(MX0, MX1, MY0, MY1, EAVE, RIDGE, inset=3.9, mat="roof", over=0.9)
    B.hip(SX0, SX1, SY0, MY0 + 0.6, 5.95, 7.7, inset=2.2, mat="roof", over=0.85)
    B.hip(MX1 - 0.4, EX1, EY0, EY1, 5.75, 7.15, inset=1.7, mat="roof", over=0.7)
    # exposed rafter tails under main eaves (west + north + south)
    x = MX0 - 0.75
    y = MY0 + 0.3
    while y < MY1:
        B.box("trim", MX0 - .95, MX0 - .55, y - .05, y + .05, EAVE - .3, EAVE - .12)
        y += 0.66
    x = MX0 + 0.3
    while x < MX1:
        B.box("trim", x - .05, x + .05, MY1 + .55, MY1 + .95, EAVE - .3, EAVE - .12)
        x += 0.66
    # large corbelled brick chimney at hip focal point
    B.box("accent", -0.62, 0.62, 0.38, 1.62, 6.6, 9.05)
    B.box("accent", -0.75, 0.75, 0.25, 1.75, 8.85, 9.25)
    B.box("trim", -0.79, 0.79, 0.21, 1.79, 9.25, 9.4)
    # ---- open front porch, SW corner west of south wing
    PX0, PX1, PY0, PY1 = -6.35, SX0, -9.15, -5.7
    B.box("wall", PX0, PX1 + 0.1, PY0, PY1, 0.32, 0.58)          # wood deck
    for px, py in [(PX0 + 0.45, PY0 + 0.45), (PX0 + 0.45, PY1 - 0.45)]:
        B.box("wall", px - .3, px + .3, py - .3, py + .3, 0.58, 3.38)  # square sided piers
        B.box("trim", px - .36, px + .36, py - .36, py + .36, 3.25, 3.42)
    # lateral short walls either side of steps
    B.box("wall", PX0 - 0.1, PX0 + 0.55, PY0 + 0.15, PY0 + 0.4, 0.3, 0.92)
    B.box("wall", PX0 - 0.1, PX0 + 0.55, PY1 - 0.4, PY1 - 0.15, 0.3, 0.92)
    B.hip(PX0, PX1 + 0.3, PY0, PY1, 3.48, 4.5, inset=1.5, mat="roof", over=0.75)
    # four-riser steps west, centred on porch
    B.steps([PX0, PY0], [PX0, PY1], 0.5, w=1.7, top=0.58, n=4)
    # front door (oak, etched glass) on south-wing west wall under porch
    B.door([SX0, SY0], [SX0, MY0], 0.52, w=1.05, h0=0.58, h1=2.85, transom=False)
    # ---- west front facade fenestration (photo)
    Wf = faces["W"]
    def tw(y): return (y - MY0) / (MY1 - MY0)
    # north bay: triple band upper, double lower (on projecting bay face)
    bay = ([-6.45, 4.0], [-6.45, MY1])
    B.rect(bay[0], bay[1], 0.52, 2.9, 4.15, 5.55, mullions=2)
    B.rect(bay[0], bay[1], 0.52, 2.5, 1.05, 2.85, mullions=1)
    # centre picture window flanked by multi-paned shutter-type windows
    B.rect(Wf[0], Wf[1], tw(0.9), 3.1, 1.05, 2.85, mullions=2)
    # upper broad multi-lite windows: centre pair + one over porch approach
    for y in (2.3, -0.5, -3.6):
        B.rect(Wf[0], Wf[1], tw(y), 1.45, 4.3, 5.55, mullions=1)
    # ground window south of picture unit, behind porch edge
    B.rect(Wf[0], Wf[1], tw(-4.6), 1.4, 1.05, 2.85, mullions=1)
    # south wing west upper window (above porch roof, photo right)
    B.rect([SX0, SY0], [SX0, MY0], 0.55, 1.3, 4.15, 5.55, mullions=1)
    # ---- other elevations (inferred regular Prairie fenestration)
    Nf = faces["N"]
    for x in (-3.4, 0.2, 3.6):
        t = (x - MX0) / (MX1 - MX0)
        B.rect(Nf[0], Nf[1], t, 1.4, 4.1, 5.55, mullions=1)
        B.rect(Nf[0], Nf[1], t, 1.4, 1.1, 2.85, mullions=1)
    Ef = faces["E"]
    for y in (-4.2, -1.2):
        B.rect(Ef[0], Ef[1], tw(y), 1.4, 4.1, 5.55, mullions=1)
        B.rect(Ef[0], Ef[1], tw(y), 1.4, 1.1, 2.85, mullions=1)
    B.door(Ef[0], Ef[1], tw(0.6), w=0.95, h0=0.5, h1=2.7, transom=False)
    # east bay windows
    B.rect([EX1, EY0], [EX1, EY1], 0.5, 1.6, 3.9, 5.3, mullions=1)
    B.rect([EX1, EY0], [EX1, EY1], 0.5, 1.6, 1.1, 2.8, mullions=1)
    # south wing south lower windows
    B.rect([SX0, SY0], [SX1, SY0], 0.72, 1.5, 1.1, 2.85, mullions=1)
    B.rect([SX0, SY0], [SX1, SY0], 0.30, 1.3, 1.1, 2.85, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hoffman, Charles, House", GERS, B,
                [0.90, 0.88, 0.82, 1], [0.30, 0.27, 0.25, 1], [0.15, 0.18, 0.22, 1],
                EAVE, RIDGE,
                "Manual bespoke from nomination text + Photos p.1 viewed. Two-story Prairie "
                "wood-frame, multi-hipped roof, ~0.9m overhangs with exposed rafter tails, "
                "8in wood siding, projecting north bay with banded windows, centre picture "
                "window flanked by multi-paned units, broad upper multi-lite windows, open "
                "hipped front porch on square sided piers with four-riser steps and lateral "
                "short walls at SW, south wing with cut-away second-floor porch, large "
                "corbelled brick chimney. Front faces west; footprint main+south wing fit, "
                "open porch outside polygon, east projection modeled as rear bay (possible "
                "merged garage, flagged). Overture ML height 4.75m rejected as eave: eave "
                "6.05m, ridge 8.35m by photo proportion. No generator, no photo textures.",
                texture="clapboard")
