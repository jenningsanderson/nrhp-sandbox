#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83002176 White, Catherine, House, Portland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Queen Anne 2.5st frame 40x40ft, steep hip flared eaves, front/side gables dormer, 2st beveled bay, wrap veranda Tuscan columns, flare chimney; hillside photo
# Footprint-rooted on Overture GERS 26f41275-db27-4ae3-b094-f4fda7237d8b (queue area 143 m2, height 6.4266815185546875, floors 3, score 34.4). Front edge 6 (8.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'26f41275-db27-4ae3-b094-f4fda7237d8b','version':2,
  'outline':[[-122.6908532,45.5120316],[-122.6909025,45.5120454],[-122.6909181,45.5120167],[-122.6909265,45.5120194],[-122.6909579,45.511965],[-122.690917,45.511953],[-122.6909248,45.5119392],[-122.6908207,45.5119099],[-122.6908167,45.5119158],[-122.6908069,45.5119131],[-122.6907873,45.5119487],[-122.6907986,45.5119524],[-122.6907621,45.5120157],[-122.6908479,45.5120395],[-122.6908532,45.5120316]]},
]
footprints.use(FOOTPRINTS, name='White, Catherine, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='83002176'; AZ=-52; EAVE=6.6; TOTAL=10.4; FRONT=6
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.32, 0.29, 0.27),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=4.1m floor0
panels(b,0,1,3.85,5.40,w=0.95,arch=False)  # edge 0 L=4.1m floor1
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=3.4m floor0
panels(b,1,1,3.85,5.40,w=0.95,arch=False)  # edge 1 L=3.4m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=6.5m floor0
panels(b,3,2,3.85,5.40,w=0.95,arch=False)  # edge 3 L=6.5m floor1
panels(b,4,1,0.85,2.40,w=0.95,arch=False)  # edge 4 L=3.5m floor0
panels(b,4,1,3.85,5.40,w=0.95,arch=False)  # edge 4 L=3.5m floor1
panels(b,6,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 6 L=8.7m floor0
panels(b,6,3,3.85,5.40,w=0.95,arch=False)  # edge 6 L=8.7m floor1
panels(b,9,1,0.85,2.40,w=0.95,arch=False)  # edge 9 L=4.2m floor0
panels(b,9,1,3.85,5.40,w=0.95,arch=False)  # edge 9 L=4.2m floor1
panels(b,11,2,0.85,2.40,w=0.95,arch=False)  # edge 11 L=7.6m floor0
panels(b,11,2,3.85,5.40,w=0.95,arch=False)  # edge 11 L=7.6m floor1
panels(b,12,2,0.85,2.40,w=0.95,arch=False)  # edge 12 L=7.2m floor0
panels(b,12,2,3.85,5.40,w=0.95,arch=False)  # edge 12 L=7.2m floor1
bay(b,FRONT,t=0.62,w=3.2,depth=1.0,h0=0.3,h1=3.10); bay(b,FRONT,t=0.62,w=3.2,depth=1.0,h0=3.60,h1=6.4)  # reviewer: bay glass slab split per story; porch_cols(b,FRONT,width_frac=0.6,h=2.9,depth=1.9,ncols=4,t_off=-0.12)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
gablet(b,FRONT,t=0.5,w=2.6,h0=6.4,h=10.2); chimney_at(b,b.cx-2,b.cy-2,11.0)
# Independent reviewer fix (tranche29, separate agent): 2-story beveled bay glass slab split per story, azimuth to front
finish(b,EAVE,TOTAL,['Queen Anne 2.5st frame 40x40ft, steep hip flared eaves, front/side gables dormer, 2st beveled bay, wrap veranda Tuscan columns, flare chimney; hillside photo','Queue footprint 143m2 height 6.4266815185546875 floors 3 score 34.4 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
