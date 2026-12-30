#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000867 Kirk, John W., and Thomas F., House, St. Paul -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Western Farmhouse T-plan 2st 34x58ft, boxed eaves porches, attached woodshed/garage windmill; photo 2st porch front
# Footprint-rooted on Overture GERS c042f52f-00f7-4a0e-9ea7-96c86f35e4a8 (queue area 342 m2, height 4.732835292816162, floors None, score 34.3). Front edge 3 (24.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c042f52f-00f7-4a0e-9ea7-96c86f35e4a8','version':2,
  'outline':[[-122.966577,45.208159],[-122.966576,45.208124],[-122.966714,45.208123],[-122.966713,45.208059],[-122.966406,45.208061],[-122.966409,45.208258],[-122.966549,45.208256],[-122.966547,45.208159],[-122.966577,45.208159]]},
]
footprints.use(FOOTPRINTS, name='Kirk, John W., and Thomas F., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='87000867'; AZ=-29; EAVE=6.2; TOTAL=9.0; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=3.9m floor0
panels(b,0,1,3.65,5.20,w=0.95,arch=False)  # edge 0 L=3.9m floor1
panels(b,1,3,0.85,2.40,w=0.95,arch=False)  # edge 1 L=10.8m floor0
panels(b,1,3,3.65,5.20,w=0.95,arch=False)  # edge 1 L=10.8m floor1
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=7.1m floor0
panels(b,2,2,3.65,5.20,w=0.95,arch=False)  # edge 2 L=7.1m floor1
panels(b,3,7,0.85,2.40,w=1.15,arch=False,door_at=3)  # edge 3 L=24.1m floor0
panels(b,3,7,3.65,5.20,w=1.15,arch=False)  # edge 3 L=24.1m floor1
panels(b,4,6,0.85,2.40,w=1.15,arch=False)  # edge 4 L=21.8m floor0
panels(b,4,6,3.65,5.20,w=1.15,arch=False)  # edge 4 L=21.8m floor1
panels(b,5,3,0.85,2.40,w=0.95,arch=False)  # edge 5 L=11.0m floor0
panels(b,5,3,3.65,5.20,w=0.95,arch=False)  # edge 5 L=11.0m floor1
panels(b,6,3,0.85,2.40,w=0.95,arch=False)  # edge 6 L=10.7m floor0
panels(b,6,3,3.65,5.20,w=0.95,arch=False)  # edge 6 L=10.7m floor1
porch_cols(b,FRONT,width_frac=0.7,h=3.0,depth=2.0,ncols=5); # reviewer: trim slab removed  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx,b.cy+3,9.6); gablet(b,FRONT,t=0.5,w=3.0,h0=6.0,h=8.8)
# Independent reviewer fix (tranche29, separate agent): held confirmed; trim bay slab (porch roof) removed, azimuth to north front
finish(b,EAVE,TOTAL,['Western Farmhouse T-plan 2st 34x58ft, boxed eaves porches, attached woodshed/garage windmill; photo 2st porch front','Queue footprint 342m2 height 4.732835292816162 floors None score 34.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill complex, needs rematch'],materials=None,held=True,held_reason='Footprint 342m2 bbox24x22m vs T-plan dwelling ~34x58ft; merges attached outbuildings/windmill complex, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
