#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 03001180 Lake County Round Sale Barn, Lakeview -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Octagonal round sale barn 1942, wood walls metal conical/hip roof, connected sheds/chutes; photo octagon+cone roof
# Footprint-rooted on Overture GERS c233f190-974c-47bc-9445-50b1d552e944 (queue area 61 m2, height None, floors None, score 34.5). Front edge 1 (9.0 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c233f190-974c-47bc-9445-50b1d552e944','version':1,
  'outline':[[-120.3612307,42.1952355],[-120.3612318,42.1953137],[-120.361341,42.1953129],[-120.3613405,42.1952774],[-120.3612956,42.1952777],[-120.361295,42.195235],[-120.3612307,42.1952355]]},
]
footprints.use(FOOTPRINTS, name='Lake County Round Sale Barn')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='03001180'; AZ=-209; EAVE=4.2; TOTAL=8.8; FRONT=1
b=B(REF,wall=(0.48, 0.36, 0.28),roof=(0.62, 0.64, 0.66),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
# round barn: octagonal prism+cone added below over footprint walls
panels(b,0,3,0.85,2.40,w=0.95,arch=False)  # edge 0 L=8.6m floor0
panels(b,1,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 1 L=9.0m floor0
panels(b,2,1,0.85,2.40,w=0.95,arch=False)  # edge 2 L=3.9m floor0
panels(b,3,1,0.85,2.40,w=0.95,arch=False)  # edge 3 L=3.7m floor0
panels(b,4,1,0.85,2.40,w=0.95,arch=False)  # edge 4 L=4.7m floor0
panels(b,5,2,0.85,2.40,w=0.95,arch=False)  # edge 5 L=5.3m floor0
prism(b,b.cx,b.cy,4.4,0,4.2,mat='wall',n=8); cone(b,b.cx,b.cy,4.9,4.2,8.8,n=8)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised monitor feature(s) from Section 7/photo
# reviewer: glass monitor removed
# Independent reviewer fix (tranche29, separate agent): held confirmed (65ft-dia 40ft-high octagon vs 61m2 fragment); glass monitor replaced by roof cupola
turret(b,b.cx,b.cy,r=1.6,h=8.2,spire=1.2)
finish(b,EAVE,TOTAL,['Octagonal round sale barn 1942, wood walls metal conical/hip roof, connected sheds/chutes; photo octagon+cone roof','Queue footprint 61m2 height None floors None score 34.5 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only, needs rematch'],materials=None,held=True,held_reason='Footprint 61m2 irregular 9x9m fragment vs octagonal sale barn+sheds in photo; fragment only, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
