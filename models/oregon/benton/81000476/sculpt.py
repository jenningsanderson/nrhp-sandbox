#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000476 Taylor, George, House, Corvallis -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st vernacular Rural Gothic farmhouse, steep gable, vertical proportions, plain trim, 1st kitchen wing and carriage-house wing; photo from south
# Footprint-rooted on Overture GERS 8f35311f-d347-4bc2-ba8d-85c8ab4d4454 (queue area 148 m2, height 5.490638732910156, floors None, score 50.5). Front edge 1 (S, 9.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8f35311f-d347-4bc2-ba8d-85c8ab4d4454','version':2,
  'outline':[[-123.2623147,44.5693873],[-123.2623417,44.5693387],[-123.262226,44.5693061],[-123.262223,44.5693114],[-123.2621922,44.5693027],[-123.2621583,44.5693639],[-123.2622009,44.5693758],[-123.2621839,44.5694064],[-123.2622369,44.5694213],[-123.2622232,44.569446],[-123.2622863,44.5694638],[-123.2623153,44.5694115],[-123.2622967,44.5694062],[-123.2623082,44.5693855],[-123.2623147,44.5693873]]},
]
footprints.use(FOOTPRINTS, name='Taylor, George, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000476'; AZ=35; EAVE=6.4; TOTAL=10.0; FRONT=1
b=B(REF,wall=(0.8, 0.76, 0.66),roof=(0.34, 0.32, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 0 L=5.8m floor0
panels(b,0,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 0 L=5.8m floor1
panels(b,1,3,0.85,2.71,w=0.95,arch=False,door_at=1)  # edge 1 L=9.9m floor0
panels(b,1,3,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 1 L=9.9m floor1
panels(b,4,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 4 L=7.3m floor0
panels(b,4,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 4 L=7.3m floor1
panels(b,5,1,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 5 L=3.6m floor0
panels(b,5,1,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 5 L=3.6m floor1
panels(b,6,1,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,7,1,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 7 L=4.5m floor0
panels(b,7,1,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 7 L=4.5m floor1
panels(b,9,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 9 L=5.4m floor0
panels(b,9,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 9 L=5.4m floor1
panels(b,10,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 10 L=6.2m floor0
panels(b,10,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 10 L=6.2m floor1
# render1 fix: steepness understated; ridge raised and chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.50,h=2.90,depth=1.9,ncols=4)
chimney_at(b,4.58,-0.05,10.70,s=0.70)
# Independent reviewer fix (tranche25, separate agent): porch narrowed, south bay window added (Sec7), chimney slimmed
bay(b,FRONT,t=0.72,w=2.4,depth=0.8,h0=0.3,h1=3.20)  # reviewer: south-facing bay (Sec7)
finish(b,EAVE,TOTAL,['2st vernacular Rural Gothic farmhouse, steep gable, vertical proportions, plain trim, 1st kitchen wing and carriage-house wing; photo from south','Queue footprint 148m2 height 5.490638732910156 floors None score 50.5 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
