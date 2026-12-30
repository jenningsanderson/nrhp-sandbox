#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 05000448 Anderson, Emanuel and Christina, House, Gresham -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st Queen Anne asymmetrical 20x54ft, cross-gable composition roof, lapped siding, shingled gable ends king-post stickwork, cutaway bays, recessed upper porch; photo north front through trees
# Footprint-rooted on Overture GERS 6fc32f54-1c75-47bd-9f2b-daca98f412b6 (queue area 136 m2, height 9.5, floors None, score 52.4). Front edge 3 (N, 5.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6fc32f54-1c75-47bd-9f2b-daca98f412b6','version':1,
  'outline':[[-122.416764,45.4862445],[-122.4167644,45.4863714],[-122.41678,45.4863715],[-122.4167813,45.4864089],[-122.4168554,45.486409],[-122.4168547,45.4863888],[-122.4168625,45.4863886],[-122.4168618,45.4863691],[-122.4168774,45.4863692],[-122.4168765,45.4863418],[-122.4168921,45.4863419],[-122.4168915,45.4863251],[-122.4168642,45.4863252],[-122.4168634,45.4863015],[-122.4168517,45.4863017],[-122.4168518,45.4862441],[-122.416764,45.4862445]]},
]
footprints.use(FOOTPRINTS, name='Anderson, Emanuel and Christina, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000448'; AZ=215; EAVE=4.6; TOTAL=8.4; FRONT=3
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.36, 0.33, 0.31),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,4,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 0 L=14.0m floor0
panels(b,0,4,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 0 L=14.0m floor1
panels(b,2,1,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 2 L=4.1m floor0
panels(b,2,1,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 2 L=4.1m floor1
panels(b,3,2,0.85,2.18,w=0.95,arch=False,door_at=1)  # edge 3 L=5.8m floor0
panels(b,3,2,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 3 L=5.8m floor1
panels(b,8,1,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 8 L=3.0m floor0
panels(b,8,1,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 8 L=3.0m floor1
panels(b,14,2,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 14 L=6.4m floor0
panels(b,14,2,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 14 L=6.4m floor1
panels(b,15,2,0.85,2.18,w=0.95,arch=False,door_at=None)  # edge 15 L=6.9m floor0
panels(b,15,2,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 15 L=6.9m floor1
# render1 fix: cross-gable front not legible; front gablet and bay added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.72,w=2.4,depth=0.8,h0=0.3,h1=3.20)
gablet(b,FRONT,t=0.5,w=2.20,h0=3.90,h=8.75)
# reviewer: no front porch in Sec7/photo
# Independent reviewer fix (tranche25, separate agent): removed invented front porch (Sec7 recessed upper west porch); cutaway bay and cross-gable reduced to house scale, west shed dormer added
dormer(b,-2.2,1.0,4.10,w=2.6,d=1.4,h=1.2,yaw=1.571)  # reviewer: west shed dormer (Sec7)
finish(b,EAVE,TOTAL,['1.5st Queen Anne asymmetrical 20x54ft, cross-gable composition roof, lapped siding, shingled gable ends king-post stickwork, cutaway bays, recessed upper porch; photo north front through trees','Queue footprint 136m2 height 9.5 floors None score 52.4 front edge 3 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
