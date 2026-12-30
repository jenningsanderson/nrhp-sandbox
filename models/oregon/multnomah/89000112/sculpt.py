#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000112 Parelius, Martin, Fourplex, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st fourplex rectangular, hip asphalt roof, east face shed dormer flanked by gable dormers shingle-clad, 2 square red-brick chimneys, bevelled shiplap, tripartite windows east facade; photo looking NW at east elevations of pair, matched footprint is one fourplex
# Footprint-rooted on Overture GERS a756bcba-fdce-4964-b691-944df9aed1cc (queue area 220 m2, height 11.2, floors 3, score 74.7).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a756bcba-fdce-4964-b691-944df9aed1cc','version':1,
  'outline':[[-122.6374545,45.5193938],[-122.6374509,45.5195384],[-122.637626,45.5195405],[-122.6376296,45.5193959],[-122.6374545,45.5193938]]},
]
footprints.use(FOOTPRINTS, name='Parelius, Martin, Fourplex')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000112'; AZ=90; EAVE=7.2; TOTAL=10.4; FRONT=0
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.33, 0.31, 0.29),trim=(0.92, 0.89, 0.82),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.34; bcy=1.62; EDGE_DIR=[0.018,1.000]; NORM=[1.000,-0.018]
hip_prism(b,bcx,bcy,16.0,13.7,EAVE,TOTAL,over=0.45,yaw=1.553,ridge_frac=0.45)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 0 L=16.0m floor0
panels(b,0,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=16.0m floor1
panels(b,0,5,6.6,7.0,w=0.95,arch=False,door_at=None)  # edge 0 L=16.0m floor2
panels(b,1,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor0
panels(b,1,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor1
panels(b,1,4,6.6,7.0,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor2
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=16.0m floor0
panels(b,2,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=16.0m floor1
panels(b,2,5,6.6,7.0,w=0.95,arch=False,door_at=None)  # edge 2 L=16.0m floor2
panels(b,3,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=13.7m floor0
panels(b,3,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=13.7m floor1
panels(b,3,4,6.6,7.0,w=0.95,arch=False,door_at=None)  # edge 3 L=13.7m floor2
b.porch(FRONT,width_frac=0.45,h=2.8,depth=1.9)
dormer(b,3.26,-1.34,8.16,w=1.15,d=1.25,h=1.15,yaw=1.553)
dormer(b,3.31,1.54,8.16,w=1.15,d=1.25,h=1.15,yaw=1.553)
dormer(b,3.36,4.42,8.16,w=1.15,d=1.25,h=1.15,yaw=1.553)
b.chimney(-0.03,-1.47,TOTAL+0.75)
b.chimney(0.03,1.47,TOTAL+0.75)
# render1 fix: render1: east dormers buried as slots in hip slope; dormers raised/seated on slope

# Independent review fix: east dormers were buried boxes and second-floor recessed porch/balustrade missing; enlarged shed+gabled dormers and balustraded upper porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.42,h=3.1,depth=1.7,ncols=4)
porch_cols(b,FRONT,width_frac=0.42,h=6.1,depth=1.7,ncols=4)
band2(b,EAVE-0.45,EAVE-0.1,'trim',0.2)
dormer(b,3.26,-1.34,7.71,w=2.1,d=1.65,h=1.7,yaw=1.553)  # enlarged dormer (was buried)
dormer(b,3.31,1.54,7.71,w=2.1,d=1.65,h=1.7,yaw=1.553)  # enlarged dormer (was buried)
dormer(b,3.36,4.42,7.71,w=2.1,d=1.65,h=1.7,yaw=1.553)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-0.03),b.cy+(-1.47),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(0.03),b.cy+(1.47),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st fourplex rectangular, hip asphalt roof, east face shed dormer flanked by gable dormers shingle-clad, 2 square red-brick chimneys, bevelled shiplap, tripartite windows east facade; photo looking NW at east elevations of pair, matched footprint is one fourplex','Queue footprint 220m2 height 11.2 floors 3 score 74.7 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
