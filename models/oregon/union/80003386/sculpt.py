#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003386 Townley, W. J., House, Union -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Queen Anne frame stone foundation, east veranda wrap NE, high hip front lateral gable rear, 3 massive brick chimneys, gablets variegated siding bays balconies, pedimented front gablet; photo east front
# Footprint-rooted on Overture GERS 2b124339-232e-4091-b59d-90250698a3ae (queue area 183 m2, height 5.486029624938965, floors None, score 74.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2b124339-232e-4091-b59d-90250698a3ae','version':4,
  'outline':[[-117.8715336,45.2141531],[-117.871748,45.2141486],[-117.8717438,45.2140511],[-117.8715295,45.2140556],[-117.8715336,45.2141531]]},
]
footprints.use(FOOTPRINTS, name='Townley, W. J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003386'; AZ=90; EAVE=7.2; TOTAL=11.6; FRONT=3
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.65; bcy=-1.13; EDGE_DIR=[-0.030,1.000]; NORM=[1.000,0.030]
hip_prism(b,bcx,bcy,10.8,16.8,EAVE,TOTAL,over=0.45,yaw=1.601,ridge_frac=0.45)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=16.8m floor0
panels(b,0,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=16.8m floor1
panels(b,1,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=10.8m floor0
panels(b,1,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=10.8m floor1
panels(b,2,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=16.8m floor0
panels(b,2,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=16.8m floor1
panels(b,3,3,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 3 L=10.8m floor0
panels(b,3,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=10.8m floor1
b.porch(FRONT,width_frac=0.9,h=3.0,depth=2.1)
dormer(b,4.07,-0.96,8.52,w=1.5,d=1.35,h=1.25,yaw=1.601)
b.chimney(0.04,-1.48,TOTAL+0.75)
b.chimney(-0.00,-0.00,TOTAL+0.75)
b.chimney(-0.05,1.48,TOTAL+0.75)
# render1 fix: render1: high hip too shallow, dormer buried; ridge raised, dormer enlarged

# Independent review fix: pedimented front gablet, wrap veranda and three massive side chimneys missing; gablet, columned veranda and enlarged chimneys added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.38,w=4.2,h0=EAVE-2.0,h=TOTAL+0.5)
porch_cols(b,FRONT,width_frac=0.9,h=3.0,depth=2.1,ncols=6)
porch_cols(b,FRONT,width_frac=0.5,h=5.9,depth=1.8,ncols=4)
dormer(b,4.07,-0.96,8.07,w=2.1,d=1.65,h=1.7,yaw=1.601)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.04),b.cy+(-1.48),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(-0.00),b.cy+(-0.00),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(-0.05),b.cy+(1.48),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Queen Anne frame stone foundation, east veranda wrap NE, high hip front lateral gable rear, 3 massive brick chimneys, gablets variegated siding bays balconies, pedimented front gablet; photo east front','Queue footprint 183m2 height 5.486029624938965 floors None score 74.2 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
