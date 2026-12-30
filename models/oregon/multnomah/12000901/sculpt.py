#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000901 Sengstake Building, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1914 Sengstake 3-story+basement red-brick two-part commercial block 100x40ft, 8 bays west/3 south, cast-stone Tudor trim/spandrels, sheet-metal belt course+cornice, storefronts 5 west/2 south plate glass+transoms; embedded photo west/south
# Footprint-rooted on Overture GERS 5d1de850-70dd-4e50-8cfd-3c78a405e748 (queue area 408 m2, height 11.7, floors 3, score 45.0). Front edge 1 (W, 31.5 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'5d1de850-70dd-4e50-8cfd-3c78a405e748','version':1,
  'outline':[[-122.6772265,45.5255541],[-122.6773917,45.5255518],[-122.6773837,45.5252673],[-122.6772184,45.5252696],[-122.6772265,45.5255541]]},
]
footprints.use(FOOTPRINTS, name='Sengstake Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='12000901'; AZ=-60; EAVE=11.0; TOTAL=11.7; FRONT=1
b=B(REF,wall=(0.62, 0.32, 0.24),roof=(0.4, 0.38, 0.36),trim=(0.85, 0.82, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,4,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 0 L=12.9m floor0
panels(b,0,4,4.69,6.67,w=1.25,arch=False,door_at=None)  # edge 0 L=12.9m floor1
panels(b,0,4,8.36,10.34,w=1.25,arch=False,door_at=None)  # edge 0 L=12.9m floor2
panels(b,1,7,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 1 L=31.5m floor0
panels(b,1,7,4.69,6.67,w=1.25,arch=False,door_at=None)  # edge 1 L=31.5m floor1
panels(b,1,7,8.36,10.34,w=1.25,arch=False,door_at=None)  # edge 1 L=31.5m floor2
panels(b,2,4,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 2 L=12.9m floor0
panels(b,2,4,4.69,6.67,w=1.25,arch=False,door_at=None)  # edge 2 L=12.9m floor1
panels(b,2,4,8.36,10.34,w=1.25,arch=False,door_at=None)  # edge 2 L=12.9m floor2
panels(b,3,9,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 3 L=31.5m floor0
panels(b,3,9,4.69,6.67,w=1.25,arch=False,door_at=None)  # edge 3 L=31.5m floor1
panels(b,3,9,8.36,10.34,w=1.25,arch=False,door_at=None)  # edge 3 L=31.5m floor2
# render1 fix: belt course/cornice too subtle; strengthened bands and storefront
band2(b,10.45,10.95,'trim',off=0.18)  # cornice/belt course
band2(b,5.72,6.12,'trim',off=0.17); band2(b,3.85,4.15,'accent',off=0.55)  # storefront awning/sign band; band2(b,3.85,4.15,'accent',off=0.55)  # storefront awning/sign band  # mid belt course
# independent review fix: azimuth west/south corner; upper Tudor-arch bay windows widened, storefront awning/sign band added per embedded photos
finish(b,EAVE,TOTAL,['1914 Sengstake 3-story+basement red-brick two-part commercial block 100x40ft, 8 bays west/3 south, cast-stone Tudor trim/spandrels, sheet-metal belt course+cornice, storefronts 5 west/2 south plate glass+transoms; embedded photo west/south', 'Queue footprint 408m2 height 11.7 floors 3 score 45.0 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
