#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000385 Mabee--Mayberry House, Dayton -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 1.5st I-plan shiplap, gable boxed eaves, 1/1 sash cornices shutters, recessed front porch square post side porch; photo gable+wing
# Footprint-rooted on Overture GERS fc4e6801-8ed0-47d2-9849-fc96dfdb8144 (queue area 96 m2, height 3.1541991233825684, floors None, score 34.0). Front edge 3 (14.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fc4e6801-8ed0-47d2-9849-fc96dfdb8144','version':2,
  'outline':[[-123.082468,45.218476],[-123.082415,45.218428],[-123.082273,45.218506],[-123.082326,45.218554],[-123.082468,45.218476]]},
]
footprints.use(FOOTPRINTS, name='Mabee--Mayberry House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='87000385'; AZ=-172; EAVE=4.0; TOTAL=7.2; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=6.7m floor0
panels(b,1,4,0.85,2.40,w=0.95,arch=False)  # edge 1 L=14.1m floor0
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=6.7m floor0
panels(b,3,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 3 L=14.1m floor0
porch_cols(b,FRONT,width_frac=0.45,h=2.6,depth=1.7,ncols=2)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
# reviewer: gablet removed; chimney_at(b,b.cx+2,b.cy,7.8)
# Independent reviewer fix (tranche29, separate agent): invented front gablet replaced by low shed dormer (I-plan photo), azimuth to recessed porch front
bay(b,FRONT,t=0.5,w=3.4,depth=0.7,h0=3.9,h1=4.9,mat='wall')
finish(b,EAVE,TOTAL,['1.5st I-plan shiplap, gable boxed eaves, 1/1 sash cornices shutters, recessed front porch square post side porch; photo gable+wing','Queue footprint 96m2 height 3.1541991233825684 floors None score 34.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
