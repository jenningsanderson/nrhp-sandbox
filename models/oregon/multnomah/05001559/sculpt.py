#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05001559 Ruby, Alfred C. and Nettie, House, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1926-27 Ruby Tudor Revival 2-story brick 1st/stucco 2nd half-timber, mock-thatch rolled-eave roof, 2-story circular stucco entry turret conical roof balcony gargoyles, leaded metal casements Tudor arches, south dormer+1-story sun porch gable; photos front/side
# Footprint-rooted on Overture GERS 81e202c9-9ad2-456b-a93b-dca305781b30 (queue area 248 m2, height 11.3, floors 2, score 34.8). Front edge 0 (E, 5.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'81e202c9-9ad2-456b-a93b-dca305781b30','version':1,
  'outline':[[-122.6233351,45.5251378],[-122.6233342,45.5251868],[-122.6233105,45.5251872],[-122.6232971,45.5252002],[-122.6232962,45.5252149],[-122.6233175,45.5252253],[-122.6233163,45.5252674],[-122.6234556,45.5252687],[-122.6234561,45.5253177],[-122.6235577,45.5253178],[-122.6235586,45.5252668],[-122.623482,45.5252663],[-122.6234841,45.525138],[-122.6234284,45.5251381],[-122.6234287,45.5251087],[-122.6233591,45.525108],[-122.6233588,45.5251384],[-122.6233351,45.5251378]]},
]
footprints.use(FOOTPRINTS, name='Ruby, Alfred C. and Nettie, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='05001559'; AZ=70; EAVE=6.8; TOTAL=10.6; FRONT=0
b=B(REF,wall=(0.72, 0.58, 0.46),roof=(0.48, 0.4, 0.3),trim=(0.9, 0.86, 0.78),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,2,0.95,2.79,w=0.95,arch=False,door_at=1)  # edge 0 L=5.4m floor0
panels(b,0,2,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 0 L=5.4m floor1
panels(b,5,1,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 5 L=4.7m floor0
panels(b,5,1,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 5 L=4.7m floor1
panels(b,6,3,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 6 L=10.9m floor0
panels(b,6,3,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 6 L=10.9m floor1
panels(b,7,2,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 7 L=5.4m floor0
panels(b,7,2,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 7 L=5.4m floor1
panels(b,8,2,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 8 L=7.9m floor0
panels(b,8,2,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 8 L=7.9m floor1
panels(b,9,2,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 9 L=5.6m floor0
panels(b,9,2,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 9 L=5.6m floor1
panels(b,10,2,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 10 L=6.0m floor0
panels(b,10,2,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 10 L=6.0m floor1
panels(b,11,4,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 11 L=14.2m floor0
panels(b,11,4,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 11 L=14.2m floor1
panels(b,12,1,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 12 L=4.3m floor0
panels(b,12,1,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 12 L=4.3m floor1
panels(b,13,1,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 13 L=3.2m floor0
panels(b,13,1,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 13 L=3.2m floor1
panels(b,14,2,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 14 L=5.4m floor0
panels(b,14,2,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 14 L=5.4m floor1
panels(b,15,1,0.95,2.79,w=0.95,arch=False,door_at=None)  # edge 15 L=3.4m floor0
panels(b,15,1,4.35,6.19,w=0.95,arch=False,door_at=None)  # edge 15 L=3.4m floor1
# render1 fix: turret cone underscaled; enlarged turret
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); turret(b,(_a[0]+_c[0])/2+_n[0]*0.9,(_a[1]+_c[1])/2+_n[1]*0.9,r=1.70,h=8.70,spire=3.40,n=12); band(b,0.0,3.30,'brick',0.08)  # entry turret
dormer(b,b.cx+1.5,b.cy-3.2,EAVE-0.8,w=1.60,d=1.40,h=1.20)  # dormers (roof slope approx)
chimney_at(b,b.cx-3.2,b.cy,11.00,s=0.95); chimney_at(b,b.cx+3.2,b.cy,11.00,s=0.95)  # paired chimneys
# independent review fix: entry turret raised/projected so conical roof clears mock-thatch hip, brick first-story band added under stucco upper, dormer moved to south slope
finish(b,EAVE,TOTAL,['1926-27 Ruby Tudor Revival 2-story brick 1st/stucco 2nd half-timber, mock-thatch rolled-eave roof, 2-story circular stucco entry turret conical roof balcony gargoyles, leaded metal casements Tudor arches, south dormer+1-story sun porch gable; photos front/side', 'Queue footprint 248m2 height 11.3 floors 2 score 34.8 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
