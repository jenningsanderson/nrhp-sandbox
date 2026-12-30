#!/usr/bin/env python3
"""Adair (Broadacre) Farm farmhouse, 1915 — manual bespoke sculpt.
Evidence: S7 read (115-acre dairy farm complex; matched footprint is in the
residence cluster and is sculpted as the 1.5-story side-gable Craftsman
bungalow farmhouse: raised concrete foundation, side-gable roof over full-
width recessed front porch on oversized rectangular columns, large gabled
front dormer with Craftsman detailing, coursed shingle siding, bracketed
knee braces, 1/1 double-hung windows, multi-paned French doors off porch,
enclosed rear porch, newer exterior brick chimney; other contributing
buildings - 1922 bow-truss hay barn, garage, woodshed, milkhouse - are
separate footprints, not modeled) + Photos pp.1,3,5 viewed (farmhouse front
behind cast-concrete/chain fence: dormer centre, chimney right, recessed
porch right, French doors left; garage/woodshed gable buildings).
Identification of this 9.2x15.1m footprint as farmhouse (front = long west
side) is inferred from cluster/size, flagged in index.
Local x N->S along west front (az180), y W->E; front y=-4.6."""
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
 {'gersId':'03f05b06-bc6d-4410-8c87-bb6d29cea25a','version':5,
  'outline':[[-121.9653786,47.686419],[-121.9655014,47.6864183],[-121.9654994,47.6862815],[-121.9653767,47.6862823],[-121.9653786,47.686419]]},
]
footprints.use(FOOTPRINTS)
REF="02000249"; GERS="03f05b06-bc6d-4410-8c87-bb6d29cea25a"
f=Frame(GERS,180)
EAVE=3.6; PEAK=6.5
f.walls_rect(-7.6,7.6,-4.6,4.6,EAVE)
f.strip([-7.6,-4.6],[7.6,-4.6],0,0.65,"trim",0.10)   # raised concrete foundation
f.gable_roof(-7.6,7.6,-4.6,4.6,EAVE,PEAK,axis="x",over=0.42)  # broad eaves
# recessed front porch (south half of front): dark recess, oversized columns
f.rect([-7.6,-4.6],[7.6,-4.6],0.72,6.4,0.55,3.35,mat="trim",trim=False,mullions=0)
for x in (0.4,3.0,5.6,7.3): f.column(x,-4.75,0.4,3.45,r=0.30,square=True)
f.box("trim",-0.2,7.6,-5.15,-4.35,0.15,0.42)          # porch floor
f.door([-7.6,-4.6],[7.6,-4.6],0.72,1.7,0.42,2.75,double=True)  # French doors
# French doors + windows, north half of front
f.door([-7.6,-4.6],[7.6,-4.6],0.20,1.7,0.42,2.75,double=True)
f.rect([-7.6,-4.6],[7.6,-4.6],0.38,1.25,1.05,2.6,mullions=1)
# large gabled front dormer, centre
f.walls_rect(-2.3,2.3,-4.7,-2.2,4.7,sides=("s","w","e"))
f.gable_roof(-2.3,2.3,-4.7,-2.0,4.7,6.15,axis="y",over=0.4)
for x in (-1.1,1.1): f.rect([-2.3,-4.7],[2.3,-4.7],(x+2.3)/4.6,1.3,3.8,4.6,mullions=2)
# knee braces under eaves (dark brackets) front
for x in (-6.8,-3.4,0,3.4,6.8):
    f.box("accent",x-0.09,x+0.09,-5.25,-4.55,2.95,3.55)
# side + rear windows; exterior brick chimney south end; enclosed rear porch
for y in (-2.6,0.4,3.0):
    f.rect([-7.6,4.6],[-7.6,-4.6],(4.6-y)/9.2,1.1,1.05,2.6)
    f.rect([7.6,-4.6],[7.6,4.6],(y+4.6)/9.2,1.1,1.05,2.6)
f.rect([-7.6,4.6],[-7.6,-4.6],0.5,1.0,4.1,5.2)   # gable windows
f.rect([7.6,-4.6],[7.6,4.6],0.5,1.0,4.1,5.2)
f.chimney(7.85,1.6,0,7.3,w=0.8,d=1.1,mat="roof")
f.walls_rect(-3.5,1.5,4.6,6.1,2.9,sides=("n","w","e"))   # enclosed rear porch
f.shed_roof(-3.5,1.5,4.4,6.1,3.5,2.9,low_side="y1",over=0.25)
for x in (-2.2,0.2): f.rect([1.5,6.1],[-3.5,6.1],(1.5-x)/5,1.3,1.1,2.4,mullions=2)
for x in (-5.5,4.5): f.rect([7.6,4.6],[-7.6,4.6],(7.6-x)/15.2,1.15,1.05,2.6)
f.finish(REF,"Adair, William and Estella, Farm (farmhouse)",GERS,(0.82,0.80,0.74),
         (0.38,0.34,0.30),(0.18,0.20,0.20),3.6,6.5,
         "1.5-story bungalow eave/peak from photo proportion; Overture ML height 4.98m between eave and peak",
         texture="clapboard")
