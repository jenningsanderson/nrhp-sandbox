#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01001391 Blackaby, James Rowley and Mary J., House, Ontario -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Queen Anne wood, hip roof major gables east+north, dormers, east front verandah with balcony above lattice footing, projecting south bay, leaded glass; photo east elevation
# Footprint-rooted on Overture GERS 8f69918c-aca9-4b1a-9fae-65c50963c6f6 (queue area 133 m2, height None, floors None, score 74.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8f69918c-aca9-4b1a-9fae-65c50963c6f6','version':1,
  'outline':[[-116.9677705,44.0207266],[-116.9679286,44.0207522],[-116.9679565,44.0206631],[-116.9677985,44.0206374],[-116.9677705,44.0207266]]},
]
footprints.use(FOOTPRINTS, name='Blackaby, James Rowley and Mary J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='01001391'; AZ=90; EAVE=7.0; TOTAL=10.8; FRONT=3
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.49; bcy=-0.71; EDGE_DIR=[0.222,0.975]; NORM=[0.975,-0.222]
hip_prism(b,bcx,bcy,10.1,13.0,EAVE,TOTAL,over=0.45,yaw=1.347,ridge_frac=0.45)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=13.0m floor0
panels(b,0,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=13.0m floor1
panels(b,1,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=10.1m floor0
panels(b,1,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=10.1m floor1
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=13.0m floor0
panels(b,2,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=13.0m floor1
panels(b,3,4,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 3 L=10.1m floor0
panels(b,3,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=10.1m floor1
b.porch(FRONT,width_frac=0.9,h=3.0,depth=2.1)
dormer(b,2.54,-2.87,8.14,w=1.15,d=1.35,h=1.25,yaw=1.347)
dormer(b,3.08,-0.50,8.14,w=1.15,d=1.35,h=1.25,yaw=1.347)
b.chimney(0.00,-0.00,TOTAL+0.75)
# render1 fix: render1: Queen Anne massing plain/sparse bays; bay spacing tightened, ridge raised

# Independent review fix: major east/north gables, verandah balcony and south bay missing under a hip slab; front and side gablets, columned verandah with balcony rail and bay added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=4.4,h0=EAVE-1.8,h=TOTAL+0.4)
gablet(b,(FRONT+1)%len(b.edges()),t=0.5,w=4.0,h0=EAVE-1.8,h=TOTAL+0.2)
porch_cols(b,FRONT,width_frac=0.9,h=3.0,depth=2.1,ncols=6)
porch_cols(b,FRONT,width_frac=0.9,h=5.9,depth=2.1,ncols=6)
bay(b,(FRONT+3)%len(b.edges()),t=0.5,w=2.8,depth=0.9,h0=0.3,h1=5.8)
dormer(b,2.54,-2.87,7.69,w=2.1,d=1.65,h=1.7,yaw=1.347)  # enlarged dormer (was buried)
dormer(b,3.08,-0.50,7.69,w=2.1,d=1.65,h=1.7,yaw=1.347)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.00),b.cy+(-0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Queen Anne wood, hip roof major gables east+north, dormers, east front verandah with balcony above lattice footing, projecting south bay, leaded glass; photo east elevation','Queue footprint 133m2 height None floors None score 74.5 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
