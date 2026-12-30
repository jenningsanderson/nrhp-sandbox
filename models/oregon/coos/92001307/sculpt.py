#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 92001307 Hub Department Store Building, Coos Bay -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st brick/stucco Moderne/Mediterranean Hub/Irving Block, terra-cotta base, belt course, 1934 rooftop residence, later Chandler/Jones expansions; photo corner storefronts
# Footprint-rooted on Overture GERS a3e1f7f7-4a8e-4b4c-b820-f81673c6be59 (queue area 930 m2, height None, floors 5, score 50.2). Front edge 1 (S, 30.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a3e1f7f7-4a8e-4b4c-b820-f81673c6be59','version':1,
  'outline':[[-124.2140218,43.367861],[-124.2140207,43.3675837],[-124.213648,43.3675846],[-124.2136492,43.3678619],[-124.2140218,43.367861]]},
]
footprints.use(FOOTPRINTS, name='Hub Department Store Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92001307'; AZ=35; EAVE=8.0; TOTAL=10.5; FRONT=1
b=B(REF,wall=(0.72, 0.62, 0.5),roof=(0.45, 0.36, 0.28),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.flat_roof(EAVE)
panels(b,0,9,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=30.7m floor0
panels(b,0,9,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 0 L=30.7m floor1
panels(b,1,9,0.85,2.75,w=1.35,arch=False,door_at=4)  # edge 1 L=30.2m floor0
panels(b,1,9,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 1 L=30.2m floor1
panels(b,2,9,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=30.7m floor0
panels(b,2,9,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 2 L=30.7m floor1
panels(b,3,9,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=30.2m floor0
panels(b,3,9,4.85,6.75,w=0.95,arch=False,door_at=None)  # edge 3 L=30.2m floor1
# render1 fix: storefront band added; merged-block held flag retained
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
# reviewer: floating awning outside footprint removed
band2(b,7.45,7.88,'trim',0.20)
band2(b,3.82,4.18,'accent',0.16)
b.box('wall',3.02,-3.06,8.20,10.60,12.00,5.00,yaw=1.566)  # reviewer: 1934 rooftop residence, not glass monitor
b.box('roof',3.02,-3.06,10.60,10.85,12.60,5.60,yaw=1.566)
# Independent reviewer fix (tranche25, separate agent): held confirmed; glass monitor replaced by 1934 rooftop residence volume, floating awning removed, storefront band on front
bay(b,FRONT,t=0.5,w=16.00,depth=0.6,h0=0.20,h1=2.90,mat='glass')  # reviewer: corner storefront glazing
panels(b,FRONT,5,0.35,2.65,w=0.16,mat='trim')  # reviewer: storefront mullions over glazing
finish(b,EAVE,TOTAL,['2st brick/stucco Moderne/Mediterranean Hub/Irving Block, terra-cotta base, belt course, 1934 rooftop residence, later Chandler/Jones expansions; photo corner storefronts','Queue footprint 930m2 height None floors 5 score 50.2 front edge 1 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'HELD: Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass; nomination blocks are separate 50x100ft volumes, needs rematch/split'],materials=None,held=True,held_reason='Footprint 930m2 30x31m merges Irving/Chandler/Jones blocks and rooftop house into one mass; nomination blocks are separate 50x100ft volumes, needs rematch/split',mismatch='footprint-mismatch',az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
