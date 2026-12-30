#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002322 Stratton-Cornelius House, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 3st Queen Anne cruciform 62x40ft, gable roof, brick basement, full-width 1st porch, elliptical 2nd balcony, projecting bays, eyebrow/dormer, 3 brick chimneys, shingle/clapboard; panorama photo
# Footprint-rooted on Overture GERS 9850d188-fc36-459e-92c5-cbaa5af031da (queue area 236 m2, height 9.9, floors 3, score 76.5). Front edge 6 (S, 5.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9850d188-fc36-459e-92c5-cbaa5af031da','version':1,
  'outline':[[-122.6963269,45.5224718],[-122.6964021,45.5224711],[-122.6964013,45.5224255],[-122.6964895,45.5224247],[-122.6964864,45.5222473],[-122.6964187,45.5222478],[-122.6964192,45.5222793],[-122.6963509,45.5222798],[-122.6963517,45.5223235],[-122.6963341,45.5223236],[-122.696335,45.5223735],[-122.6963533,45.5223734],[-122.6963535,45.5223877],[-122.6963378,45.5223879],[-122.696338,45.5223963],[-122.6963326,45.5223977],[-122.6963293,45.5223996],[-122.6963269,45.5224019],[-122.6963257,45.5224054],[-122.6963269,45.5224718]]},
]
footprints.use(FOOTPRINTS, name='Stratton-Cornelius House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002322'; AZ=35; EAVE=9.6; TOTAL=13.2; FRONT=6
b=B(REF,wall=(0.74, 0.66, 0.52),roof=(0.34, 0.31, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-rooted gable (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 0 L=5.9m floor0
panels(b,0,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 0 L=5.9m floor1
panels(b,0,2,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 0 L=5.9m floor2
panels(b,1,1,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 1 L=5.0m floor0
panels(b,1,1,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 1 L=5.0m floor1
panels(b,1,1,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 1 L=5.0m floor2
panels(b,2,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor0
panels(b,2,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor1
panels(b,2,2,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor2
panels(b,3,6,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 3 L=19.6m floor0
panels(b,3,6,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 3 L=19.6m floor1
panels(b,3,6,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 3 L=19.6m floor2
panels(b,4,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 4 L=5.3m floor0
panels(b,4,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 4 L=5.3m floor1
panels(b,4,2,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 4 L=5.3m floor2
panels(b,5,1,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 5 L=3.5m floor0
panels(b,5,1,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 5 L=3.5m floor1
panels(b,5,1,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 5 L=3.5m floor2
panels(b,6,2,0.85,2.71,w=0.95,arch=False,door_at=1)  # edge 6 L=5.3m floor0
panels(b,6,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 6 L=5.3m floor1
panels(b,6,2,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 6 L=5.3m floor2
panels(b,7,1,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 7 L=4.8m floor0
panels(b,7,1,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 7 L=4.8m floor1
panels(b,7,1,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 7 L=4.8m floor2
panels(b,9,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 9 L=5.5m floor0
panels(b,9,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 9 L=5.5m floor1
panels(b,9,2,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 9 L=5.5m floor2
panels(b,17,2,0.85,2.71,w=0.95,arch=False,door_at=None)  # edge 17 L=7.3m floor0
panels(b,17,2,4.05,5.91,w=0.95,arch=False,door_at=None)  # edge 17 L=7.3m floor1
panels(b,17,2,7.25,9.11,w=0.95,arch=False,door_at=None)  # edge 17 L=7.3m floor2
# render1 fix: porch/balcony missing; porch, balcony, bay and chimney added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=3.10,depth=2.0,ncols=4)
bay(b,FRONT,t=0.5,w=2.93,depth=1.5,h0=4.61,h1=5.61,mat='trim')
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=5.80)
chimney_at(b,5.59,-0.75,13.90,s=0.70)
dormer(b,-2.61,-7.91,9.05,w=1.25,d=1.35,h=1.25,yaw=1.581)
dormer(b,-0.26,-7.88,9.05,w=1.25,d=1.35,h=1.25,yaw=1.581)
# Independent reviewer fix (tranche25, separate agent): full-width facade porch extended across both south segments, chimney slimmed, eyebrow dormer
porch_cols(b,4,width_frac=0.95,h=3.10,depth=2.0,ncols=4)  # reviewer: porch runs width of facade, second south segment (Sec7)
bay(b,FRONT,t=0.5,w=4.50,depth=1.4,h0=3.15,h1=3.85,mat='trim')  # reviewer: elliptical balcony band
finish(b,EAVE,TOTAL,['3st Queen Anne cruciform 62x40ft, gable roof, brick basement, full-width 1st porch, elliptical 2nd balcony, projecting bays, eyebrow/dormer, 3 brick chimneys, shingle/clapboard; panorama photo','Queue footprint 236m2 height 9.9 floors 3 score 76.5 front edge 6 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
