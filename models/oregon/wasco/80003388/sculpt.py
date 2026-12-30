#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003388 Moody, Malcolm A., House, The Dalles -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 1st gable plank-construction house, north front 4 bays, 6/6 sash, pent-roof door shelter, shingled-hood bay window, sandstone east end chimney, later additions; photo north front
# Footprint-rooted on Overture GERS b2c8f278-8d02-495b-ba75-c6dcde2e6dc8 (queue area 63 m2, height None, floors None, score 74.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b2c8f278-8d02-495b-ba75-c6dcde2e6dc8','version':1,
  'outline':[[-121.1936893,45.5964569],[-121.1935897,45.5964028],[-121.1935393,45.5964482],[-121.1936389,45.5965023],[-121.1936893,45.5964569]]},
]
footprints.use(FOOTPRINTS, name='Moody, Malcolm A., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80003388'; AZ=0; EAVE=3.4; TOTAL=5.8; FRONT=2
b=B(REF,wall=(0.87, 0.84, 0.77),roof=(0.36, 0.34, 0.31),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.17; bcy=-0.10; EDGE_DIR=[-0.792,0.611]; NORM=[0.611,0.792]
gable_prism(b,bcx,bcy,9.8,6.4,EAVE,TOTAL,axis='x',over=0.4,yaw=2.485)
panels(b,0,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 0 L=9.8m floor0
panels(b,1,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 1 L=6.4m floor0
panels(b,2,3,0.9,2.6,w=0.95,arch=False,door_at=1)  # edge 2 L=9.8m floor0
panels(b,3,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 3 L=6.4m floor0
b.porch(FRONT,width_frac=0.25,h=2.5,depth=1.9)
b.chimney(0.00,0.00,TOTAL+0.75)
# render1 fix: render1: camera showed gable end, north 4-bay front edge-on; camera swung to front 3/4

# Independent review fix: sandstone east-end chimney was a small central stack and bay/pent-roof door missing; end stone chimney, hooded bay and pent porch added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.box('stone',_c[0]+(b.cx-_c[0])*0.05,_c[1]+(b.cy-_c[1])*0.05,0,TOTAL+0.35,1.05,1.05)  # east-end stone chimney
bay(b,FRONT,t=0.72,w=2.6,depth=0.9,h0=0.3,h1=2.9)
porch_cols(b,FRONT,width_frac=0.28,h=2.5,depth=1.4,ncols=2)
finish(b,EAVE,TOTAL,['1st gable plank-construction house, north front 4 bays, 6/6 sash, pent-roof door shelter, shingled-hood bay window, sandstone east end chimney, later additions; photo north front','Queue footprint 63m2 height None floors None score 74.2 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=235,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
