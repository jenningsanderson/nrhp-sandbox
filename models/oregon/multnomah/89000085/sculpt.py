#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000085 Jones, Clarence H., House, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st Queen Anne cottage, main hip cross jerkinhead dormers, dentil frieze, polygonal bays leaded transoms, north porch, 2 brick chimneys, shingle walls; photo north/west
# Footprint-rooted on Overture GERS fe71036b-3465-43f6-ae02-2c53166c898e (queue area 112 m2, height 8.6, floors 2, score 76.2). Front edge 1 (N, 9.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fe71036b-3465-43f6-ae02-2c53166c898e','version':1,
  'outline':[[-122.6466664,45.5219538],[-122.6466655,45.5220605],[-122.6467863,45.522061],[-122.6467873,45.5219543],[-122.6466664,45.5219538]]},
]
footprints.use(FOOTPRINTS, name='Jones, Clarence H., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000085'; AZ=215; EAVE=4.8; TOTAL=8.6; FRONT=1
b=B(REF,wall=(0.72, 0.64, 0.5),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 0 L=11.8m floor0
panels(b,0,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 0 L=11.8m floor1
panels(b,1,3,0.85,2.24,w=0.95,arch=False,door_at=1)  # edge 1 L=9.4m floor0
panels(b,1,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 1 L=9.4m floor1
panels(b,2,3,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 2 L=11.8m floor0
panels(b,2,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 2 L=11.8m floor1
panels(b,3,3,0.85,2.24,w=0.95,arch=False,door_at=None)  # edge 3 L=9.4m floor0
panels(b,3,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 3 L=9.4m floor1
# render1 fix: jerkin dormers/bay absent; dormers, bay, porch and chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.70,h=2.50,depth=2.0,ncols=4)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=3.20)
dormer(b,1.16,4.47,4.25,w=1.9,d=1.45,h=1.5,yaw=4.707)
dormer(b,-2.99,4.49,4.25,w=1.9,d=1.45,h=1.5,yaw=4.707)
chimney_at(b,1.66,1.18,9.30,s=0.95)
# Independent reviewer fix (tranche25, separate agent): jerkinhead dormers enlarged, polygonal bay lowered, porch narrowed to north porch
finish(b,EAVE,TOTAL,['1.5st Queen Anne cottage, main hip cross jerkinhead dormers, dentil frieze, polygonal bays leaded transoms, north porch, 2 brick chimneys, shingle walls; photo north/west','Queue footprint 112m2 height 8.6 floors 2 score 76.2 front edge 1 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
