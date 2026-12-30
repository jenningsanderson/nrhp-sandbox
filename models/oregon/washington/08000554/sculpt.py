#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08000554 Doriot--Rider Log House, Tigard -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1920s Doriot-Rider log house 1.5-story+basement 28x26ft saddle-notch logs mud/horsehair chinking, steep gable asphalt, brick chimney east gable, large multi-light windows north; photos in trees front/gable
# Footprint-rooted on Overture GERS 1b5b08a8-9425-40d4-ba23-216e6d846de3 (queue area 363 m2, height None, floors None, score 36.0). Front edge 0 (N, 23.9 m).
# HELD: Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1b5b08a8-9425-40d4-ba23-216e6d846de3','version':1,
  'outline':[[-122.8112282,45.4132683],[-122.8115034,45.4133634],[-122.811589,45.4132414],[-122.8113138,45.4131462],[-122.8112282,45.4132683]]},
]
footprints.use(FOOTPRINTS, name='Doriot--Rider Log House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='08000554'; AZ=155; EAVE=4.2; TOTAL=7.8; FRONT=0
b=B(REF,wall=(0.52, 0.4, 0.28),roof=(0.36, 0.33, 0.3),trim=(0.82, 0.78, 0.7),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,7,0.59,1.72,w=0.95,arch=False,door_at=3)  # edge 0 L=23.9m floor0
panels(b,0,7,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 0 L=23.9m floor1
panels(b,1,4,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 1 L=15.1m floor0
panels(b,1,4,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 1 L=15.1m floor1
panels(b,2,7,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 2 L=23.9m floor0
panels(b,2,7,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 2 L=23.9m floor1
panels(b,3,4,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 3 L=15.1m floor0
panels(b,3,4,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 3 L=15.1m floor1
# render1 fix: chimney/window bank underscaled; enlarged both
chimney_at(b,b.cx+6.5,b.cy,8.30,s=0.95)
band(b,0.0,0.90,'stone',0.12)  # basement level
# independent review fix: azimuth to north elevation; undocumented bay removed, brick chimney moved to east gable end, basement band added; held confirmed
finish(b,EAVE,TOTAL,['1920s Doriot-Rider log house 1.5-story+basement 28x26ft saddle-notch logs mud/horsehair chinking, steep gable asphalt, brick chimney east gable, large multi-light windows north; photos in trees front/gable', 'Queue footprint 363m2 height None floors None score 36.0 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 363m2 24x15m rectangle vs 28x26ft log house (68m2); merges adjacent mass, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
