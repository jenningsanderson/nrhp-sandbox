#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96001072 Tunturi, Fred, House, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 1st Craftsman bungalow 1031sqft, wide overhanging roof, deep full porch brick piers, lap siding, brick chimney; nomination photos are largely family/porch views, form from Sec7
# Footprint-rooted on Overture GERS bc51a385-1cec-4269-828e-63bdff0401ba (queue area 142 m2, height 7.9, floors 2, score 75.7). Front edge 3 (S, 15.2 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bc51a385-1cec-4269-828e-63bdff0401ba','version':1,
  'outline':[[-122.6628622,45.5600375],[-122.6628617,45.5601219],[-122.6630564,45.5601224],[-122.6630569,45.560038],[-122.6628622,45.5600375]]},
]
footprints.use(FOOTPRINTS, name='Tunturi, Fred, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96001072'; AZ=35; EAVE=3.6; TOTAL=6.2; FRONT=3
b=B(REF,wall=(0.74, 0.66, 0.52),roof=(0.38, 0.35, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 0 L=9.3m floor0
panels(b,1,4,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 1 L=15.2m floor0
panels(b,2,3,0.85,2.75,w=0.95,arch=False,door_at=None)  # edge 2 L=9.3m floor0
panels(b,3,4,0.85,2.75,w=0.95,arch=False,door_at=2)  # edge 3 L=15.2m floor0
# render1 fix: deep porch absent; full porch, chimney and dormer added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.95,h=2.40,depth=2.4,ncols=5,col_mat='brick')  # reviewer: deep full porch, brick piers
chimney_at(b,1.83,0.94,6.90,s=0.80)
dormer(b,-4.86,-1.11,3.05,w=2.2,d=1.45,h=0.75,yaw=1.567)
dormer(b,1.81,-1.14,3.05,w=2.2,d=1.45,h=0.75,yaw=1.567)
# Independent reviewer fix (tranche25, separate agent): deep full porch raised/widened with brick piers implied, eyebrow dormers enlarged/flattened
finish(b,EAVE,TOTAL,['1st Craftsman bungalow 1031sqft, wide overhanging roof, deep full porch brick piers, lap siding, brick chimney; nomination photos are largely family/porch views, form from Sec7','Queue footprint 142m2 height 7.9 floors 2 score 75.7 front edge 3 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
