#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003724 Boyd, Charles, Homestead Group, Bend -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 3-building homestead group: 2st 16x26ft shingled ranch house gable roof brick chimney, bunk+ice houses; photo ensemble
# Footprint-rooted on Overture GERS 630ae842-344a-455b-b648-4900b6dfc838 (queue area 103 m2, height 5.16497802734375, floors None, score 34.7). Front edge 1 (12.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'630ae842-344a-455b-b648-4900b6dfc838','version':2,
  'outline':[[-121.3032881,44.0839884],[-121.3032871,44.0839161],[-121.3031275,44.0839173],[-121.3031286,44.0839896],[-121.3032881,44.0839884]]},
]
footprints.use(FOOTPRINTS, name='Boyd, Charles, Homestead Group')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='82003724'; AZ=-29; EAVE=5.4; TOTAL=7.8; FRONT=1
b=B(REF,wall=(0.55, 0.48, 0.38),roof=(0.35, 0.3, 0.26),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=8.0m floor0
panels(b,0,2,3.25,4.80,w=0.95,arch=False)  # edge 0 L=8.0m floor1
panels(b,1,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 1 L=12.8m floor0
panels(b,1,4,3.25,4.80,w=0.95,arch=False)  # edge 1 L=12.8m floor1
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=8.0m floor0
panels(b,2,2,3.25,4.80,w=0.95,arch=False)  # edge 2 L=8.0m floor1
panels(b,3,4,0.85,2.40,w=0.95,arch=False)  # edge 3 L=12.8m floor0
panels(b,3,4,3.25,4.80,w=0.95,arch=False)  # edge 3 L=12.8m floor1
chimney_at(b,b.cx,b.cy+2,8.4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised porch_cols feature(s) from Section 7/photo
porch_cols(b,FRONT,width_frac=0.28,h=2.5,depth=1.6,ncols=3)
# Independent reviewer fix (tranche29, separate agent): held confirmed (3-building group, one footprint); porch narrowed to 7ft kitchen porch, azimuth to ensemble front
finish(b,EAVE,TOTAL,['3-building homestead group: 2st 16x26ft shingled ranch house gable roof brick chimney, bunk+ice houses; photo ensemble','Queue footprint 103m2 height 5.16497802734375 floors None score 34.7 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch'],materials=None,held=True,held_reason='Group of 3 contributing buildings on one 103m2 rectangular footprint; single footprint cannot root ranch+bunk+ice houses, needs split/rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
