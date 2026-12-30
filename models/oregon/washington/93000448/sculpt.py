#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000448 Watkins, J. F., House, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st Bungalow/Craftsman side-gable, full-width hip-roof front porch battened posts, dormers, multilight windows, shingled upper walls, west brick chimney; photo south front
# Footprint-rooted on Overture GERS 2290e6c8-0ba7-43e1-87f3-26341780324c (queue area 137 m2, height 7.2, floors None, score 50.4). Front edge 6 (S, 9.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2290e6c8-0ba7-43e1-87f3-26341780324c','version':1,
  'outline':[[-122.7605615,45.4811407],[-122.7605716,45.481151],[-122.7606597,45.4811091],[-122.7606495,45.4810978],[-122.7606571,45.4810939],[-122.7605818,45.4810153],[-122.7605638,45.4810035],[-122.7604643,45.481051],[-122.7604746,45.4810656],[-122.7605519,45.4811459],[-122.7605615,45.4811407]]},
]
footprints.use(FOOTPRINTS, name='Watkins, J. F., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000448'; AZ=35; EAVE=5.4; TOTAL=8.0; FRONT=6
b=B(REF,wall=(0.7, 0.64, 0.52),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,1,2,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 1 L=8.3m floor0
panels(b,1,2,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 1 L=8.3m floor1
panels(b,4,3,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 4 L=10.5m floor0
panels(b,4,3,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 4 L=10.5m floor1
panels(b,6,3,0.85,2.59,w=0.95,arch=False,door_at=1)  # edge 6 L=9.4m floor0
panels(b,6,3,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 6 L=9.4m floor1
panels(b,8,3,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 8 L=10.7m floor0
panels(b,8,3,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 8 L=10.7m floor1
# render1 fix: full-width porch too narrow; widened and dormers added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=2.70,depth=2.2,ncols=5)
dormer(b,1.40,-6.18,5.45,w=1.9,d=1.45,h=1.5,yaw=2.165)
dormer(b,4.81,-3.87,5.45,w=1.9,d=1.45,h=1.5,yaw=2.165)
chimney_at(b,3.01,-0.54,9.90,s=0.95)
# Independent reviewer fix (tranche25, separate agent): eave/ridge lowered to 2-story side-gable bungalow scale, full-width hip porch widened/raised, dormers enlarged
finish(b,EAVE,TOTAL,['2st Bungalow/Craftsman side-gable, full-width hip-roof front porch battened posts, dormers, multilight windows, shingled upper walls, west brick chimney; photo south front','Queue footprint 137m2 height 7.2 floors None score 50.4 front edge 6 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
