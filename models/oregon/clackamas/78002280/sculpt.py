#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002280 Straight, Hiram A., House, Park Place -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Straight House vernacular Classic Revival 2-story gabled main+attic west front, 1.5-story gabled wing each side, clapboard box construction sandstone foundation, regular 6/6 sash entry+transom, porch balcony above entry; photo west elevation
# Footprint-rooted on Overture GERS 86ba9139-ca22-49d7-a53c-6d6d142dff27 (queue area 102 m2, height 3.4, floors None, score 34.9). Front edge 1 (W, 11.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'86ba9139-ca22-49d7-a53c-6d6d142dff27','version':1,
  'outline':[[-122.5834665,45.3746442],[-122.5835762,45.3746547],[-122.5835963,45.3745499],[-122.5834867,45.3745394],[-122.5834665,45.3746442]]},
]
footprints.use(FOOTPRINTS, name='Straight, Hiram A., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='78002280'; AZ=-80; EAVE=6.0; TOTAL=9.0; FRONT=1
b=B(REF,wall=(0.88, 0.85, 0.8),roof=(0.38, 0.35, 0.32),trim=(0.95, 0.94, 0.9),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,3,0.84,2.46,w=0.95,arch=False,door_at=None)  # edge 0 L=8.7m floor0
panels(b,0,3,3.84,5.46,w=0.95,arch=False,door_at=None)  # edge 0 L=8.7m floor1
panels(b,1,3,0.84,2.46,w=0.95,arch=False,door_at=1)  # edge 1 L=11.7m floor0
panels(b,1,3,3.84,5.46,w=0.95,arch=False,door_at=None)  # edge 1 L=11.7m floor1
panels(b,2,3,0.84,2.46,w=0.95,arch=False,door_at=None)  # edge 2 L=8.6m floor0
panels(b,2,3,3.84,5.46,w=0.95,arch=False,door_at=None)  # edge 2 L=8.6m floor1
panels(b,3,3,0.84,2.46,w=0.95,arch=False,door_at=None)  # edge 3 L=11.7m floor0
panels(b,3,3,3.84,5.46,w=0.95,arch=False,door_at=None)  # edge 3 L=11.7m floor1
# render1 fix: balcony/gable underscaled; enlarged balcony band and gablet
porch_cols(b,FRONT,width_frac=0.38,h=3.00,depth=1.80,ncols=2)
bay(b,FRONT,t=0.5,w=3.58,depth=1.4,h0=2.88,h1=3.33,mat='trim')  # balcony rail band
gablet(b,FRONT,t=0.5,w=4.40,h0=5.20,h=9.10)  # front cross-gable
# independent review fix: porch narrowed to central entry/balcony, central gabled main volume widened against 1.5-story side wings
finish(b,EAVE,TOTAL,['Straight House vernacular Classic Revival 2-story gabled main+attic west front, 1.5-story gabled wing each side, clapboard box construction sandstone foundation, regular 6/6 sash entry+transom, porch balcony above entry; photo west elevation', 'Queue footprint 102m2 height 3.4 floors None score 34.9 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
