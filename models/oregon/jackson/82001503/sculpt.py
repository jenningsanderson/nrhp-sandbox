#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82001503 Chappell-Swedenburg House, Ashland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2.5st Colonial Revival frame 43x55ft E-W axis, hipped roof deck+balustrade urn finials, pedimented facade, Ionic veranda columns/pilasters, north principal facade; photo north facade c1905
# Footprint-rooted on Overture GERS 539009f0-7dc0-4dde-b69f-a7cbff824273 (queue area 410 m2, height 6.8050456047058105, floors None, score 73.9).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'539009f0-7dc0-4dde-b69f-a7cbff824273','version':4,
  'outline':[[-122.6988488,42.1883268],[-122.6989475,42.188327],[-122.6989481,42.1881484],[-122.6987659,42.188148],[-122.6987659,42.1881711],[-122.6986956,42.1881709],[-122.6986953,42.1882457],[-122.6986831,42.1882585],[-122.6986809,42.1882865],[-122.6987005,42.1883001],[-122.6987004,42.1883281],[-122.6987616,42.1883282],[-122.6987616,42.1883355],[-122.6988488,42.1883356],[-122.6988488,42.1883268]]},
]
footprints.use(FOOTPRINTS, name='Chappell-Swedenburg House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82001503'; AZ=0; EAVE=7.2; TOTAL=10.8; FRONT=0
b=B(REF,wall=(0.87, 0.84, 0.78),roof=(0.35, 0.33, 0.31),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-3.11; bcy=-3.02; EDGE_DIR=[-1.000,0.003]; NORM=[0.003,1.000]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR,hip=True)
panels(b,0,3,0.9,2.8,w=0.95,arch=False,door_at=1)  # edge 0 L=8.1m floor0
panels(b,0,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 0 L=8.1m floor1
panels(b,1,6,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 1 L=19.7m floor0
panels(b,1,6,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 1 L=19.7m floor1
panels(b,2,5,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 2 L=15.0m floor0
panels(b,2,5,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 2 L=15.0m floor1
panels(b,3,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 3 L=2.6m floor0
panels(b,3,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 3 L=2.6m floor1
panels(b,4,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 4 L=5.8m floor0
panels(b,4,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 4 L=5.8m floor1
panels(b,5,3,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 5 L=8.3m floor0
panels(b,5,3,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 5 L=8.3m floor1
panels(b,7,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 7 L=3.1m floor0
panels(b,7,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 7 L=3.1m floor1
panels(b,9,1,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 9 L=3.1m floor0
panels(b,9,1,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 9 L=3.1m floor1
panels(b,10,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 10 L=5.0m floor0
panels(b,10,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 10 L=5.0m floor1
panels(b,12,2,0.9,2.8,w=0.95,arch=False,door_at=None)  # edge 12 L=7.2m floor0
panels(b,12,2,4.0,5.9,w=0.95,arch=False,door_at=None)  # edge 12 L=7.2m floor1
b.porch(FRONT,width_frac=0.95,h=3.1,depth=2.2)
b.chimney(-3.53,-2.57,TOTAL+0.75)
# render1 fix: render1: veranda too narrow, hip shallow vs deck roof photo; porch widened, ridge raised, held retained

# Independent review fix: held veranda, pedimented facade, roof deck balustrade and pedimented dormers missing; Ionic veranda, pediment gablet, deck rail band and dormers added (still held)
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
porch_cols(b,FRONT,width_frac=0.95,h=3.1,depth=2.2,ncols=7)
porch_cols(b,FRONT,width_frac=0.95,h=4.05,depth=2.2,ncols=7,roof_mat='trim')
gablet(b,FRONT,t=0.5,w=5.0,h0=EAVE-1.8,h=TOTAL+0.3)
band2(b,TOTAL-0.55,TOTAL+0.05,'trim',-1.4)
[dormer(b,_mid[0]+(_c[0]-_a[0])*(t-0.5)*0.6+_n[0]*3.4,_mid[1]+(_c[1]-_a[1])*(t-0.5)*0.6+_n[1]*3.4,EAVE+0.7,w=1.9,d=1.5,h=1.5,yaw=_yaw) for t in (0.3,0.7)]
chimney_at(b,b.cx+(-3.53),b.cy+(-2.57),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival frame 43x55ft E-W axis, hipped roof deck+balustrade urn finials, pedimented facade, Ionic veranda columns/pilasters, north principal facade; photo north facade c1905','Queue footprint 410m2 height 6.8050456047058105 floors None score 73.9 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 410m2 oversize vs 43x55ft house (220m2); merges additions/extra mass, modelled on footprint, needs rematch',mismatch='footprint-oversize-merged',az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
