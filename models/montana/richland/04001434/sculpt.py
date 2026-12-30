#!/usr/bin/env python3
"""MANUAL bespoke: Burgess Garage (04001434), Lambert, c.1913.
Read Section 7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: balloon-framed single-story stucco, concrete floor; east false-front
parapet (photo p.7) with two paired 36in double-hung windows where the original
10x10ft sliding door was, relocated sliding door at NE corner (sign panel on it
in photos), passage door in SE corner framed at 45 degrees under cantilevered
roof with ramp (p.1); south exposure three small 4-light windows + one taller
24x36 window at east corner, 9x12ft sliding door in SW corner (flush panel,
p.3/p.5); west gable end two 16in windows off-center near apex (p.9, one
boarded); north four 16in windows (p.11); low-pitch corrugated metal gable
roof, ridge E-W. Footprint ML rectangle 15.7x14.4m fits photos (near-square
garage); heights by photo proportion: eave 3.75, ridge 5.05, parapet 5.45
(manifest 5.0/5.0 area-default superseded, flagged in review).
Plan: x east, y north; east face x=7.8, south y=-7.15.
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
 {'gersId':'303ded1e-bba8-417c-8aa4-0f72e4b73fea','version':4,
  'outline':[[-104.621383,47.683909],[-104.62159,47.68391],[-104.621592,47.683782],[-104.621385,47.68378],[-104.621383,47.683909]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "04001434", "303ded1e-bba8-417c-8aa4-0f72e4b73fea"
X0, X1, Y0, Y1 = -7.8, 7.8, -7.15, 7.1
EAVE, RIDGE, PARAPET = 3.75, 5.05, 5.45

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    south = ([X0, Y0], [6.55, Y0]); north = ([X1, Y1], [X0, Y1])
    west = ([X0, Y1], [X0, Y0]); east = ([X1, -5.9], [X1, Y1])
    chamfer = ([6.55, Y0], [X1, -5.9])  # 45-degree SE passage-door face
    for seg in (south, north, west):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)  # concrete base
    B.wall(east[0], east[1], PARAPET, "wall")           # false front
    B.wall(chamfer[0], chamfer[1], EAVE, "wall")
    B.strip(east[0], east[1], PARAPET - 0.16, PARAPET, "accent", 0.07)  # metal coping
    B.strip(east[0], east[1], 0, 0.35, "trim", 0.05)
    # low-pitch metal gable roof, ridge E-W, tucked behind false front
    ry = (Y0 + Y1) / 2
    B.roof_quad("roof", ([X0 - 0.3, Y0 - 0.3], EAVE), ([X1 - 0.05, Y0 - 0.3], EAVE),
                ([X1 - 0.05, ry], RIDGE), ([X0 - 0.3, ry], RIDGE))
    B.roof_quad("roof", ([X1 - 0.05, Y1 + 0.3], EAVE), ([X0 - 0.3, Y1 + 0.3], EAVE),
                ([X0 - 0.3, ry], RIDGE), ([X1 - 0.05, ry], RIDGE))
    g.triangle("wall", P([X0, Y0], EAVE), P([X0, Y1], EAVE), P([X0, ry], RIDGE))  # west gable
    # east face: paired windows (south/center), sliding door + sign panel (NE)
    def te(y): return (y + 5.9) / (Y1 + 5.9)
    for y in (-3.4, -0.2):
        B.rect(east[0], east[1], te(y), 1.7, 1.35, 3.05, mullions=1)
    B.rect(east[0], east[1], te(4.35), 3.66, 0.05, 3.15, mat="wall", trim=True, mullions=0)
    B.poly(east[0], east[1], te(4.35), 2.7, [(-.5, 1.05), (.5, 1.05), (.5, 2.65), (-.5, 2.65)], "accent", 0.06)
    B.poly(east[0], east[1], te(4.35), 2.5, [(-.5, 1.15), (.5, 1.15), (.5, 2.55), (-.5, 2.55)], "trim", 0.095)  # sign panel
    B.strip(east[0], east[1], 3.22, 3.34, "accent", 0.09)  # sliding track line (photo p.7)
    # SE angled passage door, cantilevered canopy, ramp + railing (photo p.1)
    B.door(chamfer[0], chamfer[1], 0.5, w=1.0, h0=0.45, h1=2.65, transom=False)
    cx, cy = 7.55, -6.9
    g.box("roof", [cx, 2.95, -cy], [2.3, 0.12, 2.3], yaw=math.radians(45))
    g.box("trim", [8.15, 0.22, 7.5], [2.6, 0.44, 1.5], yaw=math.radians(45))   # ramp platform
    for dx, dy in [(0.9, -0.9), (1.5, -0.3), (0.3, -1.5)]:
        g.box("accent", [8.15 + dx * 0.7, 0.85, 7.5 - dy * 0.7], [0.07, 0.85, 0.07])
    g.box("accent", [8.75, 1.28, 7.9], [2.4, 0.07, 0.07], yaw=math.radians(45))
    # south: sliding door panel SW, three small windows, tall window east corner
    def ts(x): return (x - X0) / (6.55 - X0)
    B.poly(south[0], south[1], ts(-6.35), 2.9, [(-.5, 0.05), (.5, 0.05), (.5, 3.45), (-.5, 3.45)], "accent", 0.06)
    B.poly(south[0], south[1], ts(-6.35), 2.74, [(-.5, 0.05), (.5, 0.05), (.5, 3.4), (-.5, 3.4)], "wall", 0.095)
    B.strip(south[0], south[1], 3.45, 3.56, "accent", 0.08)
    for x in (-3.6, -0.2, 3.2):
        B.rect(south[0], south[1], ts(x), 0.62, 1.95, 2.9, mullions=1)
    B.rect(south[0], south[1], ts(5.9), 0.62, 1.55, 3.05, mullions=0)
    # north: four 16in windows with mesh screens (dark accent)
    def tn(x): return (Y1 and (X1 - x) / (X1 - X0))
    for x in (-5.5, -2.0, 1.5, 5.0):
        B.rect(north[0], north[1], tn(x), 0.55, 2.0, 2.9, mullions=0)
    # west gable: two small windows near apex, one boarded (trim)
    def tw(y): return (Y1 - y) / (Y1 - Y0)
    B.rect(west[0], west[1], tw(1.6), 0.55, 2.55, 3.45, mullions=0)
    B.rect(west[0], west[1], tw(-1.8), 0.55, 2.55, 3.45, mat="trim", mullions=0)
    # small stack behind west roof slope (photos p.3/p.9, attribution uncertain)
    B.chimney(-6.4, 2.6, 4.2, 5.6, w=0.55, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Burgess Garage", GERS, B,
        [0.92, 0.90, 0.85, 1], [0.25, 0.26, 0.27, 1], [0.16, 0.18, 0.20, 1],
        EAVE, PARAPET,
        "Manual bespoke from Section 7 + Photos pp.1,3,5,7,9,11 viewed. White stucco single-story garage, east false-front parapet 5.45m, low metal gable ridge 5.05m, eave 3.75m by photo proportion (manifest 5.0/5.0 area-default superseded); paired east windows, NE sliding door with sign panel, 45-degree SE passage door with canopy/ramp, SW sliding door, small screened windows S/N/W. ML footprint 15.7x14.4m used as-is. No generator, no photo textures.",
        texture="stucco")
