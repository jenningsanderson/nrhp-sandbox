#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000095 Dupont, Edward D., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st Shingle Style 45x35ft, central bellcast gable E-W parallel street, bellcast-hip north dormer + shed dormers, rectangular/variegated shingles, bay windows, wrap porch columns, red-brick chimney; photo east+north
# Footprint-rooted on Overture GERS 6f5e0549-5131-4c35-a0f4-acb56f07c27a (queue area 178 m2, height 11.1, floors 2, score 73.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6f5e0549-5131-4c35-a0f4-acb56f07c27a','version':1,
  'outline':[[-122.6302392,45.5134399],[-122.6304212,45.5134405],[-122.6304219,45.5133278],[-122.6302399,45.5133272],[-122.6302392,45.5134399]]},
]
footprints.use(FOOTPRINTS, name='Dupont, Edward D., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000095'; AZ=0; EAVE=5.6; TOTAL=9.8; FRONT=0
b=B(REF,wall=(0.6, 0.5, 0.42),roof=(0.33, 0.31, 0.29),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.43; bcy=-1.24; EDGE_DIR=[-1.000,0.005]; NORM=[0.005,1.000]
gable_prism(b,bcx,bcy,14.2,12.5,EAVE,TOTAL,axis='x',over=0.4,yaw=3.137)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 0 L=14.2m floor0
panels(b,0,5,3.9,5.3,w=0.95,arch=False,door_at=None)  # edge 0 L=14.2m floor1
panels(b,1,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=12.5m floor0
panels(b,1,4,3.9,5.3,w=0.95,arch=False,door_at=None)  # edge 1 L=12.5m floor1
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=14.2m floor0
panels(b,2,5,3.9,5.3,w=0.95,arch=False,door_at=None)  # edge 2 L=14.2m floor1
panels(b,3,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=12.5m floor0
panels(b,3,4,3.9,5.3,w=0.95,arch=False,door_at=None)  # edge 3 L=12.5m floor1
b.porch(FRONT,width_frac=0.9,h=2.9,depth=2.2)
dormer(b,0.30,2.99,6.68,w=1.15,d=1.35,h=1.25,yaw=3.137)
dormer(b,-3.11,3.00,6.68,w=1.15,d=1.35,h=1.25,yaw=3.137)
b.chimney(0.00,0.00,TOTAL+0.75)
# render1 fix: render1: bellcast gable shallow, dormers buried; ridge raised

# Independent review fix: sweeping wrap porch with Tuscan supports and bellcast-hip dormer over entry were a slab and buried boxes; columned wrap porch and enlarged dormers added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.92,h=2.9,depth=2.2,ncols=6)
porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.8,h=2.9,depth=2.0,ncols=5)
dormer(b,0.30,2.99,6.23,w=2.1,d=1.65,h=1.7,yaw=3.137)  # enlarged dormer (was buried)
dormer(b,-3.11,3.00,6.23,w=2.1,d=1.65,h=1.7,yaw=3.137)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.00),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1.5st Shingle Style 45x35ft, central bellcast gable E-W parallel street, bellcast-hip north dormer + shed dormers, rectangular/variegated shingles, bay windows, wrap porch columns, red-brick chimney; photo east+north','Queue footprint 178m2 height 11.1 floors 2 score 73.3 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
