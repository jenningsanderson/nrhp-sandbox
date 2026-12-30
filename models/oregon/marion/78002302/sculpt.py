#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002302 Reed Opera House and McCornack Block Addition, Salem -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1869-70 Reed Opera House Italianate brick 3-story 57x164ft + ell, Liberty 2 large bays+central entrance, Court 7 bays, 3 round-arch windows/bay upper, dentil belt courses, rusticated pilasters, solid brick parapet (pediment/cornice removed), McCornack addition; historic photos east/north
# Footprint-rooted on Overture GERS 9ec17e05-e5be-49bf-9d35-0c13729af53a (queue area 1074 m2, height None, floors 4, score 42.4). Front edge 6 (E, 13.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9ec17e05-e5be-49bf-9d35-0c13729af53a','version':1,
  'outline':[[-123.0389369,44.941116],[-123.0391496,44.9411664],[-123.0392489,44.9409679],[-123.0390017,44.9409067],[-123.0389829,44.9409493],[-123.0386181,44.9408532],[-123.0385907,44.940907],[-123.0385329,44.9410203],[-123.0388518,44.9410959],[-123.0389369,44.941116]]},
]
footprints.use(FOOTPRINTS, name='Reed Opera House and McCornack Block Addition')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='78002302'; AZ=-160; EAVE=12.6; TOTAL=13.6; FRONT=1
b=B(REF,wall=(0.66, 0.44, 0.34),roof=(0.4, 0.37, 0.34),trim=(0.86, 0.8, 0.7),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,5,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 0 L=17.7m floor0
panels(b,0,5,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 0 L=17.7m floor1
panels(b,0,5,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 0 L=17.7m floor2
panels(b,1,7,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 1 L=23.3m floor0
panels(b,1,7,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 1 L=23.3m floor1
panels(b,1,7,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 1 L=23.3m floor2
panels(b,2,6,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 2 L=20.6m floor0
panels(b,2,6,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 2 L=20.6m floor1
panels(b,2,6,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 2 L=20.6m floor2
panels(b,3,1,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 3 L=4.9m floor0
panels(b,3,1,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 3 L=4.9m floor1
panels(b,3,1,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 3 L=4.9m floor2
panels(b,4,9,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 4 L=30.6m floor0
panels(b,4,9,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 4 L=30.6m floor1
panels(b,4,9,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 4 L=30.6m floor2
panels(b,5,2,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 5 L=6.3m floor0
panels(b,5,2,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 5 L=6.3m floor1
panels(b,5,2,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 5 L=6.3m floor2
panels(b,6,3,0.25,3.60,w=1.7,arch=True,door_at=None)  # edge 6 L=13.3m floor0
panels(b,6,3,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 6 L=13.3m floor1
panels(b,6,3,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 6 L=13.3m floor2
panels(b,7,8,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 7 L=26.5m floor0
panels(b,7,8,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 7 L=26.5m floor1
panels(b,7,8,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 7 L=26.5m floor2
panels(b,8,2,0.25,3.60,w=1.7,arch=False,door_at=None)  # edge 8 L=7.1m floor0
panels(b,8,2,5.38,7.64,w=1.10,arch=True,door_at=None)  # edge 8 L=7.1m floor1
panels(b,8,2,9.58,11.84,w=1.10,arch=True,door_at=None)  # edge 8 L=7.1m floor2
# render1 fix: bay rhythm/bands too subtle; strengthened arches and belt courses
arch_front(b,FRONT,t=0.5,w=2.80,h0=0.15,h1=4.40)  # arched entry/opening
band2(b,12.05,12.55,'trim',off=0.18)  # cornice/belt course
band2(b,6.55,6.95,'trim',off=0.17)  # mid belt course
# independent review fix: front corrected east rear->Liberty St west facade, azimuth to Liberty/Court corner; upper windows made round-arched tripartite scale per Sec7/photos
finish(b,EAVE,TOTAL,['1869-70 Reed Opera House Italianate brick 3-story 57x164ft + ell, Liberty 2 large bays+central entrance, Court 7 bays, 3 round-arch windows/bay upper, dentil belt courses, rusticated pilasters, solid brick parapet (pediment/cornice removed), McCornack addition; historic photos east/north', 'Queue footprint 1074m2 height None floors 4 score 42.4 front edge 6 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
