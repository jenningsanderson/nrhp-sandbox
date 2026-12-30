#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000944 Crum, Virgil and Beulah, House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Gothic Revival granite stone/clapboard, steep hip, pointed-arch windows, bargeboard/finial entrance gable, copper canopy, stone chimney, attached garage in footprint; photo front
# Footprint-rooted on Overture GERS 7bc0ac11-460d-4eea-971d-1ef1283d2774 (queue area 285 m2, height 13.3, floors 3, score 73.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7bc0ac11-460d-4eea-971d-1ef1283d2774','version':1,
  'outline':[[-122.6179773,45.5431013],[-122.6180198,45.5431553],[-122.6180871,45.5431296],[-122.6180433,45.5430756],[-122.6181655,45.5430283],[-122.6180821,45.5429222],[-122.6180135,45.5429489],[-122.618009,45.5429421],[-122.617884,45.5429904],[-122.6179206,45.5430377],[-122.6179124,45.5430408],[-122.6179271,45.5430601],[-122.6179339,45.5430571],[-122.6179705,45.5431034],[-122.6179773,45.5431013]]},
]
footprints.use(FOOTPRINTS, name='Crum, Virgil and Beulah, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000944'; AZ=0; EAVE=7.4; TOTAL=11.8; FRONT=3
b=B(REF,wall=(0.62, 0.58, 0.52),roof=(0.33, 0.31, 0.29),trim=(0.85, 0.82, 0.76),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-2.33; bcy=-0.83; EDGE_DIR=[-0.877,-0.481]; NORM=[-0.481,0.877]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 0 L=6.8m floor0
panels(b,0,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 0 L=6.8m floor1
panels(b,1,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 1 L=6.0m floor0
panels(b,1,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 1 L=6.0m floor1
panels(b,2,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 2 L=6.9m floor0
panels(b,2,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 2 L=6.9m floor1
panels(b,3,4,0.9,2.8,w=0.95,arch=True,door_at=2)  # edge 3 L=10.9m floor0
panels(b,3,4,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 3 L=10.9m floor1
panels(b,4,4,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 4 L=13.4m floor0
panels(b,4,4,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 4 L=13.4m floor1
panels(b,5,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 5 L=6.1m floor1
panels(b,7,4,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 7 L=11.1m floor0
panels(b,7,4,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 7 L=11.1m floor1
panels(b,8,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 8 L=6.0m floor0
panels(b,8,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 8 L=6.0m floor1
panels(b,10,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 10 L=2.4m floor0
panels(b,10,1,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 10 L=2.4m floor1
panels(b,12,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 12 L=5.9m floor0
panels(b,12,2,4.0,5.9,w=0.95,arch=True,door_at=None)  # edge 12 L=5.9m floor1
b.porch(FRONT,width_frac=0.2,h=3.0,depth=1.9)
dormer(b,-5.78,5.46,8.54,w=1.15,d=1.35,h=1.25,yaw=-2.640)
b.chimney(-2.23,-0.40,TOTAL+0.75)
# render1 fix: render1: steep Gothic hip read shallow, dormer buried; ridge raised

# Independent review fix: central stone entrance gable with finial, copper canopy and dominant stone chimney missing; entrance gablet/arch, canopy porch, enlarged dormer and stone chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=4.4,h0=3.0,h=TOTAL+0.9); arch_front(b,FRONT,t=0.5,w=2.2,h0=0.2,h1=4.6)
porch_cols(b,FRONT,width_frac=0.3,h=3.0,depth=1.7,ncols=2,col_mat='accent',roof_mat='accent')
chimney_at(b,b.cx-2.23,b.cy-0.40,TOTAL+1.7,mat='stone',s=1.3)
dormer(b,-5.78,5.46,8.09,w=2.1,d=1.65,h=1.7,yaw=-2.640)  # enlarged dormer (was buried)
finish(b,EAVE,TOTAL,['Gothic Revival granite stone/clapboard, steep hip, pointed-arch windows, bargeboard/finial entrance gable, copper canopy, stone chimney, attached garage in footprint; photo front','Queue footprint 285m2 height 13.3 floors 3 score 73.6 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
