#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000390 Mellinger--Ponnay House, Dayton -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1891 Queen Anne T-plan 2st 46x24ft shiplap decorative shingle gables steep boxed-eave gable, 1/1 sash lambs-tongue caps diamond attic windows, 2st front bay gable roof, side shed porch chamfered posts rear hip porch, two corbelled ridge chimneys; photo front bay porches
# Footprint-rooted on Overture GERS 9e496f42-3f81-4ad6-a475-9f50c9360fcf (queue area 137 m2, height 4.850983142852783, floors None, score 45.0). Front edge 0 (N, 12.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9e496f42-3f81-4ad6-a475-9f50c9360fcf','version':2,
  'outline':[[-123.069625,45.217197],[-123.069788,45.217179],[-123.069768,45.217085],[-123.069605,45.217103],[-123.069625,45.217197]]},
]
footprints.use(FOOTPRINTS, name='Mellinger--Ponnay House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000390'; AZ=180; EAVE=6.4; TOTAL=9.8; FRONT=0
b=B(REF,wall=(0.9, 0.88, 0.83),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,4,0.85,2.51,w=0.95,arch=False,door_at=2)  # edge 0 L=12.9m floor0
panels(b,0,4,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 0 L=12.9m floor1
panels(b,1,3,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 1 L=10.5m floor0
panels(b,1,3,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 1 L=10.5m floor1
panels(b,2,4,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 2 L=12.9m floor0
panels(b,2,4,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 2 L=12.9m floor1
panels(b,3,3,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor0
panels(b,3,3,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 3 L=10.5m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=3.2,depth=1.1,h0=0.3,h1=3.1)
gablet(b,FRONT,t=0.5,w=3.4,h0=6.2,h=9.6)
porch_cols(b,FRONT,width_frac=0.36,h=2.8,depth=1.7,ncols=3,t_off=0.28)
chimney_at(b,-3.0,0.0,10.3,s=0.75)  # render1 fix: first corbelled ridge chimney (pair in Sec7)
# Independent reviewer fix (tranche27, separate agent): two-storey bay glass slab split by storey, second ridge chimney added, wall whitened
bay(b,FRONT,t=0.5,w=3.0,depth=1.05,h0=3.3,h1=6.2)  # reviewer: upper storey of two-storey bay, split glass slab
chimney_at(b,3.5,0.0,10.3,s=0.7)  # reviewer: second corbelled ridge chimney (Sec7/photo)
finish(b,EAVE,TOTAL,['1891 Queen Anne T-plan 2st 46x24ft shiplap decorative shingle gables steep boxed-eave gable, 1/1 sash lambs-tongue caps diamond attic windows, 2st front bay gable roof, side shed porch chamfered posts rear hip porch, two corbelled ridge chimneys; photo front bay porches','Queue footprint 137m2 height 4.850983142852783 floors None score 45.0 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
