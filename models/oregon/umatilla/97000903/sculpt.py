#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000903 Koontz, James H. and Cynthia, House, Echo -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Italianate weatherboard square plan, truncated hip roof corbelled brick chimney, bracketed cornice, tall narrow windows projecting cornices, east front porch+balcony decorative balustrade; photo historic front
# Footprint-rooted on Overture GERS 8369d326-f48f-49fd-a6ae-868b68ad4791 (queue area 182 m2, height 4.57097053527832, floors None, score 73.2).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8369d326-f48f-49fd-a6ae-868b68ad4791','version':5,
  'outline':[[-119.1966363,45.7447343],[-119.1968603,45.7447302],[-119.1968568,45.7446367],[-119.1966328,45.7446408],[-119.1966363,45.7447343]]},
]
footprints.use(FOOTPRINTS, name='Koontz, James H. and Cynthia, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='97000903'; AZ=90; EAVE=6.8; TOTAL=9.8; FRONT=3
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.35, 0.33, 0.31),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.71; bcy=-1.08; EDGE_DIR=[-0.026,1.000]; NORM=[1.000,0.026]
hip_prism(b,bcx,bcy,10.3,17.4,EAVE,TOTAL,over=0.45,yaw=1.597,ridge_frac=0.25)
panels(b,0,6,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 0 L=17.4m floor0
panels(b,0,6,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 0 L=17.4m floor1
panels(b,1,3,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 1 L=10.3m floor0
panels(b,1,3,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 1 L=10.3m floor1
panels(b,2,6,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 2 L=17.4m floor0
panels(b,2,6,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 2 L=17.4m floor1
panels(b,3,3,0.9,2.9,w=0.95,arch=False,door_at=1)  # edge 3 L=10.3m floor0
panels(b,3,3,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 3 L=10.3m floor1
b.porch(FRONT,width_frac=0.8,h=3.0,depth=1.9)
b.chimney(0.00,0.00,TOTAL+0.75)
# render1 fix: render1: truncated hip shallow, porch narrow; ridge raised

# Independent review fix: east porch and balcony with decorative balustrade and bracketed cornice missing; two-level columned porch/balcony, cornice band and enlarged corbelled chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.85,h=3.0,depth=2.0,ncols=5)
porch_cols(b,FRONT,width_frac=0.85,h=5.9,depth=2.0,ncols=5)
band2(b,EAVE-0.55,EAVE-0.1,'trim',0.26)
chimney_at(b,b.cx+(0.00),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st Italianate weatherboard square plan, truncated hip roof corbelled brick chimney, bracketed cornice, tall narrow windows projecting cornices, east front porch+balcony decorative balustrade; photo historic front','Queue footprint 182m2 height 4.57097053527832 floors None score 73.2 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
