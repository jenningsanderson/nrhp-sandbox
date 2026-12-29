#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001115 Lucas, Robert and Ruth, House and Mary E. Rose House, Ashland -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Mirror-image pair 2.5st tri-gabled ell Queen Anne houses, wrap verandas weatherboard shingle gables oriel shed dormer; photo one gabled house porch
# Footprint-rooted on Overture GERS eacb0fb7-7fca-47b7-a4b7-bedb43ced708 (queue area 55 m2, height None, floors None, score 34.3). Front edge 7 (14.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='88001115'; AZ=134; EAVE=6.2; TOTAL=9.8; FRONT=7
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.34, 0.31, 0.29),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,0.85,2.40,w=0.95,arch=False)  # edge 0 L=3.7m floor0
panels(b,0,1,3.65,5.20,w=0.95,arch=False)  # edge 0 L=3.7m floor1
panels(b,1,1,0.85,2.40,w=0.95,arch=False)  # edge 1 L=4.3m floor0
panels(b,1,1,3.65,5.20,w=0.95,arch=False)  # edge 1 L=4.3m floor1
panels(b,3,2,0.85,2.40,w=0.95,arch=False)  # edge 3 L=8.1m floor0
panels(b,3,2,3.65,5.20,w=0.95,arch=False)  # edge 3 L=8.1m floor1
panels(b,6,1,0.85,2.40,w=0.95,arch=False)  # edge 6 L=3.3m floor0
panels(b,6,1,3.65,5.20,w=0.95,arch=False)  # edge 6 L=3.3m floor1
panels(b,7,4,0.85,2.40,w=0.95,arch=False,door_at=2)  # edge 7 L=14.1m floor0
panels(b,7,4,3.65,5.20,w=0.95,arch=False)  # edge 7 L=14.1m floor1
porch_cols(b,FRONT,width_frac=0.75,h=2.8,depth=1.9,ncols=4); bay(b,FRONT,t=0.72,w=2.2,depth=0.8,h0=3.4,h1=6.0)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised gablet feature(s) from Section 7/photo; azimuth flipped to photo front (features were on far side in render1)
gablet(b,FRONT,t=0.5,w=3.2,h0=5.8,h=9.6); chimney_at(b,b.cx,b.cy-2,10.4)
# Independent reviewer fix (tranche29, separate agent): held confirmed (pair on one footprint); upper bay kept, azimuth to front
finish(b,EAVE,TOTAL,['Mirror-image pair 2.5st tri-gabled ell Queen Anne houses, wrap verandas weatherboard shingle gables oriel shed dormer; photo one gabled house porch','Queue footprint 55m2 height None floors None score 34.3 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Listing is pair of houses (2 contributing) on single 55m2 footprint; one house fragment only, needs split/rematch'],materials=None,held=True,held_reason='Listing is pair of houses (2 contributing) on single 55m2 footprint; one house fragment only, needs split/rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
