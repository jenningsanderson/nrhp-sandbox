#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000055 Erickson--Larsen Ensemble, Astoria -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Erickson-Larsen ensemble: 1877 1.5st house gable roof wall gable N front small symmetrical porch + S kitchen T addition, and c1885 apartment house abutting Marine Dr, vernacular Italianate/Gothic weatherboard; photo house gable porch bay
# Footprint-rooted on Overture GERS 2f9919e8-486c-4aff-b9f1-836d589e36e8 (queue area 112 m2, height 6.133408546447754, floors None, score 45.0). Front edge 1 (N, 13.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2f9919e8-486c-4aff-b9f1-836d589e36e8','version':2,
  'outline':[[-123.8101379,46.190542],[-123.8102006,46.1906058],[-123.8103403,46.19054],[-123.8102776,46.1904763],[-123.8101379,46.190542]]},
]
footprints.use(FOOTPRINTS, name='Erickson--Larsen Ensemble')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000055'; AZ=180; EAVE=5.6; TOTAL=8.8; FRONT=1
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,3,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 0 L=8.5m floor0
panels(b,0,3,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 0 L=8.5m floor1
panels(b,1,4,0.85,2.31,w=0.95,arch=False,door_at=2)  # edge 1 L=13.0m floor0
panels(b,1,4,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 1 L=13.0m floor1
panels(b,2,3,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 2 L=8.5m floor0
panels(b,2,3,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 2 L=8.5m floor1
panels(b,3,4,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 3 L=13.0m floor0
panels(b,3,4,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 3 L=13.0m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.34,h=2.7,depth=1.6,ncols=3)
gablet(b,FRONT,t=0.5,w=2.8,h0=5.4,h=8.6)
bay(b,FRONT,t=0.82,w=2.0,depth=0.8,h0=0.3,h1=3.0)
chimney_at(b,-3.0,-1.0,9.4,s=0.7)  # render1 fix: brick chimney behind front gable
# Independent reviewer fix (tranche27, separate agent): held confirmed (two-building ensemble, single footprint); porch/bay/wall-gable reduced to photo scale
finish(b,EAVE,TOTAL,['Erickson-Larsen ensemble: 1877 1.5st house gable roof wall gable N front small symmetrical porch + S kitchen T addition, and c1885 apartment house abutting Marine Dr, vernacular Italianate/Gothic weatherboard; photo house gable porch bay','Queue footprint 112m2 height 6.133408546447754 floors None score 45.0 front edge 1 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint is only one/fragment and identity ambiguous vs photo; needs split/rematch'],materials=None,held=True,held_reason='Ensemble of two contributing buildings (1877 house + c1885 apartment); single 112m2 footprint is only one/fragment and identity ambiguous vs photo; needs split/rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
