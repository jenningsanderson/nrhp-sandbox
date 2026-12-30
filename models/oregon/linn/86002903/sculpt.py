#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002903 Wesely, Joseph, House and Barn, Scio -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Craftsman/Colonial 2.5st house 5600sqft, intersecting flared roofs porches columns bays dormers; barn separate contributing; photo elaborate gabled porch front
# Footprint-rooted on Overture GERS 42befd6d-168d-4ba5-a39a-961872e02073 (queue area 200 m2, height 5.734147548675537, floors None, score 34.1). Front edge 4 (18.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'42befd6d-168d-4ba5-a39a-961872e02073','version':4,
  'outline':[[-122.8491204,44.6973027],[-122.8490587,44.6973032],[-122.8490578,44.697253],[-122.8488874,44.6972545],[-122.8488894,44.6973658],[-122.8491215,44.6973637],[-122.8491204,44.6973027]]},
]
footprints.use(FOOTPRINTS, name='Wesely, Joseph, House and Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='86002903'; AZ=149; EAVE=6.8; TOTAL=11.0; FRONT=4
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.32, 0.29, 0.27),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=4.9m floor0
panels(b,0,1,3.95,5.50,w=0.95,arch=False)  # edge 0 L=4.9m floor1
panels(b,1,2,0.85,2.40,w=0.95,arch=False)  # edge 1 L=5.5m floor0
panels(b,1,2,3.95,5.50,w=0.95,arch=False)  # edge 1 L=5.5m floor1
panels(b,2,4,0.85,2.40,w=0.95,arch=False)  # edge 2 L=13.5m floor0
panels(b,2,4,3.95,5.50,w=0.95,arch=False)  # edge 2 L=13.5m floor1
panels(b,3,4,0.85,2.40,w=0.95,arch=False)  # edge 3 L=12.3m floor0
panels(b,3,4,3.95,5.50,w=0.95,arch=False)  # edge 3 L=12.3m floor1
panels(b,4,5,0.85,2.40,w=1.15,arch=False,door_at=2)  # edge 4 L=18.4m floor0
panels(b,4,5,3.95,5.50,w=1.15,arch=False)  # edge 4 L=18.4m floor1
panels(b,5,2,0.85,2.40,w=0.95,arch=False)  # edge 5 L=6.7m floor0
panels(b,5,2,3.95,5.50,w=0.95,arch=False)  # edge 5 L=6.7m floor1
porch_cols(b,FRONT,width_frac=0.7,h=3.1,depth=2.1,ncols=5); gablet(b,FRONT,t=0.68,w=3.8,h0=6.0,h=10.8)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised bay feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
bay(b,FRONT,t=0.25,w=2.8,depth=0.9,h0=0.3,h1=3.00); bay(b,FRONT,t=0.25,w=2.8,depth=0.9,h0=3.50,h1=6.2)  # reviewer: bay glass slab split per story; chimney_at(b,b.cx+4,b.cy-2,11.6)
# Independent reviewer fix (tranche29, separate agent): bay glass slab split per story, azimuth to north front 3/4
finish(b,EAVE,TOTAL,['Craftsman/Colonial 2.5st house 5600sqft, intersecting flared roofs porches columns bays dormers; barn separate contributing; photo elaborate gabled porch front','Queue footprint 200m2 height 5.734147548675537 floors None score 34.1 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
