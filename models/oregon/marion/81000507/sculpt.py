#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000507 Harding, Benjamin F., House, Salem -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st vernacular Italianate wood frame square plan+rear ell, hipped roof central brick chimney, weatherboard, elongated 1/1 sash molded caps, hip-roof front porch 4 chamfered posts, twin front doors; photo east+north 1904
# Footprint-rooted on Overture GERS 25befd04-f2af-4a4e-b1d0-8fd6e615d27a (queue area 95 m2, height None, floors None, score 74.7).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'25befd04-f2af-4a4e-b1d0-8fd6e615d27a','version':1,
  'outline':[[-123.0412936,44.9307829],[-123.0414341,44.9307866],[-123.0414382,44.9307093],[-123.0412977,44.9307055],[-123.0412936,44.9307829]]},
]
footprints.use(FOOTPRINTS, name='Harding, Benjamin F., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000507'; AZ=90; EAVE=6.8; TOTAL=9.2; FRONT=3
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.14; bcy=-0.82; EDGE_DIR=[0.038,0.999]; NORM=[0.999,-0.038]
hip_prism(b,bcx,bcy,8.6,11.1,EAVE,TOTAL,over=0.45,yaw=1.533,ridge_frac=0.45)
panels(b,0,4,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 0 L=11.1m floor0
panels(b,0,4,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 0 L=11.1m floor1
panels(b,1,3,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 1 L=8.6m floor0
panels(b,1,3,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 1 L=8.6m floor1
panels(b,2,4,0.9,2.9,w=0.95,arch=False,door_at=None)  # edge 2 L=11.1m floor0
panels(b,2,4,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 2 L=11.1m floor1
panels(b,3,3,0.9,2.9,w=0.95,arch=False,door_at=1)  # edge 3 L=8.6m floor0
panels(b,3,3,4.0,6.0,w=0.95,arch=False,door_at=None)  # edge 3 L=8.6m floor1
b.porch(FRONT,width_frac=0.8,h=2.9,depth=1.9)
b.chimney(0.00,-0.00,TOTAL+0.75)
# render1 fix: render1: porch/front read well; brick chimney colour corrected (was wall-coloured)

# Independent review fix: hip-roof front porch lacked its four chamfered posts and frieze/shingle bands; porch columns and story bands added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.8,h=2.9,depth=1.9,ncols=4)
band2(b,EAVE-0.7,EAVE-0.25,'trim',0.18)
band2(b,3.35,3.75,'accent',0.12)
chimney_at(b,b.cx+(0.00),b.cy+(-0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st vernacular Italianate wood frame square plan+rear ell, hipped roof central brick chimney, weatherboard, elongated 1/1 sash molded caps, hip-roof front porch 4 chamfered posts, twin front doors; photo east+north 1904','Queue footprint 95m2 height None floors None score 74.7 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
