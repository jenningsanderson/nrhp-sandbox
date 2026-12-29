#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000056 Elm Street Apartments, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1916 Craftsman Elm St Apartments 8-unit 2st U-plan central courtyard, four 2st porches flanking courtyard, low-pitch hip roof, brick/stucco/half-timber bands, daylight basement, brick chimneys; photo courtyard porches gabled/hipped roofs
# Footprint-rooted on Overture GERS 510559f7-f019-4af1-b1b1-aafcf27f8fbf (queue area 656 m2, height 8.3, floors None, score 45.0). Front edge 5 (S, 4.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000056'; AZ=0; EAVE=6.8; TOTAL=9.2; FRONT=5
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.42, 0.36, 0.3),trim=(0.9, 0.86, 0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,1,2,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 1 L=5.3m floor0
panels(b,1,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 1 L=5.3m floor1
panels(b,2,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 2 L=2.7m floor0
panels(b,2,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 2 L=2.7m floor1
panels(b,5,1,0.85,2.62,w=0.95,arch=False,door_at=0)  # edge 5 L=4.2m floor0
panels(b,5,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor1
panels(b,6,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 6 L=2.6m floor0
panels(b,6,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 6 L=2.6m floor1
panels(b,8,4,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 8 L=12.9m floor0
panels(b,8,4,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 8 L=12.9m floor1
panels(b,9,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 9 L=4.1m floor0
panels(b,9,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 9 L=4.1m floor1
panels(b,10,4,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 10 L=13.4m floor0
panels(b,10,4,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 10 L=13.4m floor1
panels(b,13,2,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 13 L=5.4m floor0
panels(b,13,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 13 L=5.4m floor1
panels(b,17,2,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 17 L=5.3m floor0
panels(b,17,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 17 L=5.3m floor1
panels(b,20,6,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 20 L=19.5m floor0
panels(b,20,6,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 20 L=19.5m floor1
panels(b,21,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 21 L=4.3m floor0
panels(b,21,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 21 L=4.3m floor1
panels(b,22,2,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 22 L=6.1m floor0
panels(b,22,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 22 L=6.1m floor1
panels(b,23,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 23 L=4.2m floor0
panels(b,23,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 23 L=4.2m floor1
panels(b,24,5,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 24 L=17.7m floor0
panels(b,24,5,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 24 L=17.7m floor1
panels(b,25,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 25 L=4.3m floor0
panels(b,25,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 25 L=4.3m floor1
panels(b,26,2,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 26 L=6.5m floor0
panels(b,26,2,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 26 L=6.5m floor1
panels(b,27,1,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 27 L=4.1m floor0
panels(b,27,1,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 27 L=4.1m floor1
panels(b,29,3,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 29 L=10.2m floor0
panels(b,29,3,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 29 L=10.2m floor1
panels(b,31,3,0.85,2.62,w=0.95,arch=False,door_at=None)  # edge 31 L=9.7m floor0
panels(b,31,3,4.25,6.02,w=0.95,arch=False,door_at=None)  # edge 31 L=9.7m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=3.0,depth=1.9,ncols=3)
porch_cols(b,FRONT,width_frac=0.95,h=6.2,depth=1.9,ncols=3)
band2(b,3.3,3.65,'brick',0.14)
chimney_at(b,-8.0,6.0,10.3,s=1.0)  # render1 fix: brick chimney over hip roof
# Independent reviewer fix (tranche27, separate agent): gabled porch roofs added over two-storey porches, chimney raised above hip roof
gablet(b,FRONT,t=0.3,w=3.0,h0=6.2,h=8.4)  # reviewer: low-gabled two-storey porch roof (Sec7/photo)
gablet(b,FRONT,t=0.7,w=3.0,h0=6.2,h=8.4)  # reviewer: low-gabled two-storey porch roof (Sec7/photo)
finish(b,EAVE,TOTAL,['1916 Craftsman Elm St Apartments 8-unit 2st U-plan central courtyard, four 2st porches flanking courtyard, low-pitch hip roof, brick/stucco/half-timber bands, daylight basement, brick chimneys; photo courtyard porches gabled/hipped roofs','Queue footprint 656m2 height 8.3 floors None score 45.0 front edge 5 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
