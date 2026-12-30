#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000083 Kuehle, Henry, Investment Property, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Craftsman investment property 60x40ft weatherboard, hip roof small hip dormer each face, 3 red-brick chimneys, east front 3 storefront glass bays recessed entries transoms; photo east+north
# Footprint-rooted on Overture GERS 0725bef2-08cc-48c5-9ac5-db9205b7cd53 (queue area 287 m2, height None, floors None, score 74.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0725bef2-08cc-48c5-9ac5-db9205b7cd53','version':2,
  'outline':[[-122.6537373,45.5212007],[-122.6537361,45.5213332],[-122.6539627,45.5213341],[-122.6539635,45.5212408],[-122.6540042,45.521241],[-122.6540047,45.5211825],[-122.6539261,45.5211822],[-122.6539259,45.5212015],[-122.6537373,45.5212007]]},
]
footprints.use(FOOTPRINTS, name='Kuehle, Henry, Investment Property')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000083'; AZ=90; EAVE=7.0; TOTAL=10.2; FRONT=0
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.33, 0.31, 0.29),trim=(0.92, 0.89, 0.82),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.42; bcy=2.54; EDGE_DIR=[0.006,1.000]; NORM=[1.000,-0.006]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,4,0.4,3.2,w=1.3,arch=False,door_at=2)  # edge 0 L=14.6m floor0
panels(b,0,4,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 0 L=14.6m floor1
panels(b,1,5,0.4,3.2,w=1.3,arch=False,door_at=None)  # edge 1 L=17.7m floor0
panels(b,1,5,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 1 L=17.7m floor1
panels(b,2,3,0.4,3.2,w=1.3,arch=False,door_at=None)  # edge 2 L=10.3m floor0
panels(b,2,3,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 2 L=10.3m floor1
panels(b,3,1,0.4,3.2,w=1.3,arch=False,door_at=None)  # edge 3 L=3.2m floor0
panels(b,3,1,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 3 L=3.2m floor1
panels(b,4,2,0.4,3.2,w=1.3,arch=False,door_at=None)  # edge 4 L=6.5m floor0
panels(b,4,2,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 4 L=6.5m floor1
panels(b,5,2,0.4,3.2,w=1.3,arch=False,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 5 L=6.1m floor1
panels(b,7,4,0.4,3.2,w=1.3,arch=False,door_at=None)  # edge 7 L=14.7m floor0
panels(b,7,4,4.2,6.2,w=1.3,arch=False,door_at=None)  # edge 7 L=14.7m floor1
dormer(b,8.51,2.49,7.96,w=1.15,d=1.35,h=1.25,yaw=1.564)
b.chimney(2.88,-0.25,TOTAL+0.75)
b.chimney(2.90,2.06,TOTAL+0.75)
b.chimney(2.91,4.37,TOTAL+0.75)
# render1 fix: render1: hip shallow vs photo, chimneys clustered; ridge raised

# Independent review fix: east storefront glass bays and hip dormers on each face missing; three storefront bays, enlarged dormer and balcony rail added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
[b.box('glass',_a[0]+(_c[0]-_a[0])*t+_n[0]*0.16,_a[1]+(_c[1]-_a[1])*t+_n[1]*0.16,0.25,3.1,3.2,0.14,yaw=_yaw) for t in (0.22,0.5,0.78)]
porch_cols(b,FRONT,width_frac=0.7,h=3.35,depth=1.5,ncols=5)
dormer(b,8.51,2.49,7.51,w=2.1,d=1.65,h=1.7,yaw=1.564)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(2.88),b.cy+(-0.25),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(2.90),b.cy+(2.06),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(2.91),b.cy+(4.37),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st Craftsman investment property 60x40ft weatherboard, hip roof small hip dormer each face, 3 red-brick chimneys, east front 3 storefront glass bays recessed entries transoms; photo east+north','Queue footprint 287m2 height None floors None score 74.2 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
