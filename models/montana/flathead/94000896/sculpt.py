#!/usr/bin/env python3
"""MANUAL bespoke: Kalispell Flour Mill (94000896), 506 W Center St.
Read S7/S8 + Photos pp.1,3,5,7,9,11,13,15,17,19,21,23 (captions even).
Evidence: complex; six reinforced-concrete storage tanks built 1909 dominate,
each ~24ft diameter x 85ft high (S8 says 80ft - conflict flagged), circular
bins, formerly passageway at top to demolished wooden elevator north, now
connected to modern metal tanks; one-story brick buildings west (office/scales,
flour warehouses 1+2, first floor of mill) little ornament except corbelling,
random native rock foundation west warehouse; 1980s steel tanks/scale house
east + 1960s fertilizer plant west non-historic. Photos: 3 tanks front row +
3 behind, flat tops with rim, external ladder on front tank, small headhouse
box atop rear, form-work horizontal banding, low brick buildings + canopies
west, shiny modern metal tank + leg towers NW (excluded as modern).
Matched footprint is ONLY the tank cluster (18.4x23.6m wavy merged outline);
model = six concrete tanks 2 rows x 3 (centres x+-3.7, y-7.4/0/7.4, r3.66,
h25.9=85ft) + headhouse/gallery/ladder. Contributing brick buildings west are
OUTSIDE footprint and not modelled (flagged, complex). Overture height 16m
rejected vs text 85ft. Eave=tank rim 25.9, total headhouse 27.9 est.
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
REF, GERS = "94000896", "4c1a625f-2424-41f1-aca9-0279873ed62e"
EAVE, TOP = 25.9, 27.9
def build():
    pts,b = footprint(GERS); B = Builder(pts); g = B.g
    centres = [(x,y) for x in (-3.7,3.7) for y in (-7.4,0.0,7.4)]
    for (x,y) in centres:
        g.cylinder("wall",[x,0,-y],3.88,0.85,segments=16)          # base plinth
        g.cylinder("wall",[x,0.6,-y],3.66,EAVE-0.6,segments=16)    # concrete bin
        # horizontal form-work bands (photo)
        for h in (5.2,9.4,13.6,17.8,22.0):
            g.cylinder("wall",[x,h,-y],3.70,0.16,segments=16)
        g.cylinder("roof",[x,EAVE,-y],3.74,0.32,segments=16,radius_top=3.30)  # rim/cap
        g.cylinder("roof",[x,EAVE+0.28,-y],3.30,0.18,segments=16,radius_top=2.9)
    # top gallery/passageway spine between rows (photo flat top bridge)
    g.box("roof",[0,EAVE+0.55,0],[2.0,0.9,15.6])
    g.box("trim",[0,EAVE+1.05,0],[2.3,0.18,16.0])
    # small headhouse box atop rear tanks (photos pp.1,3)
    g.box("trim",[1.4,EAVE+1.0,-6.4],[3.4,2.0,3.6])
    g.box("roof",[1.4,TOP-0.12,-6.4],[3.8,0.24,4.0])
    B.c=[1.4,6.4]; B.rect([ -0.3,4.58],[3.1,4.58],0.5,0.8,EAVE+0.9,EAVE+1.7,mullions=0)
    # external ladder on SE front tank (photo p.3): rails + rungs, south face
    x,y = 3.7,-7.4
    for dx in (-0.32,0.32):
        g.box("accent",[x+dx,13.0,-(y-3.78)],[0.09,24.6,0.09])
    for i in range(30):
        g.box("accent",[x,1.4+i*0.82,-(y-3.78)],[0.72,0.07,0.07])
    # second ladder, east face of NE tank (photo p.5)
    x,y = 3.7,7.4
    for dy in (-0.32,0.32):
        g.box("accent",[x+3.78,13.0,-(y+dy)],[0.09,24.6,0.09])
    for i in range(30):
        g.box("accent",[x+3.78,1.4+i*0.82,-y],[0.07,0.07,0.72])
    # base doors / small openings south tanks
    B.c=[0,0]
    for x in (-3.7,3.7):
        B.door([x-1.2,-11.06],[x+1.2,-11.06],0.5,w=1.05,h0=0.15,h1=2.45,transom=False)
        B.rect([x-1.2,-11.06],[x+1.2,-11.06],0.82,0.55,3.4,4.3,mullions=0)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Kalispell Flour Mill",GERS,B,
      [0.72,0.70,0.66,1],[0.38,0.37,0.35,1],[0.22,0.23,0.24,1],EAVE,TOP,
      "Manual bespoke from S7/S8+Photos odd pp.1-23. Six 1909 reinforced-concrete tanks 24ft dia x 85ft (25.9m rim, headhouse 27.9 est), 2x3, form bands, ladders, top gallery/headhouse. Footprint is tank cluster only; contributing 1-story brick buildings west outside footprint not modelled (flagged). Modern metal tanks/legs excluded. Overture 16m rejected. No generator, no photo textures.",
      texture="clapboard")
