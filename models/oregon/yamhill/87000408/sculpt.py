#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000408 Stuart, Dr., House, Dayton -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: L-plan 2st shiplap, gable roof boxed eaves, 1/1 sash, shed-roof front porch chamfered posts, 25x34ft; photo gable front
# Footprint-rooted on Overture GERS 9c27efbc-2ff9-427e-8c2d-5f0d40835cb3 (queue area 179 m2, height 5.110066890716553, floors None, score 53.0). Front edge 2 (E, 8.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000408'; AZ=90; EAVE=6.0; TOTAL=8.6; FRONT=2
b=B(REF,wall=(0.85, 0.83, 0.78),roof=(0.4, 0.38, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,1,2,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 1 L=7.6m floor0
panels(b,1,2,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 1 L=7.6m floor1
panels(b,2,2,0.85,2.59,w=0.95,arch=False,door_at=1)  # edge 2 L=8.1m floor0
panels(b,2,2,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 2 L=8.1m floor1
panels(b,3,1,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 3 L=3.2m floor0
panels(b,3,1,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 3 L=3.2m floor1
panels(b,4,1,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 4 L=4.6m floor0
panels(b,4,1,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 4 L=4.6m floor1
panels(b,5,3,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 5 L=11.2m floor0
panels(b,5,3,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 5 L=11.2m floor1
panels(b,6,4,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 6 L=14.0m floor0
panels(b,6,4,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 6 L=14.0m floor1
panels(b,7,2,0.85,2.59,w=0.95,arch=False,door_at=None)  # edge 7 L=6.9m floor0
panels(b,7,2,3.85,5.59,w=0.95,arch=False,door_at=None)  # edge 7 L=6.9m floor1
# render1 fix: porch was on long side; moved to gable front, held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.55,h=2.70,depth=1.8,ncols=4)
# Independent reviewer fix (tranche25, separate agent): held confirmed; porch narrowed to gable-front shed porch, azimuth to NW front
finish(b,EAVE,TOTAL,['L-plan 2st shiplap, gable roof boxed eaves, 1/1 sash, shed-roof front porch chamfered posts, 25x34ft; photo gable front','Queue footprint 179m2 height 5.110066890716553 floors None score 53.0 front edge 2 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch'],materials=None,held=True,held_reason='Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
