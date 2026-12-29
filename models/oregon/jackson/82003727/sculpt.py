#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003727 Wilkinson-Swem Building, Medford -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st commercial Eastlake brick Wilkinson-Swem, 20x140ft, narrow Main St facade, bay window above storefront; historic facade detail photo
# Footprint-rooted on Overture GERS 39085149-e838-4fff-9ef9-c8add91a3b1e (queue area 423 m2, height None, floors None, score 78.2). Front edge 0 (S, 15.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003727'; AZ=35; EAVE=8.0; TOTAL=9.0; FRONT=0
b=B(REF,wall=(0.6, 0.38, 0.3),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,5,0.85,2.75,w=1.35,arch=False,door_at=2)  # edge 0 L=15.6m floor0
panels(b,0,5,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 0 L=15.6m floor1
panels(b,1,8,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=25.9m floor0
panels(b,1,8,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 1 L=25.9m floor1
panels(b,2,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=5.0m floor0
panels(b,2,1,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 2 L=5.0m floor1
panels(b,4,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 4 L=6.4m floor0
panels(b,4,2,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 4 L=6.4m floor1
panels(b,6,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 6 L=4.3m floor0
panels(b,6,1,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 6 L=4.3m floor1
panels(b,7,8,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 7 L=26.5m floor0
panels(b,7,8,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 7 L=26.5m floor1
# render1 fix: upper bay/storefront added; merged held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.50,w=2.8,depth=1.3,h0=3.20,h1=6.80)  # reviewer: cantilevered oriel above storefront
bay(b,FRONT,t=0.5,w=7.00,depth=0.6,h0=0.20,h1=2.90,mat='glass')  # reviewer: storefront
band2(b,7.45,7.88,'trim',0.20)
band2(b,3.82,4.18,'accent',0.16)
# Independent reviewer fix (tranche25, separate agent): held confirmed; floating awning removed, oriel bay raised to upper facade above storefront
panels(b,FRONT,5,0.35,2.65,w=0.16,mat='trim')  # reviewer: storefront mullions over glazing
finish(b,EAVE,TOTAL,['2st commercial Eastlake brick Wilkinson-Swem, 20x140ft, narrow Main St facade, bay window above storefront; historic facade detail photo','Queue footprint 423m2 height None floors None score 78.2 front edge 0 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 423m2 bbox28x30m vs nomination 20x140ft (260m2); merges neighbouring Main St buildings, needs rematch'],materials=None,held=True,held_reason='Footprint 423m2 bbox28x30m vs nomination 20x140ft (260m2); merges neighbouring Main St buildings, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
