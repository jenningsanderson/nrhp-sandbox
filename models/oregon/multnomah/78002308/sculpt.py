#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 78002308 Beth Israel School, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 3-story brick Beth Israel School 57x94ft, cast-stone bands, full-height arched west windows Romanesque arches, grouped upper windows, gabled projections, lightwell; photo N/W
# Footprint-rooted on Overture GERS 0bbc0403-34a0-4711-a695-c293edb5cdd5 (queue area 530 m2, height 12.8, floors 3, score 34.8). Front edge 5 (292deg, 28.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0bbc0403-34a0-4711-a695-c293edb5cdd5','version':1,
  'outline':[[-122.6864055,45.5178129],[-122.6863625,45.5178015],[-122.6863015,45.5179142],[-122.6863415,45.5179248],[-122.6863043,45.5179933],[-122.6865109,45.5180483],[-122.6866396,45.5178106],[-122.686436,45.5177565],[-122.6864055,45.5178129]]},
]
footprints.use(FOOTPRINTS, name='Beth Israel School')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='78002308'; AZ=224; EAVE=12.8; TOTAL=13.8; FRONT=5
b=B(REF,wall=(0.58, 0.38, 0.3),roof=(0.4, 0.38, 0.36),trim=(0.84, 0.8, 0.72),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,0,1,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 0 L=3.6m floor0
panels(b,0,1,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 0 L=3.6m floor1
panels(b,0,1,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 0 L=3.6m floor2
panels(b,1,4,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 1 L=13.3m floor0
panels(b,1,4,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 1 L=13.3m floor1
panels(b,1,4,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 1 L=13.3m floor2
panels(b,2,1,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 2 L=3.3m floor0
panels(b,2,1,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 2 L=3.3m floor1
panels(b,2,1,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 2 L=3.3m floor2
panels(b,3,2,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 3 L=8.1m floor0
panels(b,3,2,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 3 L=8.1m floor1
panels(b,3,2,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 3 L=8.1m floor2
panels(b,4,5,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 4 L=17.2m floor0
panels(b,4,5,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 4 L=17.2m floor1
panels(b,4,5,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 4 L=17.2m floor2
panels(b,5,8,0.8,4.2,w=1.1,arch=True,door_at=4)  # edge 5 L=28.1m floor0
panels(b,5,8,5.8,8.2,w=1.1,arch=True,door_at=None)  # edge 5 L=28.1m floor1
panels(b,5,8,9.8,12.0,w=1.1,arch=True,door_at=None)  # edge 5 L=28.1m floor2
panels(b,6,5,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 6 L=17.0m floor0
panels(b,6,5,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 6 L=17.0m floor1
panels(b,6,5,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 6 L=17.0m floor2
panels(b,7,2,0.8,4.2,w=1.25,arch=True,door_at=None)  # edge 7 L=6.7m floor0
panels(b,7,2,5.8,8.2,w=1.25,arch=True,door_at=None)  # edge 7 L=6.7m floor1
panels(b,7,2,9.8,12.0,w=1.25,arch=True,door_at=None)  # edge 7 L=6.7m floor2
# bespoke features from nomination/photo: 3-story brick Beth Israel School 57x94ft, cast-stone bands, full-height arched west windows Romanesque arches, grouped upper windows, gabled projections, lightwell
band2(b,4.8,5.3,'trim',0.16); band2(b,9.0,9.4,'trim',0.16)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=3.6,h0=11.6,h=13.8); gablet(b,FRONT,t=0.18,w=2.6,h0=11.6,h=13.4); gablet(b,FRONT,t=0.82,w=2.6,h0=11.6,h=13.4)
gablet(b,FRONT,t=0.5,w=3.6,h0=11.6,h=13.8); gablet(b,FRONT,t=0.18,w=2.6,h0=11.6,h=13.4); gablet(b,FRONT,t=0.82,w=2.6,h0=11.6,h=13.4)
# independent reviewer (tranche26, did not sculpt): gabled facade projections multiplied/rescaled to photo, total corrected, azimuth to west front
finish(b,EAVE,TOTAL,['3-story brick Beth Israel School 57x94ft, cast-stone bands, full-height arched west windows Romanesque arches, grouped upper windows, gabled projections, lightwell; photo N/W','Queue footprint 530m2 height 12.8 floors 3 score 34.8 front edge 5 (292deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
