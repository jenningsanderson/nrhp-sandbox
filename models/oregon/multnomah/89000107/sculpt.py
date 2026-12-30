#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000107 Raabe, Capt. George, House, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1.5-story Shingle/Craftsman duplex, bellcast gable E-W, inset porches Tuscan columns, north hip dormer+polygonal half-tower pyramidal roof, south gable dormer, patterned shingle gable ends; photo north/west
# Footprint-rooted on Overture GERS d1caeff0-1dd5-4fa4-b028-dc41d92390d7 (queue area 81 m2, height 9.7, floors 2, score 53.6). Front edge 1 (0deg, 7.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d1caeff0-1dd5-4fa4-b028-dc41d92390d7','version':1,
  'outline':[[-122.6501566,45.5148303],[-122.650156,45.514928],[-122.6502511,45.5149283],[-122.6502517,45.5148306],[-122.6501566,45.5148303]]},
]
footprints.use(FOOTPRINTS, name='Raabe, Capt. George, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89000107'; AZ=155; EAVE=3.6; TOTAL=7.6; FRONT=1
b=B(REF,wall=(0.58, 0.5, 0.4),roof=(0.34, 0.3, 0.26),trim=(0.88, 0.84, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,3,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor0
panels(b,0,3,3.6,4.6,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor1
panels(b,1,2,0.9,2.4,w=0.95,arch=False,door_at=1)  # edge 1 L=7.4m floor0
panels(b,1,2,3.6,4.6,w=0.95,arch=False,door_at=None)  # edge 1 L=7.4m floor1
panels(b,2,3,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor0
panels(b,2,3,3.6,4.6,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor1
panels(b,3,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 3 L=7.4m floor0
panels(b,3,2,3.6,4.6,w=0.95,arch=False,door_at=None)  # edge 3 L=7.4m floor1
# bespoke features from nomination/photo: 1.5-story Shingle/Craftsman duplex, bellcast gable E-W, inset porches Tuscan columns, north hip dormer+polygonal half-tower pyramidal roof, south gable dormer, patterned shingle gable ends
porch_cols(b,FRONT,width_frac=0.9,h=2.7,depth=1.6,ncols=5); turret(b,b.cx-2.2,b.cy+3.4,r=1.35,h=5.4,spire=2.2,n=8)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- dormer(b,b.cx+1.5,b.cy+2.8,4.4,w=1.8,d=1.4,h=1.2,yaw=3.14159); chimney_at(b,b.cx+2,b.cy,7.9)
dormer(b,b.cx+1.5,b.cy+2.8,4.4,w=1.8,d=1.4,h=1.2,yaw=3.14159); chimney_at(b,b.cx+2,b.cy,7.9)
# independent reviewer (tranche26, did not sculpt): eave/total lowered to 1.5-storey bellcast form in photo (was 9.7m ridge), half-tower/dormer rescaled, azimuth to north front
finish(b,EAVE,TOTAL,['1.5-story Shingle/Craftsman duplex, bellcast gable E-W, inset porches Tuscan columns, north hip dormer+polygonal half-tower pyramidal roof, south gable dormer, patterned shingle gable ends; photo north/west','Queue footprint 81m2 height 9.7 floors 2 score 53.6 front edge 1 (0deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
