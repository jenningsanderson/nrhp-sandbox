#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002843 Schuster, Charles L., House, Corvallis -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1913 Craftsman bungalow 1.5-story frame, low double-pitched roof, shed dormers front/back with 4 windows, full-width 8ft front porch under main roof, tapered columns, south bay, shingle/weatherboard water skirt; photo east front
# Footprint-rooted on Overture GERS 95e82ad7-32a7-4960-ac78-c7e5de2716a7 (queue area 152 m2, height 6.580873012542725, floors None, score 45.0). Front edge 0 (E, 10.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'95e82ad7-32a7-4960-ac78-c7e5de2716a7','version':2,
  'outline':[[-123.2827499,44.5702523],[-123.2827503,44.5703446],[-123.2829337,44.5703442],[-123.2829337,44.5703218],[-123.2829458,44.5703217],[-123.2829457,44.5703004],[-123.2829333,44.5703004],[-123.2829331,44.5702519],[-123.2827499,44.5702523]]},
]
footprints.use(FOOTPRINTS, name='Schuster, Charles L., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='86002843'; AZ=65; EAVE=3.6; TOTAL=5.9; FRONT=0
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.38, 0.35, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False,axis=[0,1])  # gable roof, footprint-rooted
panels(b,0,3,0.50,1.48,w=0.95,arch=False,door_at=1)  # edge 0 L=10.2m floor0
panels(b,0,3,2.30,3.28,w=0.95,arch=False,door_at=None)  # edge 0 L=10.2m floor1
panels(b,1,4,0.50,1.48,w=0.95,arch=False,door_at=None)  # edge 1 L=14.5m floor0
panels(b,1,4,2.30,3.28,w=0.95,arch=False,door_at=None)  # edge 1 L=14.5m floor1
panels(b,6,2,0.50,1.48,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor0
panels(b,6,2,2.30,3.28,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor1
panels(b,7,4,0.50,1.48,w=0.95,arch=False,door_at=None)  # edge 7 L=14.5m floor0
panels(b,7,4,2.30,3.28,w=0.95,arch=False,door_at=None)  # edge 7 L=14.5m floor1
# render1 fix: porch roof/columns too light; widened porch and dormer
porch_cols(b,FRONT,width_frac=0.92,h=2.90,depth=2.44,ncols=4)
dormer(b,b.cx+3.8,b.cy,EAVE-0.35,w=1.40,d=4.60,h=1.15,yaw=1.5708)  # dormers (roof slope approx)
bay(b,7,t=0.5,w=3.0,depth=1.0,h0=0.3,h1=3.10)  # south bay per Sec7
# independent review fix: roof ridge rotated to N-S so shed dormer slope faces east front as in photo; wide shed dormer replaces two ridge dormers, bay moved east front->south elevation, porch widened to full-width 8ft-deep documented porch
finish(b,EAVE,TOTAL,['1913 Craftsman bungalow 1.5-story frame, low double-pitched roof, shed dormers front/back with 4 windows, full-width 8ft front porch under main roof, tapered columns, south bay, shingle/weatherboard water skirt; photo east front', 'Queue footprint 152m2 height 6.580873012542725 floors None score 45.0 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
