#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 13000119 Bennes, John Virginius and Annice, House, Portland -- MANUAL bespoke sculpt, Oregon tranche27 (final27).
# Evidence read/viewed: 1911 Prairie School/Mediterranean 2st stucco, rectangular plan, low-pitch terra-cotta hip roof ridge perp. front, broad low eaves, partially enclosed front porch, band of vertical windows under eaves, ornamental frieze/planters; photo cream stucco tile hip + porch
# Footprint-rooted on Overture GERS 1bbe25e3-e036-473e-a8d9-a2067fe0ccc0 (queue area 226 m2, height 5.29374885559082, floors 3, score 45.0). Front edge 6 (S, 13.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1bbe25e3-e036-473e-a8d9-a2067fe0ccc0','version':2,
  'outline':[[-122.7048619,45.5229152],[-122.704864,45.523023],[-122.7051072,45.5230289],[-122.7051099,45.5229329],[-122.7050843,45.5229334],[-122.7050839,45.5229229],[-122.7050305,45.5229195],[-122.7048619,45.5229152]]},
]
footprints.use(FOOTPRINTS, name='Bennes, John Virginius and Annice, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='13000119'; AZ=270; EAVE=6.4; TOTAL=8.6; FRONT=6
b=B(REF,wall=(0.88, 0.84, 0.74),roof=(0.62, 0.34, 0.24),trim=(0.94, 0.9, 0.8),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hipped roof
panels(b,0,4,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 0 L=11.9m floor0
panels(b,0,4,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 0 L=11.9m floor1
panels(b,1,6,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 1 L=19.0m floor0
panels(b,1,6,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 1 L=19.0m floor1
panels(b,2,3,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 2 L=10.6m floor0
panels(b,2,3,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 2 L=10.6m floor1
panels(b,5,1,0.85,2.51,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor0
panels(b,5,1,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 5 L=4.2m floor1
panels(b,6,4,0.85,2.51,w=0.95,arch=False,door_at=2)  # edge 6 L=13.2m floor0
panels(b,6,4,4.05,5.71,w=0.95,arch=False,door_at=None)  # edge 6 L=13.2m floor1
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.45,h=3.0,depth=1.6,ncols=4)
band2(b,5.7,6.15,'trim',0.20)
band2(b,0.0,0.6,'stone',0.12)
chimney_at(b,3.0,1.5,9.4,s=0.8)  # render1 fix: tile-roof chimney from photo
# Independent reviewer fix (tranche27, separate agent): render azimuth corrected to west front + south entry (render2 showed south only), south porch reduced to enclosed-porch/canopy scale, west window bank added
bay(b,2,t=0.32,w=1.1,depth=0.3,h0=4.2,h1=5.8,mat='wall')  # reviewer: west front bank of vertical windows under eaves (Sec7)
bay(b,2,t=0.5,w=1.1,depth=0.3,h0=4.2,h1=5.8,mat='wall')
bay(b,2,t=0.68,w=1.1,depth=0.3,h0=4.2,h1=5.8,mat='wall')
finish(b,EAVE,TOTAL,['1911 Prairie School/Mediterranean 2st stucco, rectangular plan, low-pitch terra-cotta hip roof ridge perp. front, broad low eaves, partially enclosed front porch, band of vertical windows under eaves, ornamental frieze/planters; photo cream stucco tile hip + porch','Queue footprint 226m2 height 5.29374885559082 floors 3 score 45.0 front edge 6 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
