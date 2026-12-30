#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003309 Central Building, Brookings -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Colonial Revival 88x44ft redwood shiplap, medium hip roof hipped shingled dormers N/E/W, north front bilateral symmetry, central hip porch square columns double doors, paired windows; photo north front
# Footprint-rooted on Overture GERS fb45aa36-f730-41f4-b483-58484d9c31c2 (queue area 380 m2, height 5.743793964385986, floors 1, score 74.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fb45aa36-f730-41f4-b483-58484d9c31c2','version':2,
  'outline':[[-124.283448,42.0520065],[-124.2834713,42.0518786],[-124.2831578,42.0518472],[-124.2831346,42.0519751],[-124.2832629,42.051988],[-124.2832609,42.0519989],[-124.2833074,42.0520035],[-124.2833094,42.0519926],[-124.283448,42.0520065]]},
]
footprints.use(FOOTPRINTS, name='Central Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003309'; AZ=0; EAVE=5.0; TOTAL=8.2; FRONT=7
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.33, 0.31, 0.29),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.68; bcy=-4.36; EDGE_DIR=[-0.991,0.133]; NORM=[0.133,0.991]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=14.3m floor0
panels(b,1,8,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=26.1m floor0
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=14.3m floor0
panels(b,3,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=10.7m floor0
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=3.9m floor0
panels(b,7,4,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 7 L=11.6m floor0
b.porch(FRONT,width_frac=0.22,h=2.9,depth=1.9)
dormer(b,6.05,0.23,7.16,w=1.7,d=1.35,h=1.25,yaw=3.008)
dormer(b,1.38,0.86,7.16,w=1.7,d=1.35,h=1.25,yaw=3.008)
dormer(b,-3.29,1.48,7.16,w=1.7,d=1.35,h=1.25,yaw=3.008)
# render1 fix: render1: hip too shallow, hipped dormers buried/tiny vs photo; ridge raised, dormers enlarged/seated

# Independent review fix: model was two full stories (eave 6.2/total 9.4) for a main-plus-basement dormered hip (Overture 5.7m, 1 floor); heights lowered, upper window row removed, dormers enlarged, square-column central porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.3,h=2.9,depth=2.0,ncols=4)
[b.box('trim',p[0],p[1],0,EAVE,0.35,0.35) for p in b.pts[::3]]  # corner pilasters
dormer(b,6.05,0.23,6.71,w=2.1,d=1.65,h=1.7,yaw=3.008)  # enlarged dormer (was buried)
dormer(b,1.38,0.86,6.71,w=2.1,d=1.65,h=1.7,yaw=3.008)  # enlarged dormer (was buried)
dormer(b,-3.29,1.48,6.71,w=2.1,d=1.65,h=1.7,yaw=3.008)  # enlarged dormer (was buried)
finish(b,EAVE,TOTAL,['2st Colonial Revival 88x44ft redwood shiplap, medium hip roof hipped shingled dormers N/E/W, north front bilateral symmetry, central hip porch square columns double doors, paired windows; photo north front','Queue footprint 380m2 height 5.743793964385986 floors 1 score 74.6 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
