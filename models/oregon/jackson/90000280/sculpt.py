#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000280 Tayler--Phipps Building, Medford -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st Chicago/Commercial Tayler-Phipps, glazed brick facade pilasters, large 2nd double-hung windows, Art Deco Carrara-glass storefront awnings; photo southeast front
# Footprint-rooted on Overture GERS 9d757716-c4e3-4694-a6a3-7fa1f5266dc0 (queue area 258 m2, height None, floors None, score 71.4). Front edge 0 (S, 12.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000280'; AZ=70; EAVE=8.4; TOTAL=9.4; FRONT=0
b=B(REF,wall=(0.78, 0.72, 0.62),roof=(0.42, 0.39, 0.36),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,4,0.85,2.75,w=1.35,arch=False,door_at=2)  # edge 0 L=12.3m floor0
panels(b,0,4,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 0 L=12.3m floor1
panels(b,1,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=20.4m floor0
panels(b,1,6,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 1 L=20.4m floor1
panels(b,2,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=12.9m floor0
panels(b,2,4,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 2 L=12.9m floor1
panels(b,3,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=20.4m floor0
panels(b,3,6,5.05,6.95,w=0.95,arch=False,door_at=None)  # edge 3 L=20.4m floor1
# render1 fix: storefront/awning band missing; storefront and belt band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.5,w=10.00,depth=0.7,h0=0.20,h1=2.90,mat='glass')  # reviewer: Carrara-glass storefront
band2(b,7.85,8.28,'trim',0.20)
band2(b,4.02,4.38,'accent',0.16)
# Independent reviewer fix (tranche25, separate agent): DEMOTED by reviewer; azimuth to southeast facade, storefront glazing + awning band, pilaster/cornice bands
bay(b,FRONT,t=0.5,w=10.50,depth=1.0,h0=2.95,h1=3.45,mat='accent')  # reviewer: storefront awnings
band2(b,7.90,8.45,'trim',0.22)  # reviewer: cornice/parapet
panels(b,FRONT,5,0.35,2.65,w=0.16,mat='trim')  # reviewer: storefront mullions over glazing
finish(b,EAVE,TOTAL,['2st Chicago/Commercial Tayler-Phipps, glazed brick facade pilasters, large 2nd double-hung windows, Art Deco Carrara-glass storefront awnings; photo southeast front','Queue footprint 258m2 height None floors None score 71.4 front edge 0 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=True,held_reason='Footprint 258m2 about 12.3x20.4m contradicts nomination 50x85ft (394m2, 15.2x25.9m); partial/truncated block, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
