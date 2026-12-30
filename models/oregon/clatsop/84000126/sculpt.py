#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84000126 Staples, Norris, House, Astoria -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2.5st Craftsman Bungalow, low flared hip roofs, narrow weatherboard, 46ft east veranda wrapping north, square columns, bay windows, brick chimney; photo east elevation
# Footprint-rooted on Overture GERS e726023f-f950-45bd-a5ad-3758f901aac6 (queue area 214 m2, height 5.537668228149414, floors 2, score 54.3). Front edge 3 (E, 13.9 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'e726023f-f950-45bd-a5ad-3758f901aac6','version':2,
  'outline':[[-123.828484,46.1838551],[-123.8285581,46.1838534],[-123.8285533,46.1837552],[-123.8283325,46.1837605],[-123.8283387,46.1838864],[-123.8284284,46.1838843],[-123.8284277,46.1838689],[-123.8284846,46.1838675],[-123.828484,46.1838551]]},
]
footprints.use(FOOTPRINTS, name='Staples, Norris, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84000126'; AZ=100; EAVE=6.2; TOTAL=9.0; FRONT=3
b=B(REF,wall=(0.62, 0.58, 0.48),roof=(0.38, 0.34, 0.3),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,2,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 0 L=5.7m floor0
panels(b,0,2,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 0 L=5.7m floor1
panels(b,1,3,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 1 L=10.9m floor0
panels(b,1,3,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 1 L=10.9m floor1
panels(b,2,5,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 2 L=17.0m floor0
panels(b,2,5,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 2 L=17.0m floor1
panels(b,3,4,0.85,2.65,w=0.95,arch=False,door_at=2)  # edge 3 L=13.9m floor0
panels(b,3,4,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 3 L=13.9m floor1
panels(b,4,2,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 4 L=6.9m floor0
panels(b,4,2,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 4 L=6.9m floor1
panels(b,6,1,0.85,2.65,w=0.95,arch=False,door_at=None)  # edge 6 L=4.4m floor0
panels(b,6,1,3.95,5.75,w=0.95,arch=False,door_at=None)  # edge 6 L=4.4m floor1
# render1 fix: veranda read as shallow slab; deepened porch and added bay/chimney
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
porch_cols(b,FRONT,width_frac=0.98,h=3.10,depth=2.6,ncols=6)
bay(b,FRONT,t=0.72,w=2.8,depth=1.0,h0=0.3,h1=5.80)
chimney_at(b,4.78,-0.17,10.60,s=0.70)
dormer(b,6.68,-5.30,5.65,w=2.2,d=1.45,h=1.6,yaw=3.176)
dormer(b,6.47,0.82,5.65,w=2.2,d=1.45,h=1.6,yaw=3.176)
# Independent reviewer fix (tranche25, separate agent): east veranda widened/deepened to Sec7 46ft wrap, dormers enlarged to gabled east dormer scale, tall brick chimney, azimuth to east front
dormer(b,7.60,-2.00,6.00,w=2.40,d=1.50,h=1.60,yaw=-1.571)  # reviewer: east dormer (photo)

finish(b,EAVE,TOTAL,['2.5st Craftsman Bungalow, low flared hip roofs, narrow weatherboard, 46ft east veranda wrapping north, square columns, bay windows, brick chimney; photo east elevation','Queue footprint 214m2 height 5.537668228149414 floors 2 score 54.3 front edge 3 (E)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
