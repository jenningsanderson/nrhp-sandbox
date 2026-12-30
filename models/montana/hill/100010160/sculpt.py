#!/usr/bin/env python3
"""MANUAL bespoke: Northern Montana College Girls Residence Hall (100010160),
Havre, 1936, Frank Bossuot, PWA; later Donaldson Hall.
NPS Text+Photos PDFs = 'Unknown Asset' (not digitized, listed 2024);
sculpted from MSU-Northern history page + circa-1930s/2004 photos (viewed)
+ SHPO/news summaries, labeled secondary. Evidence: Collegiate Gothic,
fireproof brick, four stories (3 over raised basement), long rectangular
block, steep slate gable roof, central projecting gabled entrance pavilion
with light stone ground floor + arched entrance + grouped windows in
gable, regular paired sash windows with stone trim on wings, stone
stringcourses. Footprint Overture 50x12m + central north projection
7.7x5m = entrance pavilion (principal facade north, per footprint).
Heights: eave 10.4m, ridge 14.6m, pavilion gable 15.4m by photo proportion
(ML height 8.05m rejected as below eave for 3 stories+basement, flagged).
Local coords = footprint plan metres (x east, y north), near axis-aligned.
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
 {'gersId':'582c5e63-bb49-474e-9805-b953652bbb0a','version':2,
  'outline':[[-109.6873665,48.5421027],[-109.687368,48.541994],[-109.6870986,48.5419918],[-109.6867332,48.5419887],[-109.6866925,48.5419884],[-109.6866904,48.5420952],[-109.6869721,48.5420975],[-109.6869712,48.5421427],[-109.6870757,48.5421435],[-109.6870765,48.5421003],[-109.6873665,48.5421027]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100010160", "582c5e63-bb49-474e-9805-b953652bbb0a"
EAVE, RIDGE = 10.4, 14.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -24.9, 25.0, -6.5, 5.5   # main block (south Y0, north Y1)
    PX0, PX1, PY1 = -3.4, 4.4, 10.35          # entrance pavilion, north
    north = ([X0, Y1], [PX0, Y1]); north2 = ([PX1, Y1], [X1, Y1])
    south = ([X1, Y0], [X0, Y0]); west = ([X0, Y0], [X0, Y1]); east = ([X1, Y1], [X1, Y0])
    pav_n = ([PX0, PY1], [PX1, PY1]); pav_w = ([PX0, Y1], [PX0, PY1]); pav_e = ([PX1, PY1], [PX1, Y1])
    for seg in [north, north2, south, west, east]:
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.15, "trim", 0.07)          # stone basement
        for h in (4.35, 7.55):                                   # stringcourses
            B.strip(seg[0], seg[1], h, h + 0.22, "trim", 0.06)
        B.strip(seg[0], seg[1], EAVE - 0.35, EAVE, "trim", 0.10) # eave cornice
    # pavilion: stone ground floor, brick above, taller gable
    for seg in [pav_n, pav_w, pav_e]:
        B.wall(seg[0], seg[1], 13.2, "wall")
        B.strip(seg[0], seg[1], 0, 4.35, "trim", 0.04)           # light stone base storey
        B.strip(seg[0], seg[1], 7.55, 7.77, "trim", 0.06)
    # main steep gable roof, ridge E-W; gable ends brick
    ry = (Y0 + Y1) / 2
    B.roof_quad("roof", ([X0 - 0.35, Y0 - 0.35], EAVE), ([X1 + 0.35, Y0 - 0.35], EAVE),
                ([X1 + 0.35, ry], RIDGE), ([X0 - 0.35, ry], RIDGE))
    B.roof_quad("roof", ([X1 + 0.35, Y1 + 0.35], EAVE), ([X0 - 0.35, Y1 + 0.35], EAVE),
                ([X0 - 0.35, ry], RIDGE), ([X1 + 0.35, ry], RIDGE))
    for x in (X0, X1):
        g.triangle("wall", P([x, Y0], EAVE), P([x, Y1], EAVE), P([x, ry], RIDGE))
        # gable-end windows
        seg = ([x, Y0], [x, Y1]) if x == X0 else ([x, Y1], [x, Y0])
        for h0 in (1.7, 4.9, 8.1):
            B.rect(seg[0], seg[1], 0.5, 1.5, h0, h0 + 1.9, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 0.9, 11.2, 12.6, mullions=0)
    # pavilion cross-gable roof, ridge N-S, peak above main ridge
    px = (PX0 + PX1) / 2
    B.roof_quad("roof", ([PX1 + 0.3, PY1 + 0.3], 12.6), ([PX1 + 0.3, Y1 - 1.5], 12.6),
                ([px, Y1 - 1.5], 15.4), ([px, PY1 + 0.3], 15.4))
    B.roof_quad("roof", ([PX0 - 0.3, Y1 - 1.5], 12.6), ([PX0 - 0.3, PY1 + 0.3], 12.6),
                ([px, PY1 + 0.3], 15.4), ([px, Y1 - 1.5], 15.4))
    g.triangle("wall", P([PX0, PY1 + 0.32], 12.6), P([PX1, PY1 + 0.32], 12.6), P([px, PY1 + 0.32], 15.4))
    # wing windows: paired sash, 3 floors + basement, regular bays
    def wing(seg, n):
        for i in range(n):
            t = (i + 0.5) / n
            for h0 in (1.75, 4.95, 8.15):
                B.rect(seg[0], seg[1], t, 1.55, h0, h0 + 1.95, mullions=1)
            B.rect(seg[0], seg[1], t, 1.3, 0.25, 0.95, mullions=1)
    wing(north, 6); wing(north2, 6); wing(south, 14)
    # pavilion front: arched entrance in stone storey, grouped windows above
    B.arch(pav_n[0], pav_n[1], 0.5, 2.3, 0.15, 3.7, mat="accent")
    B.steps(pav_n[0], pav_n[1], 0.5, w=3.2, top=0.35, n=2)
    for h0 in (4.95, 8.15):
        B.rect(pav_n[0], pav_n[1], 0.5, 3.1, h0, h0 + 1.95, mullions=2)
    B.rect(pav_n[0], pav_n[1], 0.5, 1.7, 11.0, 12.9, mullions=1)  # gable group
    for seg in (pav_w, pav_e):
        B.arch(seg[0], seg[1], 0.55, 1.1, 0.6, 3.2)
        for h0 in (4.95, 8.15):
            B.rect(seg[0], seg[1], 0.55, 1.3, h0, h0 + 1.95, mullions=1)
    # south (rear) centre door, inferred
    B.door(south[0], south[1], 0.5, w=1.6, h0=0.15, h1=2.9, double=True, transom=True)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Northern Montana College Girls Residence Hall", GERS, B,
      [0.50, 0.27, 0.20, 1], [0.30, 0.32, 0.36, 1], [0.16, 0.20, 0.26, 1], EAVE, 15.4,
      "Manual bespoke; NPS Text/Photos PDFs not digitized (Unknown Asset) - sculpted from MSU-Northern history photos c.1930s/2004 + SHPO summaries (secondary, labeled). Collegiate Gothic red brick, 3 stories over raised basement, steep slate gable eave 10.4/ridge 14.6m (ML 8.05 rejected, flagged), central north entrance pavilion w/ stone ground floor, arched entry, cross-gable 15.4m, paired sash wings. Footprint 50x12m + pavilion Overture. No generator, no photo textures.",
      texture="brick")
