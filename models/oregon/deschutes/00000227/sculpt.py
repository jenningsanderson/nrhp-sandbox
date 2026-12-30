#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00000227 Jones, Simpson E., House, Bend -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1924 Craftsman Bungalow 1st rectangular 25x46ft, SE porch 10.5x9.5ft S bay, clapboard lower flared stringcourse cedar shingle upper, battered water table, basalt chimneys + porch column bases, gable roofs; photo front gable porch stone piers
# Footprint-rooted on Overture GERS ee02c82a-3f12-4f40-86d3-12f38e78e453 (queue area 201 m2, height 5.639277458190918, floors None, score 45.0). Front edge 0 (E, 10.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ee02c82a-3f12-4f40-86d3-12f38e78e453','version':2,
  'outline':[[-121.315965,44.063147],[-121.315965,44.063244],[-121.316198,44.063244],[-121.316198,44.063147],[-121.315965,44.063147]]},
]
footprints.use(FOOTPRINTS, name='Jones, Simpson E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='00000227'; AZ=90; EAVE=3.6; TOTAL=6.2; FRONT=0
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.42, 0.36, 0.3),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.72,w=0.95,arch=False,door_at=1)  # edge 0 L=10.7m floor0
panels(b,1,5,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 1 L=18.6m floor0
panels(b,2,3,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 2 L=10.7m floor0
panels(b,3,5,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 3 L=18.6m floor0
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.55,h=2.7,depth=1.9,ncols=3)
gablet(b,FRONT,t=0.5,w=3.6,h0=3.5,h=6.2)
band2(b,1.85,2.1,'trim',0.14)
chimney_at(b,-2.0,2.0,6.9,s=1.05)  # render1 fix: basalt stone chimney
# Independent reviewer fix (tranche27, separate agent): held confirmed; floating chimney moved onto roof, front gable narrowed, basalt porch piers added
bay(b,FRONT,t=0.2,w=0.8,depth=0.6,h0=0.0,h1=1.2,mat='stone')  # reviewer: basalt porch pier (Sec7/photo)
bay(b,FRONT,t=0.8,w=0.8,depth=0.6,h0=0.0,h1=1.2,mat='stone')  # reviewer: basalt porch pier (Sec7/photo)
finish(b,EAVE,TOTAL,['1924 Craftsman Bungalow 1st rectangular 25x46ft, SE porch 10.5x9.5ft S bay, clapboard lower flared stringcourse cedar shingle upper, battered water table, basalt chimneys + porch column bases, gable roofs; photo front gable porch stone piers','Queue footprint 201m2 height 5.639277458190918 floors None score 45.0 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2); merges garage/addition; needs rematch'],materials=None,held=True,held_reason='Footprint 201m2 rectangle 18.6x10.7m vs nomination 25x46ft (107m2)+porch/bay (~125m2); merges garage/addition; needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
