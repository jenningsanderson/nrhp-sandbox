#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84003100 Beeks, Silas Jacob N., House, Forest Grove -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st Carpenter Gothic L-plan east facade, steep gable, front/side porches, pointed-arch gable window, 1848 wing incorporated; photo east elevation c1910
# Footprint-rooted on Overture GERS 90746435-abcf-4de4-9d4a-5069de3c735f (queue area 215 m2, height 4.032808780670166, floors 2, score 73.8).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'90746435-abcf-4de4-9d4a-5069de3c735f','version':2,
  'outline':[[-123.0743205,45.5481814],[-123.074321,45.5482233],[-123.0744278,45.5482226],[-123.0744273,45.5481747],[-123.0745297,45.5481741],[-123.0745294,45.5481566],[-123.0746026,45.5481562],[-123.074602,45.5481051],[-123.074416,45.5481062],[-123.074416,45.5481],[-123.0743169,45.5481005],[-123.0743174,45.5481407],[-123.0742997,45.5481408],[-123.0743002,45.5481815],[-123.0743205,45.5481814]]},
]
footprints.use(FOOTPRINTS, name='Beeks, Silas Jacob N., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84003100'; AZ=90; EAVE=4.6; TOTAL=8.4; FRONT=0
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-3.22; bcy=0.59; EDGE_DIR=[-0.008,1.000]; NORM=[1.000,0.008]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,1,0.9,2.7,w=0.95,arch=True,door_at=0)  # edge 0 L=4.6m floor0
panels(b,1,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 1 L=8.3m floor0
panels(b,2,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 2 L=5.3m floor0
panels(b,3,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 3 L=8.0m floor0
panels(b,5,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 5 L=5.7m floor0
panels(b,6,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 6 L=5.6m floor0
panels(b,7,5,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 7 L=14.5m floor0
panels(b,9,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 9 L=7.7m floor0
panels(b,10,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 10 L=4.4m floor0
panels(b,12,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 12 L=4.5m floor0
b.porch(FRONT,width_frac=0.5,h=2.7,depth=1.9)
b.chimney(-2.73,0.78,TOTAL+0.75)
# render1 fix: render1: Carpenter Gothic gable shallow over L footprint; ridge raised

# Independent review fix: central triangular dormer with pointed-arch balcony door and split-column porch missing under low fan roof; steep front gablet, arch and columned porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=3.4,h0=EAVE-1.4,h=TOTAL+0.8); arch_front(b,FRONT,t=0.5,w=1.6,h0=2.9,h1=EAVE+0.9)
porch_cols(b,FRONT,width_frac=0.6,h=2.7,depth=2.0,ncols=5)
chimney_at(b,b.cx+(-2.73),b.cy+(0.78),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1.5st Carpenter Gothic L-plan east facade, steep gable, front/side porches, pointed-arch gable window, 1848 wing incorporated; photo east elevation c1910','Queue footprint 215m2 height 4.032808780670166 floors 2 score 73.8 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
