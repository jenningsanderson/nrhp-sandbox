#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00000511 Mt. Stella Lookout, Prospect -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1933 L-4 lookout cabin 14x14ft wood-frame hipped wood-shingle roof 8:12, wrap-around 2/2 window bank, rustic siding below, south door, on 30ft 8x8ft timber tower; photos tower/cabin
# Footprint-rooted on Overture GERS 2188c5e4-21c5-4dac-8c7b-5e324bd59179 (queue area 35 m2, height None, floors None, score 41.0). Front edge 2 (S, 6.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2188c5e4-21c5-4dac-8c7b-5e324bd59179','version':1,
  'outline':[[-122.4346763,42.9376019],[-122.4347454,42.9376003],[-122.4347481,42.9375467],[-122.434674,42.9375484],[-122.4346763,42.9376019]]},
]
footprints.use(FOOTPRINTS, name='Mt. Stella Lookout')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='00000511'; AZ=0; EAVE=11.0; TOTAL=13.2; FRONT=2
b=B(REF,wall=(0.72, 0.62, 0.48),roof=(0.45, 0.4, 0.34),trim=(0.88, 0.84, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.box('wall',b.cx,b.cy,EAVE-2.6,EAVE,4.4,4.4)  # 14ft cabin
b.box('glass',b.cx,b.cy,EAVE-1.65,EAVE-0.35,4.55,4.55)  # wrap window bank
hip_prism(b,b.cx,b.cy,4.8,4.8,EAVE,TOTAL,over=0.45)  # hipped shingle roof
# render1 fix: tower legs/cabin glazing underscaled; enlarged legs and window bank
for _dx,_dy in [(-1.9,-1.9),(1.9,-1.9),(1.9,1.9),(-1.9,1.9)]: b.box('door',b.cx+_dx*1.25,b.cy+_dy*1.25,0,EAVE-2.6,0.32,0.32)  # splayed tower legs (approx vertical)
for _h in (2.2,4.6,7.0):
 b.box('door',b.cx,b.cy-2.4,_h,_h+0.2,5.2,0.22); b.box('door',b.cx,b.cy+2.4,_h,_h+0.2,5.2,0.22); b.box('door',b.cx-2.4,b.cy,_h,_h+0.2,0.22,5.2); b.box('door',b.cx+2.4,b.cy,_h,_h+0.2,0.22,5.2)  # tower cross-bracing frame
b.box('trim',b.cx,b.cy,EAVE-2.75,EAVE-2.5,6.0,6.0); b.box('trim',b.cx,b.cy-2.95,EAVE-1.55,EAVE-1.40,6.0,0.10); b.box('trim',b.cx,b.cy+2.95,EAVE-1.55,EAVE-1.40,6.0,0.10); b.box('trim',b.cx-2.95,b.cy,EAVE-1.55,EAVE-1.40,0.10,6.0); b.box('trim',b.cx+2.95,b.cy,EAVE-1.55,EAVE-1.40,0.10,6.0)  # catwalk + guardrail  # cabin deck
# independent review fix: azimuth to south door; total height corrected toward 30ft tower+14ft cabin (14.2->13.2m), wrap window bank reduced, 3ft catwalk deck and guardrail added
finish(b,EAVE,TOTAL,['1933 L-4 lookout cabin 14x14ft wood-frame hipped wood-shingle roof 8:12, wrap-around 2/2 window bank, rustic siding below, south door, on 30ft 8x8ft timber tower; photos tower/cabin', 'Queue footprint 35m2 height None floors None score 41.0 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
