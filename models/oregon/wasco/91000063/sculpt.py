#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000063 Van Dellen, John and Murta, House, The Dalles -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st Craftsman weatherboard, cut-out plan top story set in, low-pitch roof, front covered porch large brick pillars wide steps, brick chimney; photo north elevation
# Footprint-rooted on Overture GERS 2efb2ff9-afde-48ea-99c6-6796e1ad7905 (queue area 197 m2, height 5.578117847442627, floors None, score 74.8).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2efb2ff9-afde-48ea-99c6-6796e1ad7905','version':4,
  'outline':[[-121.1839508,45.597072],[-121.1838343,45.5970337],[-121.1837307,45.5971883],[-121.1838406,45.5972244],[-121.1838849,45.5971582],[-121.1839104,45.5971666],[-121.1839465,45.5971127],[-121.1839276,45.5971065],[-121.1839508,45.597072]]},
]
footprints.use(FOOTPRINTS, name='Van Dellen, John and Murta, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000063'; AZ=0; EAVE=4.6; TOTAL=6.4; FRONT=2
b=B(REF,wall=(0.62, 0.55, 0.45),roof=(0.32, 0.3, 0.28),trim=(0.88, 0.85, 0.78),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=3.55; bcy=0.33; EDGE_DIR=[-0.906,0.423]; NORM=[0.423,0.906]
b.gable_roof(EAVE,TOTAL,axis=NORM)
panels(b,0,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 0 L=10.0m floor0
panels(b,0,3,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 0 L=10.0m floor1
panels(b,1,6,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 1 L=18.9m floor0
panels(b,1,6,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 1 L=18.9m floor1
panels(b,2,3,0.9,2.6,w=0.95,arch=False,door_at=1)  # edge 2 L=9.4m floor0
panels(b,2,3,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 2 L=9.4m floor1
panels(b,3,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 3 L=8.1m floor0
panels(b,3,3,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 3 L=8.1m floor1
panels(b,5,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 5 L=6.6m floor0
panels(b,5,2,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 5 L=6.6m floor1
panels(b,7,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 7 L=4.2m floor0
panels(b,7,1,3.4,4.4,w=0.95,arch=False,door_at=None)  # edge 7 L=4.2m floor1
b.porch(FRONT,width_frac=0.75,h=2.7,depth=2.0)
b.chimney(2.92,-0.41,TOTAL+0.75)
# render1 fix: render1: north porch/brick pillars faced away; camera to NW 3/4 so porch+front gable read

# Independent review fix: 1.5-storey set-in top and brick-pillared porch read as a plain 2-storey slab; massive brick porch pillars, wide eave band and set-in upper volume added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.75,h=2.7,depth=2.0,ncols=4,col_mat='brick')
band2(b,EAVE-0.35,EAVE+0.05,'trim',0.55)
b.box('wall',b.cx,b.cy,EAVE-1.4,EAVE+0.9,9.0,7.0,yaw=_yaw)  # set-in top story
chimney_at(b,b.cx+(2.92),b.cy+(-0.41),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1.5st Craftsman weatherboard, cut-out plan top story set in, low-pitch roof, front covered porch large brick pillars wide steps, brick chimney; photo north elevation','Queue footprint 197m2 height 5.578117847442627 floors None score 74.8 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
