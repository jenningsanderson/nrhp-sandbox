#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002925 Glenview Orchard Ensemble, Phoenix -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Glenview Orchard principal English Arts-Crafts residence (ensemble with foreman house/barn/reservoir sheds), landscaped terraces, steep gables multi-pane windows stone/granite features; aerial photo white gabled residence in orchard grounds
# Footprint-rooted on Overture GERS 3961d386-1b16-44cd-9e0b-8b5bf81e8051 (queue area 227 m2, height None, floors None, score 45.0). Front edge 1 (N, 8.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3961d386-1b16-44cd-9e0b-8b5bf81e8051','version':1,
  'outline':[[-122.8709637,42.2791637],[-122.8709608,42.2791821],[-122.8710614,42.2791909],[-122.8710644,42.2791718],[-122.8711671,42.2791807],[-122.8711815,42.2790898],[-122.870988,42.2790729],[-122.8709823,42.2791088],[-122.8708943,42.2791011],[-122.8708855,42.2791569],[-122.8709637,42.2791637]]},
]
footprints.use(FOOTPRINTS, name='Glenview Orchard Ensemble')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86002925'; AZ=180; EAVE=5.6; TOTAL=9.0; FRONT=1
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,1,2,0.85,2.31,w=0.95,arch=False,door_at=1)  # edge 1 L=8.3m floor0
panels(b,1,2,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 1 L=8.3m floor1
panels(b,3,3,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 3 L=8.5m floor0
panels(b,3,3,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 3 L=8.5m floor1
panels(b,4,3,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 4 L=10.1m floor0
panels(b,4,3,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 4 L=10.1m floor1
panels(b,5,5,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 5 L=16.0m floor0
panels(b,5,5,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 5 L=16.0m floor1
panels(b,6,1,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 6 L=4.0m floor0
panels(b,6,1,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 6 L=4.0m floor1
panels(b,7,2,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 7 L=7.3m floor0
panels(b,7,2,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 7 L=7.3m floor1
panels(b,8,2,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 8 L=6.2m floor0
panels(b,8,2,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 8 L=6.2m floor1
panels(b,9,2,0.85,2.31,w=0.95,arch=False,door_at=None)  # edge 9 L=6.5m floor0
panels(b,9,2,3.65,5.11,w=0.95,arch=False,door_at=None)  # edge 9 L=6.5m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.42,h=2.8,depth=1.8,ncols=4)
gablet(b,FRONT,t=0.4,w=3.8,h0=5.4,h=8.8)
band2(b,0.0,0.65,'stone',0.14)
chimney_at(b,4.5,-1.0,10.0,s=0.95)  # render1 fix: masonry chimney
# Independent reviewer fix (tranche27, separate agent): wall whitened to aerial/photo, porch narrowed, gable enlarged, dormer added
gablet(b,FRONT,t=0.72,w=2.0,h0=5.6,h=8.2)  # reviewer: dormer from 1927-28 wing/dormer addition (Sec7/photo)
finish(b,EAVE,TOTAL,['Glenview Orchard principal English Arts-Crafts residence (ensemble with foreman house/barn/reservoir sheds), landscaped terraces, steep gables multi-pane windows stone/granite features; aerial photo white gabled residence in orchard grounds','Queue footprint 227m2 height None floors None score 45.0 front edge 1 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
