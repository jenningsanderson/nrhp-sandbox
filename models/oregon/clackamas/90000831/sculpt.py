#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000831 Bates, John M. and Elizabeth, House No. 3, Lake Oswego -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Bates House No.3 single-story Northwest Regional rectangular wood frame, low gable roof, horizontal beaded cedar siding, horizontal casement lights corner picture windows, enclosed former 2-bay carport, vaulted living room; photos west/front
# Footprint-rooted on Overture GERS 0fd6ba98-a8c3-4ca2-b25f-8201dd2833e5 (queue area 342 m2, height 3.8, floors None, score 35.0). Front edge 5 (W, 11.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0fd6ba98-a8c3-4ca2-b25f-8201dd2833e5','version':1,
  'outline':[[-122.7222728,45.4035433],[-122.7224832,45.4035438],[-122.7224836,45.4034634],[-122.7223897,45.4034632],[-122.7223901,45.4033928],[-122.7224512,45.4033929],[-122.7224517,45.40329],[-122.7223153,45.4032897],[-122.7223148,45.4033879],[-122.7222736,45.4033878],[-122.7222728,45.4035433]]},
]
footprints.use(FOOTPRINTS, name='Bates, John M. and Elizabeth, House No. 3')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='90000831'; AZ=-70; EAVE=3.4; TOTAL=4.8; FRONT=5
b=B(REF,wall=(0.76, 0.66, 0.52),roof=(0.42, 0.4, 0.36),trim=(0.9, 0.88, 0.82),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,5,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 0 L=16.4m floor0
panels(b,1,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 1 L=8.9m floor0
panels(b,2,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 2 L=7.3m floor0
panels(b,3,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 3 L=7.8m floor0
panels(b,4,1,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 4 L=4.8m floor0
panels(b,5,3,0.85,2.70,w=0.95,arch=False,door_at=1)  # edge 5 L=11.4m floor0
panels(b,6,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 6 L=10.7m floor0
panels(b,7,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 7 L=10.9m floor0
panels(b,8,1,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 8 L=3.2m floor0
panels(b,9,5,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 9 L=17.2m floor0
# render1 fix: corner glazing underscaled; enlarged bay glazing
band2(b,2.85,3.10,'trim',off=0.10)  # horizontal siding/casement band
chimney_at(b,b.cx+1.8,b.cy+0.8,5.70,s=0.90)
# independent review fix: protruding bay removed (corner picture windows are in wall plane), low gable total lowered, horizontal casement band added
finish(b,EAVE,TOTAL,['Bates House No.3 single-story Northwest Regional rectangular wood frame, low gable roof, horizontal beaded cedar siding, horizontal casement lights corner picture windows, enclosed former 2-bay carport, vaulted living room; photos west/front', 'Queue footprint 342m2 height 3.8 floors None score 35.0 front edge 5 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
