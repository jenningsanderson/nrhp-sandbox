#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003318 Eddings-Provost House, Ashland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: Queen Anne/Eastlake Eddings-Provost 36x32ft + west 2.5st polygonal bay, steep gables imbricated shingles, wraparound veranda tapered columns, stone foundation; photo north front
# Footprint-rooted on Overture GERS e28b832c-195c-4e74-b04d-c49ccc66b238 (queue area 45 m2, height None, floors None, score 75.7). Front edge 3 (N, 6.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003318'; AZ=215; EAVE=7.0; TOTAL=10.6; FRONT=3
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,1,2,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 1 L=6.5m floor0
panels(b,1,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 1 L=6.5m floor1
panels(b,1,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 1 L=6.5m floor2
panels(b,2,2,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor0
panels(b,2,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor1
panels(b,2,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor2
panels(b,3,2,0.85,2.20,w=0.95,arch=False,door_at=1)  # edge 3 L=6.5m floor0
panels(b,3,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 3 L=6.5m floor1
panels(b,3,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 3 L=6.5m floor2
panels(b,4,2,0.85,2.20,w=0.95,arch=False,door_at=None)  # edge 4 L=6.5m floor0
panels(b,4,2,3.18,4.54,w=0.95,arch=False,door_at=None)  # edge 4 L=6.5m floor1
panels(b,4,2,5.52,6.65,w=0.95,arch=False,door_at=None)  # edge 4 L=6.5m floor2
# render1 fix: veranda/bay/gablet added; undersize held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.70,h=2.90,depth=2.0,ncols=5)
bay(b,FRONT,t=0.72,w=2.8,depth=1.1,h0=0.3,h1=6.80)  # reviewer: 2.5-story polygonal bay
gablet(b,FRONT,t=0.5,w=3.60,h0=6.30,h=10.95)
chimney_at(b,1.93,-0.23,11.30,s=0.95)
# Independent reviewer fix (tranche25, separate agent): held confirmed; veranda narrowed/wrap, polygonal bay raised to 2.5-story, gable enlarged
finish(b,EAVE,TOTAL,['Queen Anne/Eastlake Eddings-Provost 36x32ft + west 2.5st polygonal bay, steep gables imbricated shingles, wraparound veranda tapered columns, stone foundation; photo north front','Queue footprint 45m2 height None floors None score 75.7 front edge 3 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint only 45m2 7x7m vs nomination 36x32ft house plus west bay (107m2+); partial/wrong footprint needs rematch'],materials=None,held=True,held_reason='Footprint only 45m2 7x7m vs nomination 36x32ft house plus west bay (107m2+); partial/wrong footprint needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
