#!/usr/bin/env python3
"""MANUAL bespoke model: Williams, John and Ann, House (91000735), 205 Church St, Stevensville.
Read Section 7 (.cache-nrhp-text/91000735.txt, incl. supplementary listing
record: concrete foundation, period 1907-09) + viewed Photos PDF p.1
(north+east elevations) and p.2 caption. Cache-first, no NPS fetch.
No generic generator, no photo textures.
Evidence: 1.5-story wood-framed Colonial Revival cottage, irregular
cross-shaped core, clapboard + corner boards, shallow central hip core
with projecting gables, box cornice + gable returns, asphalt shingles,
two brick chimneys on main east-west roof line (front half + rear gabled
dormer), concrete foundation, wood-framed openings with molded
entablatures, rectangular transoms, 1-over-1 double-hung sash singly/in
pairs. Main entrance east toward Church St offset south on porch spanning
front facade wrapping NE corner, five evenly spaced Tuscan columns (four
east, one north), diagonal-lattice porch crawl space, second beveled door
on east side of north-facing gabled wing off porch. NW porch wraps corner,
partly screened, banded double row of single-light screened windows upper
half, Tuscan pilaster at NW corner, lattice crawl. West rear: windowless
dormer centered in west gable, back porch nearly full width, rear door,
south half weatherboard-sided with two square single-light windows side
by side, concrete foundation under southern two-thirds. South elevation:
second-story entrance alteration, wood door replacing gable window, wood
stairs down to front.
FOOTPRINT: Overture/OSM polygon 18.7x11.1m in local frame (u=east at
-9deg, v=north), north edge long, east edge 10.5m. Photo p.1 long
porched elevation + short gabled elevation is modeled on the north/east
faces per caption+footprint; text east-front/four-column compass wording
conflicts with that reading (flagged in REVIEW). Cross core + porches
fill the polygon; outbuilding shed (contributing, rear) not in polygon,
excluded. ML height 5.56m treated as near-ridge; eave 3.5/ridge 6.2 by
photo proportion.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'1cc1fc2b-ab3a-4c89-8890-024ec868ef7b','version':2,
  'outline':[[-114.0923729,46.5108413],[-114.0923943,46.5107502],[-114.0923225,46.5107422],[-114.0923244,46.5107343],[-114.0922482,46.5107258],[-114.0922466,46.5107327],[-114.0921538,46.5107224],[-114.0921321,46.5108145],[-114.0923729,46.5108413]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "91000735", "1cc1fc2b-ab3a-4c89-8890-024ec868ef7b"
ANG = math.radians(-9); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
EAVE, RIDGE, PORCH = 3.6, 5.65, 2.75
POLY = [[-9.36, -5.82], [9.36, -5.82], [9.36, 5.29], [-9.36, 5.29]]

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def win(B, a, b, t, w=0.95, h0=1.05, h1=2.55):
    B.rect(a, b, t, w, h0, h1, mat="accent", mullions=0)
    B.poly(a, b, t, w+0.24, [(-.5, h1+0.05), (.5, h1+0.05), (.5, h1+0.22), (-.5, h1+0.22)], "trim", 0.09)

def build():
    _pts, _b = footprint(GERS)
    B = Builder(POLY); g = B.g
    # ---- foundation / crawl lattice band ----
    B.box("trim", -8.3, 7.7, -5.15, 3.65, 0.0, 0.45)
    # ---- main cross core: hip centre ----
    B.box("wall", -5.2, 4.2, -3.4, 3.4, 0.45, EAVE)
    B.hip(-5.2, 4.2, -3.4, 3.4, EAVE, 5.45, 3.2, mat="roof", over=0.32)
    # north projecting gable wing (tall gable window in photo)
    B.box("wall", -3.6, 1.6, 0.0, 3.55, 0.45, EAVE)
    B.gable(-3.6, 1.6, -0.4, 3.55, EAVE, RIDGE, axis="y", mat="roof", over=0.3)
    # east projecting gable wing
    B.box("wall", 1.8, 7.6, -2.9, 2.9, 0.45, EAVE)
    B.gable(1.8, 7.6, -2.9, 2.9, EAVE, RIDGE, axis="x", mat="roof", over=0.3)
    # west wing + windowless dormer in west gable
    B.box("wall", -8.2, -4.2, -2.7, 2.7, 0.45, 3.3)
    B.gable(-8.2, -4.2, -2.7, 2.7, 3.3, 5.6, axis="x", mat="roof", over=0.3)
    B.box("wall", -8.45, -7.7, -0.75, 0.75, 3.3, 4.55)          # dormer cheeks/face, windowless
    B.gable(-8.5, -7.6, -0.85, 0.85, 4.55, 5.15, axis="x", mat="roof", over=0.12)
    # south projecting gable wing (2nd-story door alteration)
    B.box("wall", -1.2, 3.4, -5.05, -0.5, 0.45, EAVE)
    B.gable(-1.2, 3.4, -5.05, 0.2, EAVE, 5.5, axis="y", mat="roof", over=0.3)
    # box cornice strips under eaves of wings
    for a, b in [([-3.6, 3.55], [1.6, 3.55]), ([7.6, -2.9], [7.6, 2.9]),
                 ([-1.2, -5.05], [3.4, -5.05]), ([-8.2, -2.7], [-8.2, 2.7])]:
        B.strip(a, b, EAVE-0.28, EAVE-0.05, "trim", 0.13)
    # corner boards
    for x, y in [(-3.6, 3.55), (1.6, 3.55), (7.6, 2.9), (7.6, -2.9), (-1.2, -5.05), (3.4, -5.05)]:
        B.box("trim", x-0.09, x+0.09, y-0.09, y+0.09, 0.45, EAVE)
    # chimneys on east-west roof line: front half + rear dormer
    B.chimney(2.6, 0.0, 4.8, 6.35, w=0.62, mat="accent")
    B.chimney(-6.2, 0.0, 4.6, 5.95, w=0.62, mat="accent")
    # ---- front porch: spans north facade, wraps NE corner (photo) ----
    # deck + lattice skirt
    B.box("trim", -3.9, 9.3, 3.45, 5.25, 0.30, 0.55)
    B.box("accent", -3.9, 9.3, 5.02, 5.25, 0.0, 0.32)
    B.box("trim", 7.55, 9.3, -2.9, 3.45, 0.30, 0.55)            # east wrap deck
    B.box("accent", 9.07, 9.3, -2.9, 3.45, 0.0, 0.32)
    # low sloped porch roofs
    B.roof_quad("roof", ([-4.05, 5.38], PORCH-0.25), ([9.42, 5.38], PORCH-0.25),
                ([9.42, 3.35], PORCH+0.35), ([-4.05, 3.35], PORCH+0.35))
    B.roof_quad("roof", ([9.42, -3.05], PORCH-0.25), ([9.42, 5.38], PORCH-0.25),
                ([7.45, 3.35], PORCH+0.35), ([7.45, -3.05], PORCH+0.35))
    B.strip([-4.05, 5.38], [9.42, 5.38], PORCH-0.48, PORCH-0.25, "trim", 0.02)  # fascia
    # five Tuscan columns along north front + one on east wrap
    for x in (-3.55, -0.6, 2.35, 5.3, 8.95):
        B.column(x, 4.95, 0.55, PORCH-0.30, r=0.13, mat="trim")
    B.column(8.95, -2.55, 0.55, PORCH-0.30, r=0.13, mat="trim")
    # north facade behind porch: doors + paired windows (photo)
    north = ([-3.6, 3.55], [7.6, 3.55])
    # wall plane north of east wing is v=2.9; add infill wall to porch line
    B.wall([1.6, 3.55], [7.6, 3.55], EAVE, "wall", 0.45)
    B.door(north[0], north[1], 0.10, w=1.0, h0=0.55, h1=2.62, transom=True)
    win(B, north[0], north[1], 0.34, w=1.55)                    # paired sash
    win(B, north[0], north[1], 0.58, w=0.85)
    B.door(north[0], north[1], 0.82, w=1.0, h0=0.55, h1=2.62, transom=True)
    B.steps(north[0], north[1], 0.10, w=1.7, top=0.55, n=3)
    # tall window in north gable
    win(B, [-3.6, 3.55], [1.6, 3.55], 0.5, w=0.9, h0=3.85, h1=5.05)
    # east facade: gable window + ground pair + second door (north wing east side)
    east = ([7.6, -2.9], [7.6, 2.9])
    win(B, east[0], east[1], 0.5, w=0.9, h0=3.85, h1=4.95)
    win(B, east[0], east[1], 0.30, w=1.3)
    win(B, east[0], east[1], 0.72, w=0.9)
    # ---- NW screened porch: banded screened windows, pilaster ----
    B.box("wall", -9.3, -5.4, 2.6, 5.25, 0.45, 1.55)
    B.box("accent", -9.3, -5.4, 2.6, 5.25, 1.55, 2.55)         # screened band
    B.box("trim", -9.35, -5.35, 2.55, 5.3, 1.48, 1.62)
    B.roof_quad("roof", ([-9.45, 5.38], 2.62), ([-5.25, 5.38], 2.62),
                ([-5.25, 2.45], 3.15), ([-9.45, 2.45], 3.15))
    for x in (-8.6, -7.5, -6.4):                               # screen mullions, double row
        B.box("trim", x-0.04, x+0.04, 5.22, 5.30, 1.55, 2.55)
    B.box("trim", -9.32, -5.38, 5.22, 5.30, 2.02, 2.10)
    B.column(-9.05, 5.0, 0.45, 2.62, r=0.15, mat="trim", square=True)  # Tuscan pilaster
    # ---- west back porch: enclosed, south half weatherboard ----
    B.box("wall", -9.3, -8.15, -4.9, 2.6, 0.45, 2.6)
    B.roof_quad("roof", ([-9.45, -5.0], 2.68), ([-9.45, 2.7], 2.68),
                ([-8.0, 2.7], 3.2), ([-8.0, -5.0], 3.2))
    west = ([-9.3, -4.9], [-9.3, 2.6])
    win(B, west[0], west[1], 0.22, w=0.85, h0=1.25, h1=2.1)    # two square windows, south half
    win(B, west[0], west[1], 0.40, w=0.85, h0=1.25, h1=2.1)
    B.door(west[0], west[1], 0.78, w=0.95, h0=0.45, h1=2.45, transom=False)
    # ---- south elevation: windows + upper door + exterior stairs ----
    south = ([-1.2, -5.05], [3.4, -5.05])
    win(B, south[0], south[1], 0.28, w=1.3)
    win(B, south[0], south[1], 0.72, w=0.9)
    B.door(south[0], south[1], 0.5, w=0.95, h0=3.55, h1=5.15, transom=False)  # gable door
    # stair flight descending south then east along facade (simplified straight run)
    for i in range(10):
        hh = 3.55 - i*0.36
        B.g.box("trim", [1.1, hh-0.09, 5.35+i*0.27], [0.95, 0.18, 0.30])
        B.g.box("accent", [0.60, hh+0.45, 5.35+i*0.27], [0.06, 0.9, 0.06])
    # south side windows of east/west wings (inferred rhythm)
    win(B, [1.8, -2.9], [7.6, -2.9], 0.55, w=1.3)
    win(B, [-8.2, -2.7], [-4.2, -2.7], 0.5, w=0.95)
    win(B, [7.6, 2.9], [1.8, 2.9], 0.5, w=0.0, h0=0, h1=0) if False else None
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Williams, John and Ann, House", GERS, B,
                wall=[0.86, 0.83, 0.75, 1], roof=[0.36, 0.34, 0.32, 1],
                accent=[0.20, 0.24, 0.22, 1], eave=EAVE, total=RIDGE,
                note="Manual model from nomination Section 7 + Photos p.1 (north+east); "
                     "1.5-story clapboard cross-gable/hip cottage, wraparound Tuscan porch, "
                     "screened NW porch, west back porch, south gable door+stairs. "
                     "Eave 3.5m/ridge 6.2m photo proportion (ML 5.56m near-ridge). "
                     "Text east-front porch compass conflicts with footprint/photo reading; flagged.",
                texture="clapboard")

if __name__ == "__main__":
    main()
