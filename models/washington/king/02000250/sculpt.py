#!/usr/bin/env python3
"""Allen Farm — contributing garage (matched footprint) — manual sculpt.
Evidence: S7 read (65-acre dairy farm; 1924-25 Craftsman farmhouse, twin
1926 bow-truss barns 40x80ft, milkhouse, and contributing open-frame
gable-roof garage at head of driveway opposite house entrance, end walls
weatherboard under wood-shake gable roof, enclosed shed wings attached to
each side) + Photos pp.7,9,11,13 viewed (farmhouse, garage front gable with
open bay + multi-pane shed wing, twin arch barns + milkhouse).
Matched footprint 10.5x7.0m, ML height 3.19m: too small for farmhouse or
40x80ft barns; size/height fit garage + shed wings, sculpted as that
contributing building, identification inferred and flagged in index.
Local x SW->NE along front (az67), y NW->SE front at y=-3.5 (v az-23)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'fc545f72-59a5-42db-b821-fd45bc2916ca','version':4,
  'outline':[[-121.9489541,47.7513471],[-121.9490831,47.7513098],[-121.9490462,47.7512519],[-121.9489171,47.7512892],[-121.9489541,47.7513471]]},
]
footprints.use(FOOTPRINTS)
REF="02000250"; GERS="fc545f72-59a5-42db-b821-fd45bc2916ca"
f=Frame(GERS,67)
# enclosed shed wings
f.walls_rect(-5.3,-2.6,-3.5,3.5,2.55)
f.walls_rect(2.6,5.3,-3.5,3.5,2.55)
f.shed_roof(-5.3,-2.6,-3.5,3.5,3.15,2.45,low_side="x0",over=0.3)
f.shed_roof(2.6,5.3,-3.5,3.5,3.15,2.45,low_side="x1",over=0.3)
# central open garage bay: back + side walls, front gable, shake roof
f.wall([2.6,3.5],[-2.6,3.5],2.75)
f.wall([-2.6,3.5],[-2.6,-3.5],2.75); f.wall([2.6,-3.5],[2.6,3.5],2.75)
f.tri("wall",(-2.6,-3.5,2.75),(2.6,-3.5,2.75),(0,-3.5,5.0))   # front gable
f.tri("wall",(2.6,3.5,2.75),(-2.6,3.5,2.75),(0,3.5,5.0))      # rear gable
f.gable_roof(-2.6,2.6,-3.5,3.5,2.75,5.0,axis="y",over=0.4,gable_mat="wall")
# dark open-bay interior + front posts + knee braces
f.rect([-2.6,-3.45],[2.6,-3.45],0.5,4.55,0.05,2.6,mat="accent",trim=True,mullions=0)
f.tri("wall",(-5.3,-3.5,2.55),(-2.6,-3.5,2.55),(-2.6,-3.5,3.15))
f.tri("wall",(2.6,-3.5,2.55),(5.3,-3.5,2.55),(2.6,-3.5,3.15))
f.tri("wall",(-2.6,3.5,2.55),(-5.3,3.5,2.55),(-2.6,3.5,3.15))
f.tri("wall",(5.3,3.5,2.55),(2.6,3.5,2.55),(2.6,3.5,3.15))
for x in (-2.45,2.45):
    f.column(x,-3.55,0,2.75,r=0.13,square=True)
    f.box("accent",x-0.07,x+0.07,-3.62,-3.45,1.9,2.7)
f.box("trim",-2.6,2.6,-3.68,-3.5,2.62,2.82)                  # front beam
# shed-wing windows: multi-pane front (photo right wing), side windows, door
f.rect([2.6,-3.5],[5.3,-3.5],0.5,2.0,0.85,2.25,mullions=3)
f.rect([-5.3,-3.5],[-2.6,-3.5],0.5,1.5,0.95,2.2,mullions=2)
for y in (-1.6,1.4):
    f.rect([5.3,-3.5],[5.3,3.5],(y+3.5)/7,1.3,0.95,2.2,mullions=2)
    f.rect([-5.3,3.5],[-5.3,-3.5],(3.5-y)/7,1.3,0.95,2.2,mullions=2)
f.door([5.3,3.5],[-5.3,3.5],0.78,1.0,0.05,2.2,transom=False)  # rear door
for x in (-3.95,3.95):
    f.rect([5.3,3.5],[-5.3,3.5],(5.3-x)/10.6,1.4,0.95,2.2,mullions=2)
f.finish(REF,"Allen, Horatio and Laura, Farm (garage)",GERS,(0.88,0.86,0.80),
         (0.36,0.30,0.25),(0.16,0.17,0.16),2.75,5.0,
         "Garage eave 2.75m/peak 5.0m from photo; Overture ML height 3.19m near eave",
         texture="clapboard")
