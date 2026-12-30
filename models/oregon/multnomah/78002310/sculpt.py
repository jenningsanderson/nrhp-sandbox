#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002310 Day Building, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 3st+basement Colonial Revival Day apartments, north front, 3st Corinthian columns, balconies, pediment fan window, elaborate portico; photo front with Morgan buildings
# Footprint-rooted on Overture GERS 3341d07f-0d99-4703-985a-678a41e36c29 (queue area 339 m2, height None, floors None, score 77.7). Front edge 7 (N, 9.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3341d07f-0d99-4703-985a-678a41e36c29','version':1,
  'outline':[[-122.6938858,45.5254842],[-122.6938787,45.5252824],[-122.6936956,45.5252856],[-122.6936994,45.5253945],[-122.6937095,45.5254071],[-122.6937123,45.5254901],[-122.6937398,45.5254897],[-122.6937405,45.5255108],[-122.6938565,45.5255088],[-122.6938557,45.5254847],[-122.6938858,45.5254842]]},
]
footprints.use(FOOTPRINTS, name='Day Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002310'; AZ=180; EAVE=10.5; TOTAL=12.8; FRONT=7
b=B(REF,wall=(0.72, 0.6, 0.48),roof=(0.4, 0.37, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,7,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor0
panels(b,0,7,4.35,6.25,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor1
panels(b,0,7,7.85,9.75,w=0.95,arch=False,door_at=None)  # edge 0 L=22.3m floor2
panels(b,1,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=14.3m floor0
panels(b,1,4,4.35,6.25,w=0.95,arch=False,door_at=None)  # edge 1 L=14.3m floor1
panels(b,1,4,7.85,9.75,w=0.95,arch=False,door_at=None)  # edge 1 L=14.3m floor2
panels(b,2,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=12.0m floor0
panels(b,2,4,4.35,6.25,w=0.95,arch=False,door_at=None)  # edge 2 L=12.0m floor1
panels(b,2,4,7.85,9.75,w=0.95,arch=False,door_at=None)  # edge 2 L=12.0m floor2
panels(b,4,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 4 L=9.2m floor0
panels(b,4,3,4.35,6.25,w=0.95,arch=False,door_at=None)  # edge 4 L=9.2m floor1
panels(b,4,3,7.85,9.75,w=0.95,arch=False,door_at=None)  # edge 4 L=9.2m floor2
panels(b,7,3,0.85,2.75,w=0.95,arch=False,door_at=1)  # edge 7 L=9.0m floor0
panels(b,7,3,4.35,6.25,w=0.95,arch=False,door_at=None)  # edge 7 L=9.0m floor1
panels(b,7,3,7.85,9.75,w=0.95,arch=False,door_at=None)  # edge 7 L=9.0m floor2
# render1 fix: colossal portico absent; tall columns, pediment gablet and balcony added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.62,h=9.24,depth=2.5,ncols=4)
band2(b,9.95,10.38,'trim',0.20)
band2(b,3.32,3.68,'accent',0.16)
bay(b,FRONT,t=0.5,w=4.98,depth=1.5,h0=5.04,h1=6.04,mat='trim')
# Independent reviewer fix (tranche25, separate agent): azimuth to north front, colossal portico columns 6->4, pediment with fan window added above portico, balcony band
gablet(b,FRONT,t=0.5,w=5.50,h0=9.60,h=12.60)  # reviewer: portico pediment/fan window (Sec7/photo)
bay(b,FRONT,t=0.5,w=4.98,depth=1.5,h0=7.60,h1=8.30,mat='trim')  # reviewer: upper balcony
finish(b,EAVE,TOTAL,['3st+basement Colonial Revival Day apartments, north front, 3st Corinthian columns, balconies, pediment fan window, elaborate portico; photo front with Morgan buildings','Queue footprint 339m2 height None floors None score 77.7 front edge 7 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
