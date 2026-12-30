#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000063 Gilliland, Lewis T., House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1910 Gilliland Craftsman 1.5st U-plan shingle-clad, rock-faced sandstone pergola entrance court S flanked projecting gable ends, E large porch, rear kitchen addition N, multi-pane windows stone fireplace chimney; photo twin gables pergola court
# Footprint-rooted on Overture GERS d14dcd45-7f13-4842-b044-9827c628e40c (queue area 280 m2, height 8.5, floors 2, score 45.0). Front edge 9 (S, 6.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d14dcd45-7f13-4842-b044-9827c628e40c','version':1,
  'outline':[[-122.6424285,45.5407968],[-122.6424287,45.5408312],[-122.6425625,45.5408309],[-122.6425623,45.5407928],[-122.6426657,45.5407925],[-122.6426651,45.5406914],[-122.6425868,45.5406916],[-122.6425869,45.5407107],[-122.6425175,45.5407109],[-122.6425173,45.5406808],[-122.6424345,45.540681],[-122.6424345,45.5406862],[-122.6423955,45.5406863],[-122.642396,45.5407968],[-122.6424285,45.5407968]]},
]
footprints.use(FOOTPRINTS, name='Gilliland, Lewis T., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000063'; AZ=0; EAVE=5.0; TOTAL=8.6; FRONT=9
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.42, 0.36, 0.3),trim=(0.88, 0.82, 0.7),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,1,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 0 L=3.8m floor0
panels(b,0,1,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 0 L=3.8m floor1
panels(b,1,3,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 1 L=10.4m floor0
panels(b,1,3,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 1 L=10.4m floor1
panels(b,2,1,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 2 L=4.2m floor0
panels(b,2,1,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 2 L=4.2m floor1
panels(b,3,2,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 3 L=8.1m floor0
panels(b,3,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 3 L=8.1m floor1
panels(b,4,3,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 4 L=11.2m floor0
panels(b,4,3,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 4 L=11.2m floor1
panels(b,5,2,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor1
panels(b,7,2,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 7 L=5.4m floor0
panels(b,7,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 7 L=5.4m floor1
panels(b,8,1,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 8 L=3.3m floor0
panels(b,8,1,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 8 L=3.3m floor1
panels(b,9,2,0.85,2.15,w=0.95,arch=False,door_at=1)  # edge 9 L=6.5m floor0
panels(b,9,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 9 L=6.5m floor1
panels(b,11,1,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 11 L=3.0m floor0
panels(b,11,1,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 11 L=3.0m floor1
panels(b,12,4,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 12 L=12.2m floor0
panels(b,12,4,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 12 L=12.2m floor1
panels(b,13,1,0.85,2.15,w=0.95,arch=False,door_at=None)  # edge 13 L=2.5m floor0
panels(b,13,1,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 13 L=2.5m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,12,width_frac=0.7,h=2.9,depth=2.0,ncols=4)
gablet(b,FRONT,t=0.5,w=3.0,h0=4.8,h=8.3)
band2(b,0.0,0.7,'stone',0.14)
chimney_at(b,5.0,2.0,10.0,s=1.4)  # render1 fix: stone fireplace chimney
# Independent reviewer fix (tranche27, separate agent): wall lightened to white shingle photo, south pergola court added, stone chimney enlarged
porch_cols(b,9,width_frac=0.85,h=2.6,depth=1.6,ncols=4,roof_mat='trim')  # reviewer: stone pergola entrance court, south facade (Sec7/photo)
finish(b,EAVE,TOTAL,['1910 Gilliland Craftsman 1.5st U-plan shingle-clad, rock-faced sandstone pergola entrance court S flanked projecting gable ends, E large porch, rear kitchen addition N, multi-pane windows stone fireplace chimney; photo twin gables pergola court','Queue footprint 280m2 height 8.5 floors 2 score 45.0 front edge 9 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
