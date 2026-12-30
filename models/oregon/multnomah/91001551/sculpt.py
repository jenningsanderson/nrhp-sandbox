#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001551 Haseltine, William A., House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Georgian Colonial 2st composition-shingle, hip roof central pediment fanlight, symmetrical shutters, brick terrace; photo symmetrical front
# Footprint-rooted on Overture GERS d2004ee6-3c29-4d4a-b546-72a5a1567b62 (queue area 212 m2, height 10.1, floors 2, score 34.0). Front edge 2 (16.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d2004ee6-3c29-4d4a-b546-72a5a1567b62','version':1,
  'outline':[[-122.6322859,45.5379852],[-122.63221,45.537985],[-122.6320891,45.5379846],[-122.6320881,45.5381296],[-122.6322091,45.53813],[-122.6322094,45.5380767],[-122.6322853,45.5380769],[-122.6322859,45.5379852]]},
]
footprints.use(FOOTPRINTS, name='Haseltine, William A., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='91001551'; AZ=60; EAVE=6.8; TOTAL=9.8; FRONT=2
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.34, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=5.9m floor0
panels(b,0,2,3.95,5.50,w=0.95,arch=False)  # edge 0 L=5.9m floor1
panels(b,1,3,0.85,2.40,w=0.95,arch=False)  # edge 1 L=9.4m floor0
panels(b,1,3,3.95,5.50,w=0.95,arch=False)  # edge 1 L=9.4m floor1
panels(b,2,5,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 2 L=16.0m floor0
panels(b,2,5,3.95,5.50,w=0.95,arch=False)  # edge 2 L=16.0m floor1
panels(b,3,3,0.85,2.40,w=0.95,arch=False)  # edge 3 L=9.4m floor0
panels(b,3,3,3.95,5.50,w=0.95,arch=False)  # edge 3 L=9.4m floor1
panels(b,4,2,0.85,2.40,w=0.95,arch=False)  # edge 4 L=5.9m floor0
panels(b,4,2,3.95,5.50,w=0.95,arch=False)  # edge 4 L=5.9m floor1
panels(b,5,2,0.85,2.40,w=0.95,arch=False)  # edge 5 L=5.9m floor0
panels(b,5,2,3.95,5.50,w=0.95,arch=False)  # edge 5 L=5.9m floor1
panels(b,6,3,0.85,2.40,w=0.95,arch=False)  # edge 6 L=10.1m floor0
panels(b,6,3,3.95,5.50,w=0.95,arch=False)  # edge 6 L=10.1m floor1
gablet(b,FRONT,t=0.5,w=3.6,h0=6.6,h=9.6); arch_front(b,FRONT,t=0.5,w=1.6,h0=0.1,h1=3.2)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx-5,b.cy,10.4); chimney_at(b,b.cx+5,b.cy,10.4); porch_cols(b,FRONT,width_frac=0.3,h=3.0,depth=1.6,ncols=2)
# Independent reviewer fix (tranche29, separate agent): duplicate entry arch glass slab narrowed behind portico, azimuth to front 3/4
finish(b,EAVE,TOTAL,['Georgian Colonial 2st composition-shingle, hip roof central pediment fanlight, symmetrical shutters, brick terrace; photo symmetrical front','Queue footprint 212m2 height 10.1 floors 2 score 34.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
