#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85003478 Myrtle Arms Apartment Building, Coos Bay -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Mission Revival stucco apartments 50x100ft, shaped parapet vigas, roof garden penthouse hall, tile canopy entry fire escape; photo front parapet
# Footprint-rooted on Overture GERS aa98abd9-ec7f-45f4-beff-7d6b795eadb1 (queue area 438 m2, height 7.732974529266357, floors None, score 34.4). Front edge 3 (29.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'aa98abd9-ec7f-45f4-beff-7d6b795eadb1','version':2,
  'outline':[[-124.2181407,43.3678595],[-124.2183231,43.3678614],[-124.2183284,43.3675943],[-124.2181461,43.3675924],[-124.2181407,43.3678595]]},
]
footprints.use(FOOTPRINTS, name='Myrtle Arms Apartment Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='85003478'; AZ=150; EAVE=10.8; TOTAL=12.2; FRONT=3
b=B(REF,wall=(0.86, 0.78, 0.66),roof=(0.55, 0.32, 0.24),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,4,0.85,2.40,w=0.95,arch=True)  # edge 0 L=14.8m floor0
panels(b,0,4,4.25,5.80,w=0.95,arch=True)  # edge 0 L=14.8m floor1
panels(b,0,4,7.65,9.20,w=0.95,arch=True)  # edge 0 L=14.8m floor2
panels(b,1,9,0.85,2.40,w=1.15,arch=True)  # edge 1 L=29.5m floor0
panels(b,1,9,4.25,5.80,w=1.15,arch=True)  # edge 1 L=29.5m floor1
panels(b,1,9,7.65,9.20,w=1.15,arch=True)  # edge 1 L=29.5m floor2
panels(b,2,4,0.85,2.40,w=0.95,arch=True)  # edge 2 L=14.8m floor0
panels(b,2,4,4.25,5.80,w=0.95,arch=True)  # edge 2 L=14.8m floor1
panels(b,2,4,7.65,9.20,w=0.95,arch=True)  # edge 2 L=14.8m floor2
panels(b,3,9,0.85,2.40,w=1.15,arch=True,door_at=4)  # edge 3 L=29.5m floor0
panels(b,3,9,4.25,5.80,w=1.15,arch=True)  # edge 3 L=29.5m floor1
panels(b,3,9,7.65,9.20,w=1.15,arch=True)  # edge 3 L=29.5m floor2
belvedere(b,b.cx,b.cy,w=6.0,d=5.0,h0=10.8,h=12.6)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,10.5,11.15,'accent',0.2); # reviewer: gable moved to north front
# Independent reviewer fix (tranche29, separate agent): entrance arch + Mission gable moved from east long side to north entrance edge0 (50ft front, photo), belvedere glass slab walled, azimuth to north front
arch_front(b,0,t=0.5,w=2.8,h0=0.1,h1=3.8); gablet(b,0,t=0.5,w=3.4,h0=10.4,h=12.6); b.box('wall',b.cx,b.cy,10.8,12.4,6.2,5.2)
finish(b,EAVE,TOTAL,['Mission Revival stucco apartments 50x100ft, shaped parapet vigas, roof garden penthouse hall, tile canopy entry fire escape; photo front parapet','Queue footprint 438m2 height 7.732974529266357 floors None score 34.4 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
