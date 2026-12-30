#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000847 Bates, John M. and Elizabeth, House No. 2, Lake Oswego -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: Bates House No.2 single-story modified butterfly plan Northwest Regional, low gable composition roof, red cedar siding natural, long 4-light windows, garages as thorax buffer to Bryant Rd, open garden porch far side; photos south garages/north-west house
# Footprint-rooted on Overture GERS d188dd2b-9433-4aed-905e-8243e66890ab (queue area 60 m2, height 4.2, floors None, score 34.7). Front edge 1 (S, 9.1 m).
# HELD: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d188dd2b-9433-4aed-905e-8243e66890ab','version':1,
  'outline':[[-122.7230166,45.40337],[-122.7230169,45.4033111],[-122.7229002,45.4033108],[-122.7228999,45.4033698],[-122.7230166,45.40337]]},
]
footprints.use(FOOTPRINTS, name='Bates, John M. and Elizabeth, House No. 2')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='90000847'; AZ=0; EAVE=3.4; TOTAL=5.4; FRONT=1
b=B(REF,wall=(0.74, 0.62, 0.48),roof=(0.42, 0.4, 0.36),trim=(0.9, 0.88, 0.82),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # gable roof, footprint-rooted
panels(b,0,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 0 L=6.5m floor0
panels(b,1,3,0.85,2.70,w=0.95,arch=False,door_at=1)  # edge 1 L=9.1m floor0
panels(b,2,2,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 2 L=6.5m floor0
panels(b,3,3,0.85,2.70,w=0.95,arch=False,door_at=None)  # edge 3 L=9.1m floor0
# render1 fix: garage doors/glazing underscaled; enlarged big doors
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0]); b.box('door',(_a[0]+_c[0])/2+_n[0]*0.15,(_a[1]+_c[1])/2+_n[1]*0.15,0.05,3.00,4.70,0.18,yaw=_yaw)  # large paired doors
# independent review fix: azimuth to south garage front; undocumented bay removed, garage doors retained; held confirmed (garage fragment only)
finish(b,EAVE,TOTAL,['Bates House No.2 single-story modified butterfly plan Northwest Regional, low gable composition roof, red cedar siding natural, long 4-light windows, garages as thorax buffer to Bryant Rd, open garden porch far side; photos south garages/north-west house', 'Queue footprint 60m2 height 4.2 floors None score 34.7 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
