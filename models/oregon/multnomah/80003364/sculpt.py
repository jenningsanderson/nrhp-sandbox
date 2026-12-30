#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003364 Dooly, Frank E., House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Colonial Revival 2.5st 72.5x29.25ft ~35ft high, gable roof pedimented dormers, front 3 bays corner/intermediate Tuscan pilasters modillion eaves, lap siding painted white, S pavilion sleeping porch N solarium, brick chimneys; photo white formal front dormers shutters
# Footprint-rooted on Overture GERS 6689a885-1132-405b-9ee7-3836e634190e (queue area 231 m2, height 8.6, floors 3, score 45.0). Front edge 14 (E, 17.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6689a885-1132-405b-9ee7-3836e634190e','version':1,
  'outline':[[-122.7057356,45.5292945],[-122.7057351,45.5293171],[-122.7058521,45.5293168],[-122.7058519,45.5292394],[-122.7058588,45.5292393],[-122.705858,45.5291463],[-122.7058511,45.5291464],[-122.7058498,45.5291142],[-122.7058108,45.5291139],[-122.7058103,45.5291012],[-122.7057755,45.5291009],[-122.705776,45.5291136],[-122.7057328,45.5291135],[-122.7057324,45.5291409],[-122.7057227,45.5291411],[-122.7057231,45.5292948],[-122.7057356,45.5292945]]},
]
footprints.use(FOOTPRINTS, name='Dooly, Frank E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003364'; AZ=90; EAVE=7.4; TOTAL=11.0; FRONT=14
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.4, 0.38, 0.36),trim=(0.96, 0.94, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,1,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 0 L=2.5m floor0
panels(b,0,1,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 0 L=2.5m floor1
panels(b,1,3,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 1 L=9.1m floor0
panels(b,1,3,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 1 L=9.1m floor1
panels(b,2,3,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 2 L=8.6m floor0
panels(b,2,3,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 2 L=8.6m floor1
panels(b,4,3,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 4 L=10.3m floor0
panels(b,4,3,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 4 L=10.3m floor1
panels(b,6,1,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,7,1,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 7 L=3.0m floor0
panels(b,7,1,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 7 L=3.0m floor1
panels(b,9,1,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 9 L=2.7m floor0
panels(b,9,1,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 9 L=2.7m floor1
panels(b,11,1,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 11 L=3.4m floor0
panels(b,11,1,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 11 L=3.4m floor1
panels(b,12,1,0.85,2.77,w=0.95,arch=False,door_at=None)  # edge 12 L=3.0m floor0
panels(b,12,1,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 12 L=3.0m floor1
panels(b,14,5,0.85,2.77,w=0.95,arch=False,door_at=2)  # edge 14 L=17.0m floor0
panels(b,14,5,4.55,6.47,w=0.95,arch=False,door_at=None)  # edge 14 L=17.0m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
dormer(b,b.cx+2.2,b.cy-4.5,8.9,w=1.3,d=1.3,h=1.4,yaw=1.57)
dormer(b,b.cx+2.2,b.cy+4.5,8.9,w=1.3,d=1.3,h=1.4,yaw=1.57)
band2(b,6.9,7.35,'trim',0.18)
chimney_at(b,0.0,-7.5,11.6,s=0.95)  # render1 fix: north-end brick chimney pair mass
# Independent reviewer fix (tranche27, separate agent): three pedimented dormers added (absent in render2), second documented chimney added
gablet(b,FRONT,t=0.25,w=1.8,h0=7.2,h=9.8)  # reviewer: pedimented dormer (Sec7/photo)
gablet(b,FRONT,t=0.5,w=1.8,h0=7.2,h=9.8)  # reviewer: pedimented dormer (Sec7/photo)
gablet(b,FRONT,t=0.75,w=1.8,h0=7.2,h=9.8)  # reviewer: pedimented dormer (Sec7/photo)
chimney_at(b,0.0,4.0,11.4,s=0.8)  # reviewer: second brick chimney (Sec7)
finish(b,EAVE,TOTAL,['Colonial Revival 2.5st 72.5x29.25ft ~35ft high, gable roof pedimented dormers, front 3 bays corner/intermediate Tuscan pilasters modillion eaves, lap siding painted white, S pavilion sleeping porch N solarium, brick chimneys; photo white formal front dormers shutters','Queue footprint 231m2 height 8.6 floors 3 score 45.0 front edge 14 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
