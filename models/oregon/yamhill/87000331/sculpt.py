#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000331 Baxter House, Dayton -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1.5st vernacular clapboard 22x40ft+10x14 rear wing, 3-bay front facing SE, medium-pitch gable boxed eaves, 1/1 sash, full front hip porch 4 turned posts; photo front
# Footprint-rooted on Overture GERS 684c5a38-4f47-4758-a1eb-17b6b0402d35 (queue area 108 m2, height 3.4466419219970703, floors None, score 74.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'684c5a38-4f47-4758-a1eb-17b6b0402d35','version':2,
  'outline':[[-123.079472,45.221338],[-123.079548,45.221294],[-123.079433,45.221197],[-123.079358,45.221241],[-123.079472,45.221338]]},
]
footprints.use(FOOTPRINTS, name='Baxter House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000331'; AZ=135; EAVE=4.2; TOTAL=6.8; FRONT=2
b=B(REF,wall=(0.87, 0.84, 0.76),roof=(0.35, 0.33, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=0.28; bcy=-1.56; EDGE_DIR=[0.771,0.637]; NORM=[0.637,-0.771]
gable_prism(b,bcx,bcy,7.7,14.0,EAVE,TOTAL,axis='y',over=0.4,yaw=0.691)
panels(b,0,2,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 0 L=7.7m floor0
panels(b,1,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=14.0m floor0
panels(b,2,2,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 2 L=7.6m floor0
panels(b,3,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=14.0m floor0
b.porch(FRONT,width_frac=0.95,h=2.6,depth=1.9)
b.chimney(-0.02,0.00,TOTAL+0.75)
# render1 fix: render1: SE front gable/porch faced away, long side shown; camera to SE 3/4

# Independent review fix: full front hip porch was a slab on the gable end; four turned-post porch across the front and gable window added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.95,h=2.6,depth=1.9,ncols=4)
gablet(b,FRONT,t=0.5,w=2.0,h0=EAVE-0.8,h=TOTAL-0.2)
chimney_at(b,b.cx+(-0.02),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['1.5st vernacular clapboard 22x40ft+10x14 rear wing, 3-bay front facing SE, medium-pitch gable boxed eaves, 1/1 sash, full front hip porch 4 turned posts; photo front','Queue footprint 108m2 height 3.4466419219970703 floors None score 74.6 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=80,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
