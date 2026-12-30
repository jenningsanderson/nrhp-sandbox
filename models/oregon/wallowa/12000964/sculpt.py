#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000964 Wallowa County Chieftain Building, Enterprise -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1916 one-part commercial block dressed Bowlby stone, 1 story 50x80ft, east front centered entry flanked windows, flat roof stone parapet higher front, concrete lintels/sills, north concrete-block addition set back; embedded photos east/north
# Footprint-rooted on Overture GERS cf129209-f052-47b3-ad74-e2eba9048336 (queue area 1689 m2, height 5.331845283508301, floors None, score 45.0). Front edge 3 (E, 12.5 m).
# HELD: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'cf129209-f052-47b3-ad74-e2eba9048336','version':2,
  'outline':[[-117.2790441,45.4262078],[-117.2799765,45.426212],[-117.2799785,45.4260024],[-117.2790456,45.4259982],[-117.2790446,45.4261113],[-117.279121,45.4261117],[-117.2791207,45.4261392],[-117.2790448,45.4261389],[-117.2790441,45.4262078]]},
]
footprints.use(FOOTPRINTS, name='Wallowa County Chieftain Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='12000964'; AZ=82; EAVE=4.6; TOTAL=5.3; FRONT=3
b=B(REF,wall=(0.66, 0.58, 0.48),roof=(0.42, 0.4, 0.38),trim=(0.85, 0.82, 0.76),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,14,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 0 L=72.8m floor0
panels(b,1,7,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 1 L=23.2m floor0
panels(b,2,14,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 2 L=72.9m floor0
panels(b,3,3,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 3 L=12.5m floor0
panels(b,4,2,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 4 L=6.0m floor0
panels(b,5,1,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 5 L=3.0m floor0
panels(b,6,2,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 6 L=5.9m floor0
panels(b,7,2,0.25,1.93,w=1.7,arch=False,door_at=None)  # edge 7 L=7.6m floor0
# render1 fix: parapet/front glazing understated; raised front band
band2(b,4.05,4.55,'accent',off=0.18); arch_front(b,FRONT,t=0.5,w=1.80,h0=0.10,h1=3.10)  # cornice/belt course
# independent review fix: centered east entry added, parapet metal extension band darkened per embedded photos (blue-trim stone facade); held confirmed (downtown-block merged footprint)
finish(b,EAVE,TOTAL,['1916 one-part commercial block dressed Bowlby stone, 1 story 50x80ft, east front centered entry flanked windows, flat roof stone parapet higher front, concrete lintels/sills, north concrete-block addition set back; embedded photos east/north', 'Queue footprint 1689m2 height 5.331845283508301 floors None score 45.0 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed'],materials=None,held=True,held_reason='Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
