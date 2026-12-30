#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003745 Mills, Lewis H., House, Portland -- MANUAL bespoke sculpt, Oregon tranche25.
# Evidence read/viewed: 2.5st Colonial Revival Mills townhouse 46x28ft + kitchen wing, 35ft high, channel siding quoins, hipped roof entablature, round-arch dormers, 2 tall brick chimneys, shutters; photo south front
# Footprint-rooted on Overture GERS 245ae266-c823-41c1-824c-39aa83e462ba (queue area 182 m2, height 10.9, floors 3, score 75.8). Front edge 4 (S, 14.4 m).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'245ae266-c823-41c1-824c-39aa83e462ba','version':1,
  'outline':[[-122.6933298,45.5279671],[-122.6933758,45.5279658],[-122.6933782,45.5280103],[-122.6934596,45.528008],[-122.6934516,45.527865],[-122.6932671,45.5278701],[-122.6932718,45.5279541],[-122.693329,45.5279526],[-122.6933298,45.5279671]]},
]
footprints.use(FOOTPRINTS, name='Mills, Lewis H., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='82003745'; AZ=35; EAVE=8.2; TOTAL=10.7; FRONT=4
b=B(REF,wall=(0.86, 0.84, 0.78),roof=(0.36, 0.34, 0.32),trim=(0.90,0.86,0.76),accent=(0.28,0.30,0.32)); b.colors['brick']=(0.56,0.34,0.28); b.colors['stone']=(0.62,0.60,0.55)
b.walls(EAVE,mat='wall')
band(b,0.0,0.55,'stone',0.10)  # foundation/basement plinth from nomination
b.gable_roof(EAVE,TOTAL,hip=True)  # footprint-rooted hip (render1 prism overhung on diagonal plans)
panels(b,0,1,0.85,2.44,w=0.95,arch=False,door_at=None)  # edge 0 L=3.6m floor0
panels(b,0,1,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 0 L=3.6m floor1
panels(b,0,1,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 0 L=3.6m floor2
panels(b,1,1,0.85,2.44,w=0.95,arch=False,door_at=None)  # edge 1 L=4.9m floor0
panels(b,1,1,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 1 L=4.9m floor1
panels(b,1,1,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 1 L=4.9m floor2
panels(b,2,2,0.85,2.44,w=0.95,arch=False,door_at=None)  # edge 2 L=6.4m floor0
panels(b,2,2,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 2 L=6.4m floor1
panels(b,2,2,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 2 L=6.4m floor2
panels(b,3,5,0.85,2.44,w=0.95,arch=False,door_at=None)  # edge 3 L=15.8m floor0
panels(b,3,5,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 3 L=15.8m floor1
panels(b,3,5,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 3 L=15.8m floor2
panels(b,4,4,0.85,2.44,w=0.95,arch=False,door_at=2)  # edge 4 L=14.4m floor0
panels(b,4,4,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 4 L=14.4m floor1
panels(b,4,4,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 4 L=14.4m floor2
panels(b,5,3,0.85,2.44,w=0.95,arch=False,door_at=None)  # edge 5 L=9.3m floor0
panels(b,5,3,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 5 L=9.3m floor1
panels(b,5,3,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 5 L=9.3m floor2
panels(b,6,1,0.85,2.44,w=0.95,arch=False,door_at=None)  # edge 6 L=4.5m floor0
panels(b,6,1,3.58,5.17,w=0.95,arch=False,door_at=None)  # edge 6 L=4.5m floor1
panels(b,6,1,6.32,7.85,w=0.95,arch=True,door_at=None)  # edge 6 L=4.5m floor2
# render1 fix: dormers/chimneys missing; dormers, chimneys and entablature band added
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap
dormer(b,-3.63,-6.76,8.20,w=1.7,d=1.45,h=1.5,yaw=1.610)
dormer(b,2.70,-6.52,8.20,w=1.7,d=1.45,h=1.5,yaw=1.610)
chimney_at(b,4.41,-0.22,11.40,s=0.95)
band2(b,7.65,8.08,'trim',0.20)
band2(b,2.55,2.91,'trim',0.16)
porch_cols(b,FRONT,width_frac=0.30,h=3.00,depth=1.6,ncols=4)  # reviewer: flat canopy portico (Sec7)
# Independent reviewer fix (tranche25, separate agent): oversize arch panel removed, flat-canopy portico added, dormers enlarged, second end chimney, entablature band kept
chimney_at(b,-6.20,-0.22,11.40,s=0.80)  # reviewer: second tall end chimney (Sec7 east+west ends)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival Mills townhouse 46x28ft + kitchen wing, 35ft high, channel siding quoins, hipped roof entablature, round-arch dormers, 2 tall brick chimneys, shutters; photo south front','Queue footprint 182m2 height 10.9 floors 3 score 75.8 front edge 4 (S)'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW', 'Colours inferred where nomination photos are B&W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + photo, checked vs Overture height')
