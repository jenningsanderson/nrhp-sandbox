#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 07000555 J.C. Penney Building, Newberg -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st Commercial J.C. Penney 40x104ft, brick facade cream belt courses, medallions, salmon cornice, large storefront, parapet sloping roof; photo north front
# Footprint-rooted on Overture GERS d94377b8-dbd5-4610-a8eb-f70f637b3482 (queue area 393 m2, height None, floors None, score 77.8). Front edge 0 (N, 12.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d94377b8-dbd5-4610-a8eb-f70f637b3482','version':3,
  'outline':[[-122.974098,45.3001983],[-122.9742586,45.3001993],[-122.9742621,45.2999181],[-122.9741015,45.2999171],[-122.974098,45.3001983]]},
]
footprints.use(FOOTPRINTS, name='J.C. Penney Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='07000555'; AZ=180; EAVE=6.2; TOTAL=7.2; FRONT=0
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.45, 0.42, 0.38),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,4,0.85,2.65,w=1.35,arch=False,door_at=2)  # edge 0 L=12.6m floor0
panels(b,0,4,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 0 L=12.6m floor1
panels(b,1,9,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 1 L=31.1m floor0
panels(b,1,9,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 1 L=31.1m floor1
panels(b,2,4,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 2 L=12.6m floor0
panels(b,2,4,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 2 L=12.6m floor1
panels(b,3,9,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 3 L=31.1m floor0
panels(b,3,9,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 3 L=31.1m floor1
# render1 fix: decorative belt courses missing; bands and storefront added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=9.50,depth=0.6,h0=0.20,h1=2.90,mat='glass')  # reviewer: large retail storefront
band2(b,5.65,6.08,'trim',0.20)
band2(b,2.92,3.28,'accent',0.16)
# Independent reviewer fix (tranche25, separate agent): azimuth to north facade, salmon cornice band, large storefront glazing, floating awning removed
b.colors['accent']=(0.78,0.48,0.38)
band2(b,5.90,6.25,'accent',0.22)  # reviewer: salmon cornice (Sec7)
panels(b,FRONT,5,0.35,2.65,w=0.16,mat='trim')  # reviewer: storefront mullions over glazing
finish(b,EAVE,TOTAL,['1.5st Commercial J.C. Penney 40x104ft, brick facade cream belt courses, medallions, salmon cornice, large storefront, parapet sloping roof; photo north front','Queue footprint 393m2 height None floors None score 77.8 front edge 0 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
