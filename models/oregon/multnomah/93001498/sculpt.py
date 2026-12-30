#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93001498 Clyde Hotel, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 4st Commercial Clyde Hotel, white brick, tripartite windows, belt coursing, terra-cotta/cast-stone cornice, parapet, 200x50ft; photo long street facade
# Footprint-rooted on Overture GERS 4394e353-c677-468e-8581-6994f4d371bb (queue area 806 m2, height 24.7, floors 6, score 60.0). Front edge 10 (S, 10.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4394e353-c677-468e-8581-6994f4d371bb','version':1,
  'outline':[[-122.6825023,45.522194],[-122.6823008,45.5221419],[-122.6822419,45.52225],[-122.6826085,45.5223482],[-122.6826559,45.5222615],[-122.6826325,45.5222552],[-122.6827251,45.5220857],[-122.6826202,45.5220583],[-122.6825898,45.5220666],[-122.6824981,45.5220413],[-122.6825049,45.5220282],[-122.6823771,45.5219948],[-122.6823182,45.5221023],[-122.6825228,45.5221565],[-122.6825023,45.522194]]},
]
footprints.use(FOOTPRINTS, name='Clyde Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001498'; AZ=35; EAVE=15.0; TOTAL=16.2; FRONT=10
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.45, 0.42, 0.38),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,5,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor0
panels(b,0,5,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor1
panels(b,0,5,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor2
panels(b,0,5,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor3
panels(b,1,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=12.8m floor0
panels(b,1,4,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 1 L=12.8m floor1
panels(b,1,4,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 1 L=12.8m floor2
panels(b,1,4,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 1 L=12.8m floor3
panels(b,2,9,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=30.6m floor0
panels(b,2,9,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 2 L=30.6m floor1
panels(b,2,9,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 2 L=30.6m floor2
panels(b,2,9,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 2 L=30.6m floor3
panels(b,3,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor0
panels(b,3,3,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor1
panels(b,3,3,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor2
panels(b,3,3,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor3
panels(b,5,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=20.1m floor0
panels(b,5,6,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 5 L=20.1m floor1
panels(b,5,6,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 5 L=20.1m floor2
panels(b,5,6,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 5 L=20.1m floor3
panels(b,6,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 6 L=8.7m floor0
panels(b,6,3,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 6 L=8.7m floor1
panels(b,6,3,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 6 L=8.7m floor2
panels(b,6,3,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 6 L=8.7m floor3
panels(b,8,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 8 L=7.7m floor0
panels(b,8,2,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 8 L=7.7m floor1
panels(b,8,2,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 8 L=7.7m floor2
panels(b,8,2,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 8 L=7.7m floor3
panels(b,10,3,0.85,2.75,w=1.35,arch=False,door_at=1)  # edge 10 L=10.6m floor0
panels(b,10,3,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 10 L=10.6m floor1
panels(b,10,3,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 10 L=10.6m floor2
panels(b,10,3,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 10 L=10.6m floor3
panels(b,11,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 11 L=12.7m floor0
panels(b,11,4,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 11 L=12.7m floor1
panels(b,11,4,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 11 L=12.7m floor2
panels(b,11,4,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 11 L=12.7m floor3
panels(b,12,5,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 12 L=17.0m floor0
panels(b,12,5,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 12 L=17.0m floor1
panels(b,12,5,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 12 L=17.0m floor2
panels(b,12,5,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 12 L=17.0m floor3
panels(b,13,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 13 L=4.4m floor0
panels(b,13,1,4.60,6.50,w=0.95,arch=False,door_at=None)  # edge 13 L=4.4m floor1
panels(b,13,1,8.35,10.25,w=0.95,arch=False,door_at=None)  # edge 13 L=4.4m floor2
panels(b,13,1,12.10,14.00,w=0.95,arch=False,door_at=None)  # edge 13 L=4.4m floor3
# render1 fix: belt courses/storefront added; shape-contradiction held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,14.45,14.88,'trim',0.20)
band2(b,3.57,3.93,'accent',0.16)
# reviewer: floating awning removed
# Independent reviewer fix (tranche25, separate agent): held confirmed; floating awning removed, storefront arch + cornice band
arch_front(b,FRONT,t=0.5,w=3.00,h0=0.15,h1=3.60)  # reviewer: ground storefront entry
band2(b,13.90,14.50,'trim',0.18)
finish(b,EAVE,TOTAL,['4st Commercial Clyde Hotel, white brick, tripartite windows, belt coursing, terra-cotta/cast-stone cornice, parapet, 200x50ft; photo long street facade','Queue footprint 806m2 height 24.7 floors 6 score 60.0 front edge 10 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape merges/rotates block, needs rematch'],materials=None,held=True,held_reason='Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape merges/rotates block, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
