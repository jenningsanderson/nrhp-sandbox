#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000128 Edwards, J. G., House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: Norman Farmhouse angled L stucco over hollow tile, Welsh slate intersecting gables, arched doorways, half-timber bays, prominent brick chimneys, south front turnaround; photo historic looking west
# Footprint-rooted on Overture GERS 7f96717e-8775-46e4-bdab-4e82a10bbee7 (queue area 418 m2, height 6.1, floors 2, score 73.3).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7f96717e-8775-46e4-bdab-4e82a10bbee7','version':1,
  'outline':[[-122.7044693,45.5088797],[-122.7044567,45.5089142],[-122.7047132,45.5089563],[-122.7047356,45.5088873],[-122.7047524,45.5088899],[-122.7047711,45.5088338],[-122.7048227,45.5087643],[-122.7048451,45.5087687],[-122.7048822,45.5087191],[-122.7048045,45.5086902],[-122.7047436,45.5087716],[-122.7047338,45.5087699],[-122.7047034,45.5088116],[-122.7047021,45.5088155],[-122.7044933,45.5087813],[-122.7044609,45.5088779],[-122.7044693,45.5088797]]},
]
footprints.use(FOOTPRINTS, name='Edwards, J. G., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000128'; AZ=180; EAVE=6.4; TOTAL=10.8; FRONT=13
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.36, 0.38, 0.4),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.82; bcy=-0.10; EDGE_DIR=[0.974,-0.226]; NORM=[-0.226,-0.974]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 0 L=3.9m floor0
panels(b,0,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 0 L=3.9m floor1
panels(b,1,7,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 1 L=20.5m floor0
panels(b,1,7,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 1 L=20.5m floor1
panels(b,2,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 2 L=7.8m floor0
panels(b,2,3,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 2 L=7.8m floor1
panels(b,4,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 4 L=6.4m floor0
panels(b,4,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 4 L=6.4m floor1
panels(b,5,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 5 L=8.7m floor0
panels(b,5,3,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 5 L=8.7m floor1
panels(b,7,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 7 L=6.2m floor0
panels(b,7,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 7 L=6.2m floor1
panels(b,8,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 8 L=6.9m floor0
panels(b,8,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 8 L=6.9m floor1
panels(b,9,3,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 9 L=10.2m floor0
panels(b,9,3,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 9 L=10.2m floor1
panels(b,11,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 11 L=5.2m floor0
panels(b,11,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 11 L=5.2m floor1
panels(b,13,5,0.9,2.7,w=0.95,arch=True,door_at=2)  # edge 13 L=16.7m floor0
panels(b,13,5,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 13 L=16.7m floor1
panels(b,14,4,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 14 L=11.0m floor0
panels(b,14,4,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 14 L=11.0m floor1
b.porch(FRONT,width_frac=0.3,h=2.9,depth=1.9)
dormer(b,-4.79,-9.36,7.54,w=1.15,d=1.35,h=1.25,yaw=-0.228)
dormer(b,1.77,-10.89,7.54,w=1.15,d=1.35,h=1.25,yaw=-0.228)
b.chimney(-0.66,0.86,TOTAL+0.75)
b.chimney(4.35,-0.30,TOTAL+0.75)
# render1 fix: render1: slate gables shallow and brown trim read as boarded windows; ridge raised, trim lightened

# Independent review fix: intersecting slate gables, prominent brick chimneys and arched doorway missing under fan roof; front/side gablets, arched entry, half-timber bays and enlarged chimneys added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.colors['roof']=(0.30,0.34,0.38)
gablet(b,FRONT,t=0.4,w=5.0,h0=EAVE-2.2,h=TOTAL+0.7); arch_front(b,FRONT,t=0.4,w=2.2,h0=0.2,h1=3.6)
gablet(b,(FRONT+3)%len(b.edges()),t=0.5,w=4.4,h0=EAVE-2.0,h=TOTAL+0.4)
bay(b,FRONT,t=0.72,w=3.2,depth=1.0,h0=0.3,h1=5.8)
dormer(b,-4.79,-9.36,7.09,w=2.1,d=1.65,h=1.7,yaw=-0.228)  # enlarged dormer (was buried)
dormer(b,1.77,-10.89,7.09,w=2.1,d=1.65,h=1.7,yaw=-0.228)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-0.66),b.cy+(0.86),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(4.35),b.cy+(-0.30),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['Norman Farmhouse angled L stucco over hollow tile, Welsh slate intersecting gables, arched doorways, half-timber bays, prominent brick chimneys, south front turnaround; photo historic looking west','Queue footprint 418m2 height 6.1 floors 2 score 73.3 front edge 13'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
