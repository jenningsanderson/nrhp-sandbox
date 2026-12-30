#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 75001586 Monteith,Thomas and Walter,House, Albany -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1850 Monteith House 2-story frame, conservative pre-Classic Revival bold eave detail, wood siding, gable roof, 5-bay front small central portico in photos, full-length 2-story porch type noted in text; photos front
# Footprint-rooted on Overture GERS abe53cc7-fd63-479d-88ff-148c05a54de8 (queue area 152 m2, height 5.095313549041748, floors None, score 38.0). Front edge 9 (E, 16.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'abe53cc7-fd63-479d-88ff-148c05a54de8','version':2,
  'outline':[[-123.1102532,44.635887],[-123.1104096,44.6358699],[-123.1103942,44.6357984],[-123.1103122,44.6358073],[-123.1103102,44.6357981],[-123.1103195,44.6357971],[-123.1103161,44.6357811],[-123.1103067,44.6357821],[-123.1102962,44.6357332],[-123.1102217,44.6357413],[-123.1102532,44.635887]]},
]
footprints.use(FOOTPRINTS, name='Monteith,Thomas and Walter,House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='75001586'; AZ=75; EAVE=6.4; TOTAL=9.2; FRONT=9
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.38, 0.35, 0.32),trim=(0.96, 0.95, 0.92),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,4,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 0 L=12.5m floor0
panels(b,0,4,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 0 L=12.5m floor1
panels(b,1,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 1 L=8.0m floor0
panels(b,1,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 1 L=8.0m floor1
panels(b,2,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 2 L=6.6m floor0
panels(b,2,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 2 L=6.6m floor1
panels(b,7,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor0
panels(b,7,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor1
panels(b,8,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 8 L=6.0m floor0
panels(b,8,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 8 L=6.0m floor1
panels(b,9,5,0.90,2.62,w=0.95,arch=False,door_at=2)  # edge 9 L=16.3m floor0
panels(b,9,5,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 9 L=16.3m floor1
# render1 fix: portico underscaled; enlarged porch
porch_cols(b,FRONT,width_frac=0.28,h=3.00,depth=1.70,ncols=2)
# independent review fix: full-width porch slab narrowed to small central portico in photos (2-story porch removed per Sec7), added chimney removed (original chimneys removed)
finish(b,EAVE,TOTAL,['1850 Monteith House 2-story frame, conservative pre-Classic Revival bold eave detail, wood siding, gable roof, 5-bay front small central portico in photos, full-length 2-story porch type noted in text; photos front', 'Queue footprint 152m2 height 5.095313549041748 floors None score 38.0 front edge 9 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
