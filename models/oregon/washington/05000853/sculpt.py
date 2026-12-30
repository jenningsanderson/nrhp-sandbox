#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05000853 Parsons, John and Elsie, House, Forest Grove -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st Craftsman hollow-concrete house, stucco first floor, shed dormers over side bays, full-width front porch central gable stickwork, tapered posts on piers, brick chimney; photo front
# Footprint-rooted on Overture GERS 509a9243-0b60-4559-9b5e-2f0277bae7c5 (queue area 151 m2, height 7.2, floors None, score 50.8). Front edge 3 (S, 9.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'509a9243-0b60-4559-9b5e-2f0277bae7c5','version':1,
  'outline':[[-123.0755584,45.5177575],[-123.0755586,45.5179052],[-123.0756762,45.5179051],[-123.075676,45.5177574],[-123.0755584,45.5177575]]},
]
footprints.use(FOOTPRINTS, name='Parsons, John and Elsie, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000853'; AZ=10; EAVE=4.4; TOTAL=7.6; FRONT=3
b=B(REF,wall=(0.76, 0.7, 0.58),roof=(0.38, 0.35, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,5,0.85,2.13,w=0.95,arch=False,door_at=None)  # edge 0 L=16.3m floor0
panels(b,0,5,3.05,4.05,w=0.95,arch=False,door_at=None)  # edge 0 L=16.3m floor1
panels(b,1,3,0.85,2.13,w=0.95,arch=False,door_at=None)  # edge 1 L=9.2m floor0
panels(b,1,3,3.05,4.05,w=0.95,arch=False,door_at=None)  # edge 1 L=9.2m floor1
panels(b,2,5,0.85,2.13,w=0.95,arch=False,door_at=None)  # edge 2 L=16.3m floor0
panels(b,2,5,3.05,4.05,w=0.95,arch=False,door_at=None)  # edge 2 L=16.3m floor1
panels(b,3,3,0.85,2.13,w=0.95,arch=False,door_at=1)  # edge 3 L=9.2m floor0
panels(b,3,3,3.05,4.05,w=0.95,arch=False,door_at=None)  # edge 3 L=9.2m floor1
# render1 fix: porch gable missing; central gablet and dormers added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=2.90,depth=2.2,ncols=5)
dormer(b,-2.93,-3.93,3.85,w=2.6,d=1.45,h=1.3,yaw=1.572)
dormer(b,1.10,-3.93,3.85,w=2.6,d=1.45,h=1.3,yaw=1.572)
chimney_at(b,2.67,1.63,8.30,s=0.95)
gablet(b,FRONT,t=0.5,w=3.00,h0=2.90,h=6.20)
# Independent reviewer fix (tranche25, separate agent): porch raised to full-width 1-story porch height, central porch gable reduced, shed dormers enlarged, azimuth to front
finish(b,EAVE,TOTAL,['1.5st Craftsman hollow-concrete house, stucco first floor, shed dormers over side bays, full-width front porch central gable stickwork, tapered posts on piers, brick chimney; photo front','Queue footprint 151m2 height 7.2 floors None score 50.8 front edge 3 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
