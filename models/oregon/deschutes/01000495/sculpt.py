#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01000495 Hope--Van Allen House, Bend -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st English Cottage/Tudor-Craftsman Hope house 26.7x45.5ft, clapboard, steep roof, south entry vestibule round arch, south dining bay, chimney; photo main south facade
# Footprint-rooted on Overture GERS 103c9158-65bb-4ea4-8a68-8805ae6430b3 (queue area 139 m2, height None, floors None, score 60.8). Front edge 1 (S, 14.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'103c9158-65bb-4ea4-8a68-8805ae6430b3','version':1,
  'outline':[[-121.318575,44.061827],[-121.318575,44.061739],[-121.318398,44.061739],[-121.318398,44.061827],[-121.318575,44.061827]]},
]
footprints.use(FOOTPRINTS, name='Hope--Van Allen House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='01000495'; AZ=0; EAVE=4.6; TOTAL=8.0; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 0 L=9.7m floor0
panels(b,0,3,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 0 L=9.7m floor1
panels(b,1,4,0.85,2.18,w=0.95,arch=False,door_at=2)  # edge 1 L=14.2m floor0
panels(b,1,4,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 1 L=14.2m floor1
panels(b,2,3,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 2 L=9.7m floor0
panels(b,2,3,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 2 L=9.7m floor1
panels(b,3,4,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 3 L=14.2m floor0
panels(b,3,4,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 3 L=14.2m floor1
# render1 fix: arched entry/bay weak; arch, bay, chimney and dormer added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.5,w=2.00,h0=0.15,h1=3.20)  # reviewer: round-arch entry vestibule
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=3.00)
chimney_at(b,4.53,-0.97,8.70,mat='stone',s=1.05)  # reviewer: basalt stone chimney
dormer(b,-1.70,-3.24,4.60,w=4.2,d=1.45,h=1.4,yaw=1.571)
dormer(b,4.53,-3.24,4.60,w=4.2,d=1.45,h=1.4,yaw=1.571)
# Independent reviewer fix (tranche25, separate agent): arched entry vestibule reduced, dining bay lowered, wide shed dormer, azimuth to south main facade, basalt chimney
finish(b,EAVE,TOTAL,['1.5st English Cottage/Tudor-Craftsman Hope house 26.7x45.5ft, clapboard, steep roof, south entry vestibule round arch, south dining bay, chimney; photo main south facade','Queue footprint 139m2 height None floors None score 60.8 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
