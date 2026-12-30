#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00001021 Meier & Frank Warehouse, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Meier&Frank Warehouse 7st concrete flat roof, industrial sash grid piers, loading dock; photo long concrete facade
# Footprint-rooted on Overture GERS a34016e5-0f68-4a62-8356-523605897353 (queue area 1623 m2, height 31.9, floors 7, score 34.0). Front edge 2 (38.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a34016e5-0f68-4a62-8356-523605897353','version':1,
  'outline':[[-122.6858497,45.5275311],[-122.6862477,45.5275244],[-122.6862383,45.5272512],[-122.6857466,45.5272594],[-122.6855969,45.5272619],[-122.6854533,45.5272643],[-122.6854627,45.5275403],[-122.6856457,45.5275372],[-122.6856409,45.5273973],[-122.6858451,45.5273939],[-122.6858497,45.5275311]]},
]
footprints.use(FOOTPRINTS, name='Meier & Frank Warehouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='00001021'; AZ=-29; EAVE=26.0; TOTAL=26.8; FRONT=2
b=B(REF,wall=(0.72, 0.68, 0.6),roof=(0.4, 0.38, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.flat_roof(EAVE); cap(b,EAVE+0.02)
panels(b,0,9,0.85,2.40,w=1.15,arch=False)  # edge 0 L=31.0m floor0
panels(b,0,9,4.48,6.03,w=1.15,arch=False)  # edge 0 L=31.0m floor1
panels(b,0,9,8.11,9.66,w=1.15,arch=False)  # edge 0 L=31.0m floor2
panels(b,0,9,11.74,13.29,w=1.15,arch=False)  # edge 0 L=31.0m floor3
panels(b,0,9,15.36,16.91,w=1.15,arch=False)  # edge 0 L=31.0m floor4
panels(b,0,9,18.99,20.54,w=1.15,arch=False)  # edge 0 L=31.0m floor5
panels(b,0,9,22.62,24.17,w=1.15,arch=False)  # edge 0 L=31.0m floor6
panels(b,1,9,0.85,2.40,w=1.15,arch=False)  # edge 1 L=30.2m floor0
panels(b,1,9,4.48,6.03,w=1.15,arch=False)  # edge 1 L=30.2m floor1
panels(b,1,9,8.11,9.66,w=1.15,arch=False)  # edge 1 L=30.2m floor2
panels(b,1,9,11.74,13.29,w=1.15,arch=False)  # edge 1 L=30.2m floor3
panels(b,1,9,15.36,16.91,w=1.15,arch=False)  # edge 1 L=30.2m floor4
panels(b,1,9,18.99,20.54,w=1.15,arch=False)  # edge 1 L=30.2m floor5
panels(b,1,9,22.62,24.17,w=1.15,arch=False)  # edge 1 L=30.2m floor6
panels(b,2,9,0.85,2.40,w=1.15,arch=False,door_at=4)  # edge 2 L=38.4m floor0
panels(b,2,9,4.48,6.03,w=1.15,arch=False)  # edge 2 L=38.4m floor1
panels(b,2,9,8.11,9.66,w=1.15,arch=False)  # edge 2 L=38.4m floor2
panels(b,2,9,11.74,13.29,w=1.15,arch=False)  # edge 2 L=38.4m floor3
panels(b,2,9,15.36,16.91,w=1.15,arch=False)  # edge 2 L=38.4m floor4
panels(b,2,9,18.99,20.54,w=1.15,arch=False)  # edge 2 L=38.4m floor5
panels(b,2,9,22.62,24.17,w=1.15,arch=False)  # edge 2 L=38.4m floor6
panels(b,3,3,0.85,2.40,w=0.95,arch=False)  # edge 3 L=11.7m floor0
panels(b,3,3,4.48,6.03,w=0.95,arch=False)  # edge 3 L=11.7m floor1
panels(b,3,3,8.11,9.66,w=0.95,arch=False)  # edge 3 L=11.7m floor2
panels(b,3,3,11.74,13.29,w=0.95,arch=False)  # edge 3 L=11.7m floor3
panels(b,3,3,15.36,16.91,w=0.95,arch=False)  # edge 3 L=11.7m floor4
panels(b,3,3,18.99,20.54,w=0.95,arch=False)  # edge 3 L=11.7m floor5
panels(b,3,3,22.62,24.17,w=0.95,arch=False)  # edge 3 L=11.7m floor6
panels(b,4,3,0.85,2.40,w=0.95,arch=False)  # edge 4 L=11.2m floor0
panels(b,4,3,4.48,6.03,w=0.95,arch=False)  # edge 4 L=11.2m floor1
panels(b,4,3,8.11,9.66,w=0.95,arch=False)  # edge 4 L=11.2m floor2
panels(b,4,3,11.74,13.29,w=0.95,arch=False)  # edge 4 L=11.2m floor3
panels(b,4,3,15.36,16.91,w=0.95,arch=False)  # edge 4 L=11.2m floor4
panels(b,4,3,18.99,20.54,w=0.95,arch=False)  # edge 4 L=11.2m floor5
panels(b,4,3,22.62,24.17,w=0.95,arch=False)  # edge 4 L=11.2m floor6
panels(b,5,9,0.85,2.40,w=1.15,arch=False)  # edge 5 L=30.5m floor0
panels(b,5,9,4.48,6.03,w=1.15,arch=False)  # edge 5 L=30.5m floor1
panels(b,5,9,8.11,9.66,w=1.15,arch=False)  # edge 5 L=30.5m floor2
panels(b,5,9,11.74,13.29,w=1.15,arch=False)  # edge 5 L=30.5m floor3
panels(b,5,9,15.36,16.91,w=1.15,arch=False)  # edge 5 L=30.5m floor4
panels(b,5,9,18.99,20.54,w=1.15,arch=False)  # edge 5 L=30.5m floor5
panels(b,5,9,22.62,24.17,w=1.15,arch=False)  # edge 5 L=30.5m floor6
panels(b,6,4,0.85,2.40,w=0.95,arch=False)  # edge 6 L=14.3m floor0
panels(b,6,4,4.48,6.03,w=0.95,arch=False)  # edge 6 L=14.3m floor1
panels(b,6,4,8.11,9.66,w=0.95,arch=False)  # edge 6 L=14.3m floor2
panels(b,6,4,11.74,13.29,w=0.95,arch=False)  # edge 6 L=14.3m floor3
panels(b,6,4,15.36,16.91,w=0.95,arch=False)  # edge 6 L=14.3m floor4
panels(b,6,4,18.99,20.54,w=0.95,arch=False)  # edge 6 L=14.3m floor5
panels(b,6,4,22.62,24.17,w=0.95,arch=False)  # edge 6 L=14.3m floor6
panels(b,7,5,0.85,2.40,w=0.95,arch=False)  # edge 7 L=15.5m floor0
panels(b,7,5,4.48,6.03,w=0.95,arch=False)  # edge 7 L=15.5m floor1
panels(b,7,5,8.11,9.66,w=0.95,arch=False)  # edge 7 L=15.5m floor2
panels(b,7,5,11.74,13.29,w=0.95,arch=False)  # edge 7 L=15.5m floor3
panels(b,7,5,15.36,16.91,w=0.95,arch=False)  # edge 7 L=15.5m floor4
panels(b,7,5,18.99,20.54,w=0.95,arch=False)  # edge 7 L=15.5m floor5
panels(b,7,5,22.62,24.17,w=0.95,arch=False)  # edge 7 L=15.5m floor6
panels(b,8,5,0.85,2.40,w=0.95,arch=False)  # edge 8 L=15.9m floor0
panels(b,8,5,4.48,6.03,w=0.95,arch=False)  # edge 8 L=15.9m floor1
panels(b,8,5,8.11,9.66,w=0.95,arch=False)  # edge 8 L=15.9m floor2
panels(b,8,5,11.74,13.29,w=0.95,arch=False)  # edge 8 L=15.9m floor3
panels(b,8,5,15.36,16.91,w=0.95,arch=False)  # edge 8 L=15.9m floor4
panels(b,8,5,18.99,20.54,w=0.95,arch=False)  # edge 8 L=15.9m floor5
panels(b,8,5,22.62,24.17,w=0.95,arch=False)  # edge 8 L=15.9m floor6
panels(b,9,4,0.85,2.40,w=0.95,arch=False)  # edge 9 L=15.2m floor0
panels(b,9,4,4.48,6.03,w=0.95,arch=False)  # edge 9 L=15.2m floor1
panels(b,9,4,8.11,9.66,w=0.95,arch=False)  # edge 9 L=15.2m floor2
panels(b,9,4,11.74,13.29,w=0.95,arch=False)  # edge 9 L=15.2m floor3
panels(b,9,4,15.36,16.91,w=0.95,arch=False)  # edge 9 L=15.2m floor4
panels(b,9,4,18.99,20.54,w=0.95,arch=False)  # edge 9 L=15.2m floor5
panels(b,9,4,22.62,24.17,w=0.95,arch=False)  # edge 9 L=15.2m floor6
band2(b,25.4,26.1,'trim',0.2); arch_front(b,2,t=0.5,w=5.0,h0=0.1,h1=4.2,mat='accent')  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised band2 feature(s) from Section 7/photo
band2(b,3.6,3.9,'trim',0.12); band2(b,14.4,14.7,'trim',0.12)
# Independent reviewer fix (tranche29, separate agent): azimuth flipped to Irving St south facade, belt courses at base/seventh floor (Sec7), loading arch widened
band2(b,3.9,4.3,'trim',0.16); band2(b,22.4,22.8,'trim',0.16)
finish(b,EAVE,TOTAL,['Meier&Frank Warehouse 7st concrete flat roof, industrial sash grid piers, loading dock; photo long concrete facade','Queue footprint 1623m2 height 31.9 floors 7 score 34.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
