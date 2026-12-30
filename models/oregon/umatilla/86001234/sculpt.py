#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86001234 Frazier, Williams, Farmstead, Milton-Freewater -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1892 Italianate 2-story balloon-frame farmhouse, channel siding, slanted single-story bays flanking front door, pedimented porch 4 columns balcony, hipped kitchen wing; photo front twin bays
# Footprint-rooted on Overture GERS 086bb6f6-eb11-4412-bd77-9a711fa5b226 (queue area 214 m2, height 5.903127193450928, floors None, score 59.6). Front edge 1 (157deg, 17.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'086bb6f6-eb11-4412-bd77-9a711fa5b226','version':4,
  'outline':[[-118.3785741,45.9233452],[-118.3785131,45.9232457],[-118.3783021,45.9233084],[-118.3783631,45.9234078],[-118.3785741,45.9233452]]},
]
footprints.use(FOOTPRINTS, name='Frazier, Williams, Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='86001234'; AZ=268; EAVE=6.4; TOTAL=9.6; FRONT=0
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.89, 0.82),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,9.2,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,4,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 0 L=12.0m floor0
panels(b,0,4,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 0 L=12.0m floor1
panels(b,1,5,0.9,2.5,w=0.95,arch=False,door_at=2)  # edge 1 L=17.7m floor0
panels(b,1,5,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 1 L=17.7m floor1
panels(b,2,4,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 2 L=12.0m floor0
panels(b,2,4,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 2 L=12.0m floor1
panels(b,3,5,0.9,2.5,w=0.95,arch=False,door_at=None)  # edge 3 L=17.7m floor0
panels(b,3,5,3.9,5.5,w=0.95,arch=False,door_at=None)  # edge 3 L=17.7m floor1
# bespoke features from nomination/photo: 1892 Italianate 2-story balloon-frame farmhouse, channel siding, slanted single-story bays flanking front door, pedimented porch 4 columns balcony, hipped kitchen wing
porch_cols(b,FRONT,width_frac=0.34,h=3.1,depth=1.7,ncols=4); bay(b,FRONT,t=0.20,w=2.2,depth=0.85,h0=0.3,h1=3.0); bay(b,FRONT,t=0.80,w=2.2,depth=0.85,h0=0.3,h1=3.0)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- band2(b,6.1,6.45,'trim',0.16); chimney_at(b,b.cx,b.cy,9.6)
band2(b,6.1,6.45,'trim',0.16); chimney_at(b,b.cx,b.cy,9.6)
# independent reviewer (tranche26, did not sculpt): front corrected to west-facing short facade (twin slanted bays + pedimented porch in photo), bays narrowed, spurious front gablet removed (hipped roof), azimuth to front
finish(b,EAVE,TOTAL,['1892 Italianate 2-story balloon-frame farmhouse, channel siding, slanted single-story bays flanking front door, pedimented porch 4 columns balcony, hipped kitchen wing; photo front twin bays','Queue footprint 214m2 height 5.903127193450928 floors None score 59.6 front edge 1 (157deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
