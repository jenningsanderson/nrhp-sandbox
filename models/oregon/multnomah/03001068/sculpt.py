#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 03001068 New Imperial Hotel, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 9st Commercial New Imperial, L-plan 100ft legs, cream terra-cotta 2st base, buff brick upper with quoins, detailed top story, marquise entry; photo corner
# Footprint-rooted on Overture GERS 816410ac-18f7-4da9-af84-af412d613b32 (queue area 1016 m2, height 30.7, floors 9, score 50.0). Front edge 6 (W, 15.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'816410ac-18f7-4da9-af84-af412d613b32','version':1,
  'outline':[[-122.6785307,45.5211082],[-122.6786022,45.5209781],[-122.6784414,45.5209348],[-122.6782165,45.5208741],[-122.6781299,45.5210318],[-122.6780712,45.5211387],[-122.6784569,45.5212427],[-122.6785307,45.5211082]]},
]
footprints.use(FOOTPRINTS, name='New Imperial Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='03001068'; AZ=270; EAVE=28.0; TOTAL=30.7; FRONT=6
b=B(REF,wall=(0.74, 0.62, 0.48),roof=(0.45, 0.42, 0.38),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,5,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor0
panels(b,0,5,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor1
panels(b,0,5,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor2
panels(b,0,5,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor3
panels(b,0,5,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor4
panels(b,0,5,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor5
panels(b,0,5,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor6
panels(b,0,5,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 0 L=15.4m floor7
panels(b,0,5,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 0 L=15.4m floor8
panels(b,1,4,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor0
panels(b,1,4,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor1
panels(b,1,4,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor2
panels(b,1,4,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor3
panels(b,1,4,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor4
panels(b,1,4,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor5
panels(b,1,4,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor6
panels(b,1,4,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 1 L=13.4m floor7
panels(b,1,4,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 1 L=13.4m floor8
panels(b,2,6,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor0
panels(b,2,6,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor1
panels(b,2,6,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor2
panels(b,2,6,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor3
panels(b,2,6,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor4
panels(b,2,6,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor5
panels(b,2,6,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor6
panels(b,2,6,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 2 L=18.8m floor7
panels(b,2,6,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 2 L=18.8m floor8
panels(b,3,5,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor0
panels(b,3,5,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor1
panels(b,3,5,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor2
panels(b,3,5,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor3
panels(b,3,5,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor4
panels(b,3,5,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor5
panels(b,3,5,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor6
panels(b,3,5,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 3 L=18.7m floor7
panels(b,3,5,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 3 L=18.7m floor8
panels(b,4,4,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor0
panels(b,4,4,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor1
panels(b,4,4,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor2
panels(b,4,4,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor3
panels(b,4,4,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor4
panels(b,4,4,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor5
panels(b,4,4,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor6
panels(b,4,4,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 4 L=12.7m floor7
panels(b,4,4,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 4 L=12.7m floor8
panels(b,5,9,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor0
panels(b,5,9,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor1
panels(b,5,9,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor2
panels(b,5,9,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor3
panels(b,5,9,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor4
panels(b,5,9,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor5
panels(b,5,9,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor6
panels(b,5,9,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 5 L=32.2m floor7
panels(b,5,9,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 5 L=32.2m floor8
panels(b,6,5,0.85,2.65,w=1.35,arch=False,door_at=2)  # edge 6 L=15.9m floor0
panels(b,6,5,3.96,5.77,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor1
panels(b,6,5,7.07,8.88,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor2
panels(b,6,5,10.18,11.99,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor3
panels(b,6,5,13.29,15.10,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor4
panels(b,6,5,16.41,18.21,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor5
panels(b,6,5,19.52,21.32,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor6
panels(b,6,5,22.63,24.43,w=0.95,arch=False,door_at=None)  # edge 6 L=15.9m floor7
panels(b,6,5,25.74,27.54,w=0.95,arch=True,door_at=None)  # edge 6 L=15.9m floor8
# render1 fix: two-story terra-cotta base not distinguished; base band and arched entry added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,27.45,27.88,'trim',0.20)
band2(b,2.93,3.29,'accent',0.16)
# reviewer: floating awning removed
bay(b,FRONT,t=0.5,w=4.00,depth=0.7,h0=0.15,h1=3.40,mat='glass')  # reviewer: central storefront entry
# Independent reviewer fix (tranche25, separate agent): azimuth to west/north corner, oversize arch + floating awning removed, cream terra-cotta 2-story base and top-story capital bands
band2(b,5.80,6.40,'trim',0.18)  # reviewer: 2-story terra-cotta base
band2(b,25.10,28.05,'trim',0.16)  # reviewer: detailed cream top story/capital
finish(b,EAVE,TOTAL,['9st Commercial New Imperial, L-plan 100ft legs, cream terra-cotta 2st base, buff brick upper with quoins, detailed top story, marquise entry; photo corner','Queue footprint 1016m2 height 30.7 floors 9 score 50.0 front edge 6 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
