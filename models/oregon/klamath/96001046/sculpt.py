#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96001046 Blackburn Sanitarium, Klamath Falls -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2st+basement Colonial Revival-Georgian brick sanitarium, hipped wood-shingle roof, concrete sills, 1918 addition 67x34ft, porte-cochere, arched entry; photo corner
# Footprint-rooted on Overture GERS 63335a11-5296-42e0-bf64-11a8701cf52f (queue area 256 m2, height 5.258394241333008, floors None, score 52.7). Front edge 0 (E, 21.8 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'63335a11-5296-42e0-bf64-11a8701cf52f','version':2,
  'outline':[[-121.773514,42.232665],[-121.773506,42.232862],[-121.773648,42.232865],[-121.773656,42.232669],[-121.773514,42.232665]]},
]
footprints.use(FOOTPRINTS, name='Blackburn Sanitarium')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96001046'; AZ=125; EAVE=7.4; TOTAL=10.2; FRONT=0
b=B(REF,wall=(0.55, 0.32, 0.26),roof=(0.36, 0.33, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,6,0.85,2.75,w=0.95,arch=False,door_at=3)  # edge 0 L=21.8m floor0
panels(b,0,6,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 0 L=21.8m floor1
panels(b,1,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=11.7m floor0
panels(b,1,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 1 L=11.7m floor1
panels(b,2,6,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=21.7m floor0
panels(b,2,6,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 2 L=21.7m floor1
panels(b,3,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 3 L=11.7m floor0
panels(b,3,3,4.55,6.45,w=0.95,arch=False,door_at=None)  # edge 3 L=11.7m floor1
# render1 fix: arched entry missing; arch front and belt band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
arch_front(b,FRONT,t=0.5,w=2.60,h0=0.15,h1=4.20,mat='stone')
band2(b,6.85,7.28,'trim',0.20)
band2(b,3.52,3.88,'trim',0.16)
porch_cols(b,FRONT,width_frac=0.30,h=3.20,depth=2.4,ncols=4)  # reviewer: porte-cochere only, not full porch
# Independent reviewer fix (tranche25, separate agent): removed full-width porch (Sec7: hipped roof without full-width porch, north arched entry + porte-cochere); arched entry reduced to stone arch surround
finish(b,EAVE,TOTAL,['2st+basement Colonial Revival-Georgian brick sanitarium, hipped wood-shingle roof, concrete sills, 1918 addition 67x34ft, porte-cochere, arched entry; photo corner','Queue footprint 256m2 height 5.258394241333008 floors None score 52.7 front edge 0 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
