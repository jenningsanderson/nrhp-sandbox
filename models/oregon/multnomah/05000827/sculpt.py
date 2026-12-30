#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05000827 Malarkey, Herbert and Elizabeth, House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Colonial Revival cedar-shingle, hipped roof hipped dormers, main facade NW, Doric portico fluted columns triglyph frieze, projecting bay above portico; photo front corner
# Footprint-rooted on Overture GERS 7af3c74e-264d-41b5-8440-b8094e9f27e9 (queue area 257 m2, height 8.3, floors 2, score 74.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7af3c74e-264d-41b5-8440-b8094e9f27e9','version':1,
  'outline':[[-122.6962167,45.5096383],[-122.696252,45.5096458],[-122.6963279,45.5094967],[-122.6961924,45.5094637],[-122.6961837,45.5094885],[-122.6960638,45.5094566],[-122.6960351,45.5095187],[-122.6961509,45.5095452],[-122.6961317,45.509603],[-122.6961789,45.5096158],[-122.6961791,45.5096226],[-122.6961834,45.5096335],[-122.6961934,45.5096401],[-122.6962051,45.5096412],[-122.6962167,45.5096383]]},
]
footprints.use(FOOTPRINTS, name='Malarkey, Herbert and Elizabeth, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000827'; AZ=315; EAVE=7.2; TOTAL=10.6; FRONT=1
b=B(REF,wall=(0.7, 0.66, 0.58),roof=(0.35, 0.33, 0.31),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.06; bcy=-2.80; EDGE_DIR=[-0.338,-0.941]; NORM=[-0.941,0.338]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 0 L=2.9m floor0
panels(b,0,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 0 L=2.9m floor1
panels(b,1,6,0.9,2.8,w=0.95,arch=False,door_at=3)  # edge 1 L=17.5m floor0
panels(b,1,6,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 1 L=17.5m floor1
panels(b,2,4,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 2 L=11.2m floor0
panels(b,2,4,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 2 L=11.2m floor1
panels(b,3,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 3 L=2.8m floor0
panels(b,3,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 3 L=2.8m floor1
panels(b,4,3,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 4 L=10.0m floor0
panels(b,4,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 4 L=10.0m floor1
panels(b,5,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 5 L=7.2m floor0
panels(b,5,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 5 L=7.2m floor1
panels(b,6,3,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 6 L=9.5m floor0
panels(b,6,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 6 L=9.5m floor1
panels(b,7,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 7 L=6.6m floor0
panels(b,7,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 7 L=6.6m floor1
panels(b,8,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 8 L=3.9m floor0
panels(b,8,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 8 L=3.9m floor1
b.porch(FRONT,width_frac=0.3,h=3.6,depth=2.0)
dormer(b,-6.00,1.69,8.22,w=1.15,d=1.35,h=1.25,yaw=-1.916)
dormer(b,-7.49,-2.48,8.22,w=1.15,d=1.35,h=1.25,yaw=-1.916)
b.chimney(-0.26,-2.31,TOTAL+0.75)
# render1 fix: render1: hip shallow, portico too low vs Doric portico photo; ridge+portico raised

# Independent review fix: Doric portico was a slab and hipped dormers buried; tall columned portico, projecting bay above it and enlarged dormers added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.3,h=3.9,depth=2.3,ncols=4)
bay(b,FRONT,t=0.5,w=3.0,depth=1.0,h0=4.1,h1=EAVE)
band2(b,3.9,4.25,'trim',0.3)
dormer(b,-6.00,1.69,7.77,w=2.1,d=1.65,h=1.7,yaw=-1.916)  # enlarged dormer (was buried)
dormer(b,-7.49,-2.48,7.77,w=2.1,d=1.65,h=1.7,yaw=-1.916)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-0.26),b.cy+(-2.31),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival cedar-shingle, hipped roof hipped dormers, main facade NW, Doric portico fluted columns triglyph frieze, projecting bay above portico; photo front corner','Queue footprint 257m2 height 8.3 floors 2 score 74.6 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=260,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
