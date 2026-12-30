#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 75001582 Willis, Judge William R., House, Roseburg -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st Bracketed Villa Willis house, main 29x39ft + library/kitchen ells, 2st bay windows, flat porch ornamental railing, low-medium gables pediment over bay; historic NE photo
# Footprint-rooted on Overture GERS a2992bba-9016-490c-b2a4-e378a850c8c1 (queue area 1503 m2, height 5.139932632446289, floors None, score 68.3). Front edge 2 (E, 50.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a2992bba-9016-490c-b2a4-e378a850c8c1','version':2,
  'outline':[[-123.3467135,43.2083471],[-123.3470077,43.2079495],[-123.3466805,43.2078221],[-123.3463895,43.2082226],[-123.3465192,43.2082716],[-123.3467135,43.2083471]]},
]
footprints.use(FOOTPRINTS, name='Willis, Judge William R., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='75001582'; AZ=125; EAVE=7.2; TOTAL=10.0; FRONT=2
b=B(REF,wall=(0.84, 0.8, 0.7),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,11,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=50.0m floor0
panels(b,0,11,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 0 L=50.0m floor1
panels(b,1,9,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=30.1m floor0
panels(b,1,9,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 1 L=30.1m floor1
panels(b,2,11,0.85,2.75,w=0.95,arch=False,door_at=5)  # edge 2 L=50.2m floor0
panels(b,2,11,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 2 L=50.2m floor1
panels(b,3,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=11.8m floor0
panels(b,3,3,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 3 L=11.8m floor1
panels(b,4,5,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 4 L=17.8m floor0
panels(b,4,5,4.45,6.35,w=0.95,arch=False,door_at=None)  # edge 4 L=17.8m floor1
# render1 fix: bay/porch/gablet added; huge-footprint held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.50,h=2.90,depth=1.9,ncols=4)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=6.60)  # reviewer: two-story bay
gablet(b,FRONT,t=0.5,w=3.20,h0=6.50,h=10.35)
bay(b,FRONT,t=0.5,w=6.00,depth=1.5,h0=3.46,h1=4.46,mat='trim')
# Independent reviewer fix (tranche25, separate agent): held confirmed; porch narrowed, 2-story bay raised, pediment gable reduced
finish(b,EAVE,TOTAL,['2st Bracketed Villa Willis house, main 29x39ft + library/kitchen ells, 2st bay windows, flat porch ornamental railing, low-medium gables pediment over bay; historic NE photo','Queue footprint 1503m2 height 5.139932632446289 floors None score 68.3 front edge 2 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding downtown mass, needs rematch'],materials=None,held=True,held_reason='Footprint 1503m2 bbox50x58m vs house volumes totalling roughly 150m2; merges surrounding downtown mass, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
