#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90001508 Heintz, Albert, Oscar, and Linda, House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Arts&Crafts/Tudor 45x62ft, brick lower stucco+half-timber upper, intersecting hipped-gable roof 2 shed dormers, north entrance, enclosed east sun porch; photo north front
# Footprint-rooted on Overture GERS 937b85e1-e6cd-4984-953d-9ddf3e47c552 (queue area 291 m2, height 3.661451578140259, floors 2, score 74.4).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'937b85e1-e6cd-4984-953d-9ddf3e47c552','version':2,
  'outline':[[-122.701655,45.5083075],[-122.7016561,45.5083357],[-122.7017025,45.5083254],[-122.7017493,45.5083261],[-122.7017451,45.5082745],[-122.7017718,45.5082739],[-122.7017786,45.508219],[-122.7017668,45.508144],[-122.7016644,45.5081475],[-122.7016652,45.5081679],[-122.7015497,45.5081764],[-122.7015568,45.5083031],[-122.701655,45.5083075]]},
]
footprints.use(FOOTPRINTS, name='Heintz, Albert, Oscar, and Linda, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90001508'; AZ=0; EAVE=6.6; TOTAL=10.6; FRONT=11
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.33, 0.31, 0.29),trim=(0.55, 0.4, 0.3),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,3.3,3.6,'trim',0.12)
bcx=1.69; bcy=-1.62; EDGE_DIR=[-0.998,0.063]; NORM=[0.063,0.998]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=3.1m floor0
panels(b,0,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=3.1m floor1
panels(b,1,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=3.8m floor0
panels(b,1,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=3.8m floor1
panels(b,2,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=3.7m floor0
panels(b,2,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=3.7m floor1
panels(b,3,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=5.7m floor0
panels(b,3,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=5.7m floor1
panels(b,5,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor1
panels(b,6,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 6 L=8.3m floor0
panels(b,6,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 6 L=8.3m floor1
panels(b,7,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 7 L=8.0m floor0
panels(b,7,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 7 L=8.0m floor1
panels(b,9,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 9 L=9.1m floor0
panels(b,9,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 9 L=9.1m floor1
panels(b,10,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 10 L=14.0m floor0
panels(b,10,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 10 L=14.0m floor1
panels(b,11,2,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 11 L=7.7m floor0
panels(b,11,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 11 L=7.7m floor1
b.porch(FRONT,width_frac=0.3,h=2.8,depth=1.9)
dormer(b,4.33,5.60,7.80,w=1.5,d=1.35,h=1.25,yaw=3.078)
dormer(b,-0.01,5.88,7.80,w=1.5,d=1.35,h=1.25,yaw=3.078)
b.chimney(1.90,-1.13,TOTAL+0.75)
# render1 fix: render1: shed dormers tiny/buried; enlarged, ridge raised

# Independent review fix: front porch was a third-width slab, half-timber upper story and second chimney missing; full-front porch, half-timber front, enlarged shed dormers and second chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.92,h=2.9,depth=2.0,ncols=6)
band(b,0,3.3,'brick',0.10)
[b.box('trim',_a[0]+(_c[0]-_a[0])*t+_n[0]*0.13,_a[1]+(_c[1]-_a[1])*t+_n[1]*0.13,3.6,EAVE,0.2,0.12,yaw=_yaw) for t in (0.15,0.3,0.45,0.6,0.75,0.9)]
chimney_at(b,b.cx-2.5,b.cy-1.0,TOTAL+1.1,mat='brick',s=1.0)
dormer(b,4.33,5.60,7.35,w=2.1,d=1.65,h=1.7,yaw=3.078)  # enlarged dormer (was buried)
dormer(b,-0.01,5.88,7.35,w=2.1,d=1.65,h=1.7,yaw=3.078)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(1.90),b.cy+(-1.13),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Arts&Crafts/Tudor 45x62ft, brick lower stucco+half-timber upper, intersecting hipped-gable roof 2 shed dormers, north entrance, enclosed east sun porch; photo north front','Queue footprint 291m2 height 3.661451578140259 floors 2 score 74.4 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
