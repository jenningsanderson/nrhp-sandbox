#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000415 White--Kellogg House, Oregon City -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 1.5st weatherboard Judge White house 30x36ft, long low porch columns, gable roof; historic photo long veranda
# Footprint-rooted on Overture GERS ce53131d-5e47-4bdc-b3ad-661903f9edc2 (queue area 331 m2, height 5.8, floors None, score 34.6). Front edge 0 (19.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ce53131d-5e47-4bdc-b3ad-661903f9edc2','version':1,
  'outline':[[-122.6114838,45.3310628],[-122.6113073,45.3311813],[-122.6114593,45.3312946],[-122.6116358,45.3311761],[-122.6114838,45.3310628]]},
]
footprints.use(FOOTPRINTS, name='White--Kellogg House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89000415'; AZ=13; EAVE=3.8; TOTAL=6.8; FRONT=0
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,6,0.85,2.40,w=1.15,arch=False,door_at=3)  # edge 0 L=19.0m floor0
panels(b,1,5,0.85,2.40,w=0.95,arch=False)  # edge 1 L=17.3m floor0
panels(b,2,6,0.85,2.40,w=1.15,arch=False)  # edge 2 L=19.0m floor0
panels(b,3,5,0.85,2.40,w=0.95,arch=False)  # edge 3 L=17.3m floor0
porch_cols(b,FRONT,width_frac=0.9,h=2.7,depth=2.0,ncols=6)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
chimney_at(b,b.cx,b.cy,7.4); # reviewer: gablet removed
# Independent reviewer fix (tranche29, separate agent): held confirmed; invented front gablet replaced by low shed dormer, azimuth to long porch front
bay(b,FRONT,t=0.5,w=4.2,depth=0.7,h0=3.7,h1=4.6,mat='wall')
finish(b,EAVE,TOTAL,['1.5st weatherboard Judge White house 30x36ft, long low porch columns, gable roof; historic photo long veranda','Queue footprint 331m2 height 5.8 floors None score 34.6 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings, needs rematch'],materials=None,held=True,held_reason='Footprint 331m2 diamond bbox26x26m vs 30x36ft (100m2) house; merges additions/outbuildings, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
