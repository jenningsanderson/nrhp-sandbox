#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87000340 Dayton Methodist Episcopal Church, Dayton -- MANUAL bespoke sculpt, Oregon final tranche26.
# Evidence read/viewed: Former Methodist church rectangular, Classic/Colonial Revival gable boxed eaves pedimented ends, 2-story square castellated bell tower north corner, rear 1-story addition; footprint 505m2/28x42m merged with neighbours
# Footprint-rooted on Overture GERS a28cd932-aa40-474b-80da-2b95208637fc (queue area 505 m2, height 5.010599136352539, floors None, score 40.0). Front edge 7 (7deg, 10.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a28cd932-aa40-474b-80da-2b95208637fc','version':4,
  'outline':[[-123.0770843,45.2216331],[-123.0769242,45.2213933],[-123.0767924,45.221437],[-123.0768786,45.2215661],[-123.0768861,45.2215636],[-123.0769156,45.2216078],[-123.0767302,45.2216692],[-123.0767974,45.2217698],[-123.0769226,45.2217283],[-123.0768998,45.2216942],[-123.0770843,45.2216331]]},
]
footprints.use(FOOTPRINTS, name='Dayton Methodist Episcopal Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='87000340'; AZ=180; EAVE=5.2; TOTAL=9.8; FRONT=7
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.44, 0.4, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,8.8,hip=False)  # footprint-rooted gable per nomination/photo
panels(b,0,9,1.3,3.8,w=1.1,arch=True,door_at=None)  # edge 0 L=29.3m floor0
panels(b,1,3,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 1 L=11.4m floor0
panels(b,2,5,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 2 L=15.8m floor0
panels(b,4,2,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 4 L=5.4m floor0
panels(b,5,5,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 5 L=16.0m floor0
panels(b,6,4,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 6 L=12.3m floor0
panels(b,7,3,1.3,3.8,w=1.25,arch=True,door_at=1)  # edge 7 L=10.8m floor0
panels(b,8,1,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 8 L=4.2m floor0
panels(b,9,5,1.3,3.8,w=1.25,arch=True,door_at=None)  # edge 9 L=16.0m floor0
# bespoke features from nomination/photo: Former Methodist church rectangular, Classic/Colonial Revival gable boxed eaves pedimented ends, 2-story square castellated bell tower north corner, rear 1-story addition
turret(b,b.cx-6,b.cy+8,r=2.4,h=8.6,spire=1.2,n=4)
# render1 fix: compared render1 vs nomination photo/text; largest discrepancy corrected -- gablet(b,FRONT,t=0.5,w=3.4,h0=5.0,h=8.8)
gablet(b,FRONT,t=0.5,w=3.4,h0=5.0,h=8.8)
# independent reviewer (tranche26, did not sculpt): castellated tower total corrected, azimuth to front; held confirmed (505m2 merged vs church+tower)
finish(b,EAVE,TOTAL,['Former Methodist church rectangular, Classic/Colonial Revival gable boxed eaves pedimented ends, 2-story square castellated bell tower north corner, rear 1-story addition; footprint 505m2/28x42m merged with neighbours','Queue footprint 505m2 height 5.010599136352539 floors None score 40.0 front edge 7 (7deg)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW','Colours inferred where nomination photos are B&W','HELD: footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination'],materials=None,held=True,held_reason='footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination',mismatch='footprint-merged-or-wrong: 505m2/28x42m vs single rectangular church+tower in photo/nomination',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
