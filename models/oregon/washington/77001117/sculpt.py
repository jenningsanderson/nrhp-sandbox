#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 77001117 Imbrie Farm, Hillsboro -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1866 Imbrie Italian Villa 2-story+attic/cellar 25x42ft excl porches, center 3 bays projected under gable, front porch 10x16ft parapet, brick ground course stucco, wood quoins, deep entablature bracketed cornice, batten siding; octagonal barn separate contributing not in house footprint; photos house front/side
# Footprint-rooted on Overture GERS 81fd5d7e-70fd-448b-b844-65f3fa3209c4 (queue area 168 m2, height 10.9, floors None, score 34.8). Front edge 5 (N, 8.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'81fd5d7e-70fd-448b-b844-65f3fa3209c4','version':1,
  'outline':[[-122.9004684,45.5489654],[-122.9004672,45.5490112],[-122.9004498,45.5490112],[-122.9004498,45.5490857],[-122.9004651,45.5490857],[-122.900464,45.5491246],[-122.9005685,45.549126],[-122.9005697,45.5490857],[-122.9005916,45.5490857],[-122.9005916,45.5490112],[-122.9005717,45.5490112],[-122.900573,45.5489668],[-122.9004684,45.5489654]]},
]
footprints.use(FOOTPRINTS, name='Imbrie Farm')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='77001117'; AZ=160; EAVE=7.2; TOTAL=10.9; FRONT=5
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,1,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 0 L=5.1m floor0
panels(b,0,1,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 0 L=5.1m floor1
panels(b,2,2,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 2 L=8.2m floor0
panels(b,2,2,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 2 L=8.2m floor1
panels(b,4,1,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 4 L=4.3m floor0
panels(b,4,1,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 4 L=4.3m floor1
panels(b,5,2,1.01,2.95,w=0.95,arch=False,door_at=1)  # edge 5 L=8.1m floor0
panels(b,5,2,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 5 L=8.1m floor1
panels(b,6,1,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 6 L=4.5m floor0
panels(b,6,1,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 6 L=4.5m floor1
panels(b,8,2,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 8 L=8.2m floor0
panels(b,8,2,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 8 L=8.2m floor1
panels(b,10,1,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 10 L=4.9m floor0
panels(b,10,1,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 10 L=4.9m floor1
panels(b,11,2,1.01,2.95,w=0.95,arch=False,door_at=None)  # edge 11 L=8.2m floor0
panels(b,11,2,4.61,6.55,w=0.95,arch=False,door_at=None)  # edge 11 L=8.2m floor1
# render1 fix: projected gable/porch underscaled; enlarged gablet and porch
porch_cols(b,FRONT,width_frac=0.60,h=3.20,depth=3.00,ncols=2)
gablet(b,FRONT,t=0.5,w=4.80,h0=6.20,h=10.95)  # front cross-gable
band2(b,6.65,7.15,'trim',off=0.18)  # cornice/belt course
# independent review fix: azimuth to north front (render2 showed rear); center-3-bay projected gable widened, 10x16ft parapet porch deepened
finish(b,EAVE,TOTAL,['1866 Imbrie Italian Villa 2-story+attic/cellar 25x42ft excl porches, center 3 bays projected under gable, front porch 10x16ft parapet, brick ground course stucco, wood quoins, deep entablature bracketed cornice, batten siding; octagonal barn separate contributing not in house footprint; photos house front/side', 'Queue footprint 168m2 height 10.9 floors None score 34.8 front edge 5 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
