#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000877 Roehr, Osco C., House, Lake Oswego -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1931 English Cottage 1.5-story rectilinear, steep side-gable wood-shake roof, painted brick + wide wood lap siding (white in photos), 2 shed dormers, 2 brick chimneys, 6/8-pane casements, 1990 east addition; embedded photos south/lake + gable end
# Footprint-rooted on Overture GERS c34d6316-9935-4a30-9aae-a5650f0d7762 (queue area 151 m2, height None, floors 2, score 45.0). Front edge 2 (S, 8.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c34d6316-9935-4a30-9aae-a5650f0d7762','version':1,
  'outline':[[-122.6729717,45.414643],[-122.6731935,45.414616],[-122.673176,45.4145445],[-122.6730736,45.4145568],[-122.6730713,45.4145481],[-122.67305,45.4145507],[-122.6730482,45.4145441],[-122.6729978,45.4145503],[-122.6730015,45.4145659],[-122.6729542,45.4145717],[-122.6729717,45.414643]]},
]
footprints.use(FOOTPRINTS, name='Roehr, Osco C., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='12000877'; AZ=10; EAVE=4.2; TOTAL=7.8; FRONT=2
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.45, 0.4, 0.34),trim=(0.95, 0.94, 0.9),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,5,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 0 L=17.6m floor0
panels(b,0,5,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 0 L=17.6m floor1
panels(b,1,2,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 1 L=8.0m floor0
panels(b,1,2,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 1 L=8.0m floor1
panels(b,2,2,0.59,1.72,w=0.95,arch=False,door_at=1)  # edge 2 L=8.1m floor0
panels(b,2,2,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 2 L=8.1m floor1
panels(b,6,1,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 6 L=4.0m floor0
panels(b,6,1,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 6 L=4.0m floor1
panels(b,8,1,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 8 L=3.8m floor0
panels(b,8,1,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 8 L=3.8m floor1
panels(b,9,2,0.59,1.72,w=0.95,arch=False,door_at=None)  # edge 9 L=8.0m floor0
panels(b,9,2,2.69,3.82,w=0.95,arch=False,door_at=None)  # edge 9 L=8.0m floor1
# render1 fix: roof pitch/dormers understated; steepened total height and enlarged shed dormers
dormer(b,b.cx-2.6,b.cy-1.5,EAVE-1.15,w=2.00,d=1.5,h=1.25); dormer(b,b.cx+2.6,b.cy-1.5,EAVE-1.15,w=2.00,d=1.5,h=1.25)  # dormers (roof slope approx)
chimney_at(b,b.cx-3.2,b.cy,8.60,s=0.85); chimney_at(b,b.cx+3.2,b.cy,8.60,s=0.85)  # paired chimneys
# independent review fix: azimuth to south lake facade (render2 showed rear); shed dormers moved off ridge onto south slope and widened, brick chimneys raised, undocumented front bay removed
finish(b,EAVE,TOTAL,['1931 English Cottage 1.5-story rectilinear, steep side-gable wood-shake roof, painted brick + wide wood lap siding (white in photos), 2 shed dormers, 2 brick chimneys, 6/8-pane casements, 1990 east addition; embedded photos south/lake + gable end', 'Queue footprint 151m2 height None floors 2 score 45.0 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
