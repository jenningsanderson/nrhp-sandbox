#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 75001596 Marks, Morris, House, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Italianate 2-story house creamy tan/rust sash originally (gray at nomination), recessed entry balustraded portico, full-height slant bays flanking, round/segmental windows bracketed cornice truncated hip; photo street facade
# Footprint-rooted on Overture GERS fb1833cd-ad36-481d-a4d8-7295283a0cb5 (queue area 217 m2, height 7.8, floors None, score 50.0). Front edge 1 (19deg, 15.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fb1833cd-ad36-481d-a4d8-7295283a0cb5','version':2,
  'outline':[[-122.6919054,45.5137075],[-122.6918468,45.5138307],[-122.692029,45.5138733],[-122.6920876,45.51375],[-122.6919054,45.5137075]]},
]
footprints.use(FOOTPRINTS, name='Marks, Morris, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='75001596'; AZ=137; EAVE=7.0; TOTAL=9.4; FRONT=1
b=B(REF,wall=(0.84, 0.76, 0.6),roof=(0.38, 0.34, 0.3),trim=(0.9, 0.85, 0.72),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.6,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,4,0.9,2.8,w=1.25,arch=True,door_at=None)  # edge 0 L=14.4m floor0
panels(b,0,4,4.2,6.2,w=1.25,arch=True,door_at=None)  # edge 0 L=14.4m floor1
panels(b,1,4,0.9,2.8,w=1.25,arch=True,door_at=2)  # edge 1 L=15.0m floor0
panels(b,1,4,4.2,6.2,w=1.25,arch=True,door_at=None)  # edge 1 L=15.0m floor1
panels(b,2,4,0.9,2.8,w=1.25,arch=True,door_at=None)  # edge 2 L=14.4m floor0
panels(b,2,4,4.2,6.2,w=1.25,arch=True,door_at=None)  # edge 2 L=14.4m floor1
panels(b,3,4,0.9,2.8,w=1.25,arch=True,door_at=None)  # edge 3 L=15.0m floor0
panels(b,3,4,4.2,6.2,w=1.25,arch=True,door_at=None)  # edge 3 L=15.0m floor1
# bespoke features from nomination/photo: Italianate 2-story house creamy tan/rust sash originally (gray at nomination), recessed entry balustraded portico, full-height slant bays flanking, round/segmental windows bracketed cornice truncated hip
bay(b,FRONT,t=0.22,w=2.7,depth=0.95,h0=0.3,h1=3.2); bay(b,FRONT,t=0.22,w=2.7,depth=0.95,h0=3.55,h1=6.8); bay(b,FRONT,t=0.78,w=2.7,depth=0.95,h0=0.3,h1=3.2); bay(b,FRONT,t=0.78,w=2.7,depth=0.95,h0=3.55,h1=6.8); porch_cols(b,FRONT,width_frac=0.26,h=3.4,depth=1.6,ncols=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- band2(b,3.5,3.9,'trim',0.16); chimney_at(b,b.cx+3,b.cy,9.4)
band2(b,3.5,3.9,'trim',0.16); chimney_at(b,b.cx+3,b.cy,9.4)
# independent reviewer (tranche26, did not sculpt): full-height slant bays/portico narrowed (oversize glass slabs in render2), azimuth to street facade, total to chimney
finish(b,EAVE,TOTAL,['Italianate 2-story house creamy tan/rust sash originally (gray at nomination), recessed entry balustraded portico, full-height slant bays flanking, round/segmental windows bracketed cornice truncated hip; photo street facade','Queue footprint 217m2 height 7.8 floors None score 50.0 front edge 1 (19deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
