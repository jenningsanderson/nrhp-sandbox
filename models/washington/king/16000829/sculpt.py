#!/usr/bin/env python3
"""1926 Model Brick Home — manual bespoke sculpt.
Evidence: S7 read (1.5-story Tudor Revival, all-brick skintled walls 22x35ft,
steep side-gable red clay-tile roof, steeply gabled entry vestibule with brick
diamond pattern + recessed door, front shed dormer with diamond-leaded square
casements, French doors + batten shutters to brick patio, SE integral chimney
above gable peak with grouped leaded casements + shutters, rear shed dormer,
daylight basement + integral garage NE, copper gutters) + Text-PDF photos
viewed (primary SW elevation, SE/NE corners, entry, shutters). Separate
Photos PDF not digitized (PNG placeholder returned).
Footprint 11.3m front (35ft=10.7 close) x 9.2m deep vs text 22ft=6.7m:
depth oversize flagged; house sculpted on full footprint depth.
Local x NW->SE along SW front (az137), y SW->NE; front y=-4.6."""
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
 {'gersId':'81e5b3fa-d03e-4368-bfd0-982a954fb479','version':2,
  'outline':[[-122.3028406,47.6434299],[-122.3029298,47.6433731],[-122.3028266,47.6432992],[-122.3027374,47.643356],[-122.3028406,47.6434299]]},
]
footprints.use(FOOTPRINTS)
REF="16000829"; GERS="81e5b3fa-d03e-4368-bfd0-982a954fb479"
f=Frame(GERS,137)
EAVE=3.2; PEAK=7.9
f.walls_rect(-5.6,5.6,-4.6,4.6,EAVE)
f.strip([-5.6,-4.6],[5.6,-4.6],0,0.7,"wall",0.10)      # brick foundation
f.gable_roof(-5.6,5.6,-4.6,4.6,EAVE,PEAK,axis="x",over=0.35)
# entry vestibule projection, NW end of front, steep gable + diamond pattern
f.walls_rect(-4.9,-2.7,-5.7,-4.6,3.0,sides=("s","w","e"))
f.gable_roof(-4.9,-2.7,-5.7,-4.4,3.0,5.4,axis="y",over=0.25)
f.door([-4.9,-5.7],[-2.7,-5.7],0.5,1.05,0.25,2.45,transom=False)
f.disc([-4.9,-5.7],[-2.7,-5.7],0.5,0.6,4.15,mat="trim",ring=True)
f.steps([-4.9,-5.7],[-2.7,-5.7],0.5,1.8,0.25,2)
# front French doors + batten shutters, patio slab
for x in (0.6,2.2):
    f.rect([-5.6,-4.6],[5.6,-4.6],(x+5.6)/11.2,1.25,0.35,2.55,mullions=2)
    for sx in (x-0.95,x+0.95):
        f.rect([-5.6,-4.6],[5.6,-4.6],(sx+5.6)/11.2,0.55,0.5,2.5,mat="accent",trim=False,mullions=0)
f.box("trim",-0.6,3.6,-5.9,-4.6,0,0.22)
f.rect([-5.6,-4.6],[5.6,-4.6],0.88,1.4,0.9,2.5,mullions=2)
# front shed dormer (SE half): face + shed roof back to ridge, square casements
f.wall([-0.2,-4.35],[4.6,-4.35],6.25,h0=3.6)
f.wall([-0.2,-4.35],[-0.2,-0.6],6.25,h0=3.6); f.wall([4.6,-0.6],[4.6,-4.35],6.25,h0=3.6)
f.shed_roof(-0.2,4.6,-4.35,0.2,6.25,7.55,low_side="y0",over=0.2)
for x in (1.0,3.2): f.rect([-0.2,-4.35],[4.6,-4.35],(x+0.2)/4.8,1.5,4.6,6.0,mullions=2)
# SE gable end: integral chimney above peak, grouped casements + shutters
f.chimney(5.75,0,0,8.7,w=0.75,d=1.5)
for y in (-2.9,-1.6,1.6,2.9):
    f.rect([5.6,-4.6],[5.6,4.6],(y+4.6)/9.2,1.05,0.95,2.45,mullions=1)
for y in (-2.2,2.2):
    f.rect([5.6,-4.6],[5.6,4.6],(y+4.6)/9.2,1.25,3.9,5.3,mullions=2)
# NW gable end: paired casements both floors
for y in (-2.4,2.0):
    f.rect([-5.6,4.6],[-5.6,-4.6],(4.6-y)/9.2,1.5,0.95,2.45,mullions=2)
    f.rect([-5.6,4.6],[-5.6,-4.6],(4.6-y)/9.2,1.2,3.9,5.2,mullions=2)
f.rect([-5.6,4.6],[-5.6,-4.6],0.5,0.8,5.9,6.7)  # gable window
# rear NE: wide shed dormer, garage door (NW end), rear entry, windows
f.wall([4.8,3.9],[-4.8,3.9],6.1,h0=3.9)
f.shed_roof(-4.8,4.8,0.0,3.9,7.55,6.1,low_side="y1",over=0.2)
for x in (-3.4,0,3.4): f.rect([4.8,3.9],[-4.8,3.9],(4.8-x)/9.6,1.6,4.5,5.9,mullions=2)
f.door([5.6,4.6],[-5.6,4.6],0.86,2.5,0.0,2.2,double=True,transom=False)  # garage
f.door([5.6,4.6],[-5.6,4.6],0.52,1.0,0.2,2.35,transom=False)
for x in (-1.5,2.2,4.2): f.rect([5.6,4.6],[-5.6,4.6],(5.6-x)/11.2,1.4,1.0,2.5,mullions=2)
f.finish(REF,"1926 Model Brick Home",GERS,(0.52,0.30,0.24),(0.55,0.28,0.20),
         (0.16,0.28,0.26),3.2,7.9,
         "1.5 stories, steep tile side-gable; peak near Overture height 7.73m, eave from photo proportion",
         texture="brick")
