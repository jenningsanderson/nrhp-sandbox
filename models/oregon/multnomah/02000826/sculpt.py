#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 02000826 Cobbs, Frank J. and Maude Louise, Estate, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Jacobethan estate: brick English bond main house stone trim, stucco/half-timber telescoping wings+garage wing, gray slate gable roof, fluted chimneys, oriel, leaded casements, Tudor arched entrance; photo estate from drive
# Footprint-rooted on Overture GERS 3197b544-630d-42c7-9452-cfa0bf01c2e0 (queue area 592 m2, height 5.52930212020874, floors 1, score 74.9).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3197b544-630d-42c7-9452-cfa0bf01c2e0','version':2,
  'outline':[[-122.7023982,45.5093584],[-122.7023974,45.5094436],[-122.7024475,45.5094446],[-122.7024463,45.5094838],[-122.7025008,45.5094886],[-122.7025606,45.5094885],[-122.702615,45.5094913],[-122.7026721,45.5094912],[-122.7027887,45.5094821],[-122.7027853,45.5094284],[-122.7028638,45.509372],[-122.7029018,45.5093821],[-122.7029023,45.5093233],[-122.7029165,45.5092927],[-122.7028991,45.509203],[-122.7028071,45.5092028],[-122.7028021,45.509289],[-122.7027318,45.5093413],[-122.7027173,45.5093404],[-122.702708,45.5093398],[-122.7026847,45.509349],[-122.7026825,45.5093572],[-122.7026798,45.5093658],[-122.7026422,45.5093655],[-122.7025947,45.5093625],[-122.7025942,45.509384],[-122.7024633,45.5093836],[-122.7024637,45.5093582],[-122.7023982,45.5093584]]},
]
footprints.use(FOOTPRINTS, name='Cobbs, Frank J. and Maude Louise, Estate')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02000826'; AZ=350; EAVE=6.4; TOTAL=9.8; FRONT=25
b=B(REF,wall=(0.52, 0.32, 0.26),roof=(0.36, 0.38, 0.4),trim=(0.84, 0.8, 0.72),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.04; bcy=-3.46; EDGE_DIR=[1.000,-0.004]; NORM=[0.004,1.000]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,3,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 0 L=9.4m floor0
panels(b,0,3,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 0 L=9.4m floor1
panels(b,1,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 1 L=3.9m floor0
panels(b,1,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 1 L=3.9m floor1
panels(b,2,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 2 L=4.3m floor0
panels(b,2,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 2 L=4.3m floor1
panels(b,3,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 3 L=4.3m floor0
panels(b,3,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 3 L=4.3m floor1
panels(b,4,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 4 L=4.7m floor0
panels(b,4,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 4 L=4.7m floor1
panels(b,5,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 5 L=4.3m floor0
panels(b,5,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 5 L=4.3m floor1
panels(b,6,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 6 L=4.5m floor0
panels(b,6,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 6 L=4.5m floor1
panels(b,7,3,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 7 L=9.2m floor0
panels(b,7,3,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 7 L=9.2m floor1
panels(b,8,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 8 L=5.9m floor0
panels(b,8,2,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 8 L=5.9m floor1
panels(b,9,3,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 9 L=8.7m floor0
panels(b,9,3,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 9 L=8.7m floor1
panels(b,10,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 10 L=3.2m floor0
panels(b,10,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 10 L=3.2m floor1
panels(b,11,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 11 L=6.5m floor0
panels(b,11,2,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 11 L=6.5m floor1
panels(b,12,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 12 L=3.6m floor0
panels(b,12,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 12 L=3.6m floor1
panels(b,13,3,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 13 L=10.0m floor0
panels(b,13,3,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 13 L=10.0m floor1
panels(b,14,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 14 L=7.2m floor0
panels(b,14,2,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 14 L=7.2m floor1
panels(b,15,3,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 15 L=9.5m floor0
panels(b,15,3,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 15 L=9.5m floor1
panels(b,16,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 16 L=8.0m floor0
panels(b,16,2,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 16 L=8.0m floor1
panels(b,22,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 22 L=2.9m floor0
panels(b,22,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 22 L=2.9m floor1
panels(b,23,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 23 L=3.7m floor0
panels(b,23,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 23 L=3.7m floor1
panels(b,25,3,0.9,2.8,w=0.95,arch=True,door_at=1)  # edge 25 L=10.2m floor0
panels(b,25,3,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 25 L=10.2m floor1
panels(b,26,1,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 26 L=2.8m floor0
panels(b,26,1,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 26 L=2.8m floor1
panels(b,27,2,0.9,2.8,w=0.95,arch=True,door_at=None)  # edge 27 L=5.1m floor0
panels(b,27,2,3.9,5.8,w=0.95,arch=True,door_at=None)  # edge 27 L=5.1m floor1
dormer(b,-4.77,7.43,7.42,w=1.15,d=1.25,h=1.15,yaw=-0.004)
dormer(b,4.93,7.39,7.42,w=1.15,d=1.25,h=1.15,yaw=-0.004)
b.chimney(-4.80,-3.51,TOTAL+0.75)
b.chimney(0.76,-3.53,TOTAL+0.75)
b.chimney(6.32,-3.56,TOTAL+0.75)
# render1 fix: render1: sprawling wing footprint correct but openings sparse/arch trim washed; bay spacing tightened, dormers raised

# Independent review fix: single fan roof erased telescoping wings, conical turret, oriel entrance porch and loggia; turret, gabled oriel porch, arched loggia front and fluted chimneys added, slate roof
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.colors['roof']=(0.32,0.36,0.40)
turret(b,_a[0],_a[1],r=1.9,h=EAVE+1.0,spire=2.8,n=10)
gablet(b,FRONT,t=0.5,w=3.6,h0=2.6,h=TOTAL+0.3); arch_front(b,FRONT,t=0.5,w=2.6,h0=0.2,h1=5.6)
bay(b,FRONT,t=0.5,w=2.4,depth=0.9,h0=3.4,h1=6.0)
[arch_front(b,FRONT,t=t,w=1.7,h0=0.2,h1=3.2) for t in (0.68,0.78,0.88)]
dormer(b,-4.77,7.43,6.97,w=2.1,d=1.65,h=1.7,yaw=-0.004)  # enlarged dormer (was buried)
dormer(b,4.93,7.39,6.97,w=2.1,d=1.65,h=1.7,yaw=-0.004)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(-4.80),b.cy+(-3.51),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(0.76),b.cy+(-3.53),TOTAL+1.25,mat='brick',s=1.0)
chimney_at(b,b.cx+(6.32),b.cy+(-3.56),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st Jacobethan estate: brick English bond main house stone trim, stucco/half-timber telescoping wings+garage wing, gray slate gable roof, fluted chimneys, oriel, leaded casements, Tudor arched entrance; photo estate from drive','Queue footprint 592m2 height 5.52930212020874 floors 1 score 74.9 front edge 25'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=225,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
