#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003316 Campbell, Richard Posey, House, Ashland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Campbell House Eastern Stick rectangular 24x38ft+back porch, wood frame channel siding corner boards brick foundation, steep roofs projecting gablets east/west large north gable, front porch 3 chamfered posts ornamental railing, 2/2 sash, collar tie/king post gables; photos north/west front + gablet detail
# Footprint-rooted on Overture GERS 057de844-4259-46d6-8d37-7079cfa4b765 (queue area 461 m2, height 6.0954670906066895, floors None, score 34.8). Front edge 2 (N, 33.5 m).
# HELD: Footprint 461m2 33.5x13.7m rectangle vs 24x38ft house (85m2); merges neighbouring mass, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'057de844-4259-46d6-8d37-7079cfa4b765','version':3,
  'outline':[[-122.7182725,42.1991667],[-122.717911,42.1993055],[-122.7179877,42.1994152],[-122.7183492,42.1992763],[-122.7182725,42.1991667]]},
]
footprints.use(FOOTPRINTS, name='Campbell, Richard Posey, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003316'; AZ=-140; EAVE=5.4; TOTAL=9.6; FRONT=2
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.38, 0.35, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,10,0.76,2.21,w=0.95,arch=False,door_at=None)  # edge 0 L=33.5m floor0
panels(b,0,10,3.46,4.91,w=0.95,arch=False,door_at=None)  # edge 0 L=33.5m floor1
panels(b,1,4,0.76,2.21,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor0
panels(b,1,4,3.46,4.91,w=0.95,arch=False,door_at=None)  # edge 1 L=13.7m floor1
panels(b,2,10,0.76,2.21,w=0.95,arch=False,door_at=5)  # edge 2 L=33.5m floor0
panels(b,2,10,3.46,4.91,w=0.95,arch=False,door_at=None)  # edge 2 L=33.5m floor1
panels(b,3,4,0.76,2.21,w=0.95,arch=False,door_at=None)  # edge 3 L=13.7m floor0
panels(b,3,4,3.46,4.91,w=0.95,arch=False,door_at=None)  # edge 3 L=13.7m floor1
# render1 fix: gablet/porch underscaled; enlarged both
porch_cols(b,FRONT,width_frac=0.22,h=2.90,depth=1.90,ncols=3)
gablet(b,FRONT,t=0.5,w=4.40,h0=4.60,h=9.70)  # front cross-gable
# independent review fix: azimuth to north front; porch narrowed to 3-post front porch scale on merged footprint, north gable enlarged; held confirmed
finish(b,EAVE,TOTAL,['Campbell House Eastern Stick rectangular 24x38ft+back porch, wood frame channel siding corner boards brick foundation, steep roofs projecting gablets east/west large north gable, front porch 3 chamfered posts ornamental railing, 2/2 sash, collar tie/king post gables; photos north/west front + gablet detail', 'Queue footprint 461m2 height 6.0954670906066895 floors None score 34.8 front edge 2 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 461m2 33.5x13.7m rectangle vs 24x38ft house (85m2); merges neighbouring mass, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
