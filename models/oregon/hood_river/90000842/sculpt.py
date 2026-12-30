#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000842 Valley Theater, Parkdale -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1937 false-front Valley Theater 30x70ft, wood siding, simple gable behind arched false front, central entry flanking windows; photo north front
# Footprint-rooted on Overture GERS 880b5e5b-cc78-4748-99de-b10a72c51497 (queue area 193 m2, height 5.437450885772705, floors None, score 78.5). Front edge 0 (N, 8.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'880b5e5b-cc78-4748-99de-b10a72c51497','version':3,
  'outline':[[-121.5951301,45.5195272],[-121.5952376,45.5195266],[-121.5952355,45.5193194],[-121.595128,45.5193199],[-121.5951301,45.5195272]]},
]
footprints.use(FOOTPRINTS, name='Valley Theater')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000842'; AZ=180; EAVE=5.6; TOTAL=7.4; FRONT=0
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.4, 0.37, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.75,w=1.35,arch=False,door_at=1)  # edge 0 L=8.4m floor0
panels(b,1,7,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=22.9m floor0
panels(b,2,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=8.4m floor0
panels(b,3,7,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=22.9m floor0
# render1 fix: arched false front read as plain gable; arched front panel enlarged
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=7.60,depth=0.45,h0=3.10,h1=6.60,mat='wall')  # reviewer: segmental false-front parapet
arch_front(b,FRONT,t=0.5,w=1.80,h0=4.60,h1=6.20)  # reviewer: arcuated louvered opening
porch_cols(b,FRONT,width_frac=0.62,h=2.90,depth=1.5,ncols=2,rail=False)  # reviewer: wooden marquee
# Independent reviewer fix (tranche25, separate agent): segmental-arched false front enlarged to span facade and rise above roof, marquee instead of floating awning, azimuth to north front
finish(b,EAVE,TOTAL,['1937 false-front Valley Theater 30x70ft, wood siding, simple gable behind arched false front, central entry flanking windows; photo north front','Queue footprint 193m2 height 5.437450885772705 floors None score 78.5 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
