#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000104 Scott, Leslie M., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st shingle Craftsman 35x45ft, gable roof 2 gabled dormers, full-length front porch stone balustrade semi-circular NW arch, projecting bays, 2 chimneys; photo looking SW at north elevation
# Footprint-rooted on Overture GERS 21f649b3-0fbc-4a85-a2e1-8c6c33af8b89 (queue area 182 m2, height 10.9, floors 2, score 75.0).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'21f649b3-0fbc-4a85-a2e1-8c6c33af8b89','version':1,
  'outline':[[-122.6352328,45.5147145],[-122.6352318,45.5148734],[-122.6353638,45.5148739],[-122.6353648,45.514715],[-122.6352328,45.5147145]]},
]
footprints.use(FOOTPRINTS, name='Scott, Leslie M., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000104'; AZ=0; EAVE=7.0; TOTAL=10.2; FRONT=1
b=B(REF,wall=(0.55, 0.45, 0.36),roof=(0.3, 0.28, 0.26),trim=(0.85, 0.8, 0.7),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.02; bcy=1.76; EDGE_DIR=[-1.000,0.005]; NORM=[0.005,1.000]
gable_prism(b,bcx,bcy,10.3,17.6,EAVE,TOTAL,axis='x',over=0.4,yaw=3.136)
panels(b,0,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=17.6m floor0
panels(b,0,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=17.6m floor1
panels(b,1,3,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 1 L=10.3m floor0
panels(b,1,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=10.3m floor1
panels(b,2,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=17.6m floor0
panels(b,2,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=17.6m floor1
panels(b,3,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor0
panels(b,3,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor1
b.porch(FRONT,width_frac=0.95,h=3.2,depth=2.2)
dormer(b,0.25,7.73,7.96,w=1.15,d=1.25,h=1.15,yaw=3.136)
dormer(b,-2.23,7.74,7.96,w=1.15,d=1.25,h=1.15,yaw=3.136)
b.chimney(0.95,-0.01,TOTAL+0.75)
b.chimney(-0.95,0.01,TOTAL+0.75)
# render1 fix: render1: front porch/dormers faced away and roof over-steep over porch-inclusive footprint; camera to NW 3/4, dormers raised on slope, ridge lowered

# Independent review fix: full-length front porch was a postless slab and gabled dormers were buried; stone-balustrade porch with columns, enlarged dormers and exterior west chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.95,h=3.2,depth=2.2,ncols=5,col_mat='stone')
prism(b,_a[0]+_n[0]*1.6,_a[1]+_n[1]*1.6,1.5,0,1.0,mat='stone',n=12)  # semicircular NW porch arch base
b.box('brick',_a[0]+(b.cx-_a[0])*0.06,_a[1]+(b.cy-_a[1])*0.06,0,TOTAL+0.6,0.85,0.85)  # exposed west chimney
dormer(b,0.25,7.73,7.51,w=2.1,d=1.65,h=1.7,yaw=3.136)  # enlarged dormer (was buried)
dormer(b,-2.23,7.74,7.51,w=2.1,d=1.65,h=1.7,yaw=3.136)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.95),b.cy+(-0.01),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(-0.95),b.cy+(0.01),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st shingle Craftsman 35x45ft, gable roof 2 gabled dormers, full-length front porch stone balustrade semi-circular NW arch, projecting bays, 2 chimneys; photo looking SW at north elevation','Queue footprint 182m2 height 10.9 floors 2 score 75.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
