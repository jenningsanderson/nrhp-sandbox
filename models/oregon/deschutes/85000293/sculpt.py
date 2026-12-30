#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85000293 Old US Post Office, Bend -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Old Post Office 3st reinforced concrete light-beige brick veneer, flat roof 39ft, classical east facade, rectangular plan; construction photo flat parapet
# Footprint-rooted on Overture GERS 4f40d980-507b-471c-8790-a4c1584268f8 (queue area 837 m2, height 5.097607135772705, floors 2, score 34.3). Front edge 0 (31.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4f40d980-507b-471c-8790-a4c1584268f8','version':2,
  'outline':[[-121.315633,44.0578099],[-121.3153845,44.0580347],[-121.3156021,44.0581589],[-121.3156985,44.0580716],[-121.3157987,44.0581288],[-121.3158897,44.0580465],[-121.3157993,44.0579949],[-121.3158603,44.0579396],[-121.315633,44.0578099]]},
]
footprints.use(FOOTPRINTS, name='Old US Post Office')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='85000293'; AZ=21; EAVE=11.4; TOTAL=12.0; FRONT=0
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.4, 0.38, 0.35),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,9,0.85,2.40,w=1.15,arch=True,door_at=4)  # edge 0 L=31.8m floor0
panels(b,0,9,4.45,6.00,w=1.15,arch=True)  # edge 0 L=31.8m floor1
panels(b,0,9,8.05,9.60,w=1.15,arch=True)  # edge 0 L=31.8m floor2
panels(b,1,7,0.85,2.40,w=1.15,arch=True)  # edge 1 L=22.2m floor0
panels(b,1,7,4.45,6.00,w=1.15,arch=True)  # edge 1 L=22.2m floor1
panels(b,1,7,8.05,9.60,w=1.15,arch=True)  # edge 1 L=22.2m floor2
panels(b,2,4,0.85,2.40,w=0.95,arch=True)  # edge 2 L=12.4m floor0
panels(b,2,4,4.45,6.00,w=0.95,arch=True)  # edge 2 L=12.4m floor1
panels(b,2,4,8.05,9.60,w=0.95,arch=True)  # edge 2 L=12.4m floor2
panels(b,3,3,0.85,2.40,w=0.95,arch=True)  # edge 3 L=10.2m floor0
panels(b,3,3,4.45,6.00,w=0.95,arch=True)  # edge 3 L=10.2m floor1
panels(b,3,3,8.05,9.60,w=0.95,arch=True)  # edge 3 L=10.2m floor2
panels(b,4,3,0.85,2.40,w=0.95,arch=True)  # edge 4 L=11.7m floor0
panels(b,4,3,4.45,6.00,w=0.95,arch=True)  # edge 4 L=11.7m floor1
panels(b,4,3,8.05,9.60,w=0.95,arch=True)  # edge 4 L=11.7m floor2
panels(b,5,3,0.85,2.40,w=0.95,arch=True)  # edge 5 L=9.2m floor0
panels(b,5,3,4.45,6.00,w=0.95,arch=True)  # edge 5 L=9.2m floor1
panels(b,5,3,8.05,9.60,w=0.95,arch=True)  # edge 5 L=9.2m floor2
panels(b,6,2,0.85,2.40,w=0.95,arch=True)  # edge 6 L=7.8m floor0
panels(b,6,2,4.45,6.00,w=0.95,arch=True)  # edge 6 L=7.8m floor1
panels(b,6,2,8.05,9.60,w=0.95,arch=True)  # edge 6 L=7.8m floor2
panels(b,7,7,0.85,2.40,w=1.15,arch=True)  # edge 7 L=23.2m floor0
panels(b,7,7,4.45,6.00,w=1.15,arch=True)  # edge 7 L=23.2m floor1
panels(b,7,7,8.05,9.60,w=1.15,arch=True)  # edge 7 L=23.2m floor2
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.1,h1=4.6); band2(b,10.9,11.5,'trim',0.18)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,3.8,4.15,'trim',0.14); band2(b,7.6,7.95,'trim',0.14)
# Independent reviewer fix (tranche29, separate agent): entry arch narrowed, granite base band to first level (Sec7), azimuth to east facade
band2(b,0.0,3.7,'stone',0.17)
finish(b,EAVE,TOTAL,['Old Post Office 3st reinforced concrete light-beige brick veneer, flat roof 39ft, classical east facade, rectangular plan; construction photo flat parapet','Queue footprint 837m2 height 5.097607135772705 floors 2 score 34.3 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
