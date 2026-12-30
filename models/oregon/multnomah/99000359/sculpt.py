#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000359 McDougall, Alexander D., House, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2.5st Arts & Crafts McDougall house, hip roof intersecting north gable, brick basement/first, roughcast stucco half-timber gable, bellcast porch hood, east veranda, SE sun porch tapered columns; photo west front
# Footprint-rooted on Overture GERS 1bbce657-34e3-492e-9afb-be44d4f2c042 (queue area 237 m2, height 8.0, floors 2, score 60.2). Front edge 3 (W, 9.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1bbce657-34e3-492e-9afb-be44d4f2c042','version':1,
  'outline':[[-122.7216058,45.5394769],[-122.7217444,45.53953],[-122.7217564,45.5395141],[-122.7217889,45.5395262],[-122.7218499,45.5394487],[-122.7216349,45.5393657],[-122.7216176,45.5393866],[-122.7215865,45.5393745],[-122.7215401,45.5394341],[-122.7216165,45.539464],[-122.7216058,45.5394769]]},
]
footprints.use(FOOTPRINTS, name='McDougall, Alexander D., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000359'; AZ=270; EAVE=8.0; TOTAL=11.2; FRONT=3
b=B(REF,wall=(0.72, 0.62, 0.5),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,4,0.85,2.40,w=0.95,arch=False,door_at=None)  # edge 0 L=12.3m floor0
panels(b,0,4,3.52,5.06,w=0.95,arch=False,door_at=None)  # edge 0 L=12.3m floor1
panels(b,0,4,6.18,7.65,w=0.95,arch=False,door_at=None)  # edge 0 L=12.3m floor2
panels(b,3,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 3 L=9.8m floor0
panels(b,3,3,3.52,5.06,w=0.95,arch=False,door_at=None)  # edge 3 L=9.8m floor1
panels(b,3,3,6.18,7.65,w=0.95,arch=False,door_at=None)  # edge 3 L=9.8m floor2
panels(b,4,6,0.85,2.40,w=0.95,arch=False,door_at=None)  # edge 4 L=19.1m floor0
panels(b,4,6,3.52,5.06,w=0.95,arch=False,door_at=None)  # edge 4 L=19.1m floor1
panels(b,4,6,6.18,7.65,w=0.95,arch=False,door_at=None)  # edge 4 L=19.1m floor2
panels(b,7,2,0.85,2.40,w=0.95,arch=False,door_at=None)  # edge 7 L=7.5m floor0
panels(b,7,2,3.52,5.06,w=0.95,arch=False,door_at=None)  # edge 7 L=7.5m floor1
panels(b,7,2,6.18,7.65,w=0.95,arch=False,door_at=None)  # edge 7 L=7.5m floor2
panels(b,8,2,0.85,2.40,w=0.95,arch=False,door_at=None)  # edge 8 L=6.8m floor0
panels(b,8,2,3.52,5.06,w=0.95,arch=False,door_at=None)  # edge 8 L=6.8m floor1
panels(b,8,2,6.18,7.65,w=0.95,arch=False,door_at=None)  # edge 8 L=6.8m floor2
# render1 fix: veranda/sun porch absent; porch, bay and gablet added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.55,h=2.90,depth=2.0,ncols=4)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=3.40)
gablet(b,FRONT,t=0.5,w=3.60,h0=7.30,h=11.40)
band2(b,7.45,7.88,'trim',0.20)
band2(b,2.49,2.85,'accent',0.16)
# Independent reviewer fix (tranche25, separate agent): azimuth to west front, veranda narrowed, bay lowered, north gable reduced, brick basement/first band
band2(b,0.55,2.60,'brick',0.12)  # reviewer: brick basement/first level (Sec7)
finish(b,EAVE,TOTAL,['2.5st Arts & Crafts McDougall house, hip roof intersecting north gable, brick basement/first, roughcast stucco half-timber gable, bellcast porch hood, east veranda, SE sun porch tapered columns; photo west front','Queue footprint 237m2 height 8.0 floors 2 score 60.2 front edge 3 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
