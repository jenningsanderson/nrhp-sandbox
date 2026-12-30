#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000619 Baldwin Market, Eugene -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st false-front Baldwin Market 44x45ft, shiplap, tall false gables, north gable volume + south hip volume, paired 1/1 upper windows, storefront; photo west main facade
# Footprint-rooted on Overture GERS 771cc63b-6c24-4716-84fc-a43e52c74f8d (queue area 183 m2, height 5.045055866241455, floors None, score 77.4). Front edge 1 (W, 9.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'771cc63b-6c24-4716-84fc-a43e52c74f8d','version':2,
  'outline':[[-123.1045479,44.0515284],[-123.1047982,44.0515286],[-123.1047982,44.0514464],[-123.104548,44.0514463],[-123.1045479,44.0515284]]},
]
footprints.use(FOOTPRINTS, name='Baldwin Market')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000619'; AZ=270; EAVE=6.4; TOTAL=8.6; FRONT=1
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,6,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 0 L=20.0m floor0
panels(b,0,6,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 0 L=20.0m floor1
panels(b,1,3,0.85,2.71,w=1.35,arch=False,door_at=1)  # edge 1 L=9.1m floor0
panels(b,1,3,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 1 L=9.1m floor1
panels(b,2,6,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 2 L=20.0m floor0
panels(b,2,6,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 2 L=20.0m floor1
panels(b,3,3,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor0
panels(b,3,3,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor1
# render1 fix: false-front gables not legible; front gablet and storefront added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=7.00,depth=0.6,h0=0.20,h1=2.90,mat='glass')  # reviewer: west storefront
gablet(b,FRONT,t=0.5,w=6.00,h0=5.70,h=8.95)
band2(b,5.85,6.28,'trim',0.20)
band2(b,3.02,3.38,'accent',0.16)
# Independent reviewer fix (tranche25, separate agent): DEMOTED by reviewer; false-front gable enlarged, storefront glazing, azimuth to west facade
panels(b,FRONT,5,0.35,2.65,w=0.16,mat='trim')  # reviewer: storefront mullions over glazing
finish(b,EAVE,TOTAL,['2st false-front Baldwin Market 44x45ft, shiplap, tall false gables, north gable volume + south hip volume, paired 1/1 upper windows, storefront; photo west main facade','Queue footprint 183m2 height 5.045055866241455 floors None score 77.4 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 20.0x9.1m rectangle contradicts nomination footprint 44x45ft (13.4x13.7m, two longitudinal false-front volumes); shape merges/truncates volumes, needs rematch/split',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
