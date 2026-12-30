#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90001598 IOOF--Paris Fair Building, Hood River -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1906 IOOF-Paris Fair Commercial brick 3st 50x100ft, corbelled cornice frieze recessed panels pilasters, stringcourses, 1/1 sash round-arch heads paired 3rd floor IOOF 1906 panel, storefront plate glass, parapet tar/metal roof brick chimney; photo arched windows parapet
# Footprint-rooted on Overture GERS 65597458-d09e-40e8-b656-126bdbf619bf (queue area 502 m2, height None, floors None, score 45.0). Front edge 1 (N, 15.3 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'65597458-d09e-40e8-b656-126bdbf619bf','version':1,
  'outline':[[-121.5140485,45.7085613],[-121.514045,45.7087936],[-121.5142416,45.708795],[-121.5142466,45.7085004],[-121.5140487,45.7084991],[-121.5140485,45.7085613]]},
]
footprints.use(FOOTPRINTS, name='IOOF--Paris Fair Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90001598'; AZ=180; EAVE=11.2; TOTAL=12.4; FRONT=1
b=B(REF,wall=(0.58, 0.36, 0.28),roof=(0.34, 0.32, 0.3),trim=(0.84, 0.76, 0.64),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)  # footprint-rooted flat roof + parapet/fascia
cap(b,EAVE-0.05) if False else None
panels(b,0,8,0.85,2.79,w=0.95,arch=True,door_at=None)  # edge 0 L=25.7m floor0
panels(b,0,8,4.58,6.52,w=0.95,arch=False,door_at=None)  # edge 0 L=25.7m floor1
panels(b,0,8,8.32,10.26,w=0.95,arch=False,door_at=None)  # edge 0 L=25.7m floor2
panels(b,1,4,0.85,2.79,w=0.95,arch=True,door_at=2)  # edge 1 L=15.3m floor0
panels(b,1,4,4.58,6.52,w=0.95,arch=False,door_at=None)  # edge 1 L=15.3m floor1
panels(b,1,4,8.32,10.26,w=0.95,arch=False,door_at=None)  # edge 1 L=15.3m floor2
panels(b,2,9,0.85,2.79,w=0.95,arch=True,door_at=None)  # edge 2 L=32.6m floor0
panels(b,2,9,4.58,6.52,w=0.95,arch=False,door_at=None)  # edge 2 L=32.6m floor1
panels(b,2,9,8.32,10.26,w=0.95,arch=False,door_at=None)  # edge 2 L=32.6m floor2
panels(b,3,5,0.85,2.79,w=0.95,arch=True,door_at=None)  # edge 3 L=15.4m floor0
panels(b,3,5,4.58,6.52,w=0.95,arch=False,door_at=None)  # edge 3 L=15.4m floor1
panels(b,3,5,8.32,10.26,w=0.95,arch=False,door_at=None)  # edge 3 L=15.4m floor2
panels(b,4,2,0.85,2.79,w=0.95,arch=True,door_at=None)  # edge 4 L=6.9m floor0
panels(b,4,2,4.58,6.52,w=0.95,arch=False,door_at=None)  # edge 4 L=6.9m floor1
panels(b,4,2,8.32,10.26,w=0.95,arch=False,door_at=None)  # edge 4 L=6.9m floor2
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
band2(b,3.7,4.0,'trim',0.16)
band2(b,7.4,7.7,'trim',0.16)
band2(b,10.6,11.8,'brick',0.20)
chimney_at(b,-5.5,4.0,13.4,s=0.9)  # render1 fix: western roof brick chimney
# Independent reviewer fix (tranche27, separate agent): ground storefronts added to Oak St facade (render2 plain door only)
arch_front(b,FRONT,t=0.3,w=3.2,h0=0.15,h1=3.4)  # reviewer: Oak St storefront (photo)
arch_front(b,FRONT,t=0.7,w=3.2,h0=0.15,h1=3.4)  # reviewer: Oak St storefront (photo)
finish(b,EAVE,TOTAL,['1906 IOOF-Paris Fair Commercial brick 3st 50x100ft, corbelled cornice frieze recessed panels pilasters, stringcourses, 1/1 sash round-arch heads paired 3rd floor IOOF 1906 panel, storefront plate glass, parapet tar/metal roof brick chimney; photo arched windows parapet','Queue footprint 502m2 height None floors None score 45.0 front edge 1 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
