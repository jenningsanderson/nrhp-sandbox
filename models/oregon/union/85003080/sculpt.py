#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85003080 Foley Building, La Grande -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: Foley Building white-brick Renaissance Commercial, U-plan light court, 5st south / 3st west / 2st east wings, rusticated base, elliptical-arch paired windows, cornice; photo south facade
# Footprint-rooted on Overture GERS 4b7901aa-cb39-4d7d-97c2-002fb74081e3 (queue area 306 m2, height None, floors 5, score 71.3). Front edge 3 (S, 33.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4b7901aa-cb39-4d7d-97c2-002fb74081e3','version':1,
  'outline':[[-118.0953036,45.3296894],[-118.0953908,45.3297436],[-118.0956744,45.3295178],[-118.0955872,45.3294637],[-118.0953036,45.3296894]]},
]
footprints.use(FOOTPRINTS, name='Foley Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='85003080'; AZ=35; EAVE=17.0; TOTAL=18.2; FRONT=3
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.45, 0.42, 0.38),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=9.1m floor0
panels(b,0,3,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 0 L=9.1m floor1
panels(b,0,3,7.65,9.55,w=0.95,arch=False,door_at=None)  # edge 0 L=9.1m floor2
panels(b,0,3,11.05,12.95,w=0.95,arch=False,door_at=None)  # edge 0 L=9.1m floor3
panels(b,0,3,14.45,16.35,w=0.95,arch=True,door_at=None)  # edge 0 L=9.1m floor4
panels(b,1,10,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=33.4m floor0
panels(b,1,10,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 1 L=33.4m floor1
panels(b,1,10,7.65,9.55,w=0.95,arch=False,door_at=None)  # edge 1 L=33.4m floor2
panels(b,1,10,11.05,12.95,w=0.95,arch=False,door_at=None)  # edge 1 L=33.4m floor3
panels(b,1,10,14.45,16.35,w=0.95,arch=True,door_at=None)  # edge 1 L=33.4m floor4
panels(b,2,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=9.1m floor0
panels(b,2,3,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 2 L=9.1m floor1
panels(b,2,3,7.65,9.55,w=0.95,arch=False,door_at=None)  # edge 2 L=9.1m floor2
panels(b,2,3,11.05,12.95,w=0.95,arch=False,door_at=None)  # edge 2 L=9.1m floor3
panels(b,2,3,14.45,16.35,w=0.95,arch=True,door_at=None)  # edge 2 L=9.1m floor4
panels(b,3,10,0.85,2.75,w=1.35,arch=False,door_at=5)  # edge 3 L=33.4m floor0
panels(b,3,10,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 3 L=33.4m floor1
panels(b,3,10,7.65,9.55,w=0.95,arch=False,door_at=None)  # edge 3 L=33.4m floor2
panels(b,3,10,11.05,12.95,w=0.95,arch=False,door_at=None)  # edge 3 L=33.4m floor3
panels(b,3,10,14.45,16.35,w=0.95,arch=True,door_at=None)  # edge 3 L=33.4m floor4
# render1 fix: arched windows/bands added; U-plan held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.5,w=3.00,h0=0.15,h1=3.80)  # reviewer: elliptical-arch entry
band2(b,16.45,16.88,'trim',0.20)
band2(b,3.22,3.58,'accent',0.16)
# reviewer: floating awning removed
# Independent reviewer fix (tranche25, separate agent): held confirmed; floating awning + oversize arch removed, elliptical storefront arch + cornice band
band2(b,13.60,14.20,'trim',0.20)  # reviewer: articulated cornice below top story
finish(b,EAVE,TOTAL,['Foley Building white-brick Renaissance Commercial, U-plan light court, 5st south / 3st west / 2st east wings, rusticated base, elliptical-arch paired windows, cornice; photo south facade','Queue footprint 306m2 height None floors 5 score 71.3 front edge 3 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing heights; partial wing mass needs rematch'],materials=None,held=True,held_reason='Footprint 306m2 rectangle does not carry nomination U-plan light court or 5/3/2-story wing heights; partial wing mass needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
