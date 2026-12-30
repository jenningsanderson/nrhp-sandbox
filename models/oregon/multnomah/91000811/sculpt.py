#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000811 Zimmerman--Rudeen House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Prairie stucco 65x52ft incl porches, low hipped roof overhanging eaves, grouped windows belt courses, 1st porches massive rectangular pillars, massive fireplace chimney, south front; photo south elevation
# Footprint-rooted on Overture GERS ef1952f0-4b86-4123-8936-675b68332613 (queue area 283 m2, height 9.6, floors 2, score 74.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ef1952f0-4b86-4123-8936-675b68332613','version':1,
  'outline':[[-122.6284218,45.5474693],[-122.6284216,45.5474913],[-122.6285394,45.5474918],[-122.62854,45.5474105],[-122.6285767,45.5474106],[-122.6285771,45.5473503],[-122.6285391,45.5473502],[-122.6285393,45.5473335],[-122.628525,45.5473334],[-122.6285251,45.5473273],[-122.6283801,45.5473268],[-122.6283799,45.5473543],[-122.6283122,45.5473541],[-122.6283118,45.5474183],[-122.6283652,45.5474185],[-122.6283649,45.5474691],[-122.6284218,45.5474693]]},
]
footprints.use(FOOTPRINTS, name='Zimmerman--Rudeen House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000811'; AZ=180; EAVE=6.4; TOTAL=9.6; FRONT=9
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.32, 0.3, 0.28),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,3.2,3.5,'trim',0.12)
bcx=0.85; bcy=1.17; EDGE_DIR=[1.000,-0.005]; NORM=[-0.005,-1.000]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 0 L=2.4m floor0
panels(b,0,1,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 0 L=2.4m floor1
panels(b,1,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 1 L=9.2m floor0
panels(b,1,3,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 1 L=9.2m floor1
panels(b,2,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 2 L=9.0m floor0
panels(b,2,3,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 2 L=9.0m floor1
panels(b,3,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 3 L=2.9m floor0
panels(b,3,1,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 3 L=2.9m floor1
panels(b,4,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 4 L=6.7m floor0
panels(b,4,2,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 4 L=6.7m floor1
panels(b,5,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 5 L=3.0m floor0
panels(b,5,1,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 5 L=3.0m floor1
panels(b,9,4,0.9,2.6,w=0.95,arch=False,door_at=2)  # edge 9 L=11.3m floor0
panels(b,9,4,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 9 L=11.3m floor1
panels(b,10,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 10 L=3.0m floor0
panels(b,10,1,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 10 L=3.0m floor1
panels(b,11,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 11 L=5.3m floor0
panels(b,11,2,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 11 L=5.3m floor1
panels(b,12,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 12 L=7.1m floor0
panels(b,12,2,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 12 L=7.1m floor1
panels(b,13,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 13 L=4.2m floor0
panels(b,13,1,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 13 L=4.2m floor1
panels(b,14,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 14 L=5.6m floor0
panels(b,14,2,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 14 L=5.6m floor1
panels(b,15,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 15 L=4.4m floor0
panels(b,15,1,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 15 L=4.4m floor1
b.porch(FRONT,width_frac=0.7,h=2.7,depth=2.2)
b.chimney(1.01,1.65,TOTAL+0.75)
# render1 fix: render1: Prairie hip read as flat slab; ridge raised slightly keeping low pitch/overhang

# Independent review fix: massive front-wing chimney and rectangular porch pillars were undersized; enlarged chimney, pillar porch/porte-cochere and belt courses added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.7,h=2.7,depth=2.4,ncols=4,col_mat='stone')
chimney_at(b,b.cx+1.01,b.cy+1.65,TOTAL+1.6,mat='brick',s=1.5)
band2(b,3.2,3.55,'trim',0.2); band2(b,EAVE-0.4,EAVE-0.05,'trim',0.35)
finish(b,EAVE,TOTAL,['2st Prairie stucco 65x52ft incl porches, low hipped roof overhanging eaves, grouped windows belt courses, 1st porches massive rectangular pillars, massive fireplace chimney, south front; photo south elevation','Queue footprint 283m2 height 9.6 floors 2 score 74.5 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
