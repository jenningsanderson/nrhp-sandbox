#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002151 First Baptist Church, Dayton -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Wood church with steeple + single-story annex 28x50ft shiplap gable, raised porch deck/stair, lancet windows; photo S/E steeple front
# Footprint-rooted on Overture GERS ec9c3723-8ded-4e92-a8bc-e42b5991381f (queue area 143 m2, height 3.7803521156311035, floors None, score 34.8). Front edge 3 (154deg, 10.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ec9c3723-8ded-4e92-a8bc-e42b5991381f','version':4,
  'outline':[[-123.0766075,45.2215654],[-123.0766857,45.2216808],[-123.0768015,45.2216418],[-123.0767233,45.2215264],[-123.0766075,45.2215654]]},
]
footprints.use(FOOTPRINTS, name='First Baptist Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='79002151'; AZ=0; EAVE=4.6; TOTAL=13.8; FRONT=3
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,7.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,4,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 0 L=14.2m floor0
panels(b,1,3,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 1 L=10.1m floor0
panels(b,2,4,1.3,3.6,w=1.25,arch=True,door_at=None)  # edge 2 L=14.2m floor0
panels(b,3,3,1.3,3.6,w=1.25,arch=True,door_at=1)  # edge 3 L=10.1m floor0
# bespoke features from nomination/photo: Wood church with steeple + single-story annex 28x50ft shiplap gable, raised porch deck/stair, lancet windows
_a,_c=b.edges()[FRONT]; turret(b,(_a[0]+_c[0])/2,(_a[1]+_c[1])/2,r=1.45,h=8.6,spire=5.2,n=8)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- porch_cols(b,FRONT,width_frac=0.4,h=2.7,depth=1.5,ncols=3)
porch_cols(b,FRONT,width_frac=0.4,h=2.7,depth=1.5,ncols=3)
# independent reviewer (tranche26, did not sculpt): steeple moved to front facade centre (photo), total corrected to steeple 13.8m (was 7.8), azimuth to south/east front
finish(b,EAVE,TOTAL,['Wood church with steeple + single-story annex 28x50ft shiplap gable, raised porch deck/stair, lancet windows; photo S/E steeple front','Queue footprint 143m2 height 3.7803521156311035 floors None score 34.8 front edge 3 (154deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
