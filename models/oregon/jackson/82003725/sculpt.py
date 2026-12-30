#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003725 Bursell, Victor and Bertha, House, Central Point -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st Prairie School Bursell house, wood frame, low hip roof wide eaves, east orientation, horizontal bands, grouped windows, porch; historic east elevation photo
# Footprint-rooted on Overture GERS 1339f4e2-b9db-435c-9b80-58eff18eb588 (queue area 268 m2, height 5.304745197296143, floors None, score 59.8). Front edge 1 (E, 18.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1339f4e2-b9db-435c-9b80-58eff18eb588','version':3,
  'outline':[[-122.930316,42.3607806],[-122.9301846,42.3607797],[-122.9301827,42.3609422],[-122.9303436,42.3609433],[-122.9303439,42.3609155],[-122.9304003,42.3609159],[-122.9304008,42.3608664],[-122.930374,42.3608662],[-122.9303746,42.3608167],[-122.9303156,42.3608163],[-122.930316,42.3607806]]},
]
footprints.use(FOOTPRINTS, name='Bursell, Victor and Bertha, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003725'; AZ=90; EAVE=6.6; TOTAL=8.2; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.38, 0.35, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor0
panels(b,0,3,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor1
panels(b,1,5,0.85,2.75,w=0.95,arch=False,door_at=2)  # edge 1 L=18.0m floor0
panels(b,1,5,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 1 L=18.0m floor1
panels(b,2,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=13.2m floor0
panels(b,2,4,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 2 L=13.2m floor1
panels(b,3,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=3.1m floor0
panels(b,3,1,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 3 L=3.1m floor1
panels(b,4,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 4 L=4.6m floor0
panels(b,4,1,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 4 L=4.6m floor1
panels(b,5,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=5.5m floor0
panels(b,5,2,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 5 L=5.5m floor1
panels(b,7,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor0
panels(b,7,2,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 7 L=5.5m floor1
panels(b,8,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 8 L=4.9m floor0
panels(b,8,1,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 8 L=4.9m floor1
panels(b,9,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 9 L=3.9m floor0
panels(b,9,1,4.15,6.05,w=0.95,arch=False,door_at=None)  # edge 9 L=3.9m floor1
# render1 fix: Prairie horizontality weak; wide porch, bands and bay added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.38,h=2.60,depth=1.8,ncols=4)  # reviewer: entrance porch under bay hood
band2(b,6.05,6.48,'trim',0.20)
band2(b,3.12,3.48,'accent',0.16)
bay(b,FRONT,t=0.50,w=2.8,depth=1.0,h0=3.40,h1=6.20)  # reviewer: polygonal 2nd-story bay
# Independent reviewer fix (tranche25, separate agent): full-width porch slab narrowed to central entrance porch, polygonal bay raised to 2nd story, low hip ridge lowered, azimuth to east front
finish(b,EAVE,TOTAL,['2st Prairie School Bursell house, wood frame, low hip roof wide eaves, east orientation, horizontal bands, grouped windows, porch; historic east elevation photo','Queue footprint 268m2 height 5.304745197296143 floors None score 59.8 front edge 1 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
