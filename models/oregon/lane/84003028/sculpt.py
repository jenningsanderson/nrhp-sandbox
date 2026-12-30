#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003028 Shelton--McMurphey House and Grounds, Eugene -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st+attic Queen Anne Shelton-McMurphey, irregular plan, overhanging gables dormers hips flat deck, large circular/octagonal tower spire, ornate open porch, bracketed cornices; historic SW photo
# Footprint-rooted on Overture GERS ec4f79ac-64b7-4f9d-a68a-0e802ca9179d (queue area 206 m2, height 5.5098772048950195, floors 3, score 65.0). Front edge 7 (S, 5.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ec4f79ac-64b7-4f9d-a68a-0e802ca9179d','version':2,
  'outline':[[-123.0920188,44.0564892],[-123.092177,44.0564901],[-123.0921772,44.0564667],[-123.0922492,44.0564671],[-123.0922498,44.0564103],[-123.0922038,44.0564101],[-123.0922044,44.0563552],[-123.092146,44.0563549],[-123.0920741,44.0563545],[-123.0920734,44.0564231],[-123.0920195,44.0564228],[-123.0920188,44.0564892]]},
]
footprints.use(FOOTPRINTS, name='Shelton--McMurphey House and Grounds')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84003028'; AZ=0; EAVE=7.6; TOTAL=12.4; FRONT=7
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.32, 0.3, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,4,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 0 L=12.7m floor0
panels(b,0,4,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 0 L=12.7m floor1
panels(b,0,4,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 0 L=12.7m floor2
panels(b,2,2,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,2,2,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor2
panels(b,3,2,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 3 L=6.3m floor0
panels(b,3,2,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 3 L=6.3m floor1
panels(b,3,2,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 3 L=6.3m floor2
panels(b,4,1,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 4 L=3.7m floor0
panels(b,4,1,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 4 L=3.7m floor1
panels(b,4,1,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 4 L=3.7m floor2
panels(b,5,2,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor1
panels(b,5,2,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor2
panels(b,6,1,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 6 L=4.7m floor0
panels(b,6,1,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 6 L=4.7m floor1
panels(b,6,1,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 6 L=4.7m floor2
panels(b,7,2,0.85,2.32,w=0.95,arch=False,door_at=1)  # edge 7 L=5.8m floor0
panels(b,7,2,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor1
panels(b,7,2,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor2
panels(b,8,2,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 8 L=7.6m floor0
panels(b,8,2,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 8 L=7.6m floor1
panels(b,8,2,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 8 L=7.6m floor2
panels(b,9,1,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 9 L=4.3m floor0
panels(b,9,1,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 9 L=4.3m floor1
panels(b,9,1,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 9 L=4.3m floor2
panels(b,10,2,0.85,2.32,w=0.95,arch=False,door_at=None)  # edge 10 L=7.3m floor0
panels(b,10,2,3.38,4.85,w=0.95,arch=False,door_at=None)  # edge 10 L=7.3m floor1
panels(b,10,2,5.92,7.25,w=0.95,arch=False,door_at=None)  # edge 10 L=7.3m floor2
# render1 fix: tower spire missing; turret, porch and gablet added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
turret(b,4.01,-8.09,r=1.70,h=10.80,spire=6.00,n=8)  # reviewer: large circular tower + spire
porch_cols(b,FRONT,width_frac=0.62,h=3.00,depth=2.0,ncols=5)
gablet(b,FRONT,t=0.5,w=2.40,h0=6.90,h=12.40)
dormer(b,0.70,-5.47,7.05,w=1.25,d=1.35,h=1.25,yaw=1.563)
dormer(b,3.23,-5.49,7.05,w=1.25,d=1.35,h=1.25,yaw=1.563)
# Independent reviewer fix (tranche25, separate agent): circular tower raised/steepened spire, porch narrowed, gable reduced, azimuth to south front
finish(b,EAVE,TOTAL,['2st+attic Queen Anne Shelton-McMurphey, irregular plan, overhanging gables dormers hips flat deck, large circular/octagonal tower spire, ornate open porch, bracketed cornices; historic SW photo','Queue footprint 206m2 height 5.5098772048950195 floors 3 score 65.0 front edge 7 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
