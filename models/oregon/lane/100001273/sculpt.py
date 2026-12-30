#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100001273 Clearwater, Jacob, House, Springfield -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: c1874 Gothic Revival box-frame farmhouse 1/1.5st L-plan, steep cross-gable composition roof moderate eaves plain frieze, lapped siding stone foundation, rebuilt front porch; photo white north facade picket fence + water tower separate
# Footprint-rooted on Overture GERS d80a003d-1ecb-4e75-97b3-3d19fb6936fd (queue area 101 m2, height 6.301050662994385, floors None, score 45.0). Front edge 0 (N, 8.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d80a003d-1ecb-4e75-97b3-3d19fb6936fd','version':2,
  'outline':[[-122.9511594,44.0264221],[-122.9512692,44.0264193],[-122.9512641,44.0263162],[-122.9511543,44.026319],[-122.9511594,44.0264221]]},
]
footprints.use(FOOTPRINTS, name='Clearwater, Jacob, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100001273'; AZ=180; EAVE=4.8; TOTAL=8.0; FRONT=0
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.36, 0.34, 0.32),trim=(0.94, 0.92, 0.86),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.1,w=0.95,arch=False,door_at=1)  # edge 0 L=8.8m floor0
panels(b,0,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 0 L=8.8m floor1
panels(b,1,3,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 1 L=11.4m floor0
panels(b,1,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 1 L=11.4m floor1
panels(b,2,3,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 2 L=8.8m floor0
panels(b,2,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 2 L=8.8m floor1
panels(b,3,3,0.85,2.1,w=0.95,arch=False,door_at=None)  # edge 3 L=11.4m floor0
panels(b,3,3,3.25,4.45,w=0.95,arch=False,door_at=None)  # edge 3 L=11.4m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.45,h=2.6,depth=1.7,ncols=4,t_off=0.15)
gablet(b,FRONT,t=0.35,w=2.7,h0=4.6,h=7.9)
band2(b,0.0,0.55,'stone',0.12)
chimney_at(b,0.5,0.0,8.3,s=0.7)  # render1 fix: brick chimney at cross-gable junction
# Independent reviewer fix (tranche27, separate agent): floating detached chimney moved onto ridge, porch narrowed/offset to photo, cross-gable offset to north facade composition
finish(b,EAVE,TOTAL,['c1874 Gothic Revival box-frame farmhouse 1/1.5st L-plan, steep cross-gable composition roof moderate eaves plain frieze, lapped siding stone foundation, rebuilt front porch; photo white north facade picket fence + water tower separate','Queue footprint 101m2 height 6.301050662994385 floors None score 45.0 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
