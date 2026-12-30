#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001565 Dorris Apartments, Eugene -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st apartments west-facing rectangular, complex gable composition shingles, peach stucco/beveled siding, dormers half-timber brackets overhanging gables, 4 projecting front bays intersecting gables; photo NE corner
# Footprint-rooted on Overture GERS c67b0fd6-f440-4f4d-aa49-83a9d1711352 (queue area 333 m2, height 4.404013633728027, floors None, score 73.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c67b0fd6-f440-4f4d-aa49-83a9d1711352','version':2,
  'outline':[[-123.0846873,44.0493266],[-123.0847976,44.0493267],[-123.0847976,44.049299],[-123.0848091,44.049299],[-123.0848092,44.049253],[-123.0847972,44.049253],[-123.0847972,44.0492269],[-123.0848088,44.0492269],[-123.084809,44.0491002],[-123.0847939,44.0491002],[-123.0847939,44.0490696],[-123.0848037,44.0490696],[-123.0848037,44.0490265],[-123.0847851,44.0490265],[-123.0847851,44.0490041],[-123.0846902,44.0490041],[-123.0846903,44.0491867],[-123.0846793,44.0491867],[-123.0846792,44.0492609],[-123.0846874,44.0492609],[-123.0846873,44.0493266]]},
]
footprints.use(FOOTPRINTS, name='Dorris Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91001565'; AZ=270; EAVE=6.4; TOTAL=10.2; FRONT=7
b=B(REF,wall=(0.85, 0.78, 0.68),roof=(0.34, 0.32, 0.3),trim=(0.5, 0.38, 0.3),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.39; bcy=-1.90; EDGE_DIR=[-0.001,-1.000]; NORM=[-1.000,0.001]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=8.8m floor0
panels(b,0,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=8.8m floor1
panels(b,1,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=3.1m floor0
panels(b,1,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=3.1m floor1
panels(b,3,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=5.1m floor0
panels(b,3,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=5.1m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=2.9m floor0
panels(b,5,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=2.9m floor1
panels(b,7,5,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 7 L=14.0m floor0
panels(b,7,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 7 L=14.0m floor1
panels(b,9,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 9 L=3.4m floor0
panels(b,9,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 9 L=3.4m floor1
panels(b,11,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 11 L=4.8m floor0
panels(b,11,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 11 L=4.8m floor1
panels(b,13,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 13 L=2.5m floor0
panels(b,13,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 13 L=2.5m floor1
panels(b,14,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 14 L=7.6m floor0
panels(b,14,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 14 L=7.6m floor1
panels(b,15,7,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 15 L=20.2m floor0
panels(b,15,7,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 15 L=20.2m floor1
panels(b,17,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 17 L=8.2m floor0
panels(b,17,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 17 L=8.2m floor1
panels(b,19,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 19 L=7.3m floor0
panels(b,19,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 19 L=7.3m floor1
b.porch(FRONT,width_frac=0.3,h=2.8,depth=1.9)
dormer(b,-2.14,5.81,7.36,w=1.15,d=1.35,h=1.25,yaw=-1.572)
dormer(b,-2.15,0.67,7.36,w=1.15,d=1.35,h=1.25,yaw=-1.572)
dormer(b,-2.15,-4.46,7.36,w=1.15,d=1.35,h=1.25,yaw=-1.572)
dormer(b,-2.16,-9.59,7.36,w=1.15,d=1.35,h=1.25,yaw=-1.572)
b.chimney(1.68,-1.10,TOTAL+0.75)
# render1 fix: render1: complex gable shallow, dormers small; ridge raised

# Independent review fix: four projecting front bays with intersecting gables were buried dormers on a long slab; front bay/gablet rhythm and enlarged dormers added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
[bay(b,FRONT,t=t,w=2.7,depth=1.0,h0=0.3,h1=EAVE-0.4) for t in (0.16,0.39,0.62,0.85)]
[gablet(b,FRONT,t=t,w=2.9,h0=EAVE-1.5,h=TOTAL+0.5) for t in (0.16,0.39,0.62,0.85)]
band(b,0,3.3,'brick',0.08)
dormer(b,-2.14,5.81,6.91,w=2.1,d=1.65,h=1.7,yaw=-1.572)  # enlarged dormer (was buried)
dormer(b,-2.15,0.67,6.91,w=2.1,d=1.65,h=1.7,yaw=-1.572)  # enlarged dormer (was buried)
dormer(b,-2.15,-4.46,6.91,w=2.1,d=1.65,h=1.7,yaw=-1.572)  # enlarged dormer (was buried)
dormer(b,-2.16,-9.59,6.91,w=2.1,d=1.65,h=1.7,yaw=-1.572)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(1.68),b.cy+(-1.10),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st apartments west-facing rectangular, complex gable composition shingles, peach stucco/beveled siding, dormers half-timber brackets overhanging gables, 4 projecting front bays intersecting gables; photo NE corner','Queue footprint 333m2 height 4.404013633728027 floors None score 73.5 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=305,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
