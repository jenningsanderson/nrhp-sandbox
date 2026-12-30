#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003329 Rogue Elk Hotel, Trail -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story frame hotel flat main roof, front gable over 2-level verandas 4x26ft paneled columns, encircling veranda wide front stair, double glass doors; photo south front
# Footprint-rooted on Overture GERS 1ac6a91c-917b-4a50-bb43-c9496b366e78 (queue area 267 m2, height None, floors None, score 34.0). Front edge 4 (211deg, 4.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1ac6a91c-917b-4a50-bb43-c9496b366e78','version':1,
  'outline':[[-122.7581667,42.6620333],[-122.7581741,42.6620494],[-122.7583673,42.6620012],[-122.7583444,42.6619512],[-122.7581917,42.6619892],[-122.7581752,42.6619532],[-122.7579434,42.6620111],[-122.7579757,42.6620817],[-122.7580184,42.6620711],[-122.7580258,42.6620872],[-122.7581546,42.6620551],[-122.7581343,42.6620106],[-122.7581476,42.6620072],[-122.7581603,42.6620349],[-122.7581667,42.6620333]]},
]
footprints.use(FOOTPRINTS, name='Rogue Elk Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003329'; AZ=264; EAVE=6.8; TOTAL=9.2; FRONT=4
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.44, 0.4, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,1,5,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 1 L=16.7m floor0
panels(b,1,5,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 1 L=16.7m floor1
panels(b,2,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,3,4,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 3 L=13.2m floor0
panels(b,3,4,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 3 L=13.2m floor1
panels(b,4,1,0.9,2.6,w=0.95,arch=False,door_at=0)  # edge 4 L=4.2m floor0
panels(b,4,1,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 4 L=4.2m floor1
panels(b,5,6,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 5 L=20.0m floor0
panels(b,5,6,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 5 L=20.0m floor1
panels(b,6,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 6 L=8.2m floor0
panels(b,6,2,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 6 L=8.2m floor1
panels(b,7,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 7 L=3.7m floor0
panels(b,7,1,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 7 L=3.7m floor1
panels(b,9,3,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 9 L=11.1m floor0
panels(b,9,3,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 9 L=11.1m floor1
panels(b,10,2,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 10 L=5.2m floor0
panels(b,10,2,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 10 L=5.2m floor1
panels(b,12,1,0.9,2.6,w=0.95,arch=False,door_at=None)  # edge 12 L=3.2m floor0
panels(b,12,1,4.2,6.0,w=0.95,arch=False,door_at=None)  # edge 12 L=3.2m floor1
# bespoke features from nomination/photo: 2-story frame hotel flat main roof, front gable over 2-level verandas 4x26ft paneled columns, encircling veranda wide front stair, double glass doors
porch_cols(b,FRONT,width_frac=0.95,h=7.6,depth=2.6,ncols=4); gablet(b,FRONT,t=0.5,w=4.6,h0=7.2,h=9.2)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- bay(b,FRONT,t=0.5,w=4.4,depth=2.5,h0=3.55,h1=3.85,mat='trim')
bay(b,FRONT,t=0.5,w=4.4,depth=2.5,h0=3.55,h1=3.85,mat='trim')
# independent reviewer (tranche26, did not sculpt): 2-level veranda widened to 4x26ft columns/photo, balcony slab and front gable rescaled, azimuth to veranda front
finish(b,EAVE,TOTAL,['2-story frame hotel flat main roof, front gable over 2-level verandas 4x26ft paneled columns, encircling veranda wide front stair, double glass doors; photo south front','Queue footprint 267m2 height None floors None score 34.0 front edge 4 (211deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
