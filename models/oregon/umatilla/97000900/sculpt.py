#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 97000900 Echo Methodist Church, Echo -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 2-story T-plan Gothic church 46x50ft, weatherboard stone foundation, moderately pitched gable wood shakes, crenelated corner tower 10x10ft (steeple removed), large arched N/W windows, hip east addition; footprint 66m2 fragment
# Footprint-rooted on Overture GERS 93f0c0d1-034e-496c-ae5b-fe57e7993182 (queue area 66 m2, height None, floors None, score 34.1). Front edge 0 (360deg, 10.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'93f0c0d1-034e-496c-ae5b-fe57e7993182','version':2,
  'outline':[[-119.1945944,45.7429712],[-119.1947243,45.7429705],[-119.1947236,45.7429121],[-119.1945937,45.7429129],[-119.1945944,45.7429712]]},
]
footprints.use(FOOTPRINTS, name='Echo Methodist Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='97000900'; AZ=155; EAVE=6.4; TOTAL=10.4; FRONT=0
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.44, 0.4, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,10.0,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,3,0.7,1.8,w=1.25,arch=True,door_at=1)  # edge 0 L=10.1m floor0
panels(b,0,3,2.8,5.4,w=1.25,arch=True,door_at=None)  # edge 0 L=10.1m floor1
panels(b,1,2,0.7,1.8,w=1.25,arch=True,door_at=None)  # edge 1 L=6.5m floor0
panels(b,1,2,2.8,5.4,w=1.25,arch=True,door_at=None)  # edge 1 L=6.5m floor1
panels(b,2,3,0.7,1.8,w=1.25,arch=True,door_at=None)  # edge 2 L=10.1m floor0
panels(b,2,3,2.8,5.4,w=1.25,arch=True,door_at=None)  # edge 2 L=10.1m floor1
panels(b,3,2,0.7,1.8,w=1.25,arch=True,door_at=None)  # edge 3 L=6.4m floor0
panels(b,3,2,2.8,5.4,w=1.25,arch=True,door_at=None)  # edge 3 L=6.4m floor1
# bespoke features from nomination/photo: 2-story T-plan Gothic church 46x50ft, weatherboard stone foundation, moderately pitched gable wood shakes, crenelated corner tower 10x10ft (steeple removed), large arched N/W windows, hip east addition
turret(b,b.cx-3,b.cy+2,r=1.7,h=9.4,spire=1.0,n=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,FRONT,t=0.5,w=2.2,h0=1.8,h1=5.4)
arch_front(b,FRONT,t=0.5,w=2.2,h0=1.8,h1=5.4)
# independent reviewer (tranche26, did not sculpt): arched window narrowed, crenelated tower total corrected, azimuth to front; held confirmed (66m2 fragment vs 46x50ft church)
finish(b,EAVE,TOTAL,['2-story T-plan Gothic church 46x50ft, weatherboard stone foundation, moderately pitched gable wood shakes, crenelated corner tower 10x10ft (steeple removed), large arched N/W windows, hip east addition; footprint 66m2 fragment','Queue footprint 66m2 height None floors None score 34.1 front edge 0 (360deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)'],materials=None,held=True,held_reason='footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)',mismatch='footprint-fragment: 66m2/10.1x6.5m vs church 46x50ft (~214m2)',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
