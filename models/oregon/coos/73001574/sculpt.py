#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 73001574 Marshfield Sun Printing Plant, Coos Bay -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st plain frame Marshfield Sun 26x40ft truncated SE corner, drop siding, flat roof, 2-bay facade bracketed cornice, bay window off-center entry, full transom, brick flue; photo east front
# Footprint-rooted on Overture GERS a9e91871-e853-4168-9e66-956ab98f9cdd (queue area 100 m2, height 5.583117485046387, floors None, score 69.0). Front edge 4 (E, 5.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a9e91871-e853-4168-9e66-956ab98f9cdd','version':2,
  'outline':[[-124.2121394,43.3746129],[-124.2121807,43.3746448],[-124.2122985,43.3745645],[-124.2122296,43.3745111],[-124.2121473,43.3745672],[-124.2121394,43.3746129]]},
]
footprints.use(FOOTPRINTS, name='Marshfield Sun Printing Plant')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='73001574'; AZ=90; EAVE=6.8; TOTAL=7.6; FRONT=4
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=4.9m floor0
panels(b,0,1,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 0 L=4.9m floor1
panels(b,1,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=13.0m floor0
panels(b,1,4,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 1 L=13.0m floor1
panels(b,2,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=8.1m floor0
panels(b,2,2,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 2 L=8.1m floor1
panels(b,3,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor0
panels(b,3,3,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor1
panels(b,4,1,0.85,2.75,w=1.35,arch=False,door_at=0)  # edge 4 L=5.1m floor0
panels(b,4,1,4.25,6.15,w=0.95,arch=False,door_at=None)  # edge 4 L=5.1m floor1
# render1 fix: bay/transom storefront missing; bay, storefront and flue added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.65,w=2.2,depth=0.9,h0=0.3,h1=2.80)  # reviewer: ground-story bay window
bay(b,FRONT,t=0.5,w=4.20,depth=0.35,h0=2.60,h1=3.25,mat='glass')  # reviewer: full-width transom
band2(b,6.25,6.68,'trim',0.20)
band2(b,3.22,3.58,'accent',0.16)
chimney_at(b,2.21,-0.60,7.90,s=0.55)  # reviewer: brick flue
# Independent reviewer fix (tranche25, separate agent): bay lowered to ground-story bay, flue slimmed, floating awning removed, full-width transom, azimuth to east front
finish(b,EAVE,TOTAL,['2st plain frame Marshfield Sun 26x40ft truncated SE corner, drop siding, flat roof, 2-bay facade bracketed cornice, bay window off-center entry, full transom, brick flue; photo east front','Queue footprint 100m2 height 5.583117485046387 floors None score 69.0 front edge 4 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
