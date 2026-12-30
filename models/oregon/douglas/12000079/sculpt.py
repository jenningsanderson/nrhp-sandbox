#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000079 Oregon State Soldier's Home Hospital, Roseburg -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1917 Soldiers Home Hospital Colonial Revival brick elongated, central projecting 2st gable portico six colossal Ionic columns bullseye tympanum, 1st identical wings round-arch windows keystones entablature hip roof, perpendicular end wings Palladian+bullseye gables; historic photo long brick hospital
# Footprint-rooted on Overture GERS 75d04cb3-2a69-4bf8-918d-267753814935 (queue area 697 m2, height 5.0859375, floors None, score 45.0). Front edge 2 (S, 50.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'75d04cb3-2a69-4bf8-918d-267753814935','version':1,
  'outline':[[-123.3677498,43.2138694],[-123.3679812,43.2138163],[-123.3679194,43.2137036],[-123.3673384,43.213863],[-123.3674002,43.2139741],[-123.3676117,43.2139105],[-123.3676245,43.2139403],[-123.3677689,43.2139073],[-123.3677498,43.2138694]]},
]
footprints.use(FOOTPRINTS, name="Oregon State Soldier's Home Hospital")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='12000079'; AZ=0; EAVE=5.6; TOTAL=8.8; FRONT=2
b=B(REF,wall=(0.58, 0.34, 0.27),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.86, 0.78),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,0,6,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 0 L=19.7m floor0
panels(b,1,4,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 1 L=13.4m floor0
panels(b,2,9,0.85,3.76,w=1.25,arch=True,door_at=4)  # edge 2 L=50.3m floor0
panels(b,3,4,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 3 L=13.3m floor0
panels(b,4,5,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 4 L=18.5m floor0
panels(b,5,1,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 5 L=3.5m floor0
panels(b,6,4,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 6 L=12.3m floor0
panels(b,7,1,0.85,3.76,w=0.95,arch=True,door_at=None)  # edge 7 L=4.5m floor0
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.2,h=8.2,depth=2.8,ncols=6)
gablet(b,FRONT,t=0.5,w=8.5,h0=6.8,h=9.6)
band2(b,4.9,5.35,'trim',0.18)
chimney_at(b,-12.0,0.0,9.0,s=0.9)  # render1 fix: brick chimney over west wing
# Independent reviewer fix (tranche27, separate agent): central two-storey portico raised/widened pediment, end-wing gables added
gablet(b,FRONT,t=0.08,w=3.0,h0=5.2,h=7.8)  # reviewer: end-wing gable with bullseye (Sec7/photo)
gablet(b,FRONT,t=0.92,w=3.0,h0=5.2,h=7.8)  # reviewer: end-wing gable with bullseye (Sec7/photo)
finish(b,EAVE,TOTAL,['1917 Soldiers Home Hospital Colonial Revival brick elongated, central projecting 2st gable portico six colossal Ionic columns bullseye tympanum, 1st identical wings round-arch windows keystones entablature hip roof, perpendicular end wings Palladian+bullseye gables; historic photo long brick hospital','Queue footprint 697m2 height 5.0859375 floors None score 45.0 front edge 2 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
