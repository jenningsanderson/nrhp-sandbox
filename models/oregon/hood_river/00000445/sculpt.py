#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00000445 Cliff Lodge, Hood River -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1928 Cliff Lodge Vernacular/Oregon Rustic Arts-Crafts, steep gable asymmetrical, large rock end chimney, multi-pane windows French doors, shingle siding, basalt foundation, bracketed shed porch stone front porch; photo distant gabled lodge in trees
# Footprint-rooted on Overture GERS f264e4bc-4085-45bb-b450-d076db49e3dd (queue area 209 m2, height 5.0938920974731445, floors None, score 45.0). Front edge 1 (N, 17.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f264e4bc-4085-45bb-b450-d076db49e3dd','version':2,
  'outline':[[-121.545177,45.709813],[-121.545173,45.70991],[-121.5454,45.709915],[-121.545404,45.709806],[-121.545218,45.709803],[-121.545217,45.709814],[-121.545177,45.709813]]},
]
footprints.use(FOOTPRINTS, name='Cliff Lodge')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='00000445'; AZ=180; EAVE=5.2; TOTAL=8.8; FRONT=1
b=B(REF,wall=(0.55, 0.46, 0.36),roof=(0.38, 0.32, 0.26),trim=(0.86, 0.8, 0.68),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 0 L=10.7m floor0
panels(b,0,3,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 0 L=10.7m floor1
panels(b,1,5,0.85,2.2,w=0.95,arch=False,door_at=2)  # edge 1 L=17.7m floor0
panels(b,1,5,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 1 L=17.7m floor1
panels(b,2,4,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 2 L=12.1m floor0
panels(b,2,4,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 2 L=12.1m floor1
panels(b,3,4,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 3 L=14.5m floor0
panels(b,3,4,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 3 L=14.5m floor1
panels(b,5,1,0.85,2.2,w=0.95,arch=False,door_at=None)  # edge 5 L=3.1m floor0
panels(b,5,1,3.45,4.8,w=0.95,arch=False,door_at=None)  # edge 5 L=3.1m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.45,h=2.8,depth=1.9,ncols=4)
band2(b,0.0,1.1,'stone',0.16)
gablet(b,FRONT,t=0.35,w=3.2,h0=5.0,h=8.6)
chimney_at(b,7.2,0.0,9.4,s=1.4)  # render1 fix: large rock end chimney mass
# Independent reviewer fix (tranche27, separate agent): shingle wall darkened, basalt foundation band raised, rock end chimney enlarged, porch narrowed
finish(b,EAVE,TOTAL,['1928 Cliff Lodge Vernacular/Oregon Rustic Arts-Crafts, steep gable asymmetrical, large rock end chimney, multi-pane windows French doors, shingle siding, basalt foundation, bracketed shed porch stone front porch; photo distant gabled lodge in trees','Queue footprint 209m2 height 5.0938920974731445 floors None score 45.0 front edge 1 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
