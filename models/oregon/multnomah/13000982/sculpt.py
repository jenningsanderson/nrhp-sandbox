#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000982 Rinehart Building, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1910 two-part commercial block, 2 stories+basement, beige brick/cream brick+painted concrete trim, 50x70ft, east wood storefront plate glass+transoms, prominent corner turret, dentil parapet cornice, flat roof; embedded color photos NE corner
# Footprint-rooted on Overture GERS 610e85f1-10ee-4251-970d-d82313955d0c (queue area 317 m2, height 8.9, floors None, score 45.0). Front edge 3 (E, 12.6 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'610e85f1-10ee-4251-970d-d82313955d0c','version':1,
  'outline':[[-122.6668107,45.5452606],[-122.6670515,45.5452617],[-122.6670528,45.545128],[-122.6667812,45.5451268],[-122.6667815,45.5452405],[-122.6667727,45.5452452],[-122.6667732,45.5452579],[-122.6667876,45.5452676],[-122.6668025,45.5452671],[-122.6668107,45.5452606]]},
]
footprints.use(FOOTPRINTS, name='Rinehart Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='13000982'; AZ=115; EAVE=7.6; TOTAL=8.9; FRONT=3
b=B(REF,wall=(0.76, 0.62, 0.45),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.85, 0.72),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.flat_roof(EAVE)  # flat roof + parapet/fascia
cap(b,EAVE-0.05,mat='roof',off=0.05)
panels(b,0,6,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 0 L=18.8m floor0
panels(b,0,6,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 0 L=18.8m floor1
panels(b,1,4,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 1 L=14.8m floor0
panels(b,1,4,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 1 L=14.8m floor1
panels(b,2,6,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 2 L=21.2m floor0
panels(b,2,6,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 2 L=21.2m floor1
panels(b,3,3,0.25,3.19,w=1.7,arch=False,door_at=None)  # edge 3 L=12.6m floor0
panels(b,3,3,4.86,6.92,w=0.95,arch=False,door_at=None)  # edge 3 L=12.6m floor1
# render1 fix: corner turret underscaled; enlarged turret and storefront glazing
_a,_c=b.edges()[FRONT]; turret(b,_c[0],_c[1],r=1.85,h=9.00,spire=1.40,n=10)  # corner turret
band2(b,7.05,7.55,'trim',off=0.18)  # cornice/belt course
# independent review fix: corner turret moved SE->NE corner (Williams/Monroe, footprint turret bump), spire lowered to parapet turret cap in photos; azimuth NE corner
finish(b,EAVE,TOTAL,['1910 two-part commercial block, 2 stories+basement, beige brick/cream brick+painted concrete trim, 50x70ft, east wood storefront plate glass+transoms, prominent corner turret, dentil parapet cornice, flat roof; embedded color photos NE corner', 'Queue footprint 317m2 height 8.9 floors None score 45.0 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W', 'Photos PDF 1-page placeholder; embedded photos in nomination Text PDF viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
