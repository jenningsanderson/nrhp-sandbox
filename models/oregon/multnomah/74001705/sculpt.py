#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001705 Vista House, Crown Point -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1916 Vista House octagonal reinforced concrete 44ft diameter 55ft height on 64ft substructure, light gray sandstone facing, marble/Kasota trim, green glazed tile dome roof, arched openings; photos aerial/front
# Footprint-rooted on Overture GERS 784242e2-2d87-4ad6-8359-e86cb176c35b (queue area 167 m2, height None, floors 2, score 41.0). Front edge 4 (S, 5.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'784242e2-2d87-4ad6-8359-e86cb176c35b','version':1,
  'outline':[[-122.2443446,45.539632],[-122.2444201,45.5396297],[-122.244471,45.5395907],[-122.2444677,45.5395379],[-122.2444121,45.5395022],[-122.2443367,45.5395045],[-122.2442857,45.5395435],[-122.244289,45.5395963],[-122.2443446,45.539632]]},
]
footprints.use(FOOTPRINTS, name='Vista House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001705'; AZ=0; EAVE=10.6; TOTAL=16.8; FRONT=4
b=B(REF,wall=(0.8, 0.78, 0.74),roof=(0.3, 0.52, 0.44),trim=(0.92, 0.9, 0.84),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
prism(b,b.cx,b.cy,7.0,0,1.2,mat='stone',n=8,phase=0.2)  # substructure
prism(b,b.cx,b.cy,6.4,1.2,EAVE,mat='wall',n=8,phase=0.2); prism(b,b.cx,b.cy,5.6,EAVE,EAVE+1.1,mat='wall',n=8,phase=0.2)  # octagonal superstructure
cone(b,b.cx,b.cy,6.0,EAVE+1.1,TOTAL,mat='roof',n=8,phase=0.2)  # green tile dome (faceted)
panels(b,0,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 0 L=5.9m floor0
panels(b,0,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 0 L=5.9m floor1
panels(b,1,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 1 L=5.9m floor0
panels(b,1,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 1 L=5.9m floor1
panels(b,2,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,3,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 3 L=5.9m floor0
panels(b,3,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 3 L=5.9m floor1
panels(b,4,2,1.26,3.69,w=0.95,arch=True,door_at=1)  # edge 4 L=5.9m floor0
panels(b,4,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 4 L=5.9m floor1
panels(b,5,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 5 L=5.9m floor0
panels(b,5,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 5 L=5.9m floor1
panels(b,6,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 6 L=5.8m floor0
panels(b,6,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 6 L=5.8m floor1
panels(b,7,2,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 7 L=5.9m floor0
panels(b,7,2,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 7 L=5.9m floor1
# render1 fix: dome too low vs 55ft height; raised dome
arch_front(b,FRONT,t=0.5,w=2.40,h0=0.15,h1=4.20)  # arched entry/opening
band2(b,10.05,10.55,'trim',off=0.18)  # cornice/belt course
# independent review fix: azimuth to south front; height corrected to documented 55ft (total 14.2->16.8m) with drum under green tile dome, arched entry reduced
finish(b,EAVE,TOTAL,['1916 Vista House octagonal reinforced concrete 44ft diameter 55ft height on 64ft substructure, light gray sandstone facing, marble/Kasota trim, green glazed tile dome roof, arched openings; photos aerial/front', 'Queue footprint 167m2 height None floors 2 score 41.0 front edge 4 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
