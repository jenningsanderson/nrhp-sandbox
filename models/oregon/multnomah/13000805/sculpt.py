#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000805 Green, Harry A. and Ada, House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1928 Spanish Colonial Revival/Eclectic 2st stucco red-tile roofs, attached semicircular bathhouse/pool + 3-car garage covered walkways single resource, towers curved walls cast relief elaborate surrounds iron/bronze entrance porch; photo stucco courtyard fountain blue windows tile roof
# Footprint-rooted on Overture GERS a632d8ab-11c2-4661-befa-81fe9eafea45 (queue area 565 m2, height 10.6, floors 2, score 45.0). Front edge 11 (S, 21.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a632d8ab-11c2-4661-befa-81fe9eafea45','version':1,
  'outline':[[-122.6290343,45.5219006],[-122.6290514,45.5219318],[-122.6291608,45.521902],[-122.6292341,45.5219274],[-122.6293056,45.5218626],[-122.6294126,45.5218279],[-122.6294225,45.5217663],[-122.6294749,45.5217348],[-122.6294754,45.5216577],[-122.629428,45.5216413],[-122.6294042,45.5216612],[-122.6294016,45.5216878],[-122.6291545,45.5217637],[-122.6291701,45.5217912],[-122.6289246,45.5218737],[-122.6289519,45.5219231],[-122.6290343,45.5219006]]},
]
footprints.use(FOOTPRINTS, name='Green, Harry A. and Ada, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000805'; AZ=180; EAVE=7.8; TOTAL=11.4; FRONT=2
b=B(REF,wall=(0.9, 0.86, 0.76),roof=(0.64, 0.34, 0.24),trim=(0.94, 0.9, 0.82),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,0,1,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 0 L=3.7m floor0
panels(b,0,1,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 0 L=3.7m floor1
panels(b,1,3,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 1 L=9.1m floor0
panels(b,1,3,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 1 L=9.1m floor1
panels(b,2,2,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 2 L=6.4m floor0
panels(b,2,2,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 2 L=6.4m floor1
panels(b,3,3,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor0
panels(b,3,3,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor1
panels(b,4,3,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 4 L=9.2m floor0
panels(b,4,3,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 4 L=9.2m floor1
panels(b,5,2,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 5 L=6.9m floor0
panels(b,5,2,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 5 L=6.9m floor1
panels(b,6,2,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor0
panels(b,6,2,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 6 L=5.4m floor1
panels(b,7,3,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 7 L=8.5m floor0
panels(b,7,3,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 7 L=8.5m floor1
panels(b,8,1,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 8 L=4.1m floor0
panels(b,8,1,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 8 L=4.1m floor1
panels(b,9,1,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 9 L=2.9m floor0
panels(b,9,1,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 9 L=2.9m floor1
panels(b,10,1,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 10 L=2.9m floor0
panels(b,10,1,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 10 L=2.9m floor1
panels(b,11,6,0.85,2.88,w=0.95,arch=False,door_at=3)  # edge 11 L=21.0m floor0
panels(b,11,6,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 11 L=21.0m floor1
panels(b,12,1,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 12 L=3.3m floor0
panels(b,12,1,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 12 L=3.3m floor1
panels(b,13,6,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 13 L=21.2m floor0
panels(b,13,6,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 13 L=21.2m floor1
panels(b,14,2,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 14 L=5.9m floor0
panels(b,14,2,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 14 L=5.9m floor1
panels(b,15,2,0.85,2.88,w=0.95,arch=False,door_at=None)  # edge 15 L=6.9m floor0
panels(b,15,2,4.75,6.78,w=0.95,arch=False,door_at=None)  # edge 15 L=6.9m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.5,h=3.4,depth=2.0,ncols=3)
turret(b,b.cx-6,b.cy+8,r=2.4,h=10.6,spire=1.8)
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.2,h1=4.6)
turret(b,b.cx+8,b.cy+7,r=2.0,h=10.0,spire=1.6)  # render1 fix: second tile-capped tower from Sec7 towers plural
# Independent reviewer fix (tranche27, separate agent): azimuth/front corrected to primary north elevation (render2 showed south), towers moved to north entry cluster and raised above tile roof
finish(b,EAVE,TOTAL,['1928 Spanish Colonial Revival/Eclectic 2st stucco red-tile roofs, attached semicircular bathhouse/pool + 3-car garage covered walkways single resource, towers curved walls cast relief elaborate surrounds iron/bronze entrance porch; photo stucco courtyard fountain blue windows tile roof','Queue footprint 565m2 height 10.6 floors 2 score 45.0 front edge 11 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
