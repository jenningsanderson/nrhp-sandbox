#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000356 Foster Oil Company, Dayton -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1-story Foster Oil tile-brick/brick/stucco, irregular office 18x18ft + garage 54x24ft, flat corrugated aluminium roof, stucco bands, fixed 4/6-light windows, porte-cochere 2 brick piers, sliding garage door; photo SW
# Footprint-rooted on Overture GERS 353a4055-7be5-4c5b-9273-c835da84869d (queue area 178 m2, height 4.631840705871582, floors None, score 49.2). Front edge 5 (218deg, 6.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'353a4055-7be5-4c5b-9273-c835da84869d','version':4,
  'outline':[[-123.0749746,45.2208841],[-123.0749253,45.220839],[-123.0748462,45.220882],[-123.0749668,45.2209922],[-123.0751082,45.2209155],[-123.0750369,45.2208503],[-123.0749746,45.2208841]]},
]
footprints.use(FOOTPRINTS, name='Foster Oil Company')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='87000356'; AZ=12; EAVE=3.8; TOTAL=4.4; FRONT=5
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.66, 0.68, 0.68),trim=(0.88, 0.84, 0.74),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # flat roof + parapet per nomination/photo
panels(b,0,2,0.8,2.8,w=0.95,arch=False,door_at=None)  # edge 0 L=6.3m floor0
panels(b,1,2,0.8,2.8,w=0.95,arch=False,door_at=None)  # edge 1 L=7.8m floor0
panels(b,2,5,0.8,2.8,w=0.95,arch=False,door_at=None)  # edge 2 L=15.4m floor0
panels(b,3,4,0.8,2.8,w=0.95,arch=False,door_at=None)  # edge 3 L=14.0m floor0
panels(b,4,3,0.8,2.8,w=0.95,arch=False,door_at=None)  # edge 4 L=9.1m floor0
panels(b,5,2,0.8,2.8,w=0.95,arch=False,door_at=1)  # edge 5 L=6.2m floor0
# bespoke features from nomination/photo: 1-story Foster Oil tile-brick/brick/stucco, irregular office 18x18ft + garage 54x24ft, flat corrugated aluminium roof, stucco bands, fixed 4/6-light windows, porte-cochere 2 brick piers, sliding garage door
porch_cols(b,FRONT,width_frac=0.4,h=3.0,depth=3.2,ncols=2,roof_mat='roof')
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- band2(b,3.0,3.5,'trim',0.14)
band2(b,3.0,3.5,'trim',0.14)
# independent reviewer (tranche26, did not sculpt): garage door added, porte-cochere retained, azimuth to office front
panels(b,4,1,0.25,2.9,w=3.4,arch=False,door_at=0)  # sliding garage door
finish(b,EAVE,TOTAL,['1-story Foster Oil tile-brick/brick/stucco, irregular office 18x18ft + garage 54x24ft, flat corrugated aluminium roof, stucco bands, fixed 4/6-light windows, porte-cochere 2 brick piers, sliding garage door; photo SW','Queue footprint 178m2 height 4.631840705871582 floors None score 49.2 front edge 5 (218deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
