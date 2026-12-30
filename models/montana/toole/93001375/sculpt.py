#!/usr/bin/env python3
"""MANUAL bespoke: Bethany Lutheran Church (93001375), Oilmont vicinity, 1914.
Read nomination text S7 + Photos pp.1,3,5,7,9,11,13 (captions even pp.:
east facade, south facade, south & west, reunion x2, interior, north).
Evidence: single-story wood-frame vernacular gable-front church w/ vestibule,
large square tower on east end projecting from front, double panelled doors
w/ narrow lights (tri-pane transoms originally), single double-hung window
above doors boarded over, tower terminates in square steeple skirted and
capped by pyramidal roof, tall knobbed finial, louvered vent each steeple
side; N/S elevations 3 symmetrically placed 1-over-1 double-hung windows
each w/ single wooden shutter; no openings west; concrete foundation,
clapboard + cornerboards, wood-shingle roof, red-brick interior chimney
centred on gable toward west end. South photo: chimney near west, tower
skirt flare, finial ball. Footprint ML 13.6x5.4m E-W fits nave+tower.
Manifest eave 5.0/total 10.39 area-default rejected: eave 3.5, ridge 5.4,
pyramid apex 11.0, finial ball 12.3 by photo proportion vs double doors."""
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
 {'gersId':'11161fc4-7681-4b91-8e1e-344314172024','version':4,
  'outline':[[-111.645006,48.693855],[-111.645191,48.693855],[-111.645191,48.693806],[-111.645006,48.693806],[-111.645006,48.693855]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "93001375", "11161fc4-7681-4b91-8e1e-344314172024"
EAVE, RIDGE = 3.5, 5.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -6.8, 4.4, -2.7, 2.7       # nave
    faces = {"east": ([X1,Y0],[X1,Y1]), "north": ([X1,Y1],[X0,Y1]),
             "west": ([X0,Y1],[X0,Y0]), "south": ([X0,Y0],[X1,Y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)   # concrete foundation
    for cx, cy in ((X0,Y0),(X0,Y1),(X1,Y0),(X1,Y1)):     # cornerboards
        B.box("trim", cx-0.09, cx+0.09, cy-0.09, cy+0.09, 0, EAVE)
    B.gable(X0, X1, Y0, Y1, EAVE, RIDGE, axis="x", mat="roof", over=0.38, gable_mat="wall")
    # 3 windows each N/S with single shutter panel
    for name in ("north", "south"):
        seg = faces[name]
        for t in (0.22, 0.5, 0.78):
            B.rect(seg[0], seg[1], t, 0.85, 1.25, 2.85, mullions=0)
            n, L = B.outward(seg[0], seg[1])
            B.rect(seg[0], seg[1], t + 0.62/L, 0.42, 1.25, 2.85, mat="trim", trim=False, mullions=0)
    # west gable: no openings (text); small louver only in gable peak inferred - omitted
    # red-brick chimney toward west end of ridge
    B.chimney(-4.9, 0, 4.6, 6.15, w=0.62, mat="accent")
    # tower/vestibule projecting east: x4.4..6.8, y+-1.5, to skirt at 6.4
    TX0, TX1, TY = 4.4, 6.8, 1.5
    tfaces = {"east": ([TX1,-TY],[TX1,TY]), "north": ([TX1,TY],[TX0,TY]),
              "south": ([TX0,-TY],[TX1,-TY])}
    for seg in tfaces.values():
        B.wall(seg[0], seg[1], 6.4, "wall")
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)
    for cx, cy in ((TX1,-TY),(TX1,TY)):
        B.box("trim", cx-0.09, cx+0.09, cy-0.09, cy+0.09, 0, 6.4)
    ef = tfaces["east"]
    B.door(ef[0], ef[1], 0.5, w=1.55, h0=0.35, h1=2.55, double=True, transom=True)
    B.steps(ef[0], ef[1], 0.5, w=2.0, top=0.35, n=2)
    # boarded window above doors (trim panel, photo) + tower side windows
    B.rect(ef[0], ef[1], 0.5, 0.85, 3.9, 5.35, mat="trim", trim=False, mullions=1)
    for name in ("north", "south"):
        seg = tfaces[name]
        B.rect(seg[0], seg[1], 0.5, 0.75, 3.9, 5.3, mullions=0)
    # skirted steeple: flared hip skirt 6.4..7.05, belfry inset, pyramid cap
    B.mansard_rect(TX0-0.28, TX1+0.28, -TY-0.28, TY+0.28, 6.4, 7.12, 0.68, mat="roof")
    BX0, BX1, BY = 4.85, 6.35, 1.12
    bfaces = {"east": ([BX1,-BY],[BX1,BY]), "north": ([BX1,BY],[BX0,BY]),
              "west": ([BX0,BY],[BX0,-BY]), "south": ([BX0,-BY],[BX1,-BY])}
    for seg in bfaces.values():
        B.wall(seg[0], seg[1], 8.65, "wall", 7.05, 0)
        B.strip(seg[0], seg[1], 8.45, 8.65, "trim", 0.12)  # cornice
        # louvered vent: dark panel + horizontal slats
        B.rect(seg[0], seg[1], 0.5, 0.62, 7.45, 8.35, mat="accent", trim=True, mullions=0)
        for i in range(5):
            h = 7.55 + i * 0.16
            B.rect(seg[0], seg[1], 0.5, 0.62, h, h+0.055, mat="trim", trim=False, mullions=0)
    # pyramidal steeple roof + knobbed finial on tall rod
    cx, cy = (BX0+BX1)/2, 0
    corners = [(BX0-0.3,-BY-0.3),(BX1+0.3,-BY-0.3),(BX1+0.3,BY+0.3),(BX0-0.3,BY+0.3)]
    for i in range(4):
        a, bb = corners[i], corners[(i+1) % 4]
        g.triangle("roof", P(list(a),8.65), P(list(bb),8.65), P([cx,cy],11.0))
    g.cylinder("accent", [cx, 11.0, -cy], 0.035, 1.05, segments=8)
    g.cylinder("accent", [cx, 12.0, -cy], 0.16, 0.22, segments=12, radius_top=0.10)
    g.cylinder("accent", [cx, 11.8, -cy], 0.10, 0.22, segments=12, radius_top=0.16)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bethany Lutheran Church", GERS, B,
        [0.93,0.92,0.89,1], [0.30,0.28,0.26,1], [0.32,0.27,0.24,1], EAVE, 12.3,
        "Manual bespoke from nomination text S7 + Photos pp.1,3,5,7,13 viewed. White clapboard gable nave (3 shuttered windows/side, blank west), projecting square east tower/vestibule, double doors, boarded upper window, skirted square belfry w/ louvers, pyramidal steeple + knobbed finial, red-brick chimney west. Eave 3.5m/ridge 5.4m/finial 12.3m by photo proportion (manifest area-default heights rejected, flagged). No generator, no photo textures.",
        texture="clapboard")
