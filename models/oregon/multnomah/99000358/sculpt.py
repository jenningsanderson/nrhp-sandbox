#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000358 McDougall, Natt and Christena, House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1911 Arts-Crafts McDougall residence rock/stucco/half-timber metal roof, sloping Willamette Heights lot basalt walls/terraces, W entrance stair, gabled volumes multi-pane windows; photo shingled/stucco house in trees steep roof
# Footprint-rooted on Overture GERS c6aeb493-3126-431a-9d75-1d2255d67b44 (queue area 245 m2, height 6.1, floors 2, score 45.0). Front edge 0 (N, 7.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c6aeb493-3126-431a-9d75-1d2255d67b44','version':1,
  'outline':[[-122.7211312,45.5393434],[-122.7212254,45.5393641],[-122.7212317,45.5393483],[-122.7212514,45.5393528],[-122.7212989,45.5392482],[-122.7212413,45.5392356],[-122.721254,45.5392059],[-122.721188,45.5391916],[-122.7211778,45.5392162],[-122.7210696,45.5391929],[-122.7210466,45.5392442],[-122.7210859,45.5392532],[-122.7210617,45.5393095],[-122.7211389,45.5393266],[-122.7211312,45.5393434]]},
]
footprints.use(FOOTPRINTS, name='McDougall, Natt and Christena, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000358'; AZ=180; EAVE=6.2; TOTAL=9.8; FRONT=0
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.38, 0.34, 0.3),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,2,0.85,2.46,w=0.95,arch=False,door_at=1)  # edge 0 L=7.7m floor0
panels(b,0,2,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 0 L=7.7m floor1
panels(b,3,4,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 3 L=12.1m floor0
panels(b,3,4,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 3 L=12.1m floor1
panels(b,4,1,0.85,2.46,w=1.25,arch=False,door_at=None)  # edge 4 L=4.7m floor0
panels(b,4,1,3.95,5.56,w=1.25,arch=False,door_at=None)  # edge 4 L=4.7m floor1
panels(b,5,1,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 5 L=3.4m floor0
panels(b,5,1,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 5 L=3.4m floor1
panels(b,6,2,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor0
panels(b,6,2,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor1
panels(b,7,1,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 7 L=2.8m floor0
panels(b,7,1,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 7 L=2.8m floor1
panels(b,8,3,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 8 L=8.8m floor0
panels(b,8,3,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 8 L=8.8m floor1
panels(b,9,2,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor0
panels(b,9,2,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 9 L=5.9m floor1
panels(b,10,1,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 10 L=3.2m floor0
panels(b,10,1,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 10 L=3.2m floor1
panels(b,11,2,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 11 L=6.5m floor0
panels(b,11,2,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 11 L=6.5m floor1
panels(b,12,2,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 12 L=6.3m floor0
panels(b,12,2,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 12 L=6.3m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.38,h=2.9,depth=1.8,ncols=4)
gablet(b,FRONT,t=0.45,w=3.2,h0=6.0,h=9.6)
band2(b,0.0,0.9,'stone',0.16)
band2(b,3.2,3.5,'trim',0.12)
chimney_at(b,4.0,-2.0,10.5,s=1.0)  # render1 fix: stone chimney
# Independent reviewer fix (tranche27, separate agent): stone lower-storey band added, entry porch and gable reduced to photo scale
band2(b,0.0,2.8,'stone',0.08)  # reviewer: rock/stone lower storey (Sec7/photo)
finish(b,EAVE,TOTAL,['1911 Arts-Crafts McDougall residence rock/stucco/half-timber metal roof, sloping Willamette Heights lot basalt walls/terraces, W entrance stair, gabled volumes multi-pane windows; photo shingled/stucco house in trees steep roof','Queue footprint 245m2 height 6.1 floors 2 score 45.0 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
