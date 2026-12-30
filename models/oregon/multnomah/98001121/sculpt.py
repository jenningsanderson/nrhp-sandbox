#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98001121 Povey, John E. G., House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne/Eastlake 2st 28x46ft shingle walls, steep gable, round art-glass window, ornate porch spindlework; photo gable front round window
# Footprint-rooted on Overture GERS 0b877c17-db6d-4777-bcd2-0ac57567450d (queue area 116 m2, height 10.3, floors 3, score 34.3). Front edge 3 (11.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0b877c17-db6d-4777-bcd2-0ac57567450d','version':1,
  'outline':[[-122.6520841,45.5373452],[-122.6521687,45.5373444],[-122.6521682,45.5373158],[-122.652189,45.5373156],[-122.6521871,45.5372105],[-122.6521261,45.537211],[-122.6521263,45.5372258],[-122.6520827,45.5372262],[-122.6520835,45.5372687],[-122.6520706,45.5372688],[-122.6520715,45.5373167],[-122.6520835,45.5373166],[-122.6520841,45.5373452]]},
]
footprints.use(FOOTPRINTS, name='Povey, John E. G., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='98001121'; AZ=-119; EAVE=6.4; TOTAL=10.8; FRONT=3
b=B(REF,wall=(0.72, 0.62, 0.52),roof=(0.32, 0.29, 0.27),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=6.6m floor0
panels(b,0,2,3.75,5.30,w=0.95,arch=False)  # edge 0 L=6.6m floor1
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=3.2m floor0
panels(b,1,1,3.75,5.30,w=0.95,arch=False)  # edge 1 L=3.2m floor1
panels(b,3,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 3 L=11.6m floor0
panels(b,3,3,3.75,5.30,w=0.95,arch=False)  # edge 3 L=11.6m floor1
panels(b,4,1,0.85,2.40,w=0.95,arch=False)  # edge 4 L=4.8m floor0
panels(b,4,1,3.75,5.30,w=0.95,arch=False)  # edge 4 L=4.8m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=3.4m floor0
panels(b,6,1,3.75,5.30,w=0.95,arch=False)  # edge 6 L=3.4m floor1
panels(b,7,1,0.85,2.40,w=0.95,arch=False)  # edge 7 L=4.7m floor0
panels(b,7,1,3.75,5.30,w=0.95,arch=False)  # edge 7 L=4.7m floor1
panels(b,9,2,0.85,2.40,w=0.95,arch=False)  # edge 9 L=5.3m floor0
panels(b,9,2,3.75,5.30,w=0.95,arch=False)  # edge 9 L=5.3m floor1
panels(b,11,1,0.85,2.40,w=0.95,arch=False)  # edge 11 L=3.2m floor0
panels(b,11,1,3.75,5.30,w=0.95,arch=False)  # edge 11 L=3.2m floor1
porch_cols(b,FRONT,width_frac=0.8,h=2.9,depth=2.0,ncols=5); arch_front(b,FRONT,t=0.68,w=1.8,h0=3.8,h1=6.0)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo
gablet(b,FRONT,t=0.5,w=3.4,h0=6.2,h=10.6); chimney_at(b,b.cx-2,b.cy-3,11.4)
# Independent reviewer fix (tranche29, separate agent): azimuth to south front 3/4; round art-glass arch kept at scale
finish(b,EAVE,TOTAL,['Queen Anne/Eastlake 2st 28x46ft shingle walls, steep gable, round art-glass window, ornate porch spindlework; photo gable front round window','Queue footprint 116m2 height 10.3 floors 3 score 34.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
