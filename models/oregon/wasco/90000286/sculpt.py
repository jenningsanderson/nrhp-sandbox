#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000286 Mosier, Jefferson, House, Mosier -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Jefferson Mosier Queen Anne 1.5-story cross plan 32x50ft intersecting gables+rear hip, offset NW tower, wraparound porch Eastlake spindled frieze/turned posts, shiplap+fishscale/diamond shingles, pedimented gables diamond windows; photos front/west
# Footprint-rooted on Overture GERS c3b0148a-3786-4094-b263-a83731315330 (queue area 166 m2, height 4.962134838104248, floors None, score 38.6). Front edge 1 (N, 9.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c3b0148a-3786-4094-b263-a83731315330','version':2,
  'outline':[[-121.395092,45.682221],[-121.395129,45.68237],[-121.395254,45.682355],[-121.395217,45.682206],[-121.395092,45.682221]]},
]
footprints.use(FOOTPRINTS, name='Mosier, Jefferson, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='90000286'; AZ=-155; EAVE=5.0; TOTAL=9.2; FRONT=1
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.86),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,5,0.70,2.05,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor0
panels(b,0,5,3.20,4.55,w=0.95,arch=False,door_at=None)  # edge 0 L=16.7m floor1
panels(b,1,3,0.70,2.05,w=0.95,arch=False,door_at=1)  # edge 1 L=9.9m floor0
panels(b,1,3,3.20,4.55,w=0.95,arch=False,door_at=None)  # edge 1 L=9.9m floor1
panels(b,2,5,0.70,2.05,w=0.95,arch=False,door_at=None)  # edge 2 L=16.7m floor0
panels(b,2,5,3.20,4.55,w=0.95,arch=False,door_at=None)  # edge 2 L=16.7m floor1
panels(b,3,3,0.70,2.05,w=0.95,arch=False,door_at=None)  # edge 3 L=9.9m floor0
panels(b,3,3,3.20,4.55,w=0.95,arch=False,door_at=None)  # edge 3 L=9.9m floor1
# render1 fix: tower/porch underscaled; enlarged turret and wraparound porch
_a,_c=b.edges()[FRONT]; turret(b,_c[0],_c[1],r=1.80,h=6.90,spire=3.20,n=10)  # corner turret
porch_cols(b,FRONT,width_frac=0.85,h=2.90,depth=2.10,ncols=6)
gablet(b,FRONT,t=0.5,w=3.81,h0=3.40,h=9.45)  # front cross-gable
# independent review fix: azimuth to north front; offset tower moved NE->NW corner per Sec7, wraparound porch widened with more posts
finish(b,EAVE,TOTAL,['Jefferson Mosier Queen Anne 1.5-story cross plan 32x50ft intersecting gables+rear hip, offset NW tower, wraparound porch Eastlake spindled frieze/turned posts, shiplap+fishscale/diamond shingles, pedimented gables diamond windows; photos front/west', 'Queue footprint 166m2 height 4.962134838104248 floors None score 38.6 front edge 1 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
