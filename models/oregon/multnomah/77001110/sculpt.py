#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 77001110 Concord Building, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 6st Concord Building 50x95ft corner, rust Japanese brick above stone 1st story, 5 bays, center entry bay, flat roof parapet; photo from northeast
# Footprint-rooted on Overture GERS a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1 (queue area 438 m2, height 24.5, floors 5, score 74.5).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1','version':1,
  'outline':[[-122.673726,45.5198213],[-122.6736565,45.5199505],[-122.6738274,45.5199956],[-122.6739984,45.5200408],[-122.6740679,45.5199116],[-122.673726,45.5198213]]},
]
footprints.use(FOOTPRINTS, name='Concord Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='77001110'; AZ=0; EAVE=21.0; TOTAL=21.6; FRONT=2
b=B(REF,wall=(0.55, 0.36, 0.3),roof=(0.3, 0.3, 0.3),trim=(0.8, 0.76, 0.68),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,3.9,4.3,'trim',0.12)
bcx=-2.22; bcy=0.83; EDGE_DIR=[-0.936,0.351]; NORM=[0.351,0.936]
b.flat_roof(EAVE)
panels(b,0,4,0.6,3.4,w=1.1,arch=False,door_at=None)  # edge 0 L=15.3m floor0
panels(b,0,4,4.6,7.0,w=1.1,arch=False,door_at=None)  # edge 0 L=15.3m floor1
panels(b,0,4,8.2,10.6,w=1.1,arch=False,door_at=None)  # edge 0 L=15.3m floor2
panels(b,0,4,11.8,14.2,w=1.1,arch=False,door_at=None)  # edge 0 L=15.3m floor3
panels(b,0,4,15.4,17.8,w=1.1,arch=False,door_at=None)  # edge 0 L=15.3m floor4
panels(b,0,4,19.0,20.8,w=1.1,arch=False,door_at=None)  # edge 0 L=15.3m floor5
panels(b,1,4,0.6,3.4,w=1.1,arch=False,door_at=None)  # edge 1 L=14.2m floor0
panels(b,1,4,4.6,7.0,w=1.1,arch=False,door_at=None)  # edge 1 L=14.2m floor1
panels(b,1,4,8.2,10.6,w=1.1,arch=False,door_at=None)  # edge 1 L=14.2m floor2
panels(b,1,4,11.8,14.2,w=1.1,arch=False,door_at=None)  # edge 1 L=14.2m floor3
panels(b,1,4,15.4,17.8,w=1.1,arch=False,door_at=None)  # edge 1 L=14.2m floor4
panels(b,1,4,19.0,20.8,w=1.1,arch=False,door_at=None)  # edge 1 L=14.2m floor5
panels(b,2,4,0.6,3.4,w=1.1,arch=False,door_at=2)  # edge 2 L=14.2m floor0
panels(b,2,4,4.6,7.0,w=1.1,arch=False,door_at=None)  # edge 2 L=14.2m floor1
panels(b,2,4,8.2,10.6,w=1.1,arch=False,door_at=None)  # edge 2 L=14.2m floor2
panels(b,2,4,11.8,14.2,w=1.1,arch=False,door_at=None)  # edge 2 L=14.2m floor3
panels(b,2,4,15.4,17.8,w=1.1,arch=False,door_at=None)  # edge 2 L=14.2m floor4
panels(b,2,4,19.0,20.8,w=1.1,arch=False,door_at=None)  # edge 2 L=14.2m floor5
panels(b,3,4,0.6,3.4,w=1.1,arch=False,door_at=None)  # edge 3 L=15.3m floor0
panels(b,3,4,4.6,7.0,w=1.1,arch=False,door_at=None)  # edge 3 L=15.3m floor1
panels(b,3,4,8.2,10.6,w=1.1,arch=False,door_at=None)  # edge 3 L=15.3m floor2
panels(b,3,4,11.8,14.2,w=1.1,arch=False,door_at=None)  # edge 3 L=15.3m floor3
panels(b,3,4,15.4,17.8,w=1.1,arch=False,door_at=None)  # edge 3 L=15.3m floor4
panels(b,3,4,19.0,20.8,w=1.1,arch=False,door_at=None)  # edge 3 L=15.3m floor5
panels(b,4,8,0.6,3.4,w=1.1,arch=False,door_at=None)  # edge 4 L=28.5m floor0
panels(b,4,8,4.6,7.0,w=1.1,arch=False,door_at=None)  # edge 4 L=28.5m floor1
panels(b,4,8,8.2,10.6,w=1.1,arch=False,door_at=None)  # edge 4 L=28.5m floor2
panels(b,4,8,11.8,14.2,w=1.1,arch=False,door_at=None)  # edge 4 L=28.5m floor3
panels(b,4,8,15.4,17.8,w=1.1,arch=False,door_at=None)  # edge 4 L=28.5m floor4
panels(b,4,8,19.0,20.8,w=1.1,arch=False,door_at=None)  # edge 4 L=28.5m floor5
band(b,0,3.9,'stone',0.08)  # rock-cut stone first story
# render1 fix: render1: stone first story missing (band only at spandrel); stone base band added full first story

# Independent review fix: flat roof was an overhanging dark slab with no parapet, cornice, pilasters or entry emphasis; inset cap, parapet/cornice bands, front pilasters and arched entry added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
cap(b,TOTAL-0.15,mat='roof',off=-0.2)
band2(b,TOTAL-1.15,TOTAL-0.55,'trim',0.22)
band2(b,3.9,4.3,'trim',0.2)
arch_front(b,FRONT,t=0.5,w=3.2,h0=0.2,h1=4.0)
[b.box('trim',_a[0]+(_c[0]-_a[0])*t+_n[0]*0.14,_a[1]+(_c[1]-_a[1])*t+_n[1]*0.14,4.3,TOTAL-1.1,0.4,0.16,yaw=_yaw) for t in (0.08,0.29,0.5,0.71,0.92)]
finish(b,EAVE,TOTAL,['6st Concord Building 50x95ft corner, rust Japanese brick above stone 1st story, 5 bays, center entry bay, flat roof parapet; photo from northeast','Queue footprint 438m2 height 24.5 floors 5 score 74.5 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=215,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
