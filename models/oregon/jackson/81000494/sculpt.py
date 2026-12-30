#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000494 West Side Feed and Sale Stable, Medford -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st commercial Italianate brick stable 40x70ft, southwest main facade, large arched wagon entry, segmental windows, corbelled cornice; historic photo front
# Footprint-rooted on Overture GERS a4268b6d-ef3a-4287-a7a2-972b172c4f41 (queue area 252 m2, height None, floors None, score 77.2). Front edge 0 (S, 21.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a4268b6d-ef3a-4287-a7a2-972b172c4f41','version':2,
  'outline':[[-122.8745148,42.3245634],[-122.8743059,42.3246735],[-122.8743891,42.3247612],[-122.8745986,42.3246518],[-122.8745148,42.3245634]]},
]
footprints.use(FOOTPRINTS, name='West Side Feed and Sale Stable')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000494'; AZ=35; EAVE=8.4; TOTAL=9.4; FRONT=0
b=B(REF,wall=(0.58, 0.36, 0.28),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,6,0.85,2.75,w=1.35,arch=False,door_at=3)  # edge 0 L=21.1m floor0
panels(b,0,6,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 0 L=21.1m floor1
panels(b,1,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=11.9m floor0
panels(b,1,3,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 1 L=11.9m floor1
panels(b,2,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=21.1m floor0
panels(b,2,6,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 2 L=21.1m floor1
panels(b,3,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=12.0m floor0
panels(b,3,4,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 3 L=12.0m floor1
# render1 fix: wagon arch missing; large arch front and cornice band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.5,w=3.20,h0=0.15,h1=3.60,mat='accent')  # reviewer: arched wagon entry
band2(b,7.85,8.28,'trim',0.20)
band2(b,4.02,4.38,'trim',0.16)
# reviewer: floating awning removed
# Independent reviewer fix (tranche25, separate agent): floating awning removed, wagon arch reduced to ground-story opening, sign/cornice band on main facade
bay(b,FRONT,t=0.5,w=6.00,depth=0.35,h0=6.20,h1=7.40,mat='accent')  # reviewer: painted sign panel (photo)
finish(b,EAVE,TOTAL,['2st commercial Italianate brick stable 40x70ft, southwest main facade, large arched wagon entry, segmental windows, corbelled cornice; historic photo front','Queue footprint 252m2 height None floors None score 77.2 front edge 0 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
