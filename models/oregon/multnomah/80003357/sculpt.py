#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003357 Auditorium and Music Hall, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 4st Auditorium/Music Hall 50x93ft, 68ft high, exuberant brick/stone facade, arched upper windows, cornice, storefronts; photo front elevation
# Footprint-rooted on Overture GERS 2fc637cc-ba53-4dc9-bf04-ebec0263d672 (queue area 423 m2, height 20.3, floors 4, score 76.8). Front edge 1 (W, 15.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2fc637cc-ba53-4dc9-bf04-ebec0263d672','version':1,
  'outline':[[-122.675969,45.5164648],[-122.6763068,45.516554],[-122.6763748,45.5164275],[-122.676037,45.5163383],[-122.675969,45.5164648]]},
]
footprints.use(FOOTPRINTS, name='Auditorium and Music Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003357'; AZ=250; EAVE=19.0; TOTAL=20.7; FRONT=1
b=B(REF,wall=(0.62, 0.42, 0.32),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,8,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=28.1m floor0
panels(b,0,8,5.60,7.50,w=0.95,arch=False,door_at=None)  # edge 0 L=28.1m floor1
panels(b,0,8,10.35,12.25,w=0.95,arch=False,door_at=None)  # edge 0 L=28.1m floor2
panels(b,0,8,15.10,17.00,w=0.95,arch=True,door_at=None)  # edge 0 L=28.1m floor3
panels(b,1,4,0.85,2.75,w=1.35,arch=False,door_at=2)  # edge 1 L=15.0m floor0
panels(b,1,4,5.60,7.50,w=0.95,arch=False,door_at=None)  # edge 1 L=15.0m floor1
panels(b,1,4,10.35,12.25,w=0.95,arch=False,door_at=None)  # edge 1 L=15.0m floor2
panels(b,1,4,15.10,17.00,w=0.95,arch=True,door_at=None)  # edge 1 L=15.0m floor3
panels(b,2,8,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=28.1m floor0
panels(b,2,8,5.60,7.50,w=0.95,arch=False,door_at=None)  # edge 2 L=28.1m floor1
panels(b,2,8,10.35,12.25,w=0.95,arch=False,door_at=None)  # edge 2 L=28.1m floor2
panels(b,2,8,15.10,17.00,w=0.95,arch=True,door_at=None)  # edge 2 L=28.1m floor3
panels(b,3,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=15.0m floor0
panels(b,3,4,5.60,7.50,w=0.95,arch=False,door_at=None)  # edge 3 L=15.0m floor1
panels(b,3,4,10.35,12.25,w=0.95,arch=False,door_at=None)  # edge 3 L=15.0m floor2
panels(b,3,4,15.10,17.00,w=0.95,arch=True,door_at=None)  # edge 3 L=15.0m floor3
# render1 fix: arched top floor absent; arch panels and bands added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=10.00,depth=0.6,h0=0.20,h1=3.40,mat='glass')  # reviewer: storefronts
band2(b,18.45,18.88,'trim',0.20)
band2(b,4.57,4.93,'accent',0.16)
# reviewer: floating awning removed
# Independent reviewer fix (tranche25, separate agent): floating awning + ground arch removed, arched top-floor facade panels + crest/cornice added, azimuth to front
panels(b,FRONT,5,15.20,17.60,w=1.10,arch=True)  # reviewer: arched upper facade windows (photo)
band2(b,18.80,19.45,'trim',0.24)  # reviewer: cornice/crest parapet
finish(b,EAVE,TOTAL,['4st Auditorium/Music Hall 50x93ft, 68ft high, exuberant brick/stone facade, arched upper windows, cornice, storefronts; photo front elevation','Queue footprint 423m2 height 20.3 floors 4 score 76.8 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
