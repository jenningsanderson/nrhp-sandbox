#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000060 Fawk, Henry, House, Salem -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Queen Anne 25x46ft N-S axis cross-gabled east wing, full north porch spindlework, full-width gambrel above porch Palladian window, weatherboard+shingle gables, gabled dormers, corbelled ridge chimney; photo north+east
# Footprint-rooted on Overture GERS 576be188-8e5f-4dcd-8e62-3251de379ee1 (queue area 153 m2, height 6.57521390914917, floors None, score 74.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'576be188-8e5f-4dcd-8e62-3251de379ee1','version':2,
  'outline':[[-123.047649,44.925034],[-123.047539,44.92503],[-123.047528,44.925188],[-123.047639,44.925192],[-123.047649,44.925034]]},
]
footprints.use(FOOTPRINTS, name='Fawk, Henry, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000060'; AZ=0; EAVE=6.4; TOTAL=10.2; FRONT=2
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.97; bcy=1.70; EDGE_DIR=[-0.999,0.050]; NORM=[0.050,0.999]
gable_prism(b,bcx,bcy,8.8,17.5,EAVE,8.49,axis='y',over=0.4,yaw=3.091)
gable_prism(b,bcx,bcy,8.1,10.8,8.49,TOTAL,axis='y',over=0.3,yaw=3.091)
panels(b,0,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=8.7m floor0
panels(b,0,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=8.7m floor1
panels(b,1,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=17.5m floor0
panels(b,1,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=17.5m floor1
panels(b,2,3,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 2 L=8.8m floor0
panels(b,2,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=8.8m floor1
panels(b,3,6,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=17.5m floor0
panels(b,3,6,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=17.5m floor1
b.porch(FRONT,width_frac=0.9,h=2.9,depth=1.9)
dormer(b,1.27,7.64,7.54,w=1.15,d=1.35,h=1.25,yaw=3.091)
b.chimney(0.02,0.00,TOTAL+0.75)
# render1 fix: render1: gambrel read as plain gable, dormers cluttered; ridge raised, dormers reduced to Palladian gable dormer

# Independent review fix: full-width gambrel with Palladian window, spindle porch and east cross-gable were absent; gambrel front gablet with arched window, columned porch and cross-gable added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
gablet(b,FRONT,t=0.5,w=5.2,h0=EAVE-2.2,h=TOTAL+0.5); arch_front(b,FRONT,t=0.5,w=2.2,h0=EAVE-1.6,h1=TOTAL-0.6)
porch_cols(b,FRONT,width_frac=0.9,h=2.9,depth=1.9,ncols=6)
gablet(b,(FRONT+1)%len(b.edges()),t=0.5,w=4.0,h0=EAVE-1.8,h=TOTAL+0.2)
bay(b,(FRONT+3)%len(b.edges()),t=0.5,w=3.0,depth=0.9,h0=0.3,h1=3.4)
dormer(b,1.27,7.64,7.09,w=2.1,d=1.65,h=1.7,yaw=3.091)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.02),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st Queen Anne 25x46ft N-S axis cross-gabled east wing, full north porch spindlework, full-width gambrel above porch Palladian window, weatherboard+shingle gables, gabled dormers, corbelled ridge chimney; photo north+east','Queue footprint 153m2 height 6.57521390914917 floors None score 74.5 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
