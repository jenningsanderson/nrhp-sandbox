#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 04001068 Archibald, Steven and Elizabeth, Farmstead, Tangent -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1876 Rural Gothic Vernacular 2st drop-siding farmhouse, brick foundation, wood-shingle gable roof, flat-roofed porch with jigsaw railing serving as balcony, tall 4/4 sash main facade; photo E front gable + side wing porch
# Footprint-rooted on Overture GERS 6bc5f11a-463b-479b-b187-2285142a7121 (queue area 204 m2, height None, floors None, score 45.0). Front edge 1 (E, 15.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6bc5f11a-463b-479b-b187-2285142a7121','version':1,
  'outline':[[-123.0801749,44.5121766],[-123.0800137,44.5121743],[-123.0800097,44.5123177],[-123.0801708,44.51232],[-123.0801749,44.5121766]]},
]
footprints.use(FOOTPRINTS, name='Archibald, Steven and Elizabeth, Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='04001068'; AZ=90; EAVE=6.2; TOTAL=9.4; FRONT=1
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,4,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 0 L=12.8m floor0
panels(b,0,4,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 0 L=12.8m floor1
panels(b,1,5,0.85,2.46,w=0.95,arch=False,door_at=2)  # edge 1 L=15.9m floor0
panels(b,1,5,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 1 L=15.9m floor1
panels(b,2,4,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 2 L=12.8m floor0
panels(b,2,4,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 2 L=12.8m floor1
panels(b,3,5,0.85,2.46,w=0.95,arch=False,door_at=None)  # edge 3 L=15.9m floor0
panels(b,3,5,3.95,5.56,w=0.95,arch=False,door_at=None)  # edge 3 L=15.9m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.42,h=3.1,depth=1.9,ncols=4)
band2(b,3.05,3.25,'trim',0.16)
gablet(b,FRONT,t=0.22,w=3.0,h0=6.0,h=9.2)
chimney_at(b,-2.0,2.0,10.0,s=0.8)  # render1 fix: brick fireplace chimney added
# Independent reviewer fix (tranche27, separate agent): porch narrowed to photo bay, balcony deck/rail added over flat porch roof, front gable offset to photo composition
bay(b,FRONT,t=0.5,w=6.6,depth=1.85,h0=3.12,h1=3.45,mat='trim')  # reviewer: flat porch roof balcony deck/rail (Sec7/photo)
finish(b,EAVE,TOTAL,['1876 Rural Gothic Vernacular 2st drop-siding farmhouse, brick foundation, wood-shingle gable roof, flat-roofed porch with jigsaw railing serving as balcony, tall 4/4 sash main facade; photo E front gable + side wing porch','Queue footprint 204m2 height None floors None score 45.0 front edge 1 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
