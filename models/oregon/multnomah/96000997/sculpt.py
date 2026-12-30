#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000997 Auto Rest Garage, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Auto Rest Garage 2-story wood frame red-brick veneer common bond, two near-identical halves, facade 2x3 bays pilasters, central sliding vehicle doors/display windows, sign panel between floors, 12-light windows groups of 3 upper, flat parapet raised center, bow-truss south/flat+skylights north; photos facade/east
# Footprint-rooted on Overture GERS 36efc27d-9179-43cb-8b33-14896c3fab53 (queue area 436 m2, height 7.6, floors 2, score 34.9). Front edge 1 (W, 15.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'36efc27d-9179-43cb-8b33-14896c3fab53','version':1,
  'outline':[[-122.6832309,45.5182627],[-122.6835587,45.5183496],[-122.6836311,45.5182156],[-122.683597,45.5182066],[-122.6833032,45.5181287],[-122.6832309,45.5182627]]},
]
footprints.use(FOOTPRINTS, name='Auto Rest Garage')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='96000997'; AZ=70; EAVE=7.6; TOTAL=8.6; FRONT=4
b=B(REF,wall=(0.62, 0.34, 0.26),roof=(0.42, 0.4, 0.38),trim=(0.86, 0.82, 0.74),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,8,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 0 L=27.3m floor0
panels(b,0,8,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 0 L=27.3m floor1
panels(b,1,4,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 1 L=15.9m floor0
panels(b,1,4,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 1 L=15.9m floor1
panels(b,2,1,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 2 L=2.8m floor0
panels(b,2,1,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 2 L=2.8m floor1
panels(b,3,7,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 3 L=24.5m floor0
panels(b,3,7,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 3 L=24.5m floor1
panels(b,4,5,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 4 L=15.8m floor0
panels(b,4,5,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 4 L=15.8m floor1
# render1 fix: sign band/vehicle bays too subtle; strengthened storefront and band
band2(b,7.05,7.55,'trim',off=0.18)  # cornice/belt course
band2(b,3.95,4.45,'trim',off=0.20)  # sign panel between floors
# independent review fix: DEMOTED publishable->held: footprint is one half of 100x90ft building; front corrected west rear->east 10th Ave facade, roof monitor slit removed, sign panel band between floors added
finish(b,EAVE,TOTAL,['Auto Rest Garage 2-story wood frame red-brick veneer common bond, two near-identical halves, facade 2x3 bays pilasters, central sliding vehicle doors/display windows, sign panel between floors, 12-light windows groups of 3 upper, flat parapet raised center, bow-truss south/flat+skylights north; photos facade/east', 'Queue footprint 436m2 height 7.6 floors 2 score 34.9 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 436m2 15.8x~26m is one 50ft-frontage half of documented 100x90ft building (836m2, two halves); fragment only, needs rematch DEMOTED by reviewer',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
