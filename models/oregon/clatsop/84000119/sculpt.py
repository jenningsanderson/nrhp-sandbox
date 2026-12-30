#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84000119 Griffin, John N., House, Astoria -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1892 Queen Anne/Eastlake 1.5st rectangular shingled hipped roof gables N/W/E, projecting N gable slanted bay duplicated W, roof extension shelters porch to E bay, channel siding board-batten cornice shingled bays, Palladian gable windows brackets; photo N gable bay porch
# Footprint-rooted on Overture GERS cd5384f5-074e-4ca0-b0f8-581b030e4dc2 (queue area 226 m2, height 5.127640247344971, floors None, score 45.0). Front edge 6 (N, 8.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'cd5384f5-074e-4ca0-b0f8-581b030e4dc2','version':4,
  'outline':[[-123.8248955,46.1857852],[-123.8248344,46.1857896],[-123.8248447,46.185859],[-123.8247567,46.1858653],[-123.8247769,46.1860009],[-123.8248169,46.1859981],[-123.8248196,46.1860164],[-123.8249259,46.1860089],[-123.8249199,46.1859684],[-123.824931,46.1859676],[-123.8249243,46.1859221],[-123.824906,46.1859234],[-123.824896,46.1858558],[-123.8249058,46.1858551],[-123.8248955,46.1857852]]},
]
footprints.use(FOOTPRINTS, name='Griffin, John N., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84000119'; AZ=180; EAVE=5.4; TOTAL=9.0; FRONT=6
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,0,1,0.85,2.25,w=1.25,arch=False,door_at=None)  # edge 0 L=4.7m floor0
panels(b,0,1,3.55,4.95,w=1.25,arch=False,door_at=None)  # edge 0 L=4.7m floor1
panels(b,1,2,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 1 L=7.7m floor0
panels(b,1,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 1 L=7.7m floor1
panels(b,2,2,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 2 L=6.8m floor0
panels(b,2,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 2 L=6.8m floor1
panels(b,3,4,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 3 L=15.1m floor0
panels(b,3,4,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 3 L=15.1m floor1
panels(b,4,1,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 4 L=3.1m floor0
panels(b,4,1,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 4 L=3.1m floor1
panels(b,6,2,0.85,2.25,w=0.95,arch=False,door_at=1)  # edge 6 L=8.2m floor0
panels(b,6,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 6 L=8.2m floor1
panels(b,7,1,0.85,2.25,w=1.25,arch=False,door_at=None)  # edge 7 L=4.5m floor0
panels(b,7,1,3.55,4.95,w=1.25,arch=False,door_at=None)  # edge 7 L=4.5m floor1
panels(b,9,1,0.85,2.25,w=1.25,arch=False,door_at=None)  # edge 9 L=5.1m floor0
panels(b,9,1,3.55,4.95,w=1.25,arch=False,door_at=None)  # edge 9 L=5.1m floor1
panels(b,11,2,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 11 L=7.5m floor0
panels(b,11,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 11 L=7.5m floor1
panels(b,13,2,0.85,2.25,w=0.95,arch=False,door_at=None)  # edge 13 L=7.8m floor0
panels(b,13,2,3.55,4.95,w=0.95,arch=False,door_at=None)  # edge 13 L=7.8m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=2.6,depth=0.85,h0=0.3,h1=4.9)
porch_cols(b,FRONT,width_frac=0.48,h=2.8,depth=1.8,ncols=4,t_off=-0.18)
gablet(b,FRONT,t=0.5,w=3.4,h0=5.2,h=8.8)
chimney_at(b,-3.5,-3.0,9.6,s=0.75)  # render1 fix: brick chimney through hip roof
# Independent reviewer fix (tranche27, separate agent): north bay glass slab narrowed and broken by storey band, porch narrowed
bay(b,FRONT,t=0.5,w=2.7,depth=0.95,h0=2.7,h1=2.95,mat='trim')  # reviewer: bay storey band breaking glass slab (photo)
finish(b,EAVE,TOTAL,['1892 Queen Anne/Eastlake 1.5st rectangular shingled hipped roof gables N/W/E, projecting N gable slanted bay duplicated W, roof extension shelters porch to E bay, channel siding board-batten cornice shingled bays, Palladian gable windows brackets; photo N gable bay porch','Queue footprint 226m2 height 5.127640247344971 floors None score 45.0 front edge 6 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
