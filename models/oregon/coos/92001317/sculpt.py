#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001317 Cary, Leo J., House, Coquille -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st American Foursquare Craftsman, horizontal lap siding, hipped roof 4 hipped dormers deep eaves exposed rafters, full-width porch battered posts cast-stone bases, faces south; photo front/side
# Footprint-rooted on Overture GERS 96845816-857b-4e82-894a-04cd1a38d109 (queue area 169 m2, height 4.3207688331604, floors None, score 74.7).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'96845816-857b-4e82-894a-04cd1a38d109','version':4,
  'outline':[[-124.1830708,43.1750206],[-124.1829375,43.1750206],[-124.1829375,43.1751614],[-124.1830708,43.1751614],[-124.1830708,43.1750206]]},
]
footprints.use(FOOTPRINTS, name='Cary, Leo J., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92001317'; AZ=180; EAVE=7.0; TOTAL=10.4; FRONT=0
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.34, 0.32, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=1.08; bcy=1.56; EDGE_DIR=[1.000,0.000]; NORM=[0.000,-1.000]
hip_prism(b,bcx,bcy,10.8,15.6,EAVE,TOTAL,over=0.45,yaw=0.000,ridge_frac=0.45)
panels(b,0,3,0.9,2.7,w=0.95,arch=False,door_at=1)  # edge 0 L=10.8m floor0
panels(b,0,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 0 L=10.8m floor1
panels(b,1,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 1 L=15.6m floor0
panels(b,1,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 1 L=15.6m floor1
panels(b,2,3,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor0
panels(b,2,3,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 2 L=10.8m floor1
panels(b,3,5,0.9,2.7,w=0.95,arch=False,door_at=None)  # edge 3 L=15.6m floor0
panels(b,3,5,3.9,5.7,w=0.95,arch=False,door_at=None)  # edge 3 L=15.6m floor1
b.porch(FRONT,width_frac=0.95,h=3.0,depth=2.2)
dormer(b,-0.22,-3.74,8.02,w=1.15,d=1.25,h=1.15,yaw=0.000)
dormer(b,2.38,-3.74,8.02,w=1.15,d=1.25,h=1.15,yaw=0.000)
b.chimney(0.00,0.00,TOTAL+0.75)
# render1 fix: render1: south porch faced away, hip too shallow vs photo; camera SE 3/4, ridge raised, dormers raised

# Independent review fix: four hipped dormers were two buried boxes and full porch had no battered posts; enlarged dormers, battered-post porch with solid rail and dining bay added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.95,h=3.0,depth=2.2,ncols=5)
bay(b,(FRONT+1)%len(b.edges()),t=0.5,w=2.8,depth=0.9,h0=0.3,h1=5.8)
band2(b,0,0.9,'stone',0.16)
dormer(b,-0.22,-3.74,7.57,w=2.1,d=1.65,h=1.7,yaw=0.000)  # enlarged dormer (was buried)
dormer(b,2.38,-3.74,7.57,w=2.1,d=1.65,h=1.7,yaw=0.000)  # enlarged dormer (was buried)
chimney_at(b,b.cx+(0.00),b.cy+(0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st American Foursquare Craftsman, horizontal lap siding, hipped roof 4 hipped dormers deep eaves exposed rafters, full-width porch battered posts cast-stone bases, faces south; photo front/side','Queue footprint 169m2 height 4.3207688331604 floors None score 74.7 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
