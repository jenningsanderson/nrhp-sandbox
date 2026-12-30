#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000278 Wells--Guthrie House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st wood-shingle Arts&Crafts L-plan facing south, hipped-gable/gable roof, shed dormer front, large front bay, recessed gabled front porch, 3-sided rear stair tower; photo SE elevation
# Footprint-rooted on Overture GERS e0d29282-aa20-4239-b5b6-36cf61e59051 (queue area 243 m2, height 10.3, floors 2, score 75.0).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e0d29282-aa20-4239-b5b6-36cf61e59051','version':1,
  'outline':[[-122.5948461,45.5181579],[-122.5948447,45.5183203],[-122.5949241,45.5183207],[-122.5949253,45.5182796],[-122.5950492,45.5182792],[-122.5950501,45.5181587],[-122.5948461,45.5181579]]},
]
footprints.use(FOOTPRINTS, name='Wells--Guthrie House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000278'; AZ=180; EAVE=7.0; TOTAL=10.8; FRONT=5
b=B(REF,wall=(0.72, 0.62, 0.5),roof=(0.35, 0.3, 0.25),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.63; bcy=0.01; EDGE_DIR=[1.000,-0.006]; NORM=[-0.006,-1.000]
hip_prism(b,bcx,bcy,15.9,18.0,EAVE,TOTAL,over=0.45,yaw=-0.006,ridge_frac=0.45)
panels(b,0,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=18.0m floor0
panels(b,0,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=18.0m floor1
panels(b,1,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=6.2m floor0
panels(b,1,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=6.2m floor1
panels(b,2,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=4.5m floor0
panels(b,2,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=4.5m floor1
panels(b,3,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=9.7m floor0
panels(b,3,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=9.7m floor1
panels(b,4,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=13.3m floor0
panels(b,4,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 4 L=13.3m floor1
panels(b,5,5,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 5 L=15.9m floor0
panels(b,5,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=15.9m floor1
b.porch(FRONT,width_frac=0.35,h=2.8,depth=1.9)
dormer(b,-1.66,-6.09,8.14,w=1.15,d=1.25,h=1.15,yaw=-0.006)
b.chimney(-0.58,-1.48,TOTAL+0.75)
# render1 fix: render1: south front/porch faced away, hip read as slab; camera to SE 3/4, ridge raised, shed dormer raised

# Independent review fix: hip slab hid the open south gable, shed dormer, front bay and rear stair tower; front gablet, wide shed dormer, bay and three-sided rear tower added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.32,w=4.2,h0=EAVE-1.6,h=TOTAL+0.2)
bay(b,FRONT,t=0.32,w=3.6,depth=1.0,h0=0.3,h1=3.4)
dormer(b,_mid[0]+_n[0]*2.5,_mid[1]+_n[1]*2.5,EAVE+0.7,w=3.4,d=1.7,h=1.5,yaw=_yaw)
turret(b,b.cx-EDGE_DIR[0]*6,b.cy-EDGE_DIR[1]*6,r=1.7,h=EAVE+0.4,spire=1.8,n=6)
porch_cols(b,FRONT,width_frac=0.3,h=2.9,depth=1.9,ncols=3)
chimney_at(b,b.cx+(-0.58),b.cy+(-1.48),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st wood-shingle Arts&Crafts L-plan facing south, hipped-gable/gable roof, shed dormer front, large front bay, recessed gabled front porch, 3-sided rear stair tower; photo SE elevation','Queue footprint 243m2 height 10.3 floors 2 score 75.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
