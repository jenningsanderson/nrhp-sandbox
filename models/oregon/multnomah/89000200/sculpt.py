#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000200 Flatiron Building, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Flatiron Building 2-story+mezzanine Chicago School/Classical, white Roman stone, triangular 32ft sides 21ft base, 2 bays pilasters N/S, entablature dentil cornice, undulating parapet medallions, flat roof, bay windows upper; photos west/north
# Footprint-rooted on Overture GERS 9573005e-1515-400d-ade1-6cd774181d58 (queue area 48 m2, height None, floors 2, score 41.0). Front edge 1 (W, 11.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9573005e-1515-400d-ade1-6cd774181d58','version':1,
  'outline':[[-122.683781,45.5228502],[-122.6837802,45.5228296],[-122.6836411,45.5227939],[-122.6836435,45.5228529],[-122.683781,45.5228502]]},
]
footprints.use(FOOTPRINTS, name='Flatiron Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89000200'; AZ=-35; EAVE=8.2; TOTAL=9.4; FRONT=1
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.42, 0.4, 0.38),trim=(0.96, 0.95, 0.92),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,1,3,0.25,3.44,w=1.7,arch=False,door_at=None)  # edge 1 L=11.5m floor0
panels(b,1,3,5.25,7.46,w=0.95,arch=False,door_at=None)  # edge 1 L=11.5m floor1
panels(b,2,2,0.25,3.44,w=1.7,arch=False,door_at=None)  # edge 2 L=6.5m floor0
panels(b,2,2,5.25,7.46,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor1
panels(b,3,3,0.25,3.44,w=1.7,arch=False,door_at=None)  # edge 3 L=10.7m floor0
panels(b,3,3,5.25,7.46,w=0.95,arch=False,door_at=None)  # edge 3 L=10.7m floor1
# render1 fix: parapet/cornice too subtle; strengthened bands
band2(b,7.65,8.15,'trim',off=0.18)  # cornice/belt course
band2(b,8.55,9.25,'trim',off=0.22)  # undulating parapet/entablature band
# independent review fix: azimuth to west point/SW corner; protruding 2-story bay box removed (upper convex bay windows are in facade plane), parapet/entablature band strengthened
finish(b,EAVE,TOTAL,['Flatiron Building 2-story+mezzanine Chicago School/Classical, white Roman stone, triangular 32ft sides 21ft base, 2 bays pilasters N/S, entablature dentil cornice, undulating parapet medallions, flat roof, bay windows upper; photos west/north', 'Queue footprint 48m2 height None floors 2 score 41.0 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
