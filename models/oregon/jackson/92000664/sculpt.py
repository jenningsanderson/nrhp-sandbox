#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92000664 Sweeney, Dr. Charles T. and Mary, House, Medford -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st French Renaissance Sweeney house, asymmetrical mass, high hip roof clipped gables, bullseye dormers, brick/stucco, multilight casements; photo west front/south
# Footprint-rooted on Overture GERS 81e3ad6e-228f-422c-a8dc-99b039a61a4f (queue area 242 m2, height None, floors None, score 60.6). Front edge 2 (W, 12.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92000664'; AZ=305; EAVE=7.4; TOTAL=11.4; FRONT=2
b=B(REF,wall=(0.76, 0.68, 0.56),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=8.6m floor0
panels(b,0,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 0 L=8.6m floor1
panels(b,1,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=10.4m floor0
panels(b,1,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 1 L=10.4m floor1
panels(b,2,4,0.85,2.75,w=0.95,arch=False,door_at=2)  # edge 2 L=12.7m floor0
panels(b,2,4,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 2 L=12.7m floor1
panels(b,3,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=7.4m floor0
panels(b,3,2,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 3 L=7.4m floor1
panels(b,5,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 5 L=5.1m floor0
panels(b,5,1,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 5 L=5.1m floor1
panels(b,6,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 6 L=9.9m floor0
panels(b,6,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 6 L=9.9m floor1
panels(b,7,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 7 L=9.3m floor0
panels(b,7,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 7 L=9.3m floor1
panels(b,8,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 8 L=8.4m floor0
panels(b,8,2,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 8 L=8.4m floor1
panels(b,9,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 9 L=11.5m floor0
panels(b,9,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 9 L=11.5m floor1
# render1 fix: clipped gables/dormers missing; gablet, dormers, bay and chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
dormer(b,-7.03,-3.92,6.85,w=1.25,d=1.35,h=1.25,yaw=0.278)
dormer(b,-5.50,-9.27,6.85,w=1.25,d=1.35,h=1.25,yaw=0.278)
gablet(b,FRONT,t=0.5,w=3.60,h0=6.70,h=11.40)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=3.40)
chimney_at(b,-1.00,-2.00,12.10,s=0.90)  # reviewer: prominent central chimney, was floating at footprint edge
# Independent reviewer fix (tranche25, separate agent): DEMOTED by reviewer; chimney moved from floating edge to central corbelled position, bay lowered, clipped gable reduced
finish(b,EAVE,TOTAL,['2st French Renaissance Sweeney house, asymmetrical mass, high hip roof clipped gables, bullseye dormers, brick/stucco, multilight casements; photo west front/south','Queue footprint 242m2 height None floors None score 60.6 front edge 2 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 242m2 bbox about 21x26m contradicts nomination squarish 32x36ft house plus 8ft alcove (about 120m2); merges surrounding mass, needs rematch/split',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
