#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88000095 Otis Elevator Company Building, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1st Italian Renaissance Otis building, 50ft west facade 5 bays Flemish brick/terra cotta, red tile hip main block, flat clerestory east block, arched windows/entry; photo S/W
# Footprint-rooted on Overture GERS c0ee7401-febc-4137-be90-b2055dfd370b (queue area 334 m2, height None, floors 1, score 76.7). Front edge 1 (W, 14.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c0ee7401-febc-4137-be90-b2055dfd370b','version':1,
  'outline':[[-122.6806824,45.5250463],[-122.6809739,45.525041],[-122.680969,45.524909],[-122.6806775,45.5249143],[-122.6806824,45.5250463]]},
]
footprints.use(FOOTPRINTS, name='Otis Elevator Company Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='88000095'; AZ=305; EAVE=5.2; TOTAL=7.4; FRONT=1
b=B(REF,wall=(0.58, 0.34, 0.28),roof=(0.55, 0.3, 0.22),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,7,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=22.7m floor0
panels(b,1,4,0.85,2.75,w=0.95,arch=False,door_at=2)  # edge 1 L=14.6m floor0
panels(b,2,7,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=22.7m floor0
panels(b,3,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=14.6m floor0
# render1 fix: tile hip/arch entry strengthened; truncated held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.5,w=2.40,h0=0.15,h1=3.80)
band2(b,4.65,5.08,'trim',0.20)
monitor(b,-2.24,-1.52,w=11.38,d=4.2,h0=5.60,h=6.90,yaw=0.025)  # reviewer: east clerestory
# Independent reviewer fix (tranche25, separate agent): held confirmed; entry arch reduced, clerestory monitor raised/glazed band
finish(b,EAVE,TOTAL,['1st Italian Renaissance Otis building, 50ft west facade 5 bays Flemish brick/terra cotta, red tile hip main block, flat clerestory east block, arched windows/entry; photo S/W','Queue footprint 334m2 height None floors 1 score 76.7 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block truncated, needs rematch'],materials=None,held=True,held_reason='Footprint 334m2 23x15m vs nomination 50x100ft site/building (465m2); east operations block truncated, needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
