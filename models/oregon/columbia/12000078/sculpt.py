#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12000078 Clatskanie IOOF Hall, Clatskanie -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1926 IOOF Hall 2st reinforced concrete brick facade, eclectic two-part commercial 3 bays, theatre/retail ground + lodge/offices above, board-formed concrete secondary facades; embedded photos brick front + concrete side
# Footprint-rooted on Overture GERS fde94bee-0cfc-43c6-a8bd-03c92f18164a (queue area 630 m2, height 5.800261974334717, floors None, score 45.0). Front edge 3 (W, 20.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fde94bee-0cfc-43c6-a8bd-03c92f18164a','version':3,
  'outline':[[-123.204204,46.1036167],[-123.2038526,46.10348],[-123.2037241,46.1036388],[-123.2040755,46.1037755],[-123.204204,46.1036167]]},
]
footprints.use(FOOTPRINTS, name='Clatskanie IOOF Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='12000078'; AZ=270; EAVE=8.4; TOTAL=9.4; FRONT=3
b=B(REF,wall=(0.58, 0.36, 0.28),roof=(0.34, 0.32, 0.3),trim=(0.86, 0.8, 0.68),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,9,0.85,2.83,w=0.95,arch=False,door_at=None)  # edge 0 L=31.0m floor0
panels(b,0,9,4.65,6.63,w=0.95,arch=False,door_at=None)  # edge 0 L=31.0m floor1
panels(b,1,6,0.85,2.83,w=0.95,arch=False,door_at=None)  # edge 1 L=20.2m floor0
panels(b,1,6,4.65,6.63,w=0.95,arch=False,door_at=None)  # edge 1 L=20.2m floor1
panels(b,2,9,0.85,2.83,w=0.95,arch=False,door_at=None)  # edge 2 L=31.0m floor0
panels(b,2,9,4.65,6.63,w=0.95,arch=False,door_at=None)  # edge 2 L=31.0m floor1
panels(b,3,6,0.85,2.83,w=0.95,arch=False,door_at=3)  # edge 3 L=20.2m floor0
panels(b,3,6,4.65,6.63,w=0.95,arch=False,door_at=None)  # edge 3 L=20.2m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,3.7,4.05,'trim',0.18)
band2(b,8.0,8.6,'trim',0.20)
arch_front(b,FRONT,t=0.5,w=2.2,h0=0.15,h1=3.4)
bay(b,FRONT,t=0.5,w=5.5,depth=0.7,h0=8.7,h1=9.5,mat='brick')  # render1 fix: raised central parapet block
# Independent reviewer fix (tranche27, separate agent): eave raised for tall theatre/lodge storeys, arched loggia + storefront added to brick front, parapet raised with eave
arch_front(b,FRONT,t=0.74,w=1.6,h0=0.15,h1=3.2)  # reviewer: arched loggia bays (embedded photo)
arch_front(b,FRONT,t=0.88,w=1.6,h0=0.15,h1=3.2)  # reviewer: arched loggia bays (embedded photo)
bay(b,FRONT,t=0.2,w=4.0,depth=0.4,h0=0.2,h1=3.0,mat='wall')  # reviewer: ground storefront (embedded photo)
finish(b,EAVE,TOTAL,['1926 IOOF Hall 2st reinforced concrete brick facade, eclectic two-part commercial 3 bays, theatre/retail ground + lodge/offices above, board-formed concrete secondary facades; embedded photos brick front + concrete side','Queue footprint 630m2 height 5.800261974334717 floors None score 45.0 front edge 3 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
