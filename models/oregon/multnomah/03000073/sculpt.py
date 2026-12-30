#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 03000073 Martin, George W. and Hannah,--John B. and Minnie Hosford House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1892 Queen Anne 2st rectangular 27x47ft +1st rear extension, front/south cut-away bays supporting decorative-shingle gables, drop-lap clapboard+shingles, brick daylight basement, porch balcony; photo twin front gables porch bay
# Footprint-rooted on Overture GERS 953438d0-deda-4086-a698-4d8d3178ff97 (queue area 174 m2, height 9.7, floors 2, score 45.0). Front edge 4 (W, 9.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'953438d0-deda-4086-a698-4d8d3178ff97','version':1,
  'outline':[[-122.6561816,45.537056],[-122.6561818,45.537096],[-122.6562721,45.5370958],[-122.6562721,45.5370837],[-122.6564013,45.5370834],[-122.6564009,45.5369987],[-122.6563377,45.5369989],[-122.6563377,45.5369829],[-122.6562627,45.5369831],[-122.6562627,45.5369942],[-122.6562004,45.5369944],[-122.6562007,45.5370559],[-122.6561816,45.537056]]},
]
footprints.use(FOOTPRINTS, name='Martin, George W. and Hannah,--John B. and Minnie Hosford House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='03000073'; AZ=270; EAVE=6.6; TOTAL=10.0; FRONT=4
b=B(REF,wall=(0.8, 0.74, 0.62),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.88, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable roof
panels(b,0,1,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 0 L=4.4m floor0
panels(b,0,1,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 0 L=4.4m floor1
panels(b,1,2,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 1 L=7.0m floor0
panels(b,1,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 1 L=7.0m floor1
panels(b,3,3,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 3 L=10.1m floor0
panels(b,3,3,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 3 L=10.1m floor1
panels(b,4,3,0.85,2.57,w=0.95,arch=False,door_at=1)  # edge 4 L=9.4m floor0
panels(b,4,3,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 4 L=9.4m floor1
panels(b,5,1,0.85,2.57,w=1.25,arch=False,door_at=None)  # edge 5 L=4.9m floor0
panels(b,5,1,4.15,5.87,w=1.25,arch=False,door_at=None)  # edge 5 L=4.9m floor1
panels(b,7,2,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor0
panels(b,7,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 7 L=5.8m floor1
panels(b,9,1,0.85,2.57,w=1.25,arch=False,door_at=None)  # edge 9 L=4.9m floor0
panels(b,9,1,4.15,5.87,w=1.25,arch=False,door_at=None)  # edge 9 L=4.9m floor1
panels(b,10,2,0.85,2.57,w=0.95,arch=False,door_at=None)  # edge 10 L=6.8m floor0
panels(b,10,2,4.15,5.87,w=0.95,arch=False,door_at=None)  # edge 10 L=6.8m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.72,w=2.5,depth=0.9,h0=0.4,h1=3.3)
porch_cols(b,FRONT,width_frac=0.55,h=3.0,depth=1.9,ncols=4,t_off=-0.15)
gablet(b,FRONT,t=0.72,w=3.2,h0=6.4,h=9.8)
chimney_at(b,2.0,1.0,10.4,s=0.8)  # render1 fix: brick chimney
# Independent reviewer fix (tranche27, separate agent): second front gable and porch balcony added (twin-gable photo), bay glass reduced, chimney seated on roof
gablet(b,FRONT,t=0.28,w=3.0,h0=6.4,h=9.8)  # reviewer: second front gable (photo twin gables)
bay(b,FRONT,t=0.35,w=4.5,depth=1.4,h0=3.3,h1=3.65,mat='trim')  # reviewer: porch balcony deck (photo)
finish(b,EAVE,TOTAL,['1892 Queen Anne 2st rectangular 27x47ft +1st rear extension, front/south cut-away bays supporting decorative-shingle gables, drop-lap clapboard+shingles, brick daylight basement, porch balcony; photo twin front gables porch bay','Queue footprint 174m2 height 9.7 floors 2 score 45.0 front edge 4 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
