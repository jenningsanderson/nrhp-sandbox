#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003361 Cole, David, House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: c1890 Queen Anne 2.5st main 38x54ft + 3.5st utility, hipped cedar roof 3 gabled projections + octagonal corner tower, horizontal lower/shingle upper siding imbricated bands, N+E classically detailed open porch Tuscan columns pedimented gables, Palladian gable window; photo porch pediment + tower gable
# Footprint-rooted on Overture GERS d1e8064d-5677-49a7-9302-1e8642741bbd (queue area 244 m2, height 8.3, floors None, score 45.0). Front edge 5 (N, 5.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d1e8064d-5677-49a7-9302-1e8642741bbd','version':1,
  'outline':[[-122.6822377,45.5833883],[-122.6822378,45.5834236],[-122.6822774,45.5834236],[-122.6822774,45.5834554],[-122.6823217,45.5834554],[-122.6823569,45.5834553],[-122.6824318,45.5834553],[-122.6824317,45.5833986],[-122.6824429,45.5833986],[-122.6824428,45.5833481],[-122.6824175,45.5833481],[-122.6824173,45.5832759],[-122.6823428,45.583276],[-122.6823428,45.5832577],[-122.6822953,45.5832577],[-122.6822954,45.5832782],[-122.6822887,45.5832782],[-122.6822888,45.5833882],[-122.6822377,45.5833883]]},
]
footprints.use(FOOTPRINTS, name='Cole, David, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003361'; AZ=180; EAVE=7.2; TOTAL=11.4; FRONT=5
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,0,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 0 L=3.9m floor0
panels(b,0,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 0 L=3.9m floor1
panels(b,1,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 1 L=3.1m floor0
panels(b,1,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 1 L=3.1m floor1
panels(b,2,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 2 L=3.5m floor0
panels(b,2,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 2 L=3.5m floor1
panels(b,3,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 3 L=3.5m floor0
panels(b,3,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 3 L=3.5m floor1
panels(b,4,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 4 L=2.7m floor0
panels(b,4,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 4 L=2.7m floor1
panels(b,5,2,0.85,2.72,w=0.95,arch=False,door_at=1)  # edge 5 L=5.8m floor0
panels(b,5,2,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 5 L=5.8m floor1
panels(b,6,2,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 6 L=6.3m floor0
panels(b,6,2,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 6 L=6.3m floor1
panels(b,8,2,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 8 L=5.6m floor0
panels(b,8,2,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 8 L=5.6m floor1
panels(b,10,2,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 10 L=8.0m floor0
panels(b,10,2,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 10 L=8.0m floor1
panels(b,11,2,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 11 L=5.8m floor0
panels(b,11,2,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 11 L=5.8m floor1
panels(b,13,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 13 L=3.7m floor0
panels(b,13,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 13 L=3.7m floor1
panels(b,16,4,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 16 L=12.2m floor0
panels(b,16,4,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 16 L=12.2m floor1
panels(b,17,1,0.85,2.72,w=0.95,arch=False,door_at=None)  # edge 17 L=4.0m floor0
panels(b,17,1,4.45,6.32,w=0.95,arch=False,door_at=None)  # edge 17 L=4.0m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.98,h=3.2,depth=2.2,ncols=5)
turret(b,b.cx+5.5,b.cy+7.5,r=1.8,h=10.4,spire=2.8)
gablet(b,FRONT,t=0.5,w=3.2,h0=7.0,h=11.0)
band2(b,3.45,3.85,'trim',0.14)  # render1 fix: imbricated shingle band between stories
# Independent reviewer fix (tranche27, separate agent): octagonal tower raised/narrowed so body reads above eave, north porch widened, documented east porch added
porch_cols(b,16,width_frac=0.7,h=3.2,depth=1.9,ncols=4)  # reviewer: east elevation porch (Sec7 N+E porch)
finish(b,EAVE,TOTAL,['c1890 Queen Anne 2.5st main 38x54ft + 3.5st utility, hipped cedar roof 3 gabled projections + octagonal corner tower, horizontal lower/shingle upper siding imbricated bands, N+E classically detailed open porch Tuscan columns pedimented gables, Palladian gable window; photo porch pediment + tower gable','Queue footprint 244m2 height 8.3 floors None score 45.0 front edge 5 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
