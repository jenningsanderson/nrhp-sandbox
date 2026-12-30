#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91001557 White, Isam, House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Colonial Revival weatherboard east facade, main hip roof flat balustraded side-wing roofs, attic set back gable wall dormers E/N, rounded 2st south bay, classical porch columns; photo east facade
# Footprint-rooted on Overture GERS 4fbf931e-a510-4aab-84c2-1bd6856cb87d (queue area 359 m2, height 10.8, floors 2, score 73.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4fbf931e-a510-4aab-84c2-1bd6856cb87d','version':1,
  'outline':[[-122.6928123,45.5251369],[-122.6928083,45.5250533],[-122.6927403,45.5250549],[-122.69274,45.5250492],[-122.6927369,45.5250441],[-122.6927303,45.5250398],[-122.6927206,45.5250372],[-122.6927063,45.5250371],[-122.6926953,45.5250413],[-122.6926895,45.5250463],[-122.6926899,45.5250572],[-122.6925941,45.5250594],[-122.6926023,45.525239],[-122.6926506,45.5252379],[-122.692651,45.5252459],[-122.6926807,45.5252452],[-122.6926814,45.5252596],[-122.6927503,45.525258],[-122.692749,45.5252296],[-122.6928141,45.525228],[-122.6928117,45.5251785],[-122.6928299,45.5251781],[-122.6928279,45.5251365],[-122.6928123,45.5251369]]},
]
footprints.use(FOOTPRINTS, name='White, Isam, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91001557'; AZ=90; EAVE=7.6; TOTAL=11.4; FRONT=11
b=B(REF,wall=(0.72, 0.66, 0.58),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.42; bcy=1.52; EDGE_DIR=[-0.032,0.999]; NORM=[0.999,0.032]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,3,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 0 L=9.2m floor0
panels(b,0,3,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 0 L=9.2m floor1
panels(b,1,2,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 1 L=5.3m floor0
panels(b,1,2,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 1 L=5.3m floor1
panels(b,10,2,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 10 L=7.5m floor0
panels(b,10,2,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 10 L=7.5m floor1
panels(b,11,6,0.9,2.9,w=0.95,arch=False,door_at=3)  # edge 11 L=19.9m floor0
panels(b,11,6,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 11 L=19.9m floor1
panels(b,12,1,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 12 L=3.8m floor0
panels(b,12,1,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 12 L=3.8m floor1
panels(b,16,2,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 16 L=5.4m floor0
panels(b,16,2,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 16 L=5.4m floor1
panels(b,17,1,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 17 L=3.1m floor0
panels(b,17,1,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 17 L=3.1m floor1
panels(b,18,2,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 18 L=5.1m floor0
panels(b,18,2,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 18 L=5.1m floor1
panels(b,19,2,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 19 L=5.5m floor0
panels(b,19,2,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 19 L=5.5m floor1
panels(b,21,1,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 21 L=4.6m floor0
panels(b,21,1,4.2,6.2,w=0.95,arch=False,door_at=None)  # edge 21 L=4.6m floor1
b.porch(FRONT,width_frac=0.5,h=3.4,depth=2.2)
dormer(b,7.66,-2.69,8.56,w=1.15,d=1.35,h=1.25,yaw=1.603)
dormer(b,7.52,1.72,8.56,w=1.15,d=1.35,h=1.25,yaw=1.603)
dormer(b,7.38,6.13,8.56,w=1.15,d=1.35,h=1.25,yaw=1.603)
b.chimney(1.14,1.53,TOTAL+0.75)
# render1 fix: render1: main hip shallow, attic dormers buried; ridge raised

# Independent review fix: attic wall dormers, rounded south bay and classical porch were buried boxes/slab; enlarged wall dormers, rounded bay prism and columned porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.5,h=3.4,depth=2.2,ncols=5)
prism(b,_a[0],_a[1],2.1,0,6.6,mat='wall',n=12)  # rounded two-storey bay
band2(b,EAVE-0.5,EAVE-0.1,'trim',0.24)
dormer(b,7.66,-2.69,8.11,w=2.1,d=1.65,h=1.7,yaw=1.603)  # enlarged dormer (was buried)
dormer(b,7.52,1.72,8.11,w=2.1,d=1.65,h=1.7,yaw=1.603)  # enlarged dormer (was buried)
dormer(b,7.38,6.13,8.11,w=2.1,d=1.65,h=1.7,yaw=1.603)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(1.14),b.cy+(1.53),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['Colonial Revival weatherboard east facade, main hip roof flat balustraded side-wing roofs, attic set back gable wall dormers E/N, rounded 2st south bay, classical porch columns; photo east facade','Queue footprint 359m2 height 10.8 floors 2 score 73.3 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
