#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001717 Spring Valley Presbyterian Church, Zena -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Vernacular Classic Revival church rectangular, gable roof central belfry inset from facade, hewn sills on stones, weatherboard, lancet side windows; photo NE
# Footprint-rooted on Overture GERS e8294d35-dbf1-41ea-bec6-1a9176dd9c32 (queue area 175 m2, height None, floors None, score 40.0). Front edge 3 (88deg, 10.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e8294d35-dbf1-41ea-bec6-1a9176dd9c32','version':1,
  'outline':[[-123.1284169,45.0127865],[-123.1286284,45.0127812],[-123.1286237,45.012687],[-123.1284122,45.0126923],[-123.1284169,45.0127865]]},
]
footprints.use(FOOTPRINTS, name='Spring Valley Presbyterian Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='74001717'; AZ=67; EAVE=4.2; TOTAL=10.4; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.44, 0.4, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,7.6,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,5,1.2,3.4,w=1.25,arch=True,door_at=None)  # edge 0 L=16.7m floor0
panels(b,1,3,1.2,3.4,w=1.25,arch=True,door_at=None)  # edge 1 L=10.4m floor0
panels(b,2,5,1.2,3.4,w=1.25,arch=True,door_at=None)  # edge 2 L=16.7m floor0
panels(b,3,3,1.2,3.4,w=1.25,arch=True,door_at=1)  # edge 3 L=10.4m floor0
# bespoke features from nomination/photo: Vernacular Classic Revival church rectangular, gable roof central belfry inset from facade, hewn sills on stones, weatherboard, lancet side windows
turret(b,b.cx,b.cy+2.5,r=1.05,h=8.8,spire=1.6,n=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- porch_cols(b,FRONT,width_frac=0.3,h=2.7,depth=1.4,ncols=2)
porch_cols(b,FRONT,width_frac=0.3,h=2.7,depth=1.4,ncols=2)
# independent reviewer (tranche26, did not sculpt): glass belvedere slab replaced by square louvered belfry inset from facade (photo), total to belfry cap, azimuth to east gable front
finish(b,EAVE,TOTAL,['Vernacular Classic Revival church rectangular, gable roof central belfry inset from facade, hewn sills on stones, weatherboard, lancet side windows; photo NE','Queue footprint 175m2 height None floors None score 40.0 front edge 3 (88deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
