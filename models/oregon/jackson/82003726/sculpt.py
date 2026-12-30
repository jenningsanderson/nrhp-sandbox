#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003726 Fredenburg, Andrew J., House, Medford -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: 2st vernacular brick farmhouse 32x18ft main volume, gable/double-pitched roof, segmental-arch 1/1 sash, 2 interior brick chimneys, shed porch on stem; photo brick gable front
# Footprint-rooted on Overture GERS f38c370d-749d-4c21-b946-efa0dceef658 (queue area 218 m2, height 4.613570690155029, floors None, score 34.7). Front edge 3 (20.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f38c370d-749d-4c21-b946-efa0dceef658','version':3,
  'outline':[[-122.8738678,42.3226733],[-122.8738397,42.3226879],[-122.8737177,42.3227513],[-122.8737158,42.3227523],[-122.8737931,42.3228342],[-122.8737949,42.3228333],[-122.8739933,42.3227302],[-122.873941,42.3226748],[-122.8739261,42.3226825],[-122.8739011,42.322656],[-122.8738678,42.3226733]]},
]
footprints.use(FOOTPRINTS, name='Fredenburg, Andrew J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='82003726'; AZ=-175; EAVE=6.0; TOTAL=8.8; FRONT=3
b=B(REF,wall=(0.55, 0.3, 0.24),roof=(0.32, 0.28, 0.25),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=True)  # edge 0 L=2.8m floor0
panels(b,0,1,3.55,5.10,w=0.95,arch=True)  # edge 0 L=2.8m floor1
panels(b,1,4,0.85,2.40,w=0.95,arch=True)  # edge 1 L=12.2m floor0
panels(b,1,4,3.55,5.10,w=0.95,arch=True)  # edge 1 L=12.2m floor1
panels(b,2,3,0.85,2.40,w=0.95,arch=True)  # edge 2 L=11.1m floor0
panels(b,2,3,3.55,5.10,w=0.95,arch=True)  # edge 2 L=11.1m floor1
panels(b,3,6,0.85,2.40,w=1.15,arch=True,door_at=3)  # edge 3 L=20.1m floor0
panels(b,3,6,3.55,5.10,w=1.15,arch=True)  # edge 3 L=20.1m floor1
panels(b,4,2,0.85,2.40,w=0.95,arch=True)  # edge 4 L=7.5m floor0
panels(b,4,2,3.55,5.10,w=0.95,arch=True)  # edge 4 L=7.5m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=True)  # edge 6 L=3.6m floor0
panels(b,6,1,3.55,5.10,w=0.95,arch=True)  # edge 6 L=3.6m floor1
panels(b,7,1,0.85,2.40,w=0.95,arch=True)  # edge 7 L=3.3m floor0
panels(b,7,1,3.55,5.10,w=0.95,arch=True)  # edge 7 L=3.3m floor1
chimney_at(b,b.cx-3,b.cy,9.4); chimney_at(b,b.cx+3,b.cy,9.4)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised porch_cols feature(s) from Section 7/photo
porch_cols(b,FRONT,width_frac=0.4,h=2.6,depth=1.7,ncols=3)
# Independent reviewer fix (tranche29, separate agent): held confirmed; porch narrowed, azimuth to principal front
finish(b,EAVE,TOTAL,['2st vernacular brick farmhouse 32x18ft main volume, gable/double-pitched roof, segmental-arch 1/1 sash, 2 interior brick chimneys, shed porch on stem; photo brick gable front','Queue footprint 218m2 height 4.613570690155029 floors None score 34.7 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions, needs rematch'],materials=None,held=True,held_reason='Footprint 218m2 bbox23x20m vs 32x18ft (53m2) main volume+stem; merges rear garage/additions, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
