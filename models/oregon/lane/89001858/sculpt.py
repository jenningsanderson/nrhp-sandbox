#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89001858 Beta Theta Pi Fraternity House, Old, Eugene -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Craftsman foursquare weatherboard south-facing, full-height basement, compatible 1930s north 2st addition within footprint, full front porch, tall brick chimney; photo south elevation ca1910
# Footprint-rooted on Overture GERS 21b590bc-1d74-4327-a126-eb0ff1f224ff (queue area 342 m2, height 7.767798900604248, floors None, score 74.6).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'21b590bc-1d74-4327-a126-eb0ff1f224ff','version':2,
  'outline':[[-123.086894,44.046765],[-123.0869,44.046943],[-123.087116,44.046939],[-123.08711,44.046761],[-123.086894,44.046765]]},
]
footprints.use(FOOTPRINTS, name='Beta Theta Pi Fraternity House, Old')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89001858'; AZ=180; EAVE=8.2; TOTAL=11.8; FRONT=3
b=B(REF,wall=(0.86, 0.83, 0.76),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-1.78; bcy=1.92; EDGE_DIR=[1.000,0.026]; NORM=[0.026,-1.000]
hip_prism(b,bcx,bcy,17.3,19.7,EAVE,TOTAL,over=0.45,yaw=0.026,ridge_frac=0.45)
panels(b,0,6,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 0 L=19.7m floor0
panels(b,0,6,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 0 L=19.7m floor1
panels(b,0,6,6.7,8.0,w=0.95,arch=False,door_at=None)  # edge 0 L=19.7m floor2
panels(b,1,6,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 1 L=17.3m floor0
panels(b,1,6,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 1 L=17.3m floor1
panels(b,1,6,6.7,8.0,w=0.95,arch=False,door_at=None)  # edge 1 L=17.3m floor2
panels(b,2,6,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 2 L=19.7m floor0
panels(b,2,6,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 2 L=19.7m floor1
panels(b,2,6,6.7,8.0,w=0.95,arch=False,door_at=None)  # edge 2 L=19.7m floor2
panels(b,3,6,0.9,2.6,w=0.95,arch=False,door_at=3)  # edge 3 L=17.3m floor0
panels(b,3,6,3.8,5.5,w=0.95,arch=False,door_at=None)  # edge 3 L=17.3m floor1
panels(b,3,6,6.7,8.0,w=0.95,arch=False,door_at=None)  # edge 3 L=17.3m floor2
b.porch(FRONT,width_frac=0.9,h=3.0,depth=2.2)
dormer(b,-1.61,-4.77,9.28,w=1.15,d=1.25,h=1.15,yaw=0.026)
b.chimney(0.00,-0.00,TOTAL+0.75)
# render1 fix: render1: south porch faced away, hip shallow; camera SE 3/4, ridge raised to photo pitch

# Independent review fix: front hipped dormer buried, full porch postless, crescent/three-sided bay missing; wide dormer, round-column porch, bay and modillion band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.9,h=3.0,depth=2.2,ncols=6)
bay(b,FRONT,t=0.5,w=3.4,depth=1.1,h0=0.3,h1=6.2)
dormer(b,_mid[0]+_n[0]*3.0,_mid[1]+_n[1]*3.0,EAVE+0.8,w=3.6,d=1.8,h=1.7,yaw=_yaw)
band2(b,EAVE-0.55,EAVE-0.15,'trim',0.22)
chimney_at(b,b.cx+(0.00),b.cy+(-0.00),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Craftsman foursquare weatherboard south-facing, full-height basement, compatible 1930s north 2st addition within footprint, full front porch, tall brick chimney; photo south elevation ca1910','Queue footprint 342m2 height 7.767798900604248 floors None score 74.6 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=35,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
