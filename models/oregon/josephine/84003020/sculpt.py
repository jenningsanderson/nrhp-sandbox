#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003020 McLean, Robert and Lucy, House, Grants Pass -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1890-91 Queen Anne/Stick-Eastlake 1.5st irregular 26x55ft channel siding brick foundation, projecting facade bay + gable covering upper balcony spindle railing fan brackets, steep gables dormers stickwork, S porch lattice, corbelled brick chimney; photo bay balcony porch
# Footprint-rooted on Overture GERS 78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18 (queue area 150 m2, height 5.993191719055176, floors None, score 45.0). Front edge 1 (E, 9.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'78ce85a5-27c4-4f14-b7e7-1cd1a7aa0c18','version':2,
  'outline':[[-123.326827,42.4453534],[-123.3266466,42.4453028],[-123.3266056,42.4453823],[-123.326786,42.4454329],[-123.326827,42.4453534]]},
]
footprints.use(FOOTPRINTS, name='McLean, Robert and Lucy, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84003020'; AZ=90; EAVE=5.2; TOTAL=8.8; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,5,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 0 L=15.8m floor0
panels(b,0,5,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 0 L=15.8m floor1
panels(b,1,3,0.85,2.2,w=0.95,arch=False,door_at=1)  # edge 1 L=9.4m floor0
panels(b,1,3,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 1 L=9.4m floor1
panels(b,2,5,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 2 L=15.8m floor0
panels(b,2,5,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 2 L=15.8m floor1
panels(b,3,3,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 3 L=9.4m floor0
panels(b,3,3,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 3 L=9.4m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.35,w=2.5,depth=0.95,h0=0.3,h1=3.2)
porch_cols(b,FRONT,width_frac=0.52,h=5.9,depth=1.9,ncols=4)
gablet(b,FRONT,t=0.55,w=3.4,h0=5.0,h=8.6)
chimney_at(b,-2.0,2.5,9.5,s=0.8)  # render1 fix: corbelled interior brick chimney
# Independent reviewer fix (tranche27, separate agent): upper balcony deck added, two-storey porch narrowed/raised, facade bay glass reduced
bay(b,FRONT,t=0.5,w=4.0,depth=1.7,h0=3.0,h1=3.35,mat='trim')  # reviewer: upper balcony deck/rail (photo)
finish(b,EAVE,TOTAL,['1890-91 Queen Anne/Stick-Eastlake 1.5st irregular 26x55ft channel siding brick foundation, projecting facade bay + gable covering upper balcony spindle railing fan brackets, steep gables dormers stickwork, S porch lattice, corbelled brick chimney; photo bay balcony porch','Queue footprint 150m2 height 5.993191719055176 floors None score 45.0 front edge 1 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
