#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001701 Methodist Mission Parsonage, Salem -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1841 Methodist Mission Parsonage 24x32ft 2st 24ft high horizontal plank walls lap siding, gable 6/12 molded cornice overhanging eaves, formal two doors flanked sash + four above, single-storey porch, eccentric chimney; photo white 2st porch house
# Footprint-rooted on Overture GERS b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1 (queue area 1140 m2, height 6.45662260055542, floors 3, score 45.0). Front edge 1 (S, 45.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b86785b9-b5d7-4f64-a8d1-ce2aaeaa4db1','version':2,
  'outline':[[-123.0272303,44.9345927],[-123.0273308,44.9343791],[-123.0267904,44.9342357],[-123.0266884,44.9344503],[-123.0270021,44.9345319],[-123.0272303,44.9345927]]},
]
footprints.use(FOOTPRINTS, name='Methodist Mission Parsonage')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='74001701'; AZ=0; EAVE=6.0; TOTAL=8.6; FRONT=1
b=B(REF,wall=(0.9, 0.88, 0.83),roof=(0.42, 0.38, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,7,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 0 L=24.9m floor0
panels(b,0,7,3.85,5.41,w=0.95,arch=False,door_at=None)  # edge 0 L=24.9m floor1
panels(b,1,9,0.85,2.41,w=1.25,arch=False,door_at=4)  # edge 1 L=45.4m floor0
panels(b,1,9,3.85,5.41,w=1.25,arch=False,door_at=None)  # edge 1 L=45.4m floor1
panels(b,2,7,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 2 L=25.0m floor0
panels(b,2,7,3.85,5.41,w=0.95,arch=False,door_at=None)  # edge 2 L=25.0m floor1
panels(b,3,8,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 3 L=26.3m floor0
panels(b,3,8,3.85,5.41,w=0.95,arch=False,door_at=None)  # edge 3 L=26.3m floor1
panels(b,4,6,0.85,2.41,w=0.95,arch=False,door_at=None)  # edge 4 L=19.2m floor0
panels(b,4,6,3.85,5.41,w=0.95,arch=False,door_at=None)  # edge 4 L=19.2m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.6,h=2.9,depth=1.8,ncols=5)
chimney_at(b,2.0,0.0,9.0,s=0.7)
band2(b,5.65,5.95,'trim',0.16)
band2(b,0.0,0.5,'stone',0.10)  # render1 fix: foundation plinth
# Independent reviewer fix (tranche27, separate agent): held confirmed (shared Thomas Kay packet, packet owner); white-painted wall, single-storey porch narrowed
finish(b,EAVE,TOTAL,['1841 Methodist Mission Parsonage 24x32ft 2st 24ft high horizontal plank walls lap siding, gable 6/12 molded cornice overhanging eaves, formal two doors flanked sash + four above, single-storey porch, eccentric chimney; photo white 2st porch house','Queue footprint 1140m2 height 6.45662260055542 floors 3 score 45.0 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 1140m2 merged Thomas Kay complex same GERS as Boon/Lee; nomination parsonage 24x32ft (71m2); needs footprint split/rematch'],materials=None,held=True,held_reason='Footprint 1140m2 merged Thomas Kay complex same GERS as Boon/Lee; nomination parsonage 24x32ft (71m2); needs footprint split/rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
