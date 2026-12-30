#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001313 Smith, Bernard Pitzer, House, Myrtle Creek -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: c.1875 Greek/Gothic Revival L-plan, 2-story main 41x18.5ft +1.5-story rear wing, weatherboard, cedar-shake gable, symmetrical facade pedimented window heads, central portico with 2nd-floor balcony, exterior gable chimneys; photo south facade
# Footprint-rooted on Overture GERS 6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780 (queue area 356 m2, height 5.091806888580322, floors None, score 45.0). Front edge 2 (S, 18.8 m).
# HELD: Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6fd00b1a-9ffa-436f-9ff9-ed6cd6bf4780','version':4,
  'outline':[[-123.3551186,43.0619237],[-123.3552787,43.0619747],[-123.3553773,43.0618093],[-123.3551653,43.0617419],[-123.3551365,43.0617903],[-123.3551771,43.0618032],[-123.3551751,43.0618065],[-123.3552563,43.0618323],[-123.3552249,43.061885],[-123.3551256,43.0618535],[-123.3551099,43.0618798],[-123.3550468,43.0618597],[-123.3550016,43.0619355],[-123.3550941,43.0619649],[-123.3551186,43.0619237]]},
]
footprints.use(FOOTPRINTS, name='Smith, Bernard Pitzer, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88001313'; AZ=-25; EAVE=6.2; TOTAL=9.0; FRONT=2
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.42, 0.38, 0.34),trim=(0.96, 0.95, 0.92),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,4,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 0 L=14.2m floor0
panels(b,0,4,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 0 L=14.2m floor1
panels(b,1,6,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 1 L=20.0m floor0
panels(b,1,6,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 1 L=20.0m floor1
panels(b,2,6,0.87,2.54,w=0.95,arch=False,door_at=3)  # edge 2 L=18.8m floor0
panels(b,2,6,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor1
panels(b,3,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 3 L=5.8m floor0
panels(b,3,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 3 L=5.8m floor1
panels(b,4,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 4 L=3.6m floor0
panels(b,4,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 4 L=3.6m floor1
panels(b,6,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 6 L=7.2m floor0
panels(b,6,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 6 L=7.2m floor1
panels(b,7,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 7 L=6.4m floor0
panels(b,7,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 7 L=6.4m floor1
panels(b,8,3,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 8 L=8.8m floor0
panels(b,8,3,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 8 L=8.8m floor1
panels(b,9,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 9 L=3.2m floor0
panels(b,9,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 9 L=3.2m floor1
panels(b,10,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 10 L=5.6m floor0
panels(b,10,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 10 L=5.6m floor1
panels(b,11,3,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 11 L=9.1m floor0
panels(b,11,3,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 11 L=9.1m floor1
panels(b,12,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 12 L=8.2m floor0
panels(b,12,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 12 L=8.2m floor1
panels(b,13,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 13 L=5.0m floor0
panels(b,13,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 13 L=5.0m floor1
# render1 fix: portico/balcony underscaled; enlarged portico and balcony band
porch_cols(b,FRONT,width_frac=0.30,h=3.10,depth=1.80,ncols=2)
bay(b,FRONT,t=0.5,w=2.60,depth=1.10,h0=3.05,h1=3.55,mat='trim')  # balcony rail band
chimney_at(b,b.cx-3.2,b.cy,9.40,s=0.95); chimney_at(b,b.cx+3.2,b.cy,9.40,s=0.95)  # paired chimneys
# independent review fix: azimuth to south facade/portico (render2 showed rear); central portico+balcony narrowed to documented scale; held confirmed (farm-complex merged footprint)
finish(b,EAVE,TOTAL,['c.1875 Greek/Gothic Revival L-plan, 2-story main 41x18.5ft +1.5-story rear wing, weatherboard, cedar-shake gable, symmetrical facade pedimented window heads, central portico with 2nd-floor balcony, exterior gable chimneys; photo south facade', 'Queue footprint 356m2 height 5.091806888580322 floors None score 45.0 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 356m2 bbox31x26m vs main+rear wing ~106m2; merges farm-complex buildings, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
