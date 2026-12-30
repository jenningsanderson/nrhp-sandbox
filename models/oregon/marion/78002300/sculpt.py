#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002300 McCully, David, House, Salem -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: Carpenter Gothic cottage, gabled ends, central gable pointed-arch double doors to porch deck, pierced horseshoe posts, 9/1 and 4/4 windows; photo east elevation
# Footprint-rooted on Overture GERS 4c79588b-db17-408b-9415-2ae023e94e61 (queue area 109 m2, height 5.737491130828857, floors None, score 54.3). Front edge 3 (E, 12.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4c79588b-db17-408b-9415-2ae023e94e61','version':2,
  'outline':[[-123.050291,44.9278395],[-123.0504001,44.9278426],[-123.0504066,44.9277284],[-123.0502975,44.9277253],[-123.050291,44.9278395]]},
]
footprints.use(FOOTPRINTS, name='McCully, David, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002300'; AZ=90; EAVE=5.2; TOTAL=8.2; FRONT=3
b=B(REF,wall=(0.36,0.46,0.56),roof=(0.35, 0.32, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.36,w=0.95,arch=False,door_at=None)  # edge 0 L=8.6m floor0
panels(b,0,3,3.45,4.85,w=0.95,arch=False,door_at=None)  # edge 0 L=8.6m floor1
panels(b,1,4,0.85,2.36,w=0.95,arch=False,door_at=None)  # edge 1 L=12.6m floor0
panels(b,1,4,3.45,4.85,w=0.95,arch=False,door_at=None)  # edge 1 L=12.6m floor1
panels(b,2,3,0.85,2.36,w=0.95,arch=False,door_at=None)  # edge 2 L=8.6m floor0
panels(b,2,3,3.45,4.85,w=0.95,arch=False,door_at=None)  # edge 2 L=8.6m floor1
panels(b,3,4,0.85,2.36,w=0.95,arch=False,door_at=2)  # edge 3 L=12.6m floor0
panels(b,3,4,3.45,4.85,w=0.95,arch=False,door_at=None)  # edge 3 L=12.6m floor1
# render1 fix: central gable/porch deck was underscaled; gablet and arched front enlarged
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.42,h=2.60,depth=1.8,ncols=4)
gablet(b,FRONT,t=0.5,w=3.20,h0=4.20,h=8.55)
arch_front(b,FRONT,t=0.5,w=2.20,h0=0.15,h1=4.60)
# Independent reviewer fix (tranche25, separate agent): wall colour to Sec7 Cape Hatteras blue/white trim; full-width porch slab narrowed to central porch+deck, oversize arched glass panel reduced to pointed-arch entry, north-end chimney added
chimney_at(b,-1.0,4.6,8.70,s=0.70)  # reviewer: 1910 north-end chimney (Sec7/photo)
bay(b,FRONT,t=0.5,w=3.0,depth=1.5,h0=2.62,h1=3.05,mat='trim')  # reviewer: upper porch deck/balcony rail band
finish(b,EAVE,TOTAL,['Carpenter Gothic cottage, gabled ends, central gable pointed-arch double doors to porch deck, pierced horseshoe posts, 9/1 and 4/4 windows; photo east elevation','Queue footprint 109m2 height 5.737491130828857 floors None score 54.3 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
