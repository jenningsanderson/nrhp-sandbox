#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000111 Piper, Charles, Building, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: Piper Building Mission/Spanish Revival 1st rectangular flat roof parapet street elevations stepped to NW corner, combed red brick facades pilasters 4 bays Hawthorne, display windows leaded transoms yellow tile bulkheads, clipped NW corner round-arch recessed entry red-tile hip hood highest parapet; photo corner arch tile hoods
# Footprint-rooted on Overture GERS 4b6072d8-049e-4634-be28-fbdc7539bb57 (queue area 291 m2, height None, floors None, score 45.0). Front edge 5 (N, 12.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4b6072d8-049e-4634-be28-fbdc7539bb57','version':1,
  'outline':[[-122.6265607,45.5119665],[-122.6265946,45.5119408],[-122.6265949,45.5118311],[-122.626595,45.5117925],[-122.6263995,45.5117922],[-122.626399,45.5119662],[-122.6265607,45.5119665]]},
]
footprints.use(FOOTPRINTS, name='Piper, Charles, Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000111'; AZ=180; EAVE=5.2; TOTAL=6.4; FRONT=5
b=B(REF,wall=(0.6, 0.36, 0.28),roof=(0.36, 0.33, 0.31),trim=(0.88, 0.82, 0.7),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,1,0.85,3.55,w=0.95,arch=True,door_at=None)  # edge 0 L=3.9m floor0
panels(b,1,4,0.85,3.55,w=0.95,arch=True,door_at=None)  # edge 1 L=12.1m floor0
panels(b,2,1,0.85,3.55,w=0.95,arch=True,door_at=None)  # edge 2 L=4.3m floor0
panels(b,3,4,0.85,3.55,w=0.95,arch=True,door_at=None)  # edge 3 L=15.3m floor0
panels(b,4,6,0.85,3.55,w=0.95,arch=True,door_at=None)  # edge 4 L=19.2m floor0
panels(b,5,4,0.85,3.55,w=0.95,arch=True,door_at=2)  # edge 5 L=12.6m floor0
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.08,w=2.4,h0=0.15,h1=4.0)
band2(b,4.7,5.5,'brick',0.20)
turret(b,b.cx-6.5,b.cy+7.5,r=1.7,h=6.2,spire=1.2,n=8)
bay(b,FRONT,t=0.55,w=7.5,depth=0.6,h0=3.55,h1=4.05,mat='trim')  # render1 fix: leaded-glass transom band over storefronts
# Independent reviewer fix (tranche27, separate agent): NW corner tower reduced to red-tile hip hood scale, corner arch reduced, display storefronts added both street elevations
arch_front(b,FRONT,t=0.45,w=3.0,h0=0.15,h1=3.4)  # reviewer: Hawthorne display storefront (photo)
arch_front(b,1,t=0.5,w=3.0,h0=0.15,h1=3.4)  # reviewer: 36th Ave display storefront (photo)
finish(b,EAVE,TOTAL,['Piper Building Mission/Spanish Revival 1st rectangular flat roof parapet street elevations stepped to NW corner, combed red brick facades pilasters 4 bays Hawthorne, display windows leaded transoms yellow tile bulkheads, clipped NW corner round-arch recessed entry red-tile hip hood highest parapet; photo corner arch tile hoods','Queue footprint 291m2 height None floors None score 45.0 front edge 5 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
