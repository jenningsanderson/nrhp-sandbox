#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 76001578 Baker, Horace, Log Cabin, Carver -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st log cabin 20x30ft, square milled logs, cantilevered gable loft over south door and east stair/balcony, stone chimney, 12-light windows; photo front/side cantilever
# Footprint-rooted on Overture GERS aa404afc-9747-4726-b5a7-0bc12b634bd2 (queue area 83 m2, height 7.2, floors None, score 52.1). Front edge 3 (S, 9.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'aa404afc-9747-4726-b5a7-0bc12b634bd2','version':1,
  'outline':[[-122.4965788,45.3900623],[-122.4965677,45.3901422],[-122.4966859,45.3901503],[-122.496697,45.3900704],[-122.4965788,45.3900623]]},
]
footprints.use(FOOTPRINTS, name='Baker, Horace, Log Cabin')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='76001578'; AZ=0; EAVE=3.4; TOTAL=6.8; FRONT=3
b=B(REF,wall=(0.45, 0.34, 0.24),roof=(0.42, 0.36, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=8.9m floor0
panels(b,1,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=9.3m floor0
panels(b,2,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=8.9m floor0
panels(b,3,3,0.85,2.75,w=0.95,arch=False,door_at=1)  # edge 3 L=9.3m floor0
# render1 fix: cantilever loft/balcony absent; porch deck, balcony rail and stone chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
# reviewer: cantilever has no porch posts
chimney_at(b,1.24,0.97,7.50,mat='stone',s=1.10)
bay(b,FRONT,t=0.5,w=6.00,depth=1.7,h0=2.20,h1=3.45,mat='wall')  # reviewer: cantilevered loft/balcony
# Independent reviewer fix (tranche25, separate agent): removed porch posts/balcony slab contradicting cantilevered loft; cantilevered loft/balcony volume + stone chimney instead
finish(b,EAVE,TOTAL,['1.5st log cabin 20x30ft, square milled logs, cantilevered gable loft over south door and east stair/balcony, stone chimney, 12-light windows; photo front/side cantilever','Queue footprint 83m2 height 7.2 floors None score 52.1 front edge 3 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
