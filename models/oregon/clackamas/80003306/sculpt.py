#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003306 Latourette, Charles David, House, Oregon City -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st 56x38.5ft mansard roof gable projections each elevation, south front hip porch iron supports, shingled spandrel panels, bracketed Stick gables, slant bays; photo south side c1900
# Footprint-rooted on Overture GERS cf90c295-b836-4e81-99f4-55c5ccb36f09 (queue area 186 m2, height 7.9, floors None, score 74.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'cf90c295-b836-4e81-99f4-55c5ccb36f09','version':1,
  'outline':[[-122.6084042,45.3560586],[-122.6083687,45.3561002],[-122.6083237,45.3561451],[-122.6083934,45.3561872],[-122.608435,45.3562089],[-122.6085608,45.3560838],[-122.6084517,45.3560289],[-122.6084161,45.3560645],[-122.6084042,45.3560586]]},
]
footprints.use(FOOTPRINTS, name='Latourette, Charles David, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003306'; AZ=180; EAVE=6.2; TOTAL=9.8; FRONT=5
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.93; bcy=1.65; EDGE_DIR=[0.815,-0.580]; NORM=[-0.580,-0.815]
hip_prism(b,bcx,bcy,11.6,17.0,EAVE,TOTAL,over=0.25,yaw=-0.618,ridge_frac=0.72)
band(b,EAVE-0.25,EAVE+0.05,'trim',0.18)
panels(b,0,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 0 L=5.4m floor0
panels(b,0,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 0 L=5.4m floor1
panels(b,1,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 1 L=6.1m floor0
panels(b,1,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 1 L=6.1m floor1
panels(b,2,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor0
panels(b,2,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 2 L=7.2m floor1
panels(b,3,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 3 L=4.0m floor0
panels(b,3,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 3 L=4.0m floor1
panels(b,4,5,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 4 L=17.0m floor0
panels(b,4,5,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 4 L=17.0m floor1
panels(b,5,3,0.9,2.8,w=0.95,arch=False,door_at=1)  # edge 5 L=10.5m floor0
panels(b,5,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 5 L=10.5m floor1
panels(b,6,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 6 L=4.8m floor0
panels(b,6,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 6 L=4.8m floor1
b.porch(FRONT,width_frac=0.7,h=2.9,depth=1.9)
dormer(b,-6.98,-1.84,7.28,w=1.6,d=1.35,h=1.25,yaw=-0.618)
dormer(b,-5.28,-3.05,7.28,w=1.6,d=1.35,h=1.25,yaw=-0.618)
dormer(b,-3.58,-4.26,7.28,w=1.6,d=1.35,h=1.25,yaw=-0.618)
b.chimney(-1.80,1.02,TOTAL+0.75)
# render1 fix: render1: mansard read as hip slab, dormers buried; ridge raised, dormers enlarged

# Independent review fix: mansard roof with gable projections read as a plain hip; steep mansard overlay, front/side gablets, enlarged dormers and iron-support porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
hip_prism(b,bcx,bcy,11.6,17.0,EAVE-1.7,TOTAL,over=0.3,yaw=-0.618,ridge_frac=0.62)
gablet(b,FRONT,t=0.5,w=4.0,h0=EAVE-2.2,h=TOTAL+0.5)
porch_cols(b,FRONT,width_frac=0.7,h=2.9,depth=1.9,ncols=5,col_mat='accent')
dormer(b,-6.98,-1.84,6.83,w=2.1,d=1.65,h=1.7,yaw=-0.618)  # enlarged dormer (was buried)
dormer(b,-5.28,-3.05,6.83,w=2.1,d=1.65,h=1.7,yaw=-0.618)  # enlarged dormer (was buried)
dormer(b,-3.58,-4.26,6.83,w=2.1,d=1.65,h=1.7,yaw=-0.618)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-1.80),b.cy+(1.02),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st 56x38.5ft mansard roof gable projections each elevation, south front hip porch iron supports, shingled spandrel panels, bracketed Stick gables, slant bays; photo south side c1900','Queue footprint 186m2 height 7.9 floors None score 74.2 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
