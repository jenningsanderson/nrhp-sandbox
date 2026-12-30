#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000621 Baker, Hiram, House, Lebanon -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st Stick/Eastlake Queen Anne balloon frame central mass cross gables, scroll pediments coupled gable windows, varied cladding; photo front corner
# Footprint-rooted on Overture GERS d6d7014a-1315-4e8b-8b0c-59707c7b3512 (queue area 154 m2, height 7.426345348358154, floors None, score 74.0).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d6d7014a-1315-4e8b-8b0c-59707c7b3512','version':2,
  'outline':[[-122.899344,44.538384],[-122.899393,44.538385],[-122.899396,44.538284],[-122.899257,44.538281],[-122.899252,44.538419],[-122.899343,44.538421],[-122.899344,44.538384]]},
]
footprints.use(FOOTPRINTS, name='Baker, Hiram, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000621'; AZ=180; EAVE=5.4; TOTAL=9.4; FRONT=2
b=B(REF,wall=(0.85, 0.81, 0.73),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.69; bcy=-1.59; EDGE_DIR=[1.000,-0.030]; NORM=[-0.030,-1.000]
gable_prism(b,bcx,bcy,11.1,15.3,EAVE,TOTAL,axis='y',over=0.4,yaw=-0.030)
panels(b,0,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=3.9m floor0
panels(b,0,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 0 L=3.9m floor1
panels(b,1,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=11.2m floor0
panels(b,1,4,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 1 L=11.2m floor1
panels(b,2,4,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 2 L=11.0m floor0
panels(b,2,4,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 2 L=11.0m floor1
panels(b,3,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=15.3m floor0
panels(b,3,5,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 3 L=15.3m floor1
panels(b,4,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=7.2m floor0
panels(b,4,2,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 4 L=7.2m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=4.1m floor0
panels(b,5,1,3.9,5.2,w=0.95,arch=False,door_at=None)  # edge 5 L=4.1m floor1
b.porch(FRONT,width_frac=0.5,h=2.7,depth=1.9)
b.chimney(0.54,-1.25,TOTAL+0.75)
# render1 fix: render1: cross-gable mass read as long barn; ridge raised to Queen Anne pitch

# Independent review fix: central hipped-gable front, projecting bays and Eastlake entry porch missing; front gablet, bays and columned porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=4.2,h0=EAVE-1.6,h=TOTAL+0.5)
bay(b,FRONT,t=0.5,w=3.0,depth=0.9,h0=0.3,h1=5.2)
porch_cols(b,FRONT,width_frac=0.42,h=2.7,depth=1.9,ncols=4)
chimney_at(b,b.cx+(0.54),b.cy+(-1.25),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1.5st Stick/Eastlake Queen Anne balloon frame central mass cross gables, scroll pediments coupled gable windows, varied cladding; photo front corner','Queue footprint 154m2 height 7.426345348358154 floors None score 74.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
