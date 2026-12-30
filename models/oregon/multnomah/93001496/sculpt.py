#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93001496 Salmon, W. S., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st+attic Queen Anne weatherboard/shingle, deeply pitched cross-gable roof N/S + west projection, projecting S/E bays, imbricated siding, formal east facade turret spire; photo eastern elevation
# Footprint-rooted on Overture GERS 69329ce2-9bf2-4fc5-8797-68292cc2de86 (queue area 107 m2, height 12.1, floors 3, score 73.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'69329ce2-9bf2-4fc5-8797-68292cc2de86','version':1,
  'outline':[[-122.6529876,45.5161032],[-122.652988,45.5160382],[-122.6527983,45.5160376],[-122.6527979,45.5161026],[-122.6529876,45.5161032]]},
]
footprints.use(FOOTPRINTS, name='Salmon, W. S., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001496'; AZ=90; EAVE=7.0; TOTAL=12.0; FRONT=2
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.33, 0.31, 0.29),trim=(0.92, 0.89, 0.82),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.48; bcy=-0.73; EDGE_DIR=[0.004,1.000]; NORM=[1.000,-0.004]
gable_prism(b,bcx,bcy,7.2,14.8,EAVE,TOTAL,axis='y',over=0.4,yaw=1.566)
panels(b,0,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=7.2m floor0
panels(b,0,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=7.2m floor1
panels(b,1,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=14.8m floor0
panels(b,1,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=14.8m floor1
panels(b,2,2,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 2 L=7.2m floor0
panels(b,2,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor1
panels(b,3,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=14.8m floor0
panels(b,3,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=14.8m floor1
b.porch(FRONT,width_frac=0.7,h=3.0,depth=1.9)
dormer(b,6.51,-0.75,8.32,w=1.15,d=1.35,h=1.25,yaw=1.566)
b.chimney(0.00,0.00,TOTAL+0.75)
b.tower(6.0,2.0,2.6,9.2,2.6)  # conical turret/spire at front corner per photo
# render1 fix: render1: turret hidden inside roof mass, cross-gable shallow; turret moved to front corner, ridge raised

# Independent review fix: formal east facade turret/spire was hidden behind roof and cross-gables absent; front-corner turret, cross-gablet, bay and columned porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
turret(b,_c[0],_c[1],r=1.7,h=EAVE+1.6,spire=3.2,n=8)
gablet(b,FRONT,t=0.45,w=4.4,h0=EAVE-2.0,h=TOTAL+0.6)
bay(b,FRONT,t=0.45,w=3.2,depth=1.0,h0=0.3,h1=6.4)
porch_cols(b,FRONT,width_frac=0.65,h=3.0,depth=1.9,ncols=5)
dormer(b,6.51,-0.75,7.87,w=2.1,d=1.65,h=1.7,yaw=1.566)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.00),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st+attic Queen Anne weatherboard/shingle, deeply pitched cross-gable roof N/S + west projection, projecting S/E bays, imbricated siding, formal east facade turret spire; photo eastern elevation','Queue footprint 107m2 height 12.1 floors 3 score 73.5 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
