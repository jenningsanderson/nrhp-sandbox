#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003310 Hughes, Patrick, House, Sixes -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Patrick Hughes 2-story ranch house 46x68ft cross-axial wings Queen Anne/Eastlake, cedar shingle fancy butts variegated, shingled gable roof bracketed eaves/frieze, lunettes gable ends, shed porch SW angle + NE porch, SE hip sun porch + polygonal bay, paint ochre body/maroon trim/red roof; photos SE/NE
# Footprint-rooted on Overture GERS 1422dcea-9d8c-4d7a-aba8-dad011d854d6 (queue area 225 m2, height 4.839876174926758, floors None, score 41.4). Front edge 19 (SE, 6.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1422dcea-9d8c-4d7a-aba8-dad011d854d6','version':3,
  'outline':[[-124.5387017,42.8422855],[-124.5387156,42.8423049],[-124.5386577,42.8423272],[-124.5386889,42.8423708],[-124.5387139,42.8423612],[-124.5387329,42.8423878],[-124.5387061,42.8423981],[-124.5387492,42.8424584],[-124.5387674,42.8424514],[-124.538776,42.8424634],[-124.5388348,42.8424408],[-124.538822,42.8424229],[-124.538867,42.8424056],[-124.5388592,42.8423947],[-124.5388844,42.842385],[-124.5388695,42.8423642],[-124.5388816,42.8423595],[-124.5388476,42.842312],[-124.5388159,42.8423241],[-124.5387697,42.8422594],[-124.5387017,42.8422855]]},
]
footprints.use(FOOTPRINTS, name='Hughes, Patrick, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003310'; AZ=25; EAVE=6.2; TOTAL=9.4; FRONT=19
b=B(REF,wall=(0.78, 0.62, 0.38),roof=(0.62, 0.3, 0.24),trim=(0.45, 0.22, 0.2),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,1,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 1 L=5.3m floor0
panels(b,1,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 1 L=5.3m floor1
panels(b,2,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 2 L=5.5m floor0
panels(b,2,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 2 L=5.5m floor1
panels(b,4,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 4 L=3.3m floor0
panels(b,4,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 4 L=3.3m floor1
panels(b,6,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 6 L=7.5m floor0
panels(b,6,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 6 L=7.5m floor1
panels(b,9,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 9 L=5.4m floor0
panels(b,9,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 9 L=5.4m floor1
panels(b,11,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 11 L=4.1m floor0
panels(b,11,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 11 L=4.1m floor1
panels(b,14,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 14 L=2.6m floor0
panels(b,14,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 14 L=2.6m floor1
panels(b,16,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 16 L=5.9m floor0
panels(b,16,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 16 L=5.9m floor1
panels(b,17,1,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 17 L=2.9m floor0
panels(b,17,1,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 17 L=2.9m floor1
panels(b,18,2,0.87,2.54,w=0.95,arch=False,door_at=None)  # edge 18 L=8.1m floor0
panels(b,18,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 18 L=8.1m floor1
panels(b,19,2,0.87,2.54,w=0.95,arch=False,door_at=1)  # edge 19 L=6.3m floor0
panels(b,19,2,3.97,5.64,w=0.95,arch=False,door_at=None)  # edge 19 L=6.3m floor1
# render1 fix: porch/bay underscaled; enlarged both, roof to documented red
porch_cols(b,FRONT,width_frac=0.80,h=2.90,depth=1.90,ncols=4)
bay(b,FRONT,t=0.32,w=3.36,depth=1.23,h0=0.3,h1=5.60)  # bay window
gablet(b,FRONT,t=0.5,w=3.81,h0=4.60,h=9.65)  # front cross-gable
chimney_at(b,b.cx-3.0,b.cy+1.0,9.90,s=0.80); chimney_at(b,b.cx+0.5,b.cy-1.5,10.10,s=0.80); chimney_at(b,b.cx+3.5,b.cy+2.0,9.80,s=0.80)
# independent review fix: azimuth to SE polygonal-bay front (render2 showed rear); three stuccoed ridge chimneys added per Sec7 (was one), porch scaled to SE sun-porch/bay
finish(b,EAVE,TOTAL,['Patrick Hughes 2-story ranch house 46x68ft cross-axial wings Queen Anne/Eastlake, cedar shingle fancy butts variegated, shingled gable roof bracketed eaves/frieze, lunettes gable ends, shed porch SW angle + NE porch, SE hip sun porch + polygonal bay, paint ochre body/maroon trim/red roof; photos SE/NE', 'Queue footprint 225m2 height 4.839876174926758 floors None score 41.4 front edge 19 (SE)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
