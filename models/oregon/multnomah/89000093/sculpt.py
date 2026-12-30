#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000093 Farrer, Franklin W., House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Craftsman 2st rectangular intersecting gables, cast-stone first floor stucco second/gables, N front porch cast-stone supports diamond balustrade flat roof + uncovered upper porch balustrade pediment entry, cast-stone chimneys E+centre, rectangular side bays shed hoods; photo elevated porch + gables
# Footprint-rooted on Overture GERS 26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8 (queue area 150 m2, height 10.9, floors 2, score 45.0). Front edge 3 (N, 10.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8','version':1,
  'outline':[[-122.6379684,45.51557],[-122.6379692,45.5154458],[-122.6378304,45.5154454],[-122.6378296,45.5155695],[-122.6379684,45.51557]]},
]
footprints.use(FOOTPRINTS, name='Farrer, Franklin W., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000093'; AZ=180; EAVE=6.8; TOTAL=10.4; FRONT=3
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,4,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 0 L=13.7m floor0
panels(b,0,4,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 0 L=13.7m floor1
panels(b,1,3,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 1 L=10.8m floor0
panels(b,1,3,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 1 L=10.8m floor1
panels(b,2,4,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 2 L=13.7m floor0
panels(b,2,4,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 2 L=13.7m floor1
panels(b,3,3,0.85,2.62,w=0.95,arch=False,door_at=1)  # edge 3 L=10.8m floor0
panels(b,3,3,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 3 L=10.8m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.68,h=3.1,depth=2.0,ncols=4)
bay(b,FRONT,t=0.5,w=4.4,depth=1.7,h0=3.25,h1=3.6,mat='trim')
band2(b,3.35,3.7,'stone',0.16)
gablet(b,FRONT,t=0.72,w=2.8,h0=6.6,h=10.1)
chimney_at(b,3.0,0.0,10.8,s=1.0)  # render1 fix: exposed east cast-stone chimney
# Independent reviewer fix (tranche27, separate agent): floating chimney moved onto roof, cast-stone first-floor band added, porch/upper-porch deck narrowed
band2(b,0.0,3.3,'stone',0.07)  # reviewer: cast-stone first floor (Sec7)
finish(b,EAVE,TOTAL,['Craftsman 2st rectangular intersecting gables, cast-stone first floor stucco second/gables, N front porch cast-stone supports diamond balustrade flat roof + uncovered upper porch balustrade pediment entry, cast-stone chimneys E+centre, rectangular side bays shed hoods; photo elevated porch + gables','Queue footprint 150m2 height 10.9 floors 2 score 45.0 front edge 3 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
