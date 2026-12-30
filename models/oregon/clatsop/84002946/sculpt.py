#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84002946 Astoria Fire House No. 2, Astoria -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1896 solid-brick brewery/fire house, main 42.5x59.5ft 43.5ft to parapet, flat roof, sheet-metal cornice, square-inset parapet, arched 11ft garage doorways with brick keys + centre door S, 6/6 sash, 1st brick-front wing E; photo S front two arched bays + wing
# Footprint-rooted on Overture GERS e469ae10-b8ae-4269-ac97-5d5c926285c8 (queue area 403 m2, height 6.698513031005859, floors None, score 45.0). Front edge 6 (S, 14.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e469ae10-b8ae-4269-ac97-5d5c926285c8','version':2,
  'outline':[[-123.8111033,46.190403],[-123.8110086,46.1904454],[-123.811111,46.190555],[-123.8112057,46.1905126],[-123.811227,46.1905353],[-123.8113841,46.1904649],[-123.8112488,46.1903203],[-123.8110917,46.1903906],[-123.8111033,46.190403]]},
]
footprints.use(FOOTPRINTS, name='Astoria Fire House No. 2')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84002946'; AZ=0; EAVE=12.6; TOTAL=13.3; FRONT=6
b=B(REF,wall=(0.55, 0.32, 0.26),roof=(0.3, 0.28, 0.27),trim=(0.78, 0.7, 0.6),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,3,0.85,3.03,w=0.95,arch=True,door_at=None)  # edge 0 L=8.7m floor0
panels(b,0,3,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 0 L=8.7m floor1
panels(b,0,3,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 0 L=8.7m floor2
panels(b,1,4,0.85,3.03,w=0.95,arch=True,door_at=None)  # edge 1 L=14.5m floor0
panels(b,1,4,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 1 L=14.5m floor1
panels(b,1,4,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 1 L=14.5m floor2
panels(b,2,3,0.85,3.03,w=0.95,arch=True,door_at=None)  # edge 2 L=8.7m floor0
panels(b,2,3,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 2 L=8.7m floor1
panels(b,2,3,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 2 L=8.7m floor2
panels(b,3,1,0.85,3.03,w=0.95,arch=True,door_at=None)  # edge 3 L=3.0m floor0
panels(b,3,1,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 3 L=3.0m floor1
panels(b,3,1,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 3 L=3.0m floor2
panels(b,4,4,0.85,3.03,w=0.95,arch=True,door_at=None)  # edge 4 L=14.4m floor0
panels(b,4,4,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 4 L=14.4m floor1
panels(b,4,4,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 4 L=14.4m floor2
panels(b,5,6,0.85,3.03,w=0.95,arch=True,door_at=None)  # edge 5 L=19.1m floor0
panels(b,5,6,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 5 L=19.1m floor1
panels(b,5,6,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 5 L=19.1m floor2
panels(b,6,4,0.85,3.03,w=0.95,arch=True,door_at=2)  # edge 6 L=14.4m floor0
panels(b,6,4,5.05,7.23,w=0.95,arch=False,door_at=None)  # edge 6 L=14.4m floor1
panels(b,6,4,9.25,11.43,w=0.95,arch=False,door_at=None)  # edge 6 L=14.4m floor2
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.30,w=3.0,h0=0.1,h1=3.9)
arch_front(b,FRONT,t=0.72,w=3.0,h0=0.1,h1=3.9)
band2(b,11.6,12.6,'trim',0.18)
band2(b,8.2,8.45,'trim',0.14)  # render1 fix: stringcourse between upper floors from photo
# Independent reviewer fix (tranche27, separate agent): garage arches reduced to photo scale, centre door and sign panel added; 1-storey east wing remains same-height in footprint extrusion (labelled gap)
arch_front(b,FRONT,t=0.5,w=1.3,h0=0.1,h1=3.2)  # reviewer: centre pedestrian door between garage bays (photo)
b.box('trim',0,-10.35,9.8,10.6,3.0,0.25)  # reviewer: FIRE STATION sign panel (photo)
finish(b,EAVE,TOTAL,['1896 solid-brick brewery/fire house, main 42.5x59.5ft 43.5ft to parapet, flat roof, sheet-metal cornice, square-inset parapet, arched 11ft garage doorways with brick keys + centre door S, 6/6 sash, 1st brick-front wing E; photo S front two arched bays + wing','Queue footprint 403m2 height 6.698513031005859 floors None score 45.0 front edge 6 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
