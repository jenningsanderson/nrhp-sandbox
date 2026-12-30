#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05001057 Cardwell-Holman House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Tudor/Arts&Crafts weatherboard+shingle, hip roof multiple front gables mock half-timber stucco infill, near-symmetrical front, raised terraced lot; photo front
# Footprint-rooted on Overture GERS 48fee16b-6db7-4466-a5be-5edf2d9693d5 (queue area 247 m2, height 6.1, floors 2, score 74.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'48fee16b-6db7-4466-a5be-5edf2d9693d5','version':1,
  'outline':[[-122.7029571,45.5288367],[-122.7029576,45.5288479],[-122.7030351,45.5288464],[-122.7030153,45.5288067],[-122.7030234,45.5287793],[-122.7029845,45.5287768],[-122.7029896,45.5286724],[-122.7028959,45.5286694],[-122.7028967,45.5286902],[-122.7028284,45.5286948],[-122.702814,45.5287351],[-122.7028247,45.5287766],[-122.7028284,45.5288119],[-122.7028352,45.5288117],[-122.702834,45.5288406],[-122.7029571,45.5288367]]},
]
footprints.use(FOOTPRINTS, name='Cardwell-Holman House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05001057'; AZ=90; EAVE=7.0; TOTAL=10.8; FRONT=10
b=B(REF,wall=(0.72, 0.64, 0.54),roof=(0.33, 0.31, 0.29),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.56; bcy=-2.04; EDGE_DIR=[-0.179,0.984]; NORM=[0.984,0.179]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,1,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=6.0m floor0
panels(b,1,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=6.0m floor1
panels(b,2,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=4.7m floor0
panels(b,2,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=4.7m floor1
panels(b,3,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=3.1m floor0
panels(b,3,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=3.1m floor1
panels(b,4,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=3.0m floor0
panels(b,4,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 4 L=3.0m floor1
panels(b,5,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=11.5m floor0
panels(b,5,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=11.5m floor1
panels(b,6,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 6 L=7.3m floor0
panels(b,6,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 6 L=7.3m floor1
panels(b,8,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 8 L=5.4m floor0
panels(b,8,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 8 L=5.4m floor1
panels(b,9,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 9 L=4.6m floor0
panels(b,9,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 9 L=4.6m floor1
panels(b,10,2,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 10 L=4.7m floor0
panels(b,10,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 10 L=4.7m floor1
panels(b,11,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 11 L=3.9m floor0
panels(b,11,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 11 L=3.9m floor1
panels(b,13,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 13 L=3.2m floor0
panels(b,13,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 13 L=3.2m floor1
panels(b,14,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 14 L=9.6m floor0
panels(b,14,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 14 L=9.6m floor1
b.porch(FRONT,width_frac=0.6,h=2.9,depth=1.9)
dormer(b,5.16,-3.58,8.14,w=1.4,d=1.35,h=1.25,yaw=1.751)
dormer(b,4.25,1.42,8.14,w=1.4,d=1.35,h=1.25,yaw=1.751)
b.chimney(-0.77,-1.60,TOTAL+0.75)
# render1 fix: render1: hip shallow, dormers boxy; ridge raised, dormers enlarged

# Independent review fix: multiple front gables with half-timber infill and bracketed entrance porch missing under hip slab; front gablets, half-timber trim and columned porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.3,w=3.6,h0=EAVE-2.0,h=TOTAL+0.4); gablet(b,FRONT,t=0.7,w=3.6,h0=EAVE-2.0,h=TOTAL+0.4)
porch_cols(b,FRONT,width_frac=0.45,h=2.9,depth=2.0,ncols=4)
[b.box('trim',_a[0]+(_c[0]-_a[0])*t+_n[0]*0.13,_a[1]+(_c[1]-_a[1])*t+_n[1]*0.13,3.8,EAVE,0.2,0.12,yaw=_yaw) for t in (0.2,0.4,0.6,0.8)]
dormer(b,5.16,-3.58,7.69,w=2.1,d=1.65,h=1.7,yaw=1.751)  # enlarged dormer (was buried)
dormer(b,4.25,1.42,7.69,w=2.1,d=1.65,h=1.7,yaw=1.751)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-0.77),b.cy+(-1.60),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Tudor/Arts&Crafts weatherboard+shingle, hip roof multiple front gables mock half-timber stucco infill, near-symmetrical front, raised terraced lot; photo front','Queue footprint 247m2 height 6.1 floors 2 score 74.2 front edge 10'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
