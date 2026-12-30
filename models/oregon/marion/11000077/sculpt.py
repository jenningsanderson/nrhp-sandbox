#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11000077 DeGuire, Murton E. and Lillian, House, Silverton -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1906 Queen Anne/Colonial Revival 2.5st front-gabled flared bellcast eaves, opposing E/W wall dormers pedimented gables pent roofs, pedimented S entry porch Tuscan columns, square landing bay E canted bay W clipped SE corner 3-bay window, weatherboard+shingle gables granite foundation; photo side bay + dormer
# Footprint-rooted on Overture GERS 6bd3c341-8eba-46a7-a26c-c0bca9c3eae9 (queue area 116 m2, height None, floors None, score 45.0). Front edge 3 (S, 6.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6bd3c341-8eba-46a7-a26c-c0bca9c3eae9','version':1,
  'outline':[[-122.7793603,45.0097968],[-122.7793557,45.0099484],[-122.779443,45.0099498],[-122.7794477,45.0097981],[-122.7793603,45.0097968]]},
]
footprints.use(FOOTPRINTS, name='DeGuire, Murton E. and Lillian, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='11000077'; AZ=0; EAVE=6.8; TOTAL=10.4; FRONT=3
b=B(REF,wall=(0.62, 0.58, 0.5),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,5,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 0 L=16.8m floor0
panels(b,0,5,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 0 L=16.8m floor1
panels(b,1,2,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 1 L=6.9m floor0
panels(b,1,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 1 L=6.9m floor1
panels(b,2,5,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 2 L=16.8m floor0
panels(b,2,5,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 2 L=16.8m floor1
panels(b,3,2,0.85,2.62,w=0.95,arch=False,door_at=1)  # edge 3 L=6.9m floor0
panels(b,3,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 3 L=6.9m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=3.0,depth=1.9,ncols=5)
gablet(b,FRONT,t=0.5,w=3.4,h0=6.6,h=10.2)
bay(b,0,t=0.5,w=2.2,depth=0.7,h0=3.2,h1=6.2)
chimney_at(b,0.0,3.0,11.0,s=0.75)  # render1 fix: ridge chimney
# Independent reviewer fix (tranche27, separate agent): wall darkened to photo siding, south porch widened full-front, east landing bay glass reduced, stone foundation added
band2(b,0.0,1.0,'stone',0.12)  # reviewer: granite/stone foundation (photo)
finish(b,EAVE,TOTAL,['1906 Queen Anne/Colonial Revival 2.5st front-gabled flared bellcast eaves, opposing E/W wall dormers pedimented gables pent roofs, pedimented S entry porch Tuscan columns, square landing bay E canted bay W clipped SE corner 3-bay window, weatherboard+shingle gables granite foundation; photo side bay + dormer','Queue footprint 116m2 height None floors None score 45.0 front edge 3 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
