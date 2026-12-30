#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001706 Bishop's House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 3st Victorian Gothic 24ft wide south front brick/stucco/cast iron dull yellow, pointed-arch windows pediment verticality, high ceilings; photo south-facing front
# Footprint-rooted on Overture GERS a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a (queue area 208 m2, height 17.3, floors 3, score 74.0).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a','version':1,
  'outline':[[-122.6740183,45.5202239],[-122.6739163,45.5201969],[-122.6738052,45.5204026],[-122.6739072,45.5204296],[-122.6740183,45.5202239]]},
]
footprints.use(FOOTPRINTS, name="Bishop's House")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='74001706'; AZ=180; EAVE=13.5; TOTAL=16.8; FRONT=0
b=B(REF,wall=(0.78, 0.68, 0.42),roof=(0.32, 0.3, 0.28),trim=(0.88, 0.82, 0.62),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
band(b,4.2,4.6,'trim',0.12)
bcx=1.66; bcy=1.98; EDGE_DIR=[0.936,-0.351]; NORM=[-0.351,-0.936]
gable_prism(b,bcx,bcy,8.6,24.3,EAVE,TOTAL,axis='y',over=0.4,yaw=-0.359)
panels(b,0,3,0.6,3.6,w=1.0,arch=True,door_at=1)  # edge 0 L=8.5m floor0
panels(b,0,3,5.0,8.2,w=1.0,arch=True,door_at=None)  # edge 0 L=8.5m floor1
panels(b,0,3,9.6,12.8,w=1.0,arch=True,door_at=None)  # edge 0 L=8.5m floor2
panels(b,1,9,0.6,3.6,w=1.0,arch=True,door_at=None)  # edge 1 L=24.3m floor0
panels(b,1,9,5.0,8.2,w=1.0,arch=True,door_at=None)  # edge 1 L=24.3m floor1
panels(b,1,9,9.6,12.8,w=1.0,arch=True,door_at=None)  # edge 1 L=24.3m floor2
panels(b,2,3,0.6,3.6,w=1.0,arch=True,door_at=None)  # edge 2 L=8.5m floor0
panels(b,2,3,5.0,8.2,w=1.0,arch=True,door_at=None)  # edge 2 L=8.5m floor1
panels(b,2,3,9.6,12.8,w=1.0,arch=True,door_at=None)  # edge 2 L=8.5m floor2
panels(b,3,9,0.6,3.6,w=1.0,arch=True,door_at=None)  # edge 3 L=24.3m floor0
panels(b,3,9,5.0,8.2,w=1.0,arch=True,door_at=None)  # edge 3 L=24.3m floor1
panels(b,3,9,9.6,12.8,w=1.0,arch=True,door_at=None)  # edge 3 L=24.3m floor2
# render1 fix: render1: camera showed long brick side, narrow Gothic south front edge-on; camera swung to south front

# Independent review fix: narrow south front lacked large third-storey pedimented pointed-arch window and story bands; tall arched front, pediment gablet and bands added, dull-yellow/blue-green accents
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
arch_front(b,FRONT,t=0.5,w=3.1,h0=8.2,h1=12.7)
gablet(b,FRONT,t=0.5,w=5.4,h0=12.6,h=TOTAL+0.7)
band2(b,4.2,4.65,'accent',0.2); band2(b,8.7,9.1,'accent',0.2); band2(b,13.1,13.55,'trim',0.24)
[arch_front(b,FRONT,t=t,w=1.5,h0=0.4,h1=4.0) for t in (0.25,0.5,0.75)]
finish(b,EAVE,TOTAL,['3st Victorian Gothic 24ft wide south front brick/stucco/cast iron dull yellow, pointed-arch windows pediment verticality, high ceilings; photo south-facing front','Queue footprint 208m2 height 17.3 floors 3 score 74.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=305,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
