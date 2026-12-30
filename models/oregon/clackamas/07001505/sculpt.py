#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07001505 Shipley--Cook Farmstead, Lake Oswego -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: c.1862 cross-wing farmhouse 1.5-story, steep intersecting gables asphalt, narrow lap siding, wide frieze/boxed eaves, 3 tall corbelled chimneys, front entrance porch, attached west woodshed/milk room; photos south facade + woodshed
# Footprint-rooted on Overture GERS b09fbef6-3be5-416c-aa1d-527612f39998 (queue area 256 m2, height 2.5109546184539795, floors None, score 45.0). Front edge 1 (S, 9.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b09fbef6-3be5-416c-aa1d-527612f39998','version':2,
  'outline':[[-122.6916139,45.391733],[-122.6916175,45.3916688],[-122.6914971,45.3916657],[-122.6914981,45.3916474],[-122.6915094,45.3916478],[-122.6915132,45.3915788],[-122.6914093,45.3915759],[-122.691409,45.3915805],[-122.6913531,45.3915791],[-122.6913492,45.3916569],[-122.6913852,45.3916578],[-122.6913831,45.391695],[-122.6914065,45.3916954],[-122.6914054,45.3917122],[-122.6914201,45.3917126],[-122.6914191,45.3917297],[-122.6915356,45.3917326],[-122.6915339,45.3917662],[-122.6915906,45.3917675],[-122.6915922,45.3917324],[-122.6916139,45.391733]]},
]
footprints.use(FOOTPRINTS, name='Shipley--Cook Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='07001505'; AZ=65; EAVE=4.4; TOTAL=7.6; FRONT=8
b=B(REF,wall=(0.88, 0.85, 0.8),roof=(0.36, 0.34, 0.32),trim=(0.95, 0.93, 0.9),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,2,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 0 L=7.1m floor0
panels(b,0,2,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 0 L=7.1m floor1
panels(b,1,3,0.62,1.80,w=0.95,arch=False,door_at=1)  # edge 1 L=9.4m floor0
panels(b,1,3,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 1 L=9.4m floor1
panels(b,4,2,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 4 L=7.6m floor0
panels(b,4,2,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 4 L=7.6m floor1
panels(b,5,2,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 5 L=8.1m floor0
panels(b,5,2,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 5 L=8.1m floor1
panels(b,7,1,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 7 L=4.4m floor0
panels(b,7,1,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 7 L=4.4m floor1
panels(b,8,3,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 8 L=8.6m floor0
panels(b,8,3,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 8 L=8.6m floor1
panels(b,9,1,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 9 L=2.8m floor0
panels(b,9,1,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 9 L=2.8m floor1
panels(b,10,1,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 10 L=4.1m floor0
panels(b,10,1,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 10 L=4.1m floor1
panels(b,15,3,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 15 L=9.1m floor0
panels(b,15,3,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 15 L=9.1m floor1
panels(b,16,1,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 16 L=3.7m floor0
panels(b,16,1,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 16 L=3.7m floor1
panels(b,17,1,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 17 L=4.4m floor0
panels(b,17,1,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 17 L=4.4m floor1
panels(b,18,1,0.62,1.80,w=0.95,arch=False,door_at=None)  # edge 18 L=3.9m floor0
panels(b,18,1,2.82,4.00,w=0.95,arch=False,door_at=None)  # edge 18 L=3.9m floor1
# render1 fix: cross-gable/porch underscaled; enlarged gablet and porch
porch_cols(b,FRONT,width_frac=0.42,h=2.90,depth=1.80,ncols=2,t_off=0.28)
gablet(b,FRONT,t=0.5,w=3.20,h0=3.40,h=7.60)  # front cross-gable
chimney_at(b,b.cx-3.2,b.cy,8.20,s=0.75); chimney_at(b,b.cx,b.cy+1.0,8.40,s=0.75); chimney_at(b,b.cx+3.2,b.cy,8.20,s=0.75)  # paired chimneys
# independent review fix: front corrected south->east facade (Sec7 east front, parlor wing); small hip porch narrowed/offset to apex, cross-gable reduced, third tall chimney added; azimuth east
finish(b,EAVE,TOTAL,['c.1862 cross-wing farmhouse 1.5-story, steep intersecting gables asphalt, narrow lap siding, wide frieze/boxed eaves, 3 tall corbelled chimneys, front entrance porch, attached west woodshed/milk room; photos south facade + woodshed', 'Queue footprint 256m2 height 2.5109546184539795 floors None score 45.0 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
