#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 11000769 Andrus, Jerry, House, Albany -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1893 Late-Victorian Stick/Eastlake stucco-over-brick 1.5st, steep multiple gable+hip roof, veranda turned posts, keyhole/Moorish windows N+E facades, 1/1 sash, spool/spindle Eastlake ornament; photo N front keyhole window + sunburst gable
# Footprint-rooted on Overture GERS 0b640e0d-eec8-49ee-8cd5-56892104f963 (queue area 242 m2, height None, floors None, score 45.0). Front edge 2 (N, 12.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0b640e0d-eec8-49ee-8cd5-56892104f963','version':1,
  'outline':[[-123.0993225,44.6377658],[-123.0991881,44.6377801],[-123.0992285,44.6379715],[-123.099379,44.6379554],[-123.0993637,44.6378829],[-123.0993476,44.6378846],[-123.0993239,44.6377727],[-123.0993225,44.6377658]]},
]
footprints.use(FOOTPRINTS, name='Andrus, Jerry, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='11000769'; AZ=180; EAVE=4.6; TOTAL=8.4; FRONT=2
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.35, 0.3, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.05,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor0
panels(b,0,3,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor1
panels(b,1,6,0.85,2.05,w=0.95,arch=False,door_at=None)  # edge 1 L=21.4m floor0
panels(b,1,6,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 1 L=21.4m floor1
panels(b,2,4,0.85,2.05,w=0.95,arch=False,door_at=2)  # edge 2 L=12.1m floor0
panels(b,2,4,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 2 L=12.1m floor1
panels(b,3,2,0.85,2.05,w=0.95,arch=False,door_at=None)  # edge 3 L=8.1m floor0
panels(b,3,2,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 3 L=8.1m floor1
panels(b,5,4,0.85,2.05,w=0.95,arch=False,door_at=None)  # edge 5 L=12.5m floor0
panels(b,5,4,3.15,4.25,w=0.95,arch=False,door_at=None)  # edge 5 L=12.5m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.38,h=2.7,depth=1.8,ncols=4,t_off=-0.22)
gablet(b,FRONT,t=0.72,w=3.0,h0=4.4,h=8.2)
arch_front(b,FRONT,t=0.72,w=1.15,h0=1.2,h1=3.3)
chimney_at(b,2.5,3.0,9.0,s=0.7)  # render1 fix: ridge chimney absent in render1 vs photo roofline
# Independent reviewer fix (tranche27, separate agent): north porch narrowed/offset to documented 6x11ft NE cross-gable porch (render2 full-width slab), keyhole arch reduced to Sec7 46in scale, front gable widened
finish(b,EAVE,TOTAL,['1893 Late-Victorian Stick/Eastlake stucco-over-brick 1.5st, steep multiple gable+hip roof, veranda turned posts, keyhole/Moorish windows N+E facades, 1/1 sash, spool/spindle Eastlake ornament; photo N front keyhole window + sunburst gable','Queue footprint 242m2 height None floors None score 45.0 front edge 2 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
