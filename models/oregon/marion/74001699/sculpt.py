#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001699 Conser, Jacob, House, Jefferson -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1854 Conser House 1.5-story gable L-plan c.55x55ft wings 34ft wide, shiplap, 1.5-story portico 29x7ft fluted columns, 6/6 sash 1st 3/3 upper opening to portico, boxed cornice returns corner pilasters; photos front/side
# Footprint-rooted on Overture GERS 128ba6e0-fc41-409c-8a06-f0f17421859d (queue area 280 m2, height 4.374959945678711, floors None, score 34.9). Front edge 1 (W, 14.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'128ba6e0-fc41-409c-8a06-f0f17421859d','version':2,
  'outline':[[-123.0124809,44.7198021],[-123.0126552,44.7198015],[-123.0126543,44.7196681],[-123.0127053,44.719668],[-123.0127047,44.7195784],[-123.0125518,44.7195789],[-123.0125529,44.719739],[-123.0124804,44.7197392],[-123.0124809,44.7198021]]},
]
footprints.use(FOOTPRINTS, name='Conser, Jacob, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001699'; AZ=112; EAVE=4.6; TOTAL=7.6; FRONT=5
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.38, 0.35, 0.32),trim=(0.96, 0.95, 0.92),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,4,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 0 L=13.8m floor0
panels(b,0,4,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 0 L=13.8m floor1
panels(b,1,4,0.64,1.89,w=0.95,arch=False,door_at=2)  # edge 1 L=14.7m floor0
panels(b,1,4,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 1 L=14.7m floor1
panels(b,2,1,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 2 L=4.0m floor0
panels(b,2,1,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 2 L=4.0m floor1
panels(b,3,3,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 3 L=9.9m floor0
panels(b,3,3,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 3 L=9.9m floor1
panels(b,4,4,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 4 L=12.1m floor0
panels(b,4,4,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 4 L=12.1m floor1
panels(b,5,5,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 5 L=17.7m floor0
panels(b,5,5,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 5 L=17.7m floor1
panels(b,6,2,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor0
panels(b,6,2,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 6 L=5.7m floor1
panels(b,7,2,0.64,1.89,w=0.95,arch=False,door_at=None)  # edge 7 L=7.0m floor0
panels(b,7,2,2.94,4.19,w=0.95,arch=False,door_at=None)  # edge 7 L=7.0m floor1
# render1 fix: portico underscaled; enlarged porch
porch_cols(b,FRONT,width_frac=0.50,h=4.40,depth=2.23,ncols=2)
chimney_at(b,b.cx+1.8,b.cy+0.8,8.10,s=0.90)
# independent review fix: front corrected west rear->east recessed portico facade; portico sized to documented 29x7ft 1.5-story with fluted columns, balcony band removed
finish(b,EAVE,TOTAL,['1854 Conser House 1.5-story gable L-plan c.55x55ft wings 34ft wide, shiplap, 1.5-story portico 29x7ft fluted columns, 6/6 sash 1st 3/3 upper opening to portico, boxed cornice returns corner pilasters; photos front/side', 'Queue footprint 280m2 height 4.374959945678711 floors None score 34.9 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
