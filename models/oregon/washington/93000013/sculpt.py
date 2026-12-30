#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 93000013 Feldman, Adam and Johanna, House, Portland -- MANUAL bespoke sculpt, Oregon tranche19.
# Evidence read/viewed: 2st Rural Gothic T-plan weatherboard gable roofs, gabled projections 3 elevations fancy ornament pointed-arch paired windows, polygonal bays S/W, SE front porch spindlework; photo east front
# Footprint-rooted on Overture GERS 15ad9dbe-67ea-49a7-b7bf-b0973923eadb (queue area 156 m2, height 9.1, floors None, score 73.8).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'15ad9dbe-67ea-49a7-b7bf-b0973923eadb','version':1,
  'outline':[[-122.7675704,45.4669666],[-122.7676055,45.4669664],[-122.7676065,45.4669935],[-122.7676572,45.4669932],[-122.7676561,45.4669654],[-122.7676854,45.4669652],[-122.7676845,45.4669439],[-122.7676943,45.4669439],[-122.767694,45.4668877],[-122.7676882,45.466842],[-122.7676687,45.4668421],[-122.7676684,45.4668338],[-122.7675866,45.4668344],[-122.7675868,45.4668416],[-122.7675654,45.4668417],[-122.7675653,45.4668878],[-122.7675575,45.466888],[-122.7675598,45.4669459],[-122.7675696,45.4669459],[-122.7675704,45.4669666]]},
]
footprints.use(FOOTPRINTS, name='Feldman, Adam and Johanna, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93000013'; AZ=90; EAVE=6.2; TOTAL=9.4; FRONT=16
b=B(REF,wall=(0.42, 0.36, 0.32),roof=(0.32, 0.3, 0.28),trim=(0.93, 0.91, 0.86),accent=(0.25, 0.28, 0.3)); b.colors['brick']=(0.55,0.32,0.26)
b.walls(EAVE,mat='wall')
bcx=-0.30; bcy=-0.12; EDGE_DIR=[-0.028,1.000]; NORM=[1.000,0.028]
b.gable_roof(EAVE,TOTAL,axis=EDGE_DIR)
panels(b,0,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 0 L=2.7m floor0
panels(b,0,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 0 L=2.7m floor1
panels(b,1,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 1 L=3.0m floor0
panels(b,1,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 1 L=3.0m floor1
panels(b,2,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 2 L=4.0m floor0
panels(b,2,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 2 L=4.0m floor1
panels(b,3,1,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 3 L=3.1m floor0
panels(b,3,1,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 3 L=3.1m floor1
panels(b,7,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 7 L=6.2m floor0
panels(b,7,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 7 L=6.2m floor1
panels(b,8,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 8 L=5.1m floor0
panels(b,8,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 8 L=5.1m floor1
panels(b,11,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 11 L=6.4m floor0
panels(b,11,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 11 L=6.4m floor1
panels(b,14,2,0.9,2.7,w=0.95,arch=True,door_at=None)  # edge 14 L=5.1m floor0
panels(b,14,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 14 L=5.1m floor1
panels(b,16,2,0.9,2.7,w=0.95,arch=True,door_at=1)  # edge 16 L=6.4m floor0
panels(b,16,2,3.9,5.7,w=0.95,arch=True,door_at=None)  # edge 16 L=6.4m floor1
b.porch(FRONT,width_frac=0.5,h=2.8,depth=1.9)
b.chimney(-0.09,0.18,TOTAL+0.75)
# render1 fix: render1: east front bays sparse vs paired pointed-arch windows; spacing tightened

# Independent review fix: fancy front gable ornament, spindle porch and polygonal bays missing and walls too dark; front gablet, columned porch, bays and lighter weatherboard added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); _mid=[(_a[0]+_c[0])/2,(_a[1]+_c[1])/2]
b.colors['wall']=(0.72,0.68,0.60)
gablet(b,FRONT,t=0.5,w=4.0,h0=EAVE-1.6,h=TOTAL+0.6); arch_front(b,FRONT,t=0.5,w=1.7,h0=EAVE-0.8,h1=TOTAL-0.5)
porch_cols(b,FRONT,width_frac=0.55,h=2.8,depth=2.0,ncols=4)
bay(b,(FRONT+4)%len(b.edges()),t=0.5,w=2.8,depth=0.9,h0=0.3,h1=3.4)
chimney_at(b,b.cx+(-0.09),b.cy+(0.18),TOTAL+1.25,mat='brick',s=1.0)
finish(b,EAVE,TOTAL,['2st Rural Gothic T-plan weatherboard gable roofs, gabled projections 3 elevations fancy ornament pointed-arch paired windows, polygonal bays S/W, SE front porch spindlework; photo east front','Queue footprint 156m2 height 9.1 floors None score 73.8 front edge 16'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=125,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
