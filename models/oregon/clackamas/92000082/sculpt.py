#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000082 Weinstein, Clara and Samuel B., House, Lake Oswego -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Weinstein Norman Farmhouse Tudor 1.5-story wood frame concrete foundation half-basement, south front oversized brick chimney left + projecting entry turret cone roof center stucco + small porch right, stucco/clinker brick south, diamond leaded glass, weatherboard upper sides, steep gable; photos south front (garage separate)
# Footprint-rooted on Overture GERS e0526d53-11ec-438c-8931-169406acc76d (queue area 181 m2, height 9.1, floors None, score 34.8). Front edge 2 (S, 14.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e0526d53-11ec-438c-8931-169406acc76d','version':1,
  'outline':[[-122.7085523,45.4037831],[-122.7087296,45.4038264],[-122.7087811,45.4037217],[-122.7086039,45.4036784],[-122.7085523,45.4037831]]},
]
footprints.use(FOOTPRINTS, name='Weinstein, Clara and Samuel B., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='92000082'; AZ=-20; EAVE=4.8; TOTAL=9.1; FRONT=2
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.37, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,4,0.67,1.97,w=0.95,arch=False,door_at=None)  # edge 0 L=14.7m floor0
panels(b,0,4,3.07,4.37,w=0.95,arch=False,door_at=None)  # edge 0 L=14.7m floor1
panels(b,1,4,0.67,1.97,w=0.95,arch=False,door_at=None)  # edge 1 L=12.3m floor0
panels(b,1,4,3.07,4.37,w=0.95,arch=False,door_at=None)  # edge 1 L=12.3m floor1
panels(b,2,4,0.67,1.97,w=0.95,arch=False,door_at=2)  # edge 2 L=14.7m floor0
panels(b,2,4,3.07,4.37,w=0.95,arch=False,door_at=None)  # edge 2 L=14.7m floor1
panels(b,3,4,0.67,1.97,w=0.95,arch=False,door_at=None)  # edge 3 L=12.3m floor0
panels(b,3,4,3.07,4.37,w=0.95,arch=False,door_at=None)  # edge 3 L=12.3m floor1
# render1 fix: turret/chimney underscaled; enlarged turret and chimney
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); turret(b,(_a[0]+_c[0])/2+_n[0]*0.6,(_a[1]+_c[1])/2+_n[1]*0.6,r=1.85,h=6.40,spire=3.40,n=12)  # entry turret
porch_cols(b,FRONT,width_frac=0.26,h=2.90,depth=1.90,ncols=2,t_off=0.32)
chimney_at(b,b.cx-5.2,b.cy-3.4,9.80,s=1.45)
# independent review fix: azimuth to south front; full-width porch narrowed/offset to small kitchen porch right, oversized brick chimney moved to front-left with larger scale, entry turret center retained
finish(b,EAVE,TOTAL,['Weinstein Norman Farmhouse Tudor 1.5-story wood frame concrete foundation half-basement, south front oversized brick chimney left + projecting entry turret cone roof center stucco + small porch right, stucco/clinker brick south, diamond leaded glass, weatherboard upper sides, steep gable; photos south front (garage separate)', 'Queue footprint 181m2 height 9.1 floors None score 34.8 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
