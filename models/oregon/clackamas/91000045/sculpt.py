#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000045 Black, Dr. Walter, House, Lake Oswego -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1933 English Cottage/Arts-Crafts 2st lap siding+brick, steep intersecting wood-shingle gables, small gabled dormers N/S/W, shed porch rustic tooled posts S entrance, massive W endwall brick chimney + ridge chimney, multi-light casements groups; photo steep gables dormers
# Footprint-rooted on Overture GERS 7ea34f70-4f21-4af1-a386-f75d4793af91 (queue area 156 m2, height None, floors None, score 45.0). Front edge 0 (S, 19.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7ea34f70-4f21-4af1-a386-f75d4793af91','version':1,
  'outline':[[-122.6721703,45.4097855],[-122.6719197,45.4097812],[-122.6719183,45.4098249],[-122.6719444,45.4098252],[-122.6719438,45.4098409],[-122.6719898,45.4098416],[-122.6719884,45.4098858],[-122.6720574,45.409887],[-122.6720586,45.4098475],[-122.6721681,45.4098492],[-122.6721703,45.4097855]]},
]
footprints.use(FOOTPRINTS, name='Black, Dr. Walter, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000045'; AZ=0; EAVE=5.4; TOTAL=9.2; FRONT=0
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.45, 0.36, 0.28),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,6,0.85,2.25,w=0.95,arch=False,door_at=3)  # edge 0 L=19.6m floor0
panels(b,0,6,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 0 L=19.6m floor1
panels(b,1,1,0.85,2.25,w=1.25,arch=False,door_at=None)  # edge 1 L=4.8m floor0
panels(b,1,1,3.55,4.95,w=1.25,arch=False,door_at=None)  # edge 1 L=4.8m floor1
panels(b,4,1,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 4 L=3.6m floor0
panels(b,4,1,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 4 L=3.6m floor1
panels(b,5,1,0.85,2.25,w=1.25,arch=False,door_at=None)  # edge 5 L=4.9m floor0
panels(b,5,1,3.55,4.95,w=1.25,arch=False,door_at=None)  # edge 5 L=4.9m floor1
panels(b,6,2,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor0
panels(b,6,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor1
panels(b,7,1,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 7 L=4.4m floor0
panels(b,7,1,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 7 L=4.4m floor1
panels(b,8,3,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 8 L=8.6m floor0
panels(b,8,3,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 8 L=8.6m floor1
panels(b,9,2,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 9 L=7.0m floor0
panels(b,9,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 9 L=7.0m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.28,h=2.7,depth=1.5,ncols=3)
gablet(b,FRONT,t=0.52,w=3.6,h0=5.2,h=9.0)
dormer(b,b.cx-5,b.cy-3.2,6.2,w=1.1,d=1.2,h=1.1,yaw=0)
chimney_at(b,-8.6,0.0,10.0,s=1.3)  # render1 fix: massive west endwall chimney enlarged
# Independent reviewer fix (tranche27, separate agent): brick lower storey band added, west endwall chimney enlarged, documented ridge chimney added, porch reduced to shed-porch scale
band2(b,0.0,2.6,'brick',0.08)  # reviewer: brick lower storey (photo/Sec7)
chimney_at(b,2.0,0.0,10.2,s=0.9)  # reviewer: second massive ridge chimney (Sec7)
finish(b,EAVE,TOTAL,['1933 English Cottage/Arts-Crafts 2st lap siding+brick, steep intersecting wood-shingle gables, small gabled dormers N/S/W, shed porch rustic tooled posts S entrance, massive W endwall brick chimney + ridge chimney, multi-light casements groups; photo steep gables dormers','Queue footprint 156m2 height None floors None score 45.0 front edge 0 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
