#!/usr/bin/env python3
"""MANUAL bespoke: Peterson House (87002350), c.1895, 216 N. Wallace, Bozeman.
Read text + Photo p.1 (caption p.2: looking east, Apr 1987). Facade therefore
WEST to N. Wallace. Evidence: 'one-and-one-half story... L-shaped plan with an
open front porch in the interior joint of the ell'; porch 'shed roof, solid
railing, squared wood posts with decorative knee braces'; 'two-bay facade is
asymmetrical and consists of two offset front entrances with one-over-one
double hung windows'; 'common bond brick with diamond cut shingles in the
gable ends', low concrete foundation; 'gable roof... dark green asphalt
shingles and has two chimneys, one brick and one metal'; trigabled vernacular;
brick rear addition by 1904 + later frame addition west of it (text says rear
'(west)' - contradicts photo caption looking east / facade west; additions
placed EAST/rear per footprint, flagged). Photo p.1: south (right) projecting
gable wing with paired 1/1 window + diamond-shingle gable, north (left)
recessed porch under main roof slope, picket fence (not modeled).
FOOTPRINT: polygon 19.7x11.5m L: west block x[-8.9,6.5] y[-6.1,5.4] plus NE
rear addition x[6.5,10.8] y[-0.4,5.0]. Long E-W extent = house + rear
additions, not facade width; model fills polygon as main+additions, porch
recessed into NW front. Heights: eave 3.4m, ridge 6.4m by photo proportion;
Overture lidar height 6.0m ~ total, manifest total 10.1m rejected (flagged).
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
 {'gersId':'db020989-defa-4fac-93ff-f4e068d22bf0','version':1,
  'outline':[[-111.028099,45.6820684],[-111.0280973,45.6821171],[-111.0283472,45.6821214],[-111.0283508,45.6820208],[-111.0281542,45.6820174],[-111.0281523,45.6820693],[-111.028099,45.6820684]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87002350", "db020989-defa-4fac-93ff-f4e068d22bf0"
EAVE, RIDGE = 3.4, 6.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # south projecting wing x[-8.9,1.5] y[-6.1,0.2]; north main block recessed
    # porch front wall x=-6.9, block x[-6.9,3.0] y[0.2,5.4]; rear additions east
    blocks = [(-8.9, 1.5, -6.1, 0.2), (-6.9, 3.0, 0.2, 5.4),
              (1.5, 6.5, -6.1, 5.4), (6.5, 10.8, -0.4, 5.0)]
    for x0, x1, y0, y1 in blocks:
        B.box("wall", x0, x1, y0, y1, 0, EAVE)
        B.box("trim", x0-.05, x1+.05, y0-.05, y1+.05, 0, 0.45)  # concrete foundation
    # roofs: south wing gable ridge E-W (gable to street, photo); north main
    # gable ridge N-S; rear addition lower gable ridge E-W (third gable)
    B.gable(-8.9, 2.2, -6.1, 0.2, EAVE, RIDGE, axis="x", mat="roof", over=0.35, gable_mat="trim")
    B.gable(-6.9, 3.0, 0.2, 5.4, EAVE, 6.1, axis="y", mat="roof", over=0.35, gable_mat="trim")
    B.gable(2.2, 10.8, -0.4, 5.4, 3.1, 5.2, axis="x", mat="roof", over=0.3, gable_mat="trim")
    B.gable(1.5, 6.5, -6.1, -0.4, 3.1, 4.9, axis="y", mat="roof", over=0.3, gable_mat="wall")
    # diamond-shingle gable detail: small trim diamonds on west gable
    west_s = ([-8.9, -6.1], [-8.9, 0.2])
    for t, h in [(0.5, 5.6), (0.38, 5.0), (0.62, 5.0), (0.5, 4.45)]:
        B.disc(west_s[0], west_s[1], t, 0.42, h, mat="wall", off=0.09, seg=4)
    # paired 1/1 window in south wing west facade (photo) + entrance offset
    B.rect(west_s[0], west_s[1], 0.42, 0.75, 1.05, 2.75, mullions=0)
    B.rect(west_s[0], west_s[1], 0.60, 0.75, 1.05, 2.75, mullions=0)
    # porch in interior joint (NW front): shed roof, squared posts, knee braces,
    # solid railing, two offset entrances (one porch, one south wing north face)
    for y in (0.55, 2.7, 4.95):
        B.column(-8.55, y, 0.45, 3.05, r=0.09, mat="trim", square=True)
        B.box("trim", -8.62, -8.15, y-.06, y+.06, 2.62, 3.02)  # knee brace block
    B.roof_quad("roof", ([-8.95, 0.15], 3.18), ([-8.95, 5.45], 3.18),
                ([-6.75, 5.45], 3.62), ([-6.75, 0.15], 3.62))
    B.box("trim", -8.72, -8.42, 0.35, 5.25, 0.45, 1.12)       # solid railing
    B.box("trim", -8.78, -8.36, 0.35, 5.25, 1.12, 1.22)
    porch_wall = ([-6.9, 0.2], [-6.9, 5.4])
    B.door(porch_wall[0], porch_wall[1], 0.30, w=1.0, h0=0.45, h1=2.65, transom=False)
    B.rect(porch_wall[0], porch_wall[1], 0.72, 0.9, 1.05, 2.65, mullions=0)
    # second offset entrance on south wing north face opening to porch joint
    joint = ([-8.9, 0.2], [-6.9, 0.2])
    B.door(joint[0], joint[1], 0.55, w=0.95, h0=0.45, h1=2.6, transom=False)
    B.box("trim", -9.55, -8.75, 2.0, 3.4, 0, 0.22); B.box("trim", -9.25, -8.75, 2.0, 3.4, 0.22, 0.45)
    # side/rear 1/1 windows, segmental arches on brick rear addition (text)
    south = ([-8.9, -6.1], [6.5, -6.1])
    for t in (0.22, 0.45, 0.72, 0.9): B.arch(south[0], south[1], t, 0.9, 1.05, 2.7)
    north = ([10.8, 5.0], [-8.9, 5.4])
    for t in (0.18, 0.42, 0.68, 0.88): B.arch(north[0], north[1], t, 0.9, 1.05, 2.7)
    east = ([10.8, -0.4], [10.8, 5.0])
    for t in (0.3, 0.7): B.arch(east[0], east[1], t, 0.9, 1.05, 2.7)
    B.door(east[0], east[1], 0.5, w=0.95, h0=0.1, h1=2.4, transom=False)
    # two chimneys: brick (south wing, photo left) + metal (photo centre)
    B.chimney(-5.5, -3.0, RIDGE-0.6, RIDGE+0.75, w=0.55, mat="wall")
    g.cylinder("accent", [0.8, 5.55, -2.8], 0.14, 1.1, segments=10)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Peterson House", GERS, B,
      [0.52,0.30,0.24,1],[0.16,0.30,0.22,1],[0.18,0.22,0.26,1], EAVE, RIDGE+0.75,
      "Manual bespoke from text + Photo p.1 viewed (looking east, facade west). 1.5-story common-bond brick L-plan, south projecting gable wing w/ paired 1/1 + diamond-shingle gable, recessed NW porch shed roof/squared posts/knee braces/solid railing, two offset entrances, dark-green gable roofs, brick+metal chimneys, rear brick/frame additions filling E footprint. Eave 3.4m ridge 6.4m photo proportion (manifest 10.1m rejected). No generator, no photo textures.",
      texture="brick")
