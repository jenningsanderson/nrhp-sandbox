#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 98000207 Northwestern Electric Company--Alberta Substation, Portland -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: 1-story Mediterranean Revival substation 41ft square concrete stucco, low truncated hip Mission tile, entablature corner pilasters string course, 3-bay south front Roman-arch entries tall arched windows; photo south
# Footprint-rooted on Overture GERS 64ef8786-36fe-483a-b928-aeffee991728 (queue area 165 m2, height 7.9, floors 1, score 34.1). Front edge 2 (179deg, 14.7 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='98000207'; AZ=335; EAVE=6.2; TOTAL=7.9; FRONT=2
b=B(REF,wall=(0.84, 0.78, 0.66),roof=(0.62, 0.36, 0.26),trim=(0.9, 0.86, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,7.9,hip=True)  # footprint-rooted hipped roof per nomination/photo
panels(b,0,3,1.0,4.6,w=1.25,arch=True,door_at=None)  # edge 0 L=10.6m floor0
panels(b,2,4,1.0,4.6,w=1.25,arch=True,door_at=2)  # edge 2 L=14.7m floor0
panels(b,3,2,1.0,4.6,w=1.25,arch=True,door_at=None)  # edge 3 L=5.5m floor0
panels(b,5,2,1.0,4.6,w=1.25,arch=True,door_at=None)  # edge 5 L=5.7m floor0
panels(b,6,1,1.0,4.6,w=1.25,arch=True,door_at=None)  # edge 6 L=4.8m floor0
panels(b,8,2,1.0,4.6,w=1.25,arch=True,door_at=None)  # edge 8 L=5.6m floor0
panels(b,11,1,1.0,4.6,w=1.25,arch=True,door_at=None)  # edge 11 L=2.6m floor0
# bespoke features from nomination/photo: 1-story Mediterranean Revival substation 41ft square concrete stucco, low truncated hip Mission tile, entablature corner pilasters string course, 3-bay south front Roman-arch entries tall arched windows
band2(b,5.4,6.2,'trim',0.18)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- arch_front(b,FRONT,t=0.5,w=2.0,h0=0.2,h1=4.2)
arch_front(b,FRONT,t=0.5,w=2.0,h0=0.2,h1=4.2)
# independent reviewer (tranche26, did not sculpt): pilasters added to 3-bay south front, Roman-arch entry narrowed, truncated hip tile roof retained, azimuth to south front
[b.box('trim',x,-6.6,0.3,5.6,0.6,0.35) for x in (-6.5,-2.2,2.2,6.5)]  # corner/bay pilasters, 3-bay south front
finish(b,EAVE,TOTAL,['1-story Mediterranean Revival substation 41ft square concrete stucco, low truncated hip Mission tile, entablature corner pilasters string course, 3-bay south front Roman-arch entries tall arched windows; photo south','Queue footprint 165m2 height 7.9 floors 1 score 34.1 front edge 2 (179deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
