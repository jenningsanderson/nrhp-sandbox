#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89001861 Klamath Falls City Hall, Klamath Falls -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Klamath Falls City Hall Beaux Arts 2-story+daylight basement buff pressed brick 54x74ft rectangular flat roof, 4 bays pilastered columns, recessed entry pair fluted Ionic columns, balcony above entry, brick parapet dentil cornice medallion frieze, cupola removed c.1950 (not modelled); photos east/south/west
# Footprint-rooted on Overture GERS 1487ee28-85d8-45d5-ab5c-1492d38a9771 (queue area 398 m2, height 6.797565460205078, floors None, score 37.3). Front edge 0 (E, 17.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1487ee28-85d8-45d5-ab5c-1492d38a9771','version':2,
  'outline':[[-121.782049,42.222872],[-121.78192,42.222992],[-121.782142,42.223122],[-121.782271,42.223002],[-121.782049,42.222872]]},
]
footprints.use(FOOTPRINTS, name='Klamath Falls City Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='89001861'; AZ=55; EAVE=9.0; TOTAL=10.2; FRONT=0
b=B(REF,wall=(0.78, 0.64, 0.48),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.87, 0.8),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,5,1.26,3.69,w=0.95,arch=False,door_at=2)  # edge 0 L=17.0m floor0
panels(b,0,5,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 0 L=17.0m floor1
panels(b,1,7,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 1 L=23.3m floor0
panels(b,1,7,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 1 L=23.3m floor1
panels(b,2,5,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 2 L=17.0m floor0
panels(b,2,5,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 2 L=17.0m floor1
panels(b,3,7,1.26,3.69,w=0.95,arch=False,door_at=None)  # edge 3 L=23.3m floor0
panels(b,3,7,5.76,8.19,w=0.95,arch=False,door_at=None)  # edge 3 L=23.3m floor1
# render1 fix: Ionic portico underscaled; enlarged porch columns/balcony
porch_cols(b,FRONT,width_frac=0.34,h=6.40,depth=1.50,ncols=2)
bay(b,FRONT,t=0.5,w=3.58,depth=1.4,h0=4.32,h1=4.77,mat='trim')  # balcony rail band
band2(b,8.45,8.95,'trim',off=0.18)  # cornice/belt course
# independent review fix: azimuth to SE/east facade; wide porch slab replaced by recessed entry with pair of tall Ionic columns, balcony band above entry retained, cupola correctly absent
finish(b,EAVE,TOTAL,['Klamath Falls City Hall Beaux Arts 2-story+daylight basement buff pressed brick 54x74ft rectangular flat roof, 4 bays pilastered columns, recessed entry pair fluted Ionic columns, balcony above entry, brick parapet dentil cornice medallion frieze, cupola removed c.1950 (not modelled); photos east/south/west', 'Queue footprint 398m2 height 6.797565460205078 floors None score 37.3 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
