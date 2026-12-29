#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80003353 Geer, R. C., Farmhouse, Salem -- MANUAL bespoke sculpt, Oregon tranche29 (final29).
# Evidence read/viewed: Federal farmhouse 2st front wing 36ft +1.5st back wing total 63ft, shiplap, gable roofs, 8ft embracing porch; photo long porch front
# Footprint-rooted on Overture GERS 4979e1d9-786c-4f3d-af2d-568e8add3d26 (queue area 68 m2, height 5.09668493270874, floors None, score 34.5). Front edge 3 (10.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='80003353'; AZ=60; EAVE=5.8; TOTAL=8.4; FRONT=3
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,2,0.85,2.40,w=0.95,arch=False)  # edge 0 L=6.7m floor0
panels(b,0,2,3.45,5.00,w=0.95,arch=False)  # edge 0 L=6.7m floor1
panels(b,1,3,0.85,2.40,w=0.95,arch=False)  # edge 1 L=10.1m floor0
panels(b,1,3,3.45,5.00,w=0.95,arch=False)  # edge 1 L=10.1m floor1
panels(b,2,2,0.85,2.40,w=0.95,arch=False)  # edge 2 L=6.7m floor0
panels(b,2,2,3.45,5.00,w=0.95,arch=False)  # edge 2 L=6.7m floor1
panels(b,3,3,0.85,2.40,w=0.95,arch=False,door_at=1)  # edge 3 L=10.1m floor0
panels(b,3,3,3.45,5.00,w=0.95,arch=False)  # edge 3 L=10.1m floor1
porch_cols(b,FRONT,width_frac=0.8,h=2.9,depth=2.4,ncols=6)  # principal feature(s) from Section 7/photo
# render1 fix: compared vs nomination photo; added/emphasised chimney_at feature(s) from Section 7/photo
chimney_at(b,b.cx-2,b.cy,9.0); chimney_at(b,b.cx+2,b.cy,9.0)
# Independent reviewer fix (tranche29, separate agent): held confirmed; embracing porch narrowed, azimuth to front
finish(b,EAVE,TOTAL,['Federal farmhouse 2st front wing 36ft +1.5st back wing total 63ft, shiplap, gable roofs, 8ft embracing porch; photo long porch front','Queue footprint 68m2 height 5.09668493270874 floors None score 34.5 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 68m2 7x10m fragment vs 63ft-long farmhouse; fragment only, needs rematch'],materials=None,held=True,held_reason='Footprint 68m2 7x10m fragment vs 63ft-long farmhouse; fragment only, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
