#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87001523 Baldwin, Thomas M., House, Prineville -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2.5-story wood-frame Colonial Revival/Craftsman, narrow weatherboard, hipped roof dormers each elevation, wrap veranda Tuscan columns, massive brick chimney; photo north front; nomination 41.6x38.6ft vs footprint 366m2
# Footprint-rooted on Overture GERS ad241baa-685b-43b6-ab2a-e7a9d8be1d3b (queue area 366 m2, height None, floors None, score 59.6). Front edge 0 (0deg, 17.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ad241baa-685b-43b6-ab2a-e7a9d8be1d3b','version':1,
  'outline':[[-120.8478828,44.3008397],[-120.8481005,44.3008408],[-120.8481024,44.3006514],[-120.8478847,44.3006503],[-120.8478828,44.3008397]]},
]
footprints.use(FOOTPRINTS, name='Baldwin, Thomas M., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='87001523'; AZ=155; EAVE=7.0; TOTAL=11.0; FRONT=0
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.35, 0.33, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.5,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,5,0.9,2.4,w=0.95,arch=False,door_at=2)  # edge 0 L=17.3m floor0
panels(b,0,5,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 0 L=17.3m floor1
panels(b,0,5,6.2,7.0,w=0.95,arch=False,door_at=None)  # edge 0 L=17.3m floor2
panels(b,1,6,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 1 L=20.9m floor0
panels(b,1,6,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 1 L=20.9m floor1
panels(b,1,6,6.2,7.0,w=0.95,arch=False,door_at=None)  # edge 1 L=20.9m floor2
panels(b,2,5,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 2 L=17.3m floor0
panels(b,2,5,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 2 L=17.3m floor1
panels(b,2,5,6.2,7.0,w=0.95,arch=False,door_at=None)  # edge 2 L=17.3m floor2
panels(b,3,6,0.9,2.4,w=0.95,arch=False,door_at=None)  # edge 3 L=20.9m floor0
panels(b,3,6,3.8,5.3,w=0.95,arch=False,door_at=None)  # edge 3 L=20.9m floor1
panels(b,3,6,6.2,7.0,w=0.95,arch=False,door_at=None)  # edge 3 L=20.9m floor2
# bespoke features from nomination/photo: 2.5-story wood-frame Colonial Revival/Craftsman, narrow weatherboard, hipped roof dormers each elevation, wrap veranda Tuscan columns, massive brick chimney
porch_cols(b,FRONT,width_frac=0.85,h=3.0,depth=2.4,ncols=6)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- dormer(b,b.cx,b.cy+4.5,7.6,w=1.6,d=1.4,h=1.2,yaw=3.14159); chimney_at(b,b.cx+3,b.cy,11.0)
dormer(b,b.cx,b.cy+4.5,7.6,w=1.6,d=1.4,h=1.2,yaw=3.14159); chimney_at(b,b.cx+3,b.cy,11.0)
# independent reviewer (tranche26, did not sculpt): azimuth to north veranda front; second dormer (dormers each elevation), total to chimney 11.0; held confirmed (366m2 vs 41.6x38.6ft)
dormer(b,b.cx-4.5,b.cy,7.6,w=1.6,d=1.4,h=1.2,yaw=1.5708)
finish(b,EAVE,TOTAL,['2.5-story wood-frame Colonial Revival/Craftsman, narrow weatherboard, hipped roof dormers each elevation, wrap veranda Tuscan columns, massive brick chimney; photo north front; nomination 41.6x38.6ft vs footprint 366m2','Queue footprint 366m2 height None floors None score 59.6 front edge 0 (0deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)',mismatch='footprint-merged-or-wrong: 366m2/17.5x21.1m vs nomination house 41.6x38.6ft (~150m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
