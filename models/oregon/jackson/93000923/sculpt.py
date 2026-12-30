#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000923 Patton, Hamilton and Edith, House, Medford -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Tudor/Arts&Crafts 60x30ft+20x20 attached garage in footprint, steep clay-tile gables N-S ridge + front cross gable, brick/stucco/shingle/half-timber, multi-pane casements; photo front gable
# Footprint-rooted on Overture GERS fd993b63-c8d7-417a-adb1-47d86a54ab5c (queue area 210 m2, height 5.640044212341309, floors None, score 74.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fd993b63-c8d7-417a-adb1-47d86a54ab5c','version':2,
  'outline':[[-122.8430264,42.332468],[-122.8430306,42.3325988],[-122.8431662,42.3325964],[-122.8431599,42.3324012],[-122.8430794,42.3324026],[-122.8430815,42.332467],[-122.8430264,42.332468]]},
]
footprints.use(FOOTPRINTS, name='Patton, Hamilton and Edith, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000923'; AZ=90; EAVE=6.6; TOTAL=10.0; FRONT=0
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.5, 0.32, 0.24),trim=(0.45, 0.32, 0.22),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.22; bcy=1.55; EDGE_DIR=[-0.024,1.000]; NORM=[1.000,0.024]
gable_prism(b,bcx,bcy,21.6,11.2,EAVE,TOTAL,axis='y',over=0.2,yaw=1.595)
panels(b,0,5,0.9,2.7,w=0.95,arch=False,door_at=2)  # edge 0 L=14.5m floor0
panels(b,0,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=14.5m floor1
panels(b,1,4,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=11.2m floor0
panels(b,1,4,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=11.2m floor1
panels(b,2,7,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=21.6m floor0
panels(b,2,7,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=21.6m floor1
panels(b,3,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=6.6m floor0
panels(b,3,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=6.6m floor1
panels(b,4,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 4 L=7.1m floor0
panels(b,4,2,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 4 L=7.1m floor1
panels(b,5,1,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 5 L=4.5m floor0
panels(b,5,1,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 5 L=4.5m floor1
b.porch(FRONT,width_frac=0.3,h=2.8,depth=1.9)
b.chimney(-0.46,1.22,TOTAL+0.75)
# render1 fix: render1: clay-tile gable overhang wing floated past footprint; overhang reduced, ridge lowered

# Independent review fix: steep front cross-gable with half-timbering and brick first story missing under one clay-tile slope; cross-gable, half-timber front, brick lower band and tall chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.42,w=5.0,h0=3.2,h=TOTAL+0.5)
band(b,0,3.3,'brick',0.10)
[b.box('trim',_a[0]+(_c[0]-_a[0])*t+_n[0]*0.13,_a[1]+(_c[1]-_a[1])*t+_n[1]*0.13,3.6,EAVE,0.2,0.12,yaw=_yaw) for t in (0.2,0.35,0.5,0.65,0.8)]
chimney_at(b,b.cx+(-0.46),b.cy+(1.22),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Tudor/Arts&Crafts 60x30ft+20x20 attached garage in footprint, steep clay-tile gables N-S ridge + front cross gable, brick/stucco/shingle/half-timber, multi-pane casements; photo front gable','Queue footprint 210m2 height 5.640044212341309 floors None score 74.3 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
