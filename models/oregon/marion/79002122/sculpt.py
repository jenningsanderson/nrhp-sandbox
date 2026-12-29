#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 79002122 Starkey-McCully Block, Salem -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st brick Starkey-McCully Block 1867, cast-iron arcade 17 ground bays originally, trabeated 2nd openings, bracketed cornice/parapet, remaining northerly 70ft; historic photo Court St
# Footprint-rooted on Overture GERS 4387dc35-bd20-4dcb-be9d-f319702358ac (queue area 365 m2, height None, floors None, score 78.5). Front edge 2 (W, 8.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79002122'; AZ=305; EAVE=8.0; TOTAL=9.2; FRONT=2
b=B(REF,wall=(0.56, 0.34, 0.28),roof=(0.4, 0.37, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,11,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=40.2m floor0
panels(b,0,11,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 0 L=40.2m floor1
panels(b,1,1,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=4.2m floor0
panels(b,1,1,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 1 L=4.2m floor1
panels(b,2,2,0.85,2.75,w=1.35,arch=False,door_at=1)  # edge 2 L=8.2m floor0
panels(b,2,2,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 2 L=8.2m floor1
panels(b,3,11,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=44.2m floor0
panels(b,3,11,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 3 L=44.2m floor1
panels(b,4,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 4 L=8.0m floor0
panels(b,4,2,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 4 L=8.0m floor1
# render1 fix: arcade arches and cornice band added; strip held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
# reviewer: floating awning removed
band2(b,7.45,7.88,'trim',0.20)
band2(b,3.82,4.18,'accent',0.16)
arch_front(b,FRONT,t=0.5,w=2.50,h0=0.15,h1=3.60,mat='accent')  # reviewer: cast-iron arcade bay
# Independent reviewer fix (tranche25, separate agent): held confirmed; floating awning + oversize arch removed, cast-iron arcade arch + bracketed cornice band
band2(b,7.60,8.05,'trim',0.22)  # reviewer: bracketed cornice/parapet
finish(b,EAVE,TOTAL,['2st brick Starkey-McCully Block 1867, cast-iron arcade 17 ground bays originally, trabeated 2nd openings, bracketed cornice/parapet, remaining northerly 70ft; historic photo Court St','Queue footprint 365m2 height None floors None score 78.5 front edge 2 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint is a 44m-long narrow strip (365m2) vs remaining block about 70ft frontage with deep plan; partial/merged strip needs rematch'],materials=None,held=True,held_reason='Footprint is a 44m-long narrow strip (365m2) vs remaining block about 70ft frontage with deep plan; partial/merged strip needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
