#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003345 Porter-Brasfield House, Shedd -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 2.5-story T-plan Gothic farmhouse 1874, weatherboard, gable roof, east front, full-width entry porch + 2-story recessed piazza center 3 bays, 4/4 sash, 1.5-story west woodshed; photo east elevation
# Footprint-rooted on Overture GERS b000826a-9bb3-4904-84f1-d409d79bdf12 (queue area 286 m2, height 3.6126062870025635, floors None, score 45.0). Front edge 0 (E, 17.6 m).
# HELD: Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b000826a-9bb3-4904-84f1-d409d79bdf12','version':2,
  'outline':[[-123.112759,44.461049],[-123.112763,44.461208],[-123.113066,44.461204],[-123.113064,44.461131],[-123.112882,44.461134],[-123.112879,44.461048],[-123.112759,44.461049]]},
]
footprints.use(FOOTPRINTS, name='Porter-Brasfield House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003345'; AZ=65; EAVE=6.4; TOTAL=9.6; FRONT=0
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.35, 0.32, 0.3),trim=(0.95, 0.93, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,5,0.90,2.62,w=0.95,arch=False,door_at=2)  # edge 0 L=17.6m floor0
panels(b,0,5,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 0 L=17.6m floor1
panels(b,1,7,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 1 L=24.1m floor0
panels(b,1,7,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 1 L=24.1m floor1
panels(b,2,2,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 2 L=8.1m floor0
panels(b,2,2,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 2 L=8.1m floor1
panels(b,3,4,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 3 L=14.5m floor0
panels(b,3,4,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 3 L=14.5m floor1
panels(b,4,3,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 4 L=9.5m floor0
panels(b,4,3,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 4 L=9.5m floor1
panels(b,5,3,0.90,2.62,w=0.95,arch=False,door_at=None)  # edge 5 L=9.5m floor0
panels(b,5,3,4.10,5.82,w=0.95,arch=False,door_at=None)  # edge 5 L=9.5m floor1
# render1 fix: porch/piazza underscaled vs photo; enlarged porch and piazza band
porch_cols(b,FRONT,width_frac=0.42,h=3.10,depth=2.0,ncols=4)
porch_cols(b,FRONT,width_frac=0.38,h=5.60,depth=1.70,ncols=4)  # 2-story piazza/portico upper
chimney_at(b,b.cx+1.8,b.cy+0.8,10.10,s=0.90)
# independent review fix: azimuth to east front; entry porch and 2-story piazza narrowed from full merged-footprint width to documented east volumes; held confirmed (T-plan vs merged footprint)
finish(b,EAVE,TOTAL,['2.5-story T-plan Gothic farmhouse 1874, weatherboard, gable roof, east front, full-width entry porch + 2-story recessed piazza center 3 bays, 4/4 sash, 1.5-story west woodshed; photo east elevation', 'Queue footprint 286m2 height 3.6126062870025635 floors None score 45.0 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 286m2 bbox24x18m vs T-plan wings 22x29ft+22x32ft (~111m2 plus woodshed); merges adjacent mass, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
