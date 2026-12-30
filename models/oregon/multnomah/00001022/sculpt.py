#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00001022 Tichner, Abraham, House, Portland -- MANUAL bespoke sculpt, Oregon final tranche28.
# Evidence read/viewed: 1915 2.5-story Colonial Revival wood-frame rectangular, cedar shingle siding, low-pitched composition roof, modillioned cornice/entablature, central portico, projecting pedimented bay dormer 3 windows, porte-cochere Tuscan columns, 1931 north addition; photo west facade
# Footprint-rooted on Overture GERS 7d5af25d-a027-498f-8fde-77fdf95b75ba (queue area 241 m2, height 6.734947681427002, floors 2, score 45.0). Front edge 1 (W, 10.1 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7d5af25d-a027-498f-8fde-77fdf95b75ba','version':1,
  'outline':[[-122.7063682,45.5233979],[-122.706494,45.5233989],[-122.7064954,45.5233076],[-122.7065108,45.5233077],[-122.7065113,45.5232715],[-122.7064976,45.5232714],[-122.7064984,45.5232165],[-122.7064078,45.5232159],[-122.706408,45.5231999],[-122.7063495,45.5231994],[-122.7063485,45.5232667],[-122.7063324,45.5232666],[-122.7063316,45.523324],[-122.7063693,45.5233243],[-122.7063682,45.5233979]]},
]
footprints.use(FOOTPRINTS, name='Tichner, Abraham, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
REF='00001022'; AZ=-70; EAVE=7.0; TOTAL=9.8; FRONT=1
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.4, 0.37, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.25,0.28,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)  # hipped roof, footprint-rooted
panels(b,0,3,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 0 L=9.8m floor0
panels(b,0,3,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 0 L=9.8m floor1
panels(b,1,3,0.98,2.87,w=0.95,arch=False,door_at=1)  # edge 1 L=10.1m floor0
panels(b,1,3,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 1 L=10.1m floor1
panels(b,3,1,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 3 L=4.0m floor0
panels(b,3,1,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 3 L=4.0m floor1
panels(b,5,2,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor0
panels(b,5,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 5 L=6.1m floor1
panels(b,6,2,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 6 L=7.1m floor0
panels(b,6,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 6 L=7.1m floor1
panels(b,8,1,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 8 L=4.6m floor0
panels(b,8,1,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 8 L=4.6m floor1
panels(b,9,2,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 9 L=7.4m floor0
panels(b,9,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 9 L=7.4m floor1
panels(b,11,2,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 11 L=6.3m floor0
panels(b,11,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 11 L=6.3m floor1
panels(b,12,1,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 12 L=2.9m floor0
panels(b,12,1,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 12 L=2.9m floor1
panels(b,13,2,0.98,2.87,w=0.95,arch=False,door_at=None)  # edge 13 L=8.1m floor0
panels(b,13,2,4.48,6.37,w=0.95,arch=False,door_at=None)  # edge 13 L=8.1m floor1
# render1 fix: portico/dormer underscaled; enlarged both
porch_cols(b,FRONT,width_frac=0.48,h=5.90,depth=2.20,ncols=4)
gablet(b,FRONT,t=0.5,w=3.00,h0=6.10,h=8.70)  # dormers (roof slope approx)
band2(b,6.45,6.95,'trim',off=0.18)  # cornice/belt course
# independent review fix: central portico raised to full-height documented portico and narrowed, projecting pedimented bay dormer placed above portico on west slope (two ridge dormers removed), undocumented front bay removed
finish(b,EAVE,TOTAL,['1915 2.5-story Colonial Revival wood-frame rectangular, cedar shingle siding, low-pitched composition roof, modillioned cornice/entablature, central portico, projecting pedimented bay dormer 3 windows, porte-cochere Tuscan columns, 1931 north addition; photo west facade', 'Queue footprint 241m2 height 6.734947681427002 floors 2 score 45.0 front edge 1 (W)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
