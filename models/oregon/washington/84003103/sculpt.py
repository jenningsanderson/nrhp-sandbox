#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003103 Fanno, Augustus, Farmhouse, Beaverton -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1.5-story farmhouse steep gable asphalt over cedar, central front gable, rear ell, clapboard wide frieze boxed cornice returns, 6/6 windows, porch deck (later removed); photo front/side; nomination dims OCR 78x50ft treated as suspect vs footprint/photo scale
# Footprint-rooted on Overture GERS 44583b6d-0c11-45b9-ac14-8f5911dd35cd (queue area 106 m2, height 7.3, floors 2, score 49.9). Front edge 1 (1deg, 7.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'44583b6d-0c11-45b9-ac14-8f5911dd35cd','version':1,
  'outline':[[-122.7931681,45.4588903],[-122.7931924,45.4589399],[-122.7932884,45.458916],[-122.7932844,45.4589074],[-122.7933074,45.4589019],[-122.7932864,45.4588607],[-122.7932634,45.4588666],[-122.7932374,45.4588122],[-122.7931414,45.4588356],[-122.7931681,45.4588903]]},
]
footprints.use(FOOTPRINTS, name='Fanno, Augustus, Farmhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='84003103'; AZ=174; EAVE=4.4; TOTAL=8.4; FRONT=1
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,7.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 0 L=5.8m floor0
panels(b,0,2,3.4,4.3,w=0.95,arch=False,door_at=None)  # edge 0 L=5.8m floor1
panels(b,1,2,0.9,2.4,w=0.95,arch=False,door_at=1)  # edge 1 L=7.9m floor0
panels(b,1,2,3.4,4.3,w=0.95,arch=False,door_at=None)  # edge 1 L=7.9m floor1
panels(b,4,1,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 4 L=4.8m floor0
panels(b,4,1,3.4,4.3,w=0.95,arch=False,door_at=None)  # edge 4 L=4.8m floor1
panels(b,6,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 6 L=6.3m floor0
panels(b,6,2,3.4,4.3,w=0.95,arch=False,door_at=None)  # edge 6 L=6.3m floor1
panels(b,7,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 7 L=7.9m floor0
panels(b,7,2,3.4,4.3,w=0.95,arch=False,door_at=None)  # edge 7 L=7.9m floor1
panels(b,8,2,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 8 L=6.4m floor0
panels(b,8,2,3.4,4.3,w=0.95,arch=False,door_at=None)  # edge 8 L=6.4m floor1
# bespoke features from nomination/photo: 1.5-story farmhouse steep gable asphalt over cedar, central front gable, rear ell, clapboard wide frieze boxed cornice returns, 6/6 windows, porch deck (later removed)
porch_cols(b,FRONT,width_frac=0.5,h=2.8,depth=1.7,ncols=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=2.8,h0=4.2,h=7.9); chimney_at(b,b.cx+2,b.cy-2,8.4)
gablet(b,FRONT,t=0.5,w=2.8,h0=4.2,h=7.9); chimney_at(b,b.cx+2,b.cy-2,8.4)
# independent reviewer (tranche26, did not sculpt): porch reduced to photo deck scale (later removed, noted), central front gable retained, azimuth to front; Sec7 78x50ft dims inconsistent with photo/footprint scale, flagged not demoted
finish(b,EAVE,TOTAL,['1.5-story farmhouse steep gable asphalt over cedar, central front gable, rear ell, clapboard wide frieze boxed cornice returns, 6/6 windows, porch deck (later removed); photo front/side; nomination dims OCR 78x50ft treated as suspect vs footprint/photo scale','Queue footprint 106m2 height 7.3 floors 2 score 49.9 front edge 1 (1deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
