#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003734 Quackenbush Hardware Store, Eugene -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story red-brick hardware store + concrete-block rear warehouse, flat roof parapet, ribbon upper windows, large display windows striped awning, recessed entry angled displays; photo front
# Footprint-rooted on Overture GERS 637b8976-752b-4ceb-b407-263cbece3058 (queue area 595 m2, height 6.723823547363281, floors 2, score 51.7). Front edge 2 (356deg, 15.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'637b8976-752b-4ceb-b407-263cbece3058','version':2,
  'outline':[[-123.0902409,44.0494922],[-123.0902162,44.0494921],[-123.0902146,44.049824],[-123.0904137,44.0498242],[-123.0904149,44.0494922],[-123.0902986,44.0494922],[-123.0902986,44.0494768],[-123.090241,44.0494768],[-123.0902409,44.0494922]]},
]
footprints.use(FOOTPRINTS, name='Quackenbush Hardware Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='82003734'; AZ=155; EAVE=6.8; TOTAL=7.4; FRONT=2
b=B(REF,wall=(0.52, 0.3, 0.24),roof=(0.36, 0.34, 0.32),trim=(0.84, 0.8, 0.72),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,1,11,0.5,2.8,w=1.1,arch=False,door_at=None)  # edge 1 L=36.7m floor0
panels(b,1,11,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 1 L=36.7m floor1
panels(b,2,5,0.5,2.8,w=0.95,arch=False,door_at=2)  # edge 2 L=15.9m floor0
panels(b,2,5,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 2 L=15.9m floor1
panels(b,3,11,0.5,2.8,w=1.1,arch=False,door_at=None)  # edge 3 L=36.7m floor0
panels(b,3,11,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 3 L=36.7m floor1
panels(b,4,3,0.5,2.8,w=0.95,arch=False,door_at=None)  # edge 4 L=9.3m floor0
panels(b,4,3,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 4 L=9.3m floor1
panels(b,6,1,0.5,2.8,w=0.95,arch=False,door_at=None)  # edge 6 L=4.6m floor0
panels(b,6,1,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 6 L=4.6m floor1
# bespoke features from nomination/photo: 2-story red-brick hardware store + concrete-block rear warehouse, flat roof parapet, ribbon upper windows, large display windows striped awning, recessed entry angled displays
bay(b,FRONT,t=0.5,w=13.5,depth=1.5,h0=3.05,h1=3.35,mat='accent')
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- band2(b,3.4,3.9,'trim',0.16)
band2(b,3.4,3.9,'trim',0.16)
# independent reviewer (tranche26, did not sculpt): columned porch replaced by striped awning slab + display windows per photo, azimuth to north storefront
panels(b,FRONT,3,0.35,2.9,w=3.6,arch=False,door_at=1)  # large display windows, recessed entry
finish(b,EAVE,TOTAL,['2-story red-brick hardware store + concrete-block rear warehouse, flat roof parapet, ribbon upper windows, large display windows striped awning, recessed entry angled displays; photo front','Queue footprint 595m2 height 6.723823547363281 floors 2 score 51.7 front edge 2 (356deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
