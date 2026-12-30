#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003349 Burggraf-Burt-Webster House, Salem -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1.5st Queen Anne cottage, east gable, north octagonal observatory tower, west hip, imbricated gable shingles, NE Eastlake porch, chimneys; historic photo
# Footprint-rooted on Overture GERS 2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab (queue area 186 m2, height 5.102479934692383, floors None, score 76.2). Front edge 7 (E, 9.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab','version':2,
  'outline':[[-123.0296781,44.928644],[-123.0297522,44.9286435],[-123.0297512,44.9285646],[-123.0296794,44.9285651],[-123.0296793,44.9285577],[-123.0295507,44.9285586],[-123.0295509,44.928569],[-123.0294768,44.9285695],[-123.0294778,44.9286505],[-123.0295434,44.9286501],[-123.0295433,44.928638],[-123.0296379,44.9286374],[-123.0296377,44.928622],[-123.0296778,44.9286218],[-123.0296781,44.928644]]},
]
footprints.use(FOOTPRINTS, name='Burggraf-Burt-Webster House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003349'; AZ=90; EAVE=5.0; TOTAL=8.8; FRONT=7
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 0 L=5.8m floor0
panels(b,0,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 0 L=5.8m floor1
panels(b,1,3,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 1 L=8.7m floor0
panels(b,1,3,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 1 L=8.7m floor1
panels(b,2,2,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 2 L=5.7m floor0
panels(b,2,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 2 L=5.7m floor1
panels(b,4,3,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 4 L=10.1m floor0
panels(b,4,3,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 4 L=10.1m floor1
panels(b,6,2,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 6 L=5.8m floor0
panels(b,6,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 6 L=5.8m floor1
panels(b,7,3,0.85,2.30,w=0.95,arch=False,door_at=1)  # edge 7 L=9.0m floor0
panels(b,7,3,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 7 L=9.0m floor1
panels(b,8,2,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 8 L=5.2m floor0
panels(b,8,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 8 L=5.2m floor1
panels(b,10,2,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 10 L=7.5m floor0
panels(b,10,2,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 10 L=7.5m floor1
panels(b,12,1,0.85,2.30,w=0.95,arch=False,door_at=None)  # edge 12 L=3.2m floor0
panels(b,12,1,3.35,4.65,w=0.95,arch=False,door_at=None)  # edge 12 L=3.2m floor1
# render1 fix: octagonal tower missing; turret, porch and gablet added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
turret(b,11.29,3.33,r=1.60,h=8.60,spire=5.00,n=8)  # reviewer: peaked observatory tower
porch_cols(b,FRONT,width_frac=0.45,h=2.50,depth=1.8,ncols=4)
chimney_at(b,5.17,-0.28,9.50,s=0.95)
gablet(b,FRONT,t=0.5,w=3.00,h0=4.30,h=9.15)
# Independent reviewer fix (tranche25, separate agent): octagonal observatory tower raised/steepened, NE porch narrowed, gable reduced, azimuth to front/tower
finish(b,EAVE,TOTAL,['1.5st Queen Anne cottage, east gable, north octagonal observatory tower, west hip, imbricated gable shingles, NE Eastlake porch, chimneys; historic photo','Queue footprint 186m2 height 5.102479934692383 floors None score 76.2 front edge 7 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
