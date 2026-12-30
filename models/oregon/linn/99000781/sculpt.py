#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000781 Macpherson, Hector and Margaret, Barn, Albany -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1924-25 end-opening 3-aisle dairy barn 34x110ft, Gothic laminated-rafter roof metal-clad, hayhood, 16 windows side elevations, open shed rear east; footprint area matches
# Footprint-rooted on Overture GERS d078374c-c4f7-44ab-9ef9-5eaab9d8a96e (queue area 341 m2, height 5.209774494171143, floors None, score 59.1). Front edge 1 (19deg, 11.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d078374c-c4f7-44ab-9ef9-5eaab9d8a96e','version':2,
  'outline':[[-123.1939185,44.5119893],[-123.1938917,44.5120325],[-123.1940242,44.5120742],[-123.1940856,44.5119749],[-123.1941336,44.51199],[-123.1941836,44.5119092],[-123.1940795,44.5118765],[-123.1940725,44.5118877],[-123.1940052,44.5118665],[-123.193973,44.5119185],[-123.193884,44.5118905],[-123.1938385,44.5119641],[-123.1939185,44.5119893]]},
]
footprints.use(FOOTPRINTS, name='Macpherson, Hector and Margaret, Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='99000781'; AZ=131; EAVE=4.2; TOTAL=9.8; FRONT=1
b=B(REF,wall=(0.55, 0.38, 0.3),roof=(0.62, 0.63, 0.64),trim=(0.88, 0.85, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,9.5,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 0 L=5.2m floor0
panels(b,1,3,1.0,2.2,w=0.95,arch=False,door_at=1)  # edge 1 L=11.5m floor0
panels(b,2,4,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 2 L=12.0m floor0
panels(b,3,1,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 3 L=4.2m floor0
panels(b,4,3,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 4 L=9.8m floor0
panels(b,5,3,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 5 L=9.0m floor0
panels(b,7,2,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor0
panels(b,8,2,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 8 L=6.3m floor0
panels(b,9,2,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 9 L=7.7m floor0
panels(b,10,3,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 10 L=8.9m floor0
panels(b,11,2,1.0,2.2,w=0.95,arch=False,door_at=None)  # edge 11 L=6.9m floor0
# bespoke features from nomination/photo: 1924-25 end-opening 3-aisle dairy barn 34x110ft, Gothic laminated-rafter roof metal-clad, hayhood, 16 windows side elevations, open shed rear east
arch_front(b,FRONT,t=0.5,w=5.2,h0=0.1,h1=5.6,mat='wall')
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=3.2,h0=5.2,h=9.8)
gablet(b,FRONT,t=0.5,w=3.2,h0=5.2,h=9.8)
# independent reviewer (tranche26, did not sculpt): Gothic-arch end enlarged to photo profile (laminated rafters foundation-to-ridge), hayhood added, azimuth to north end; side shed in footprint retained
b.box('trim',b.cx,b.cy+8.5,6.2,8.6,2.6,1.4)  # hayhood projection, north gable
finish(b,EAVE,TOTAL,['1924-25 end-opening 3-aisle dairy barn 34x110ft, Gothic laminated-rafter roof metal-clad, hayhood, 16 windows side elevations, open shed rear east; footprint area matches','Queue footprint 341m2 height 5.209774494171143 floors None score 59.1 front edge 1 (19deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
