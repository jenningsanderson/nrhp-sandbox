#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000479 Jackson, C. S. "Sam", Log House, Oregon City -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1915 Alder Lea Adirondack Rustic 2st log house 35ft high full stone/cement basement, split-log walls inside/out, shake gable roof log ceiling, 444sqft log-column porch Dutch-door front, 25ft stone fireplace, exterior balcony decks, multi-pane windows; photo log walls deep porch decks
# Footprint-rooted on Overture GERS 93ab535e-3cda-4e1d-92ac-e8644a178e85 (queue area 357 m2, height 9.3, floors None, score 45.0). Front edge 5 (S, 13.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'93ab535e-3cda-4e1d-92ac-e8644a178e85','version':1,
  'outline':[[-122.4939865,45.3886856],[-122.4939883,45.3887111],[-122.4941556,45.3887055],[-122.4941541,45.3886828],[-122.4941744,45.3886821],[-122.4941615,45.3884918],[-122.4939841,45.3884977],[-122.4939895,45.3885769],[-122.4939582,45.3885779],[-122.4939655,45.3886863],[-122.4939865,45.3886856]]},
]
footprints.use(FOOTPRINTS, name='Jackson, C. S. "Sam", Log House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000479'; AZ=0; EAVE=7.0; TOTAL=10.8; FRONT=5
b=B(REF,wall=(0.46, 0.35, 0.24),roof=(0.44, 0.36, 0.28),trim=(0.78, 0.68, 0.52),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,1,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 0 L=2.8m floor0
panels(b,0,1,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 0 L=2.8m floor1
panels(b,1,4,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 1 L=13.1m floor0
panels(b,1,4,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 1 L=13.1m floor1
panels(b,2,1,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 2 L=2.5m floor0
panels(b,2,1,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 2 L=2.5m floor1
panels(b,4,6,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 4 L=21.1m floor0
panels(b,4,6,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 4 L=21.1m floor1
panels(b,5,4,0.85,2.67,w=0.95,arch=False,door_at=2)  # edge 5 L=13.9m floor0
panels(b,5,4,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 5 L=13.9m floor1
panels(b,6,3,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 6 L=8.8m floor0
panels(b,6,3,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 6 L=8.8m floor1
panels(b,7,1,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 7 L=2.4m floor0
panels(b,7,1,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 7 L=2.4m floor1
panels(b,8,4,0.85,2.67,w=0.95,arch=False,door_at=None)  # edge 8 L=12.0m floor0
panels(b,8,4,4.35,6.17,w=0.95,arch=False,door_at=None)  # edge 8 L=12.0m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.8,h=3.2,depth=2.9,ncols=5)
band2(b,1.7,1.88,'trim',0.08)
band2(b,3.5,3.68,'trim',0.08)
band2(b,0.0,0.9,'stone',0.16)
chimney_at(b,3.0,1.0,11.8,s=1.45)  # render1 fix: massive stone fireplace chimney
# Independent reviewer fix (tranche27, separate agent): log wall darkened, porch deepened/widened to 444sqft log porch, log course and stone chimney enlarged
band2(b,2.6,2.78,'trim',0.06)  # reviewer: split-log course (Sec7/photo)
finish(b,EAVE,TOTAL,['1915 Alder Lea Adirondack Rustic 2st log house 35ft high full stone/cement basement, split-log walls inside/out, shake gable roof log ceiling, 444sqft log-column porch Dutch-door front, 25ft stone fireplace, exterior balcony decks, multi-pane windows; photo log walls deep porch decks','Queue footprint 357m2 height 9.3 floors None score 45.0 front edge 5 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
