#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002059 U.S. Post Office, Roseburg -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1916 U.S. Post Office 2 stories+basement flat roof, cream face brick Flemish bond, sandstone/granite trim, 5-bay south facade tall stilted-arch windows, pilasters Roman Doric capitals, denticulated cornice, parapet balustrade; photos south/east
# Footprint-rooted on Overture GERS 3efbdfd9-84da-421f-bc2f-d59bec1c5c16 (queue area 566 m2, height 6.740275859832764, floors None, score 45.0). Front edge 0 (S, 27.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3efbdfd9-84da-421f-bc2f-d59bec1c5c16','version':2,
  'outline':[[-123.3464866,43.2086959],[-123.3461855,43.2085803],[-123.3460676,43.2087433],[-123.3463688,43.208859],[-123.3464866,43.2086959]]},
]
footprints.use(FOOTPRINTS, name='U.S. Post Office')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='79002059'; AZ=-30; EAVE=8.6; TOTAL=9.6; FRONT=0
b=B(REF,wall=(0.86, 0.8, 0.68),roof=(0.45, 0.42, 0.38),trim=(0.92, 0.9, 0.84),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,8,1.20,3.90,w=1.15,arch=True,door_at=4)  # edge 0 L=27.6m floor0
panels(b,0,8,5.50,7.83,w=0.95,arch=False,door_at=None)  # edge 0 L=27.6m floor1
panels(b,1,6,1.20,3.53,w=0.95,arch=False,door_at=None)  # edge 1 L=20.4m floor0
panels(b,1,6,5.50,7.83,w=0.95,arch=False,door_at=None)  # edge 1 L=20.4m floor1
panels(b,2,8,1.20,3.53,w=0.95,arch=False,door_at=None)  # edge 2 L=27.6m floor0
panels(b,2,8,5.50,7.83,w=0.95,arch=False,door_at=None)  # edge 2 L=27.6m floor1
panels(b,3,6,1.20,3.53,w=0.95,arch=False,door_at=None)  # edge 3 L=20.4m floor0
panels(b,3,6,5.50,7.83,w=0.95,arch=False,door_at=None)  # edge 3 L=20.4m floor1
# render1 fix: arched openings/cornice too subtle; enlarged arch front and bands
arch_front(b,FRONT,t=0.5,w=2.60,h0=0.15,h1=4.90)  # arched entry/opening
band2(b,8.05,8.55,'trim',off=0.18)  # cornice/belt course
band2(b,4.47,4.87,'trim',off=0.17)  # mid belt course
# independent review fix: azimuth to south Cass Ave facade (render2 showed rear/side); central arched entry narrowed/tallened, south 5-bay stilted-arch windows made arched and wider
finish(b,EAVE,TOTAL,['1916 U.S. Post Office 2 stories+basement flat roof, cream face brick Flemish bond, sandstone/granite trim, 5-bay south facade tall stilted-arch windows, pilasters Roman Doric capitals, denticulated cornice, parapet balustrade; photos south/east', 'Queue footprint 566m2 height 6.740275859832764 floors None score 45.0 front edge 0 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
