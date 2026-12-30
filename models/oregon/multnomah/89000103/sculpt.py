#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 89000103 Sensel, Henry, Building, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st wood commercial Sensel building, flat roof parapet broad eaves scroll rafters, shiplap, symmetrical north front display windows transoms, 2 polygonal 2nd bays; photo north/west
# Footprint-rooted on Overture GERS a5747669-5a54-4487-a3c4-5b4857d1c15e (queue area 74 m2, height 8.6, floors 2, score 66.4). Front edge 2 (N, 6.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a5747669-5a54-4487-a3c4-5b4857d1c15e','version':1,
  'outline':[[-122.6274164,45.5118667],[-122.6273277,45.5118667],[-122.6273276,45.5119633],[-122.6274163,45.5119633],[-122.6274164,45.5118667]]},
]
footprints.use(FOOTPRINTS, name='Sensel, Henry, Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000103'; AZ=215; EAVE=7.4; TOTAL=8.6; FRONT=2
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.4, 0.37, 0.34),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,2,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=6.9m floor0
panels(b,0,2,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 0 L=6.9m floor1
panels(b,1,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=10.7m floor0
panels(b,1,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 1 L=10.7m floor1
panels(b,2,2,0.85,2.75,w=1.35,arch=False,door_at=1)  # edge 2 L=6.9m floor0
panels(b,2,2,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 2 L=6.9m floor1
panels(b,3,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=10.7m floor0
panels(b,3,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 3 L=10.7m floor1
# render1 fix: polygonal bays/storefront added; partial held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=5.80)
bay(b,FRONT,t=0.5,w=5.50,depth=0.6,h0=0.20,h1=2.90,mat='glass')  # reviewer: display storefronts
band2(b,6.85,7.28,'trim',0.20)
band2(b,3.52,3.88,'accent',0.16)
# Independent reviewer fix (tranche25, separate agent): held confirmed; second polygonal bay added for symmetrical north front, storefront glazing, floating awning removed
bay(b,FRONT,t=0.28,w=2.4,depth=1.0,h0=3.40,h1=6.60)  # reviewer: second polygonal 2nd-story bay (Sec7 symmetrical front)
panels(b,FRONT,5,0.35,2.65,w=0.16,mat='trim')  # reviewer: storefront mullions over glazing
finish(b,EAVE,TOTAL,['2st wood commercial Sensel building, flat roof parapet broad eaves scroll rafters, shiplap, symmetrical north front display windows transoms, 2 polygonal 2nd bays; photo north/west','Queue footprint 74m2 height 8.6 floors 2 score 66.4 front edge 2 (N)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front; partial footprint needs rematch'],materials=None,held=True,held_reason='Footprint 74m2 7x11m is narrower than 33ft lot/frontage and photo two-bay commercial front; partial footprint needs rematch',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
